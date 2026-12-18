#!/usr/bin/env python3
"""Exact IIT-4.0 study: causal_bottleneck_hourglass_n4.

Nodes (n = 4): (H1, H2, A, O) = (0, 1, 2, 3)
- H1, H2: human inputs receiving institutional feedback O -> {H1, H2} with strength f in {0.0, 0.5, 1.0}
- A: algorithmic choke-point receiving strictly from {H1, H2} via rule in {AND, XOR, MAJ}
- O: institutional outcome receiving from A and direct human bypass {H1, H2} -> O with strength b in {0.0, 0.25, 0.5, 0.75, 1.0}
- Uniform symmetric channel noise eps in [0, 0.5]
"""

from __future__ import annotations

import argparse
import hashlib
import itertools
import json
import os
import pathlib
import pickle
import time
from concurrent.futures import ProcessPoolExecutor
from typing import Any

os.environ["PYPHI_WELCOME_OFF"] = "yes"

import numpy as np
import pyphi
from pyphi import exceptions as pyphi_exc
from pyphi import new_big_phi as nbp
from pyphi import partition as pyphi_part
from pyphi.tpm import ExplicitTPM

pyphi.config.PROGRESS_BARS = False
pyphi.config.PARALLEL = False

NODE_LABELS = ("H1", "H2", "A", "O")
RULES = ("AND", "XOR", "MAJ")
FEEDBACK_LEVELS = (0.0, 0.5, 1.0)
BYPASS_LEVELS = (0.0, 0.25, 0.5, 0.75, 1.0)
CORNER_EPS_LEVELS = (0.0, 0.01, 0.05, 0.15, 0.30, 0.50)
MAIN_EPS = 0.05
TOL = 1e-12

ALL_SUBSETS_GE2 = tuple(
    subset
    for k in (2, 3, 4)
    for subset in itertools.combinations(range(4), k)
)


def state_from_index_loli(s: int) -> tuple[int, int, int, int]:
    return (s & 1, (s >> 1) & 1, (s >> 2) & 1, (s >> 3) & 1)


def gate2(rule: str, x0: int, x1: int) -> float:
    if rule == "AND":
        return 1.0 if (x0 == 1 and x1 == 1) else 0.0
    if rule == "XOR":
        return float(x0 ^ x1)
    if rule == "MAJ":
        return 0.5 * (x0 + x1)
    raise ValueError(f"Unknown rule: {rule}")


def gate3(rule: str, x0: int, x1: int, x2: int) -> float:
    if rule == "AND":
        return 1.0 if (x0 + x1 + x2 == 3) else 0.0
    if rule == "XOR":
        return float(x0 ^ x1 ^ x2)
    if rule == "MAJ":
        return 1.0 if (x0 + x1 + x2 >= 2) else 0.0
    raise ValueError(f"Unknown rule: {rule}")


def build_tpm_and_cm(rule: str, f: float, b: float, eps: float) -> tuple[np.ndarray, np.ndarray]:
    """Build (16, 4) LOLI state-by-node TPM and (4, 4) analytic connectivity matrix."""
    tpm = np.zeros((16, 4), dtype=float)
    for s in range(16):
        h1, h2, a, o = state_from_index_loli(s)
        p_h1 = (1.0 - f) * 0.5 + f * o
        p_h2 = (1.0 - f) * 0.5 + f * o
        p_a = gate2(rule, h1, h2)
        p_o = (1.0 - b) * a + b * gate3(rule, h1, h2, a)
        raw = (p_h1, p_h2, p_a, p_o)
        for j, p in enumerate(raw):
            tpm[s, j] = (1.0 - 2.0 * eps) * p + eps

    cm = np.zeros((4, 4), dtype=int)
    if eps < 0.5:
        if f > 0.0:
            cm[3, 0] = 1
            cm[3, 1] = 1
        cm[0, 2] = 1
        cm[1, 2] = 1
        cm[2, 3] = 1
        if b > 0.0:
            cm[0, 3] = 1
            cm[1, 3] = 1
    return tpm, cm


def tpm_derived_cm(tpm: np.ndarray, tol: float = 1e-12) -> np.ndarray:
    """Exact causal dependence CM directly from the (16, 4) LOLI TPM."""
    cm = np.zeros((4, 4), dtype=int)
    for i in range(4):
        bit = 1 << i
        for j in range(4):
            dep = False
            for s in range(16):
                if (s & bit) == 0:
                    if abs(tpm[s, j] - tpm[s | bit, j]) > tol:
                        dep = True
                        break
            cm[i, j] = 1 if dep else 0
    return cm


def eval_single_network(task: tuple[str, float, float, float]) -> dict[str, Any]:
    """Evaluate all 16 states and all 11 subsets (size >= 2) for one (rule, f, b, eps)."""
    pyphi.config.PROGRESS_BARS = False
    pyphi.config.PARALLEL = False
    rule, f, b, eps = task
    tpm, cm = build_tpm_and_cm(rule, f, b, eps)
    derived_cm = tpm_derived_cm(tpm)
    cm_exact_match = bool(np.array_equal(cm, derived_cm))

    net = pyphi.Network(tpm, cm=cm, node_labels=NODE_LABELS)

    sia_calls = 0
    unreachable_whole = 0
    unreachable_subsets = 0
    evaluable_subsets = 0
    total_subset_attempts = 16 * len(ALL_SUBSETS_GE2)
    negative_raw_count = 0
    min_raw_phi = 0.0
    pickle_doubling_observed = 0

    whole_clamped_phis: list[float] = []
    whole_raw_phis: list[float] = []
    win_phis: list[float] = []
    pos_win_count = 0
    whole_win_count = 0
    a_in_pos_win = 0
    h1_in_pos_win = 0
    h2_in_pos_win = 0
    both_h_in_pos_win = 0
    max_subset_phi = 0.0

    for s in range(16):
        state = state_from_index_loli(s)
        best_phi = -1.0
        best_subsets: list[tuple[int, ...]] = []

        for subset in ALL_SUBSETS_GE2:
            try:
                sub = pyphi.Subsystem(net, state, nodes=subset)
            except pyphi_exc.StateUnreachableError as err:
                unreachable_subsets += 1
                if len(subset) == 4:
                    unreachable_whole += 1
                # Live check of StateUnreachableError pickle doubling
                rt = pickle.loads(pickle.dumps(err))
                if str(rt).count("cannot be reached") >= 2:
                    pickle_doubling_observed += 1
                continue

            evaluable_subsets += 1
            res = nbp.sia(sub)
            sia_calls += 1
            raw_phi = float(res.phi)
            if raw_phi < -TOL:
                negative_raw_count += 1
                if raw_phi < min_raw_phi:
                    min_raw_phi = raw_phi
            clamped_phi = max(0.0, raw_phi)

            if len(subset) == 4:
                whole_raw_phis.append(raw_phi)
                whole_clamped_phis.append(clamped_phi)

            if clamped_phi > max_subset_phi:
                max_subset_phi = clamped_phi

            if clamped_phi > best_phi + TOL:
                best_phi = clamped_phi
                best_subsets = [subset]
            elif abs(clamped_phi - best_phi) <= TOL:
                best_subsets.append(subset)

        if best_phi < 0.0:
            best_phi = 0.0
        win_phis.append(best_phi)

        if best_phi > TOL and best_subsets:
            pos_win_count += 1
            # Tie-safe fractional inclusion across tied winning complexes
            inv_k = 1.0 / len(best_subsets)
            if any(len(sub) == 4 for sub in best_subsets):
                whole_win_count += sum(inv_k for sub in best_subsets if len(sub) == 4)
            a_in_pos_win += sum(inv_k for sub in best_subsets if 2 in sub)
            h1_in_pos_win += sum(inv_k for sub in best_subsets if 0 in sub)
            h2_in_pos_win += sum(inv_k for sub in best_subsets if 1 in sub)
            both_h_in_pos_win += sum(inv_k for sub in best_subsets if (0 in sub and 1 in sub))

    mean_whole_clamped = float(np.mean(whole_clamped_phis)) if whole_clamped_phis else 0.0
    mean_whole_raw = float(np.mean(whole_raw_phis)) if whole_raw_phis else 0.0
    mean_win_phi = float(np.mean(win_phis)) if win_phis else 0.0

    return {
        "rule": rule,
        "f": f,
        "b": b,
        "eps": eps,
        "cm_exact_match": cm_exact_match,
        "sia_calls": sia_calls,
        "evaluable_subsets": evaluable_subsets,
        "total_subset_attempts": total_subset_attempts,
        "subset_coverage": evaluable_subsets / total_subset_attempts,
        "unreachable_whole": unreachable_whole,
        "unreachable_subsets": unreachable_subsets,
        "negative_raw_count": negative_raw_count,
        "min_raw_phi": min_raw_phi,
        "pickle_doubling_observed": pickle_doubling_observed,
        "mean_whole_clamped_phi": mean_whole_clamped,
        "mean_whole_raw_phi": mean_whole_raw,
        "max_whole_clamped_phi": float(max(whole_clamped_phis)) if whole_clamped_phis else 0.0,
        "mean_win_phi": mean_win_phi,
        "max_subset_phi": max_subset_phi,
        "pos_win_states": pos_win_count,
        "whole_win_rate": (whole_win_count / pos_win_count) if pos_win_count > 0 else 0.0,
        "a_inclusion_rate": (a_in_pos_win / pos_win_count) if pos_win_count > 0 else 0.0,
        "h1_inclusion_rate": (h1_in_pos_win / pos_win_count) if pos_win_count > 0 else 0.0,
        "h2_inclusion_rate": (h2_in_pos_win / pos_win_count) if pos_win_count > 0 else 0.0,
        "mean_human_inclusion_rate": (
            0.5 * (h1_in_pos_win + h2_in_pos_win) / pos_win_count
            if pos_win_count > 0
            else 0.0
        ),
        "both_human_inclusion_rate": (both_h_in_pos_win / pos_win_count) if pos_win_count > 0 else 0.0,
    }


def permute_tpm_and_cm(
    tpm: np.ndarray, cm: np.ndarray, perm: tuple[int, int, int, int]
) -> tuple[np.ndarray, np.ndarray]:
    """Relabel nodes so new node k corresponds to old node perm[k]."""
    new_tpm = np.zeros_like(tpm)
    for new_s in range(16):
        new_bits = state_from_index_loli(new_s)
        old_bits = [0, 0, 0, 0]
        for new_idx, old_idx in enumerate(perm):
            old_bits[old_idx] = new_bits[new_idx]
        old_s = old_bits[0] + 2 * old_bits[1] + 4 * old_bits[2] + 8 * old_bits[3]
        for new_j, old_j in enumerate(perm):
            new_tpm[new_s, new_j] = tpm[old_s, old_j]
    idx = list(perm)
    new_cm = cm[np.ix_(idx, idx)]
    return new_tpm, new_cm


def run_c2_relabeling(quick: bool = False) -> dict[str, Any]:
    """Control C2: node-relabeling invariance over S_4 permutations."""
    perms = list(itertools.permutations(range(4)))
    if quick:
        perms = [(0, 1, 2, 3), (3, 2, 1, 0), (2, 0, 3, 1)]
    rules = ("AND", "XOR", "MAJ")
    f, b, eps = 1.0, 0.5, MAIN_EPS

    sia_calls = 0
    max_raw_asym = 0.0
    max_clamped_asym = 0.0
    raw_asym_cases = 0
    clamped_asym_cases = 0
    total_comparisons = 0
    worst_raw_detail: dict[str, Any] | None = None
    worst_clamped_detail: dict[str, Any] | None = None

    for rule in rules:
        base_tpm, base_cm = build_tpm_and_cm(rule, f, b, eps)
        base_net = pyphi.Network(base_tpm, cm=base_cm, node_labels=NODE_LABELS)
        base_raw = []
        base_clamped = []
        for s in range(16):
            st = state_from_index_loli(s)
            res = nbp.sia(pyphi.Subsystem(base_net, st, nodes=base_net.node_indices))
            sia_calls += 1
            r = float(res.phi)
            base_raw.append(r)
            base_clamped.append(max(0.0, r))

        for perm in perms:
            if perm == (0, 1, 2, 3):
                continue
            p_tpm, p_cm = permute_tpm_and_cm(base_tpm, base_cm, perm)
            p_labels = tuple(NODE_LABELS[i] for i in perm)
            p_net = pyphi.Network(p_tpm, cm=p_cm, node_labels=p_labels)
            for s in range(16):
                old_bits = state_from_index_loli(s)
                new_st = tuple(old_bits[i] for i in perm)
                res = nbp.sia(pyphi.Subsystem(p_net, new_st, nodes=p_net.node_indices))
                sia_calls += 1
                r = float(res.phi)
                c = max(0.0, r)
                d_raw = abs(r - base_raw[s])
                d_clamped = abs(c - base_clamped[s])
                total_comparisons += 1
                if d_raw > 1e-9:
                    raw_asym_cases += 1
                if d_clamped > 1e-9:
                    clamped_asym_cases += 1
                if d_raw > max_raw_asym:
                    max_raw_asym = d_raw
                    worst_raw_detail = {
                        "rule": rule,
                        "perm": list(perm),
                        "base_state": list(old_bits),
                        "base_raw": base_raw[s],
                        "perm_raw": r,
                        "diff": d_raw,
                    }
                if d_clamped > max_clamped_asym:
                    max_clamped_asym = d_clamped
                    worst_clamped_detail = {
                        "rule": rule,
                        "perm": list(perm),
                        "base_state": list(old_bits),
                        "base_clamped": base_clamped[s],
                        "perm_clamped": c,
                        "diff": d_clamped,
                    }

    return {
        "permutations_tested": len(perms),
        "rules_tested": list(rules),
        "total_comparisons": total_comparisons,
        "sia_calls": sia_calls,
        "raw_asym_cases": raw_asym_cases,
        "clamped_asym_cases": clamped_asym_cases,
        "max_raw_asymmetry": max_raw_asym,
        "max_clamped_asymmetry": max_clamped_asym,
        "worst_raw_detail": worst_raw_detail,
        "worst_clamped_detail": worst_clamped_detail,
        "pass_clamped": max_clamped_asym <= 1e-9,
        "pass_raw": max_raw_asym <= 1e-9,
    }


def verify_pyphi_integrity() -> dict[str, Any]:
    """Hash all 77 installed pyphi .py files and verify zero modifications against distribution RECORD if present."""
    pyphi_dir = pathlib.Path(pyphi.__file__).parent
    py_files = sorted(pyphi_dir.rglob("*.py"))
    hashes: dict[str, str] = {}
    for fp in py_files:
        rel = str(fp.relative_to(pyphi_dir))
        hashes[rel] = hashlib.sha256(fp.read_bytes()).hexdigest()

    # Check dist-info RECORD if available
    sp = pyphi_dir.parent
    dist_infos = sorted(sp.glob("pyphi-*.dist-info"))
    modified_files: list[str] = []
    record_checked = False
    if dist_infos:
        rec = dist_infos[0] / "RECORD"
        if rec.exists():
            record_checked = True
            import base64
            for line in rec.read_text().splitlines():
                parts = line.split(",")
                if len(parts) >= 2 and parts[0].startswith("pyphi/") and parts[0].endswith(".py"):
                    rel = parts[0][len("pyphi/"):]
                    if parts[1].startswith("sha256=") and rel in hashes:
                        expected_b64 = parts[1][len("sha256="):]
                        actual_b64 = base64.urlsafe_b64encode(
                            bytes.fromhex(hashes[rel])
                        ).rstrip(b"=").decode("ascii")
                        if actual_b64 != expected_b64:
                            modified_files.append(rel)

    # Also check graphillion stub presence
    graphillion_path = sp / "graphillion.py"
    return {
        "pyphi_dir": str(pyphi_dir),
        "py_file_count": len(py_files),
        "record_checked": record_checked,
        "modified_count": len(modified_files),
        "modified_files": modified_files,
        "tree_sha256": hashlib.sha256(
            json.dumps(hashes, sort_keys=True).encode("utf-8")
        ).hexdigest(),
        "graphillion_stub_present": graphillion_path.exists(),
        "graphillion_stub_path": str(graphillion_path),
    }


def run_pyphi_upstream_audit(
    network_rows: list[dict[str, Any]],
    c2: dict[str, Any],
    integrity: dict[str, Any],
) -> dict[str, Any]:
    """Run targeted, empirically grounded probes for PyPhi 4.0 upstream defects."""
    defects: list[dict[str, Any]] = []

    # 1. Negative raw sia.phi
    total_neg = sum(r["negative_raw_count"] for r in network_rows)
    min_raw = min((r["min_raw_phi"] for r in network_rows), default=0.0)
    defects.append({
        "id": "negative_raw_sia_phi",
        "reproduced": total_neg > 0,
        "location": "pyphi/new_big_phi/__init__.py:297-335",
        "summary": "pyphi.new_big_phi.sia() returns strictly negative raw sia.phi values instead of clamping at 0.0.",
        "evidence": {
            "negative_raw_count": total_neg,
            "min_raw_phi": min_raw,
        },
    })

    # 2. Node-relabeling asymmetry (raw and/or clamped)
    defects.append({
        "id": "node_relabeling_asymmetry",
        "reproduced": (c2["raw_asym_cases"] > 0) or (c2["clamped_asym_cases"] > 0),
        "location": "pyphi/new_big_phi/__init__.py:297-335 (tie-breaking / partition enumeration order)",
        "summary": "Permuting node labels changes sia.phi across isomorphic networks.",
        "evidence": {
            "raw_asym_cases": c2["raw_asym_cases"],
            "clamped_asym_cases": c2["clamped_asym_cases"],
            "max_raw_asymmetry": c2["max_raw_asymmetry"],
            "max_clamped_asymmetry": c2["max_clamped_asymmetry"],
            "worst_raw_detail": c2["worst_raw_detail"],
            "worst_clamped_detail": c2["worst_clamped_detail"],
        },
    })

    # 3. infer_cm() 1e-9 ghost edge
    tpm_null, _ = build_tpm_and_cm("AND", 0.0, 0.0, 0.50)
    ghost_tpm = tpm_null.copy()
    ghost_tpm[1, 3] += 1e-9  # H1 bit=1 perturbs O by 1e-9
    etpm_ghost = ExplicitTPM(ghost_tpm)
    inferred_ghost = etpm_ghost.infer_cm()
    ghost_edge_present = bool(inferred_ghost[0, 3] == 1)
    defects.append({
        "id": "infer_cm_1e9_ghost_edge",
        "reproduced": ghost_edge_present,
        "location": "pyphi/tpm.py:478-488 (infer_cm -> infer_edge exact inequality)",
        "summary": "ExplicitTPM.infer_cm() infers a causal edge from a 1e-9 floating-point perturbation on an otherwise null TPM.",
        "evidence": {
            "perturbation": 1e-9,
            "inferred_edge_0_3": int(inferred_ghost[0, 3]),
            "inferred_cm_sum": int(inferred_ghost.sum()),
        },
    })

    # 4. NullPhiStructure missing node_indices (and returned by maximal_complex on null network)
    null_net = pyphi.Network(tpm_null, cm=np.zeros((4, 4), dtype=int), node_labels=NODE_LABELS)
    mc_null = nbp.maximal_complex(null_net, (0, 0, 0, 0))
    null_missing_attr = False
    null_err = ""
    try:
        _ = mc_null.node_indices
    except AttributeError as e:
        null_missing_attr = True
        null_err = str(e)
    defects.append({
        "id": "null_phi_structure_missing_node_indices",
        "reproduced": null_missing_attr,
        "location": "pyphi/new_big_phi/__init__.py:519-526 and 578-582",
        "summary": "maximal_complex() returns NullPhiStructure on irreducible-free networks, which lacks .node_indices (AttributeError) unlike SystemIrreducibilityAnalysis.",
        "evidence": {
            "returned_type": type(mc_null).__name__,
            "error": null_err,
        },
    })

    # 5. maximal_complex() returns singleton or disagrees with size>=2 complex scan
    tpm_hg, cm_hg = build_tpm_and_cm("AND", 1.0, 0.0, MAIN_EPS)
    net_hg = pyphi.Network(tpm_hg, cm=cm_hg, node_labels=NODE_LABELS)
    singleton_states = 0
    mc_examples = []
    for s in range(16):
        st = state_from_index_loli(s)
        mc = nbp.maximal_complex(net_hg, st)
        if hasattr(mc, "node_indices") and len(mc.node_indices) == 1:
            singleton_states += 1
            if len(mc_examples) < 3:
                mc_examples.append({"state": list(st), "nodes": list(mc.node_indices), "phi": float(mc.phi)})
    defects.append({
        "id": "maximal_complex_singleton_winner",
        "reproduced": singleton_states > 0,
        "location": "pyphi/new_big_phi/__init__.py:578-582",
        "summary": "maximal_complex() can select a 1-node singleton as the winning complex on a 4-node connected hourglass network.",
        "evidence": {
            "tested_network": "AND, f=1.0, b=0.0, eps=0.05",
            "singleton_winning_states_of_16": singleton_states,
            "examples": mc_examples,
        },
    })

    # 6. ExplicitTPM.conditionally_independent() 2D state-by-node TPM crash
    ci_crashed = False
    ci_err = ""
    try:
        ExplicitTPM(tpm_hg).conditionally_independent()
    except ValueError as e:
        ci_crashed = True
        ci_err = str(e)
    defects.append({
        "id": "conditionally_independent_2d_tpm_crash",
        "reproduced": ci_crashed,
        "location": "pyphi/tpm.py:329-347",
        "summary": "ExplicitTPM.conditionally_independent() crashes with ValueError broadcast mismatch when initialized with a 2D state-by-node TPM.",
        "evidence": {
            "tpm_shape": list(tpm_hg.shape),
            "error": ci_err,
        },
    })

    # 7. StateUnreachableError pickle doubling (both live from sweep + direct check)
    live_pickle_doublings = sum(r["pickle_doubling_observed"] for r in network_rows)
    err_direct = pyphi_exc.StateUnreachableError((0, 1, 0, 1))
    rt_direct = pickle.loads(pickle.dumps(err_direct))
    direct_doubled = str(rt_direct).count("cannot be reached") >= 2
    defects.append({
        "id": "state_unreachable_error_pickle_doubling",
        "reproduced": direct_doubled,
        "location": "pyphi/exceptions.py:13-19",
        "summary": "StateUnreachableError.__init__ formats its message without custom __reduce__, doubling the error string on pickle round-trip.",
        "evidence": {
            "live_sweep_doublings": live_pickle_doublings,
            "original_str": str(err_direct),
            "unpickled_str": str(rt_direct),
        },
    })

    # 8. _cut_matrices(4, symmetric=True) produces asymmetric matrices
    sym_mats = list(pyphi_part._cut_matrices(4, symmetric=True))
    asym_count = sum(1 for m in sym_mats if not np.array_equal(m, m.T))
    defects.append({
        "id": "cut_matrices_symmetric_asymmetry",
        "reproduced": asym_count > 0,
        "location": "pyphi/partition.py:721-747",
        "summary": "_cut_matrices(4, symmetric=True) assigns identical flat arrays to triu_indices and tril_indices (row-major mismatch), producing non-symmetric matrices.",
        "evidence": {
            "total_matrices": len(sym_mats),
            "asymmetric_matrices": asym_count,
        },
    })

    # 9. validate.state_reachable() subset StateUnreachableError at eps = 0.0
    eps0_rows = [r for r in network_rows if r["eps"] == 0.0]
    eps0_unreach_sub = sum(r["unreachable_subsets"] for r in eps0_rows)
    eps0_unreach_whole = sum(r["unreachable_whole"] for r in eps0_rows)
    defects.append({
        "id": "validate_state_reachable_subset_error",
        "reproduced": eps0_unreach_sub > 0,
        "location": "pyphi/validate.py:121-132 (called from pyphi/subsystem.py:110-111)",
        "summary": "Deterministic eps=0.0 hourglass TPMs trigger StateUnreachableError in validate.state_reachable() on conditioned subsets.",
        "evidence": {
            "eps0_networks": len(eps0_rows),
            "unreachable_whole_states": eps0_unreach_whole,
            "unreachable_subset_states": eps0_unreach_sub,
        },
    })

    reproduced_count = sum(1 for d in defects if d["reproduced"])
    return {
        "pyphi_integrity": integrity,
        "defects_tested": len(defects),
        "defects_reproduced": reproduced_count,
        "defects": defects,
    }


def evaluate_hypotheses(
    rows: list[dict[str, Any]],
    c2: dict[str, Any],
    audit: dict[str, Any],
) -> dict[str, Any]:
    by_key = {(r["rule"], r["f"], r["b"], r["eps"]): r for r in rows}

    # H1: At f=1.0, eps=0.05, b=1.0 > b=0.0 for >=2/3 rules, and XOR gain >= 25%
    h1_details = {}
    h1_gains_pos = 0
    for rule in RULES:
        phi0 = by_key[(rule, 1.0, 0.0, MAIN_EPS)]["mean_whole_clamped_phi"]
        phi1 = by_key[(rule, 1.0, 1.0, MAIN_EPS)]["mean_whole_clamped_phi"]
        rel = ((phi1 - phi0) / phi0) if phi0 > TOL else float("inf") if phi1 > TOL else 0.0
        if phi1 > phi0 + TOL:
            h1_gains_pos += 1
        h1_details[rule] = {"phi_b0": phi0, "phi_b1": phi1, "abs_diff": phi1 - phi0, "rel_gain": rel}
    xor_rel = h1_details["XOR"]["rel_gain"]
    h1_supported = (h1_gains_pos >= 2) and (xor_rel >= 0.25)

    # H2: At f=0.0, eps=0.05, all 15 (rule, b) have mean_whole_clamped_phi == 0 and max_subset_phi == 0
    f0_rows = [r for r in rows if r["f"] == 0.0 and r["eps"] == MAIN_EPS]
    h2_max_whole = max((r["mean_whole_clamped_phi"] for r in f0_rows), default=0.0)
    h2_max_sub = max((r["max_subset_phi"] for r in f0_rows), default=0.0)
    h2_supported = (len(f0_rows) == 15) and (h2_max_whole <= TOL) and (h2_max_sub <= TOL)

    # H3: At f=1.0, eps=0.05 (pooled across 3 rules):
    # b=0.0: A inclusion >= 0.90 and (A - mean_human) >= 0.10
    # b=1.0: gap narrows by >= 50% relative to b=0.0
    def pooled_inclusion(b_val: float) -> tuple[float, float, float]:
        rlist = [by_key[(rule, 1.0, b_val, MAIN_EPS)] for rule in RULES]
        tot_pos = sum(r["pos_win_states"] for r in rlist)
        if tot_pos == 0:
            return 0.0, 0.0, 0.0
        a_inc = sum(r["a_inclusion_rate"] * r["pos_win_states"] for r in rlist) / tot_pos
        h_inc = sum(r["mean_human_inclusion_rate"] * r["pos_win_states"] for r in rlist) / tot_pos
        both_h = sum(r["both_human_inclusion_rate"] * r["pos_win_states"] for r in rlist) / tot_pos
        return a_inc, h_inc, both_h

    a0, h0, bh0 = pooled_inclusion(0.0)
    a1, h1_inc, bh1 = pooled_inclusion(1.0)
    gap0 = a0 - h0
    gap1 = a1 - h1_inc
    gap_narrowing_frac = ((gap0 - gap1) / gap0) if gap0 > TOL else 0.0
    h3_supported = (a0 >= 0.90) and (gap0 >= 0.10) and (gap_narrowing_frac >= 0.50)

    # H4: At f=1.0, eps=0.05 averaged across all 5 b levels: XOR > AND > MAJ and XOR/MAJ >= 1.5
    rule_means = {}
    for rule in RULES:
        rule_means[rule] = float(
            np.mean([by_key[(rule, 1.0, b_val, MAIN_EPS)]["mean_whole_clamped_phi"] for b_val in BYPASS_LEVELS])
        )
    xor_maj_ratio = (rule_means["XOR"] / rule_means["MAJ"]) if rule_means["MAJ"] > TOL else float("inf")
    h4_supported = (
        (rule_means["XOR"] > rule_means["AND"] + TOL)
        and (rule_means["AND"] > rule_means["MAJ"] + TOL)
        and (xor_maj_ratio >= 1.5)
    )

    # H5: Across all 6 corner-rule series, monotone non-increasing on eps in {0.01,0.05,0.15,0.30,0.50},
    # Phi_4(0.50) == 0.0, and eps=0.0 has subset_coverage < 1.0
    noisy_eps = (0.01, 0.05, 0.15, 0.30, 0.50)
    h5_series = {}
    all_mono = True
    all_null_zero = True
    all_eps0_below_100 = True
    for rule in RULES:
        for b_val in (0.0, 1.0):
            key = f"{rule}_b{b_val}"
            vals = [by_key[(rule, 1.0, b_val, e)]["mean_whole_clamped_phi"] for e in noisy_eps]
            mono = all(vals[i] >= vals[i + 1] - TOL for i in range(len(vals) - 1))
            null_ok = vals[-1] <= TOL
            cov0 = by_key[(rule, 1.0, b_val, 0.0)]["subset_coverage"]
            eps0_drop = cov0 < 1.0
            if not mono:
                all_mono = False
            if not null_ok:
                all_null_zero = False
            if not eps0_drop:
                all_eps0_below_100 = False
            h5_series[key] = {
                "phi_noisy": dict(zip([str(e) for e in noisy_eps], vals)),
                "monotone": mono,
                "null_zero": null_ok,
                "eps0_phi": by_key[(rule, 1.0, b_val, 0.0)]["mean_whole_clamped_phi"],
                "eps0_subset_coverage": cov0,
                "eps0_unreachable_subsets": by_key[(rule, 1.0, b_val, 0.0)]["unreachable_subsets"],
            }
    h5_supported = all_mono and all_null_zero and all_eps0_below_100

    # H6: >= 7 distinct upstream PyPhi 4.0 defects reproduced
    h6_supported = audit["defects_reproduced"] >= 7

    return {
        "H1": {"supported": h1_supported, "rules_with_gain": h1_gains_pos, "details": h1_details},
        "H2": {"supported": h2_supported, "f0_count": len(f0_rows), "max_whole_phi": h2_max_whole, "max_subset_phi": h2_max_sub},
        "H3": {
            "supported": h3_supported,
            "b0_a_inc": a0,
            "b0_h_inc": h0,
            "b0_both_h_inc": bh0,
            "b0_gap": gap0,
            "b1_a_inc": a1,
            "b1_h_inc": h1_inc,
            "b1_both_h_inc": bh1,
            "b1_gap": gap1,
            "gap_narrowing_frac": gap_narrowing_frac,
        },
        "H4": {"supported": h4_supported, "rule_means_f1_eps005": rule_means, "xor_to_maj_ratio": xor_maj_ratio},
        "H5": {
            "supported": h5_supported,
            "all_monotone": all_mono,
            "all_null_zero": all_null_zero,
            "all_eps0_below_100_coverage": all_eps0_below_100,
            "series": h5_series,
        },
        "H6": {
            "supported": h6_supported,
            "defects_reproduced": audit["defects_reproduced"],
            "defects_tested": audit["defects_tested"],
        },
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Causal bottleneck hourglass n=4 exact IIT-4.0 study")
    parser.add_argument("--jobs", type=int, default=2, help="Max worker processes (capped at 2)")
    parser.add_argument("--quick", action="store_true", help="Fast CI verification mode (<45s)")
    args = parser.parse_args()
    jobs = max(1, min(2, args.jobs))

    t0 = time.perf_counter()
    study_dir = pathlib.Path(__file__).resolve().parent
    results_dir = study_dir / "results"
    results_dir.mkdir(parents=True, exist_ok=True)

    if args.quick:
        # Fast CI subset: C1 null, f=0 feedforward, f=1 b=0 & b=1 for all 3 rules + eps=0.0 XOR corner
        tasks: list[tuple[str, float, float, float]] = [
            ("AND", 1.0, 0.0, 0.50),
            ("XOR", 1.0, 0.0, 0.50),
            ("MAJ", 1.0, 0.0, 0.50),
            ("AND", 0.0, 0.0, MAIN_EPS),
            ("XOR", 0.0, 1.0, MAIN_EPS),
            ("AND", 1.0, 0.0, MAIN_EPS),
            ("AND", 1.0, 1.0, MAIN_EPS),
            ("XOR", 1.0, 0.0, MAIN_EPS),
            ("XOR", 1.0, 1.0, MAIN_EPS),
            ("MAJ", 1.0, 0.0, MAIN_EPS),
            ("MAJ", 1.0, 1.0, MAIN_EPS),
            ("XOR", 1.0, 0.0, 0.0),
        ]
    else:
        task_set: set[tuple[str, float, float, float]] = set()
        for rule in RULES:
            for f in FEEDBACK_LEVELS:
                for b in BYPASS_LEVELS:
                    task_set.add((rule, f, b, MAIN_EPS))
        for rule in RULES:
            for b in (0.0, 1.0):
                for eps in CORNER_EPS_LEVELS:
                    task_set.add((rule, 1.0, b, eps))
        tasks = sorted(task_set)

    if jobs > 1:
        with ProcessPoolExecutor(max_workers=jobs) as ex:
            rows = list(ex.map(eval_single_network, tasks))
    else:
        rows = [eval_single_network(t) for t in tasks]

    c2 = run_c2_relabeling(quick=args.quick)
    integrity = verify_pyphi_integrity()
    audit = run_pyphi_upstream_audit(rows, c2, integrity)

    # Control C1: eps=0.50 max clamped Phi == 0.0
    c1_rows = [r for r in rows if r["eps"] == 0.50]
    c1_max_phi = max((r["max_subset_phi"] for r in c1_rows), default=0.0)
    c1_pass = (len(c1_rows) > 0) and (c1_max_phi <= TOL)

    # Control C3: analytic CM exactness + 0/77 PyPhi files modified
    cm_matches = sum(1 for r in rows if r["cm_exact_match"])
    c3_pass = (cm_matches == len(rows)) and (integrity["modified_count"] == 0)

    total_sia_calls = sum(r["sia_calls"] for r in rows) + c2["sia_calls"]
    elapsed = time.perf_counter() - t0

    if args.quick:
        by_key = {(r["rule"], r["f"], r["b"], r["eps"]): r for r in rows}
        print(f"C1 eps=0.50 null max_clamped_phi={c1_max_phi:.6f}: {'PASS' if c1_pass else 'FAIL'}")
        print(
            f"C2 relabeling ({c2['permutations_tested']} perms): "
            f"max_raw_asym={c2['max_raw_asymmetry']:.6f} max_clamped_asym={c2['max_clamped_asymmetry']:.6f} "
            f"{'PASS' if c2['pass_clamped'] else 'FAIL'}"
        )
        print(
            f"C3 analytic_cm={cm_matches}/{len(rows)} pyphi_modified={integrity['modified_count']}/{integrity['py_file_count']}: "
            f"{'PASS' if c3_pass else 'FAIL'}"
        )
        for rule in RULES:
            p0 = by_key[(rule, 1.0, 0.0, MAIN_EPS)]["mean_whole_clamped_phi"]
            p1 = by_key[(rule, 1.0, 1.0, MAIN_EPS)]["mean_whole_clamped_phi"]
            print(f"CORNER {rule} f=1.0 eps=0.05: b=0.0 Phi4={p0:.6f} -> b=1.0 Phi4={p1:.6f}")
        print(f"AUDIT defects_reproduced={audit['defects_reproduced']}/{audit['defects_tested']}")
        print(f"QUICK OK networks={len(rows)} sia_calls={total_sia_calls} elapsed={elapsed:.2f}s")
        return

    hypotheses = evaluate_hypotheses(rows, c2, audit)
    summary = {
        "study": "causal_bottleneck_hourglass_n4",
        "date": "2026-12-18",
        "n_nodes": 4,
        "node_labels": list(NODE_LABELS),
        "unique_networks": len(rows),
        "total_sia_calls": total_sia_calls,
        "runtime_seconds": elapsed,
        "controls": {
            "C1": {"pass": c1_pass, "null_networks": len(c1_rows), "max_clamped_phi": c1_max_phi},
            "C2": c2,
            "C3": {
                "pass": c3_pass,
                "cm_exact_matches": cm_matches,
                "total_networks": len(rows),
                "pyphi_modified_count": integrity["modified_count"],
                "pyphi_file_count": integrity["py_file_count"],
                "pyphi_tree_sha256": integrity["tree_sha256"],
                "graphillion_stub_present": integrity["graphillion_stub_present"],
            },
        },
        "hypotheses": hypotheses,
        "networks": rows,
    }

    (results_dir / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")
    (results_dir / "pyphi_audit.json").write_text(json.dumps(audit, indent=2) + "\n")

    print(f"FULL RUN COMPLETE: networks={len(rows)} sia_calls={total_sia_calls} elapsed={elapsed:.2f}s")
    print(f"C1={'PASS' if c1_pass else 'FAIL'} C2_clamped={'PASS' if c2['pass_clamped'] else 'FAIL'} C2_raw={'PASS' if c2['pass_raw'] else 'FAIL'} C3={'PASS' if c3_pass else 'FAIL'}")
    for hk in ("H1", "H2", "H3", "H4", "H5", "H6"):
        print(f"{hk}: {'SUPPORTED' if hypotheses[hk]['supported'] else 'REFUTED'}")
    print(f"PyPhi audit: {audit['defects_reproduced']}/{audit['defects_tested']} defects reproduced")


if __name__ == "__main__":
    main()
