#!/usr/bin/env python3
"""Exact IIT 4.0 study: Hub Star vs. Ring Homotopy (n = 4).

Nodes: (H1, H2, A, O) = indices (0, 1, 2, 3).
- alpha = 0.0: Centralized star hub (A <-> H1, A <-> H2, A <-> O; zero peer edges).
- alpha = 1.0: Decentralized bidirectional ring (H1 <-> A <-> O <-> H2 <-> H1; degree 2 everywhere).
- Convex state-by-node homotopy P_alpha(X_i' = 1 | s) = (1 - alpha) P_star + alpha P_ring.
"""

from __future__ import annotations

import argparse
import base64
import csv
import hashlib
import inspect
import itertools
import json
import os
import pathlib
import pickle
import time
from concurrent.futures import ProcessPoolExecutor

os.environ.setdefault("PYPHI_WELCOME_OFF", "yes")

import numpy as np
import pyphi
from pyphi import new_big_phi

# Required PyPhi configuration
pyphi.config.PROGRESS_BARS = False
pyphi.config.PARALLEL = False

NODE_LABELS = ("H1", "H2", "A", "O")
N_NODES = 4

# Parent sets in each endpoint topology (indices: H1=0, H2=1, A=2, O=3)
STAR_PARENTS = {
    0: (2,),          # H1 <- A
    1: (2,),          # H2 <- A
    2: (0, 1, 3),     # A  <- H1, H2, O
    3: (2,),          # O  <- A
}

RING_PARENTS = {
    0: (2, 1),        # H1 <- A, H2
    1: (0, 3),        # H2 <- H1, O
    2: (0, 3),        # A  <- H1, O
    3: (2, 1),        # O  <- A, H2
}

ALPHAS = (0.0, 0.25, 0.5, 0.75, 1.0)
COUPLINGS = (0.0, 0.25, 0.5, 0.75, 1.0)
RULES = ("AND", "XOR", "MAJ")
NOISE_GRID = (0.0, 0.01, 0.05, 0.15, 0.30, 0.50)

# All 11 multi-node subsets (size >= 2)
SUBSETS = tuple(
    sub
    for k in (2, 3, 4)
    for sub in itertools.combinations(range(N_NODES), k)
)

# All 16 states in PyPhi little-endian (LOLI) order: state index idx -> bit i is (idx >> i) & 1
ALL_STATES = tuple(
    tuple((idx >> i) & 1 for i in range(N_NODES))
    for idx in range(1 << N_NODES)
)


def rule_output(rule: str, parent_bits: tuple[int, ...]) -> float:
    d = len(parent_bits)
    k = sum(parent_bits)
    if rule == "AND":
        return 1.0 if k == d else 0.0
    if rule == "XOR":
        return 1.0 if (k % 2 == 1) else 0.0
    if rule == "MAJ":
        if 2 * k > d:
            return 1.0
        if 2 * k < d:
            return 0.0
        return 0.5
    raise ValueError(f"Unknown rule: {rule}")


def build_tpm_and_cm(
    alpha: float, coupling: float, rule: str, eps: float
) -> tuple[np.ndarray, np.ndarray]:
    """Build 16x4 state-by-node TPM (LOLI order) and 4x4 connectivity matrix."""
    tpm = np.zeros((1 << N_NODES, N_NODES), dtype=float)
    scale = (1.0 - 2.0 * eps) * coupling

    for idx, state in enumerate(ALL_STATES):
        for i in range(N_NODES):
            f_star = rule_output(rule, tuple(state[p] for p in STAR_PARENTS[i]))
            f_ring = rule_output(rule, tuple(state[p] for p in RING_PARENTS[i]))
            p_star = 0.5 + scale * (f_star - 0.5)
            p_ring = 0.5 + scale * (f_ring - 0.5)
            tpm[idx, i] = (1.0 - alpha) * p_star + alpha * p_ring

    cm = np.zeros((N_NODES, N_NODES), dtype=int)
    if alpha < 1.0:
        for dst, parents in STAR_PARENTS.items():
            for src in parents:
                cm[src, dst] = 1
    if alpha > 0.0:
        for dst, parents in RING_PARENTS.items():
            for src in parents:
                cm[src, dst] = 1
    return tpm, cm


def permute_tpm_and_cm(
    tpm: np.ndarray, cm: np.ndarray, perm: tuple[int, ...]
) -> tuple[np.ndarray, np.ndarray]:
    """Relabel nodes so new index j corresponds to old node perm[j]."""
    n = len(perm)
    new_tpm = np.zeros_like(tpm)
    for new_idx in range(1 << n):
        new_state = tuple((new_idx >> j) & 1 for j in range(n))
        old_state = [0] * n
        for j, old_i in enumerate(perm):
            old_state[old_i] = new_state[j]
        old_idx = sum(bit << i for i, bit in enumerate(old_state))
        for j, old_i in enumerate(perm):
            new_tpm[new_idx, j] = tpm[old_idx, old_i]

    new_cm = np.zeros_like(cm)
    for j_src, old_src in enumerate(perm):
        for j_dst, old_dst in enumerate(perm):
            new_cm[j_src, j_dst] = cm[old_src, old_dst]
    return new_tpm, new_cm


def _init_worker() -> None:
    os.environ["PYPHI_WELCOME_OFF"] = "yes"
    pyphi.config.PROGRESS_BARS = False
    pyphi.config.PARALLEL = False


def evaluate_cell(task: tuple[float, float, str, float]) -> dict:
    """Evaluate all 16 states x 11 multi-node subsystems for one (alpha, c, rule, eps)."""
    alpha, coupling, rule, eps = task
    tpm, cm = build_tpm_and_cm(alpha, coupling, rule, eps)
    network = pyphi.Network(tpm, cm=cm, node_labels=NODE_LABELS)

    phi4_clamped = []
    phi4_raw = []
    win_phis = []
    win_sizes = []
    node_wins = {lbl: 0 for lbl in NODE_LABELS}
    n_nonzero_winners = 0
    n_full4_winners = 0
    n_sia_calls = 0
    n_neg_raw = 0
    min_raw = 0.0
    neg_example = None
    n_unreachable = 0
    unreachable_full_reachable = 0
    pickle_doubled_count = 0
    pickle_example = None

    # Precompute full-network state reachability directly from TPM
    full_reachable = set()
    for s in ALL_STATES:
        test = tpm - np.array(s, dtype=float)
        if np.any(np.logical_and(-1.0 < test, test < 1.0).all(-1)):
            full_reachable.add(s)

    for state in ALL_STATES:
        best_phi = 0.0
        best_subs: list[tuple[int, ...]] = []
        for sub in SUBSETS:
            n_sia_calls += 1
            try:
                subsystem = pyphi.Subsystem(network, state, sub)
                sia_res = new_big_phi.sia(subsystem)
                raw_phi = float(sia_res.phi)
            except pyphi.exceptions.StateUnreachableError as err:
                n_unreachable += 1
                if state in full_reachable:
                    unreachable_full_reachable += 1
                rt = pickle.loads(pickle.dumps(err))
                if str(rt) != str(err) and str(err) in str(rt):
                    pickle_doubled_count += 1
                    if pickle_example is None:
                        pickle_example = {
                            "alpha": alpha,
                            "coupling": coupling,
                            "rule": rule,
                            "eps": eps,
                            "state": list(state),
                            "subset": [NODE_LABELS[i] for i in sub],
                            "original": str(err),
                            "unpickled": str(rt),
                        }
                raw_phi = 0.0

            if raw_phi < -1e-12:
                n_neg_raw += 1
                if raw_phi < min_raw:
                    min_raw = raw_phi
                    neg_example = {
                        "alpha": alpha,
                        "coupling": coupling,
                        "rule": rule,
                        "eps": eps,
                        "state": list(state),
                        "subset": [NODE_LABELS[i] for i in sub],
                        "raw_phi": raw_phi,
                    }

            clamped = max(0.0, raw_phi)
            if len(sub) == N_NODES:
                phi4_raw.append(raw_phi)
                phi4_clamped.append(clamped)

            # Tie-break: higher phi wins; equal phi favors larger cardinality; equal cardinality splits equally
            if clamped > best_phi + 1e-12:
                best_phi = clamped
                best_subs = [sub]
            elif clamped > 1e-12 and abs(clamped - best_phi) <= 1e-12:
                if not best_subs or len(sub) > len(best_subs[0]):
                    best_subs = [sub]
                elif len(sub) == len(best_subs[0]):
                    best_subs.append(sub)

        win_phis.append(best_phi)
        if best_subs and best_phi > 1e-12:
            n_nonzero_winners += 1
            win_len = len(best_subs[0])
            win_sizes.append(win_len)
            if win_len == N_NODES:
                n_full4_winners += 1
            w = 1.0 / len(best_subs)
            for bsub in best_subs:
                for i in bsub:
                    node_wins[NODE_LABELS[i]] += w
        else:
            win_sizes.append(0)

    p_inc = {lbl: node_wins[lbl] / len(ALL_STATES) for lbl in NODE_LABELS}
    human_inc = 0.5 * (p_inc["H1"] + p_inc["H2"])
    hub_skew = p_inc["A"] - human_inc

    return {
        "alpha": alpha,
        "coupling": coupling,
        "rule": rule,
        "eps": eps,
        "mean_phi4": float(np.mean(phi4_clamped)),
        "max_phi4": float(np.max(phi4_clamped)),
        "mean_phi4_raw": float(np.mean(phi4_raw)),
        "mean_win_phi": float(np.mean(win_phis)),
        "mean_win_size": float(np.mean(win_sizes)),
        "full4_win_rate": n_full4_winners / len(ALL_STATES),
        "nonzero_win_rate": n_nonzero_winners / len(ALL_STATES),
        "node_inclusion": p_inc,
        "human_inclusion": human_inc,
        "hub_inclusion": p_inc["A"],
        "hub_skew": hub_skew,
        "n_sia_calls": n_sia_calls,
        "n_neg_raw": n_neg_raw,
        "min_raw_phi": min_raw,
        "neg_example": neg_example,
        "n_unreachable": n_unreachable,
        "unreachable_full_reachable": unreachable_full_reachable,
        "pickle_doubled_count": pickle_doubled_count,
        "pickle_example": pickle_example,
    }


def evaluate_c2_cell(task: tuple[float, str, tuple[int, ...]]) -> dict:
    """C2 relabeling invariance check for one (alpha, rule) at c=1.0, eps=0.05."""
    alpha, rule, perm = task
    tpm, cm = build_tpm_and_cm(alpha, 1.0, rule, 0.05)
    net1 = pyphi.Network(tpm, cm=cm, node_labels=NODE_LABELS)

    ptpm, pcm = permute_tpm_and_cm(tpm, cm, perm)
    plabels = tuple(NODE_LABELS[i] for i in perm)
    net2 = pyphi.Network(ptpm, cm=pcm, node_labels=plabels)

    inv_perm = {old_i: new_j for new_j, old_i in enumerate(perm)}

    n_pairs = 0
    raw_asym = 0
    clamped_asym = 0
    max_raw_diff = 0.0
    max_clamped_diff = 0.0
    example_raw_asym = None

    for state in ALL_STATES:
        pstate = tuple(state[old_i] for old_i in perm)
        for sub in SUBSETS:
            n_pairs += 1
            psub = tuple(sorted(inv_perm[i] for i in sub))
            s1 = new_big_phi.sia(pyphi.Subsystem(net1, state, sub))
            s2 = new_big_phi.sia(pyphi.Subsystem(net2, pstate, psub))
            r1, r2 = float(s1.phi), float(s2.phi)
            c1, c2 = max(0.0, r1), max(0.0, r2)
            rd = abs(r1 - r2)
            cd = abs(c1 - c2)
            if rd > 1e-9:
                raw_asym += 1
                if rd > max_raw_diff:
                    max_raw_diff = rd
                    example_raw_asym = {
                        "alpha": alpha,
                        "rule": rule,
                        "state": list(state),
                        "subset": [NODE_LABELS[i] for i in sub],
                        "raw_orig": r1,
                        "raw_perm": r2,
                        "diff": rd,
                    }
            if cd > 1e-9:
                clamped_asym += 1
                if cd > max_clamped_diff:
                    max_clamped_diff = cd

    return {
        "alpha": alpha,
        "rule": rule,
        "perm": list(perm),
        "n_pairs": n_pairs,
        "raw_asym": raw_asym,
        "clamped_asym": clamped_asym,
        "max_raw_diff": max_raw_diff,
        "max_clamped_diff": max_clamped_diff,
        "example_raw_asym": example_raw_asym,
    }


def check_c3_pyphi_integrity() -> dict:
    """C3: Verify SHA-256 hashes of all 77 PyPhi .py files against RECORD."""
    pyphi_dir = pathlib.Path(inspect.getfile(pyphi)).parent
    sp = pyphi_dir.parent
    dist_infos = sorted(sp.glob("pyphi*.dist-info"))
    if not dist_infos:
        raise RuntimeError("Could not find pyphi*.dist-info")
    dist_info = dist_infos[0]
    record_path = dist_info / "RECORD"
    checked = 0
    modified = []
    for row in csv.reader(record_path.open()):
        rel, digest, _size = row
        if not rel.startswith("pyphi/") or not rel.endswith(".py"):
            continue
        checked += 1
        p = sp / rel
        if not p.exists():
            modified.append({"file": rel, "reason": "missing"})
            continue
        if digest.startswith("sha256="):
            h = (
                base64.urlsafe_b64encode(hashlib.sha256(p.read_bytes()).digest())
                .decode()
                .rstrip("=")
            )
            if h != digest.split("=", 1)[1]:
                modified.append({"file": rel, "reason": "sha256_mismatch"})

    graphillion_stub = sp / "graphillion.py"
    return {
        "dist_info": dist_info.name,
        "checked_py_files": checked,
        "modified_py_files": len(modified),
        "modified": modified,
        "pass": checked == 77 and len(modified) == 0,
        "graphillion_stub_present": graphillion_stub.exists(),
        "graphillion_stub_path": str(graphillion_stub) if graphillion_stub.exists() else None,
        "graphillion_stub_bytes": graphillion_stub.stat().st_size if graphillion_stub.exists() else 0,
    }


def run_targeted_pyphi_audit(
    all_cells: list[dict], c2_results: list[dict], c3_result: dict
) -> dict:
    """Compile live PyPhi 4.0 upstream defect audit with exact file:line citations."""
    defects = []

    # D1: Negative raw sia.phi (pyphi/new_big_phi/__init__.py:251-256)
    total_neg = sum(c["n_neg_raw"] for c in all_cells)
    min_raw_cell = min(all_cells, key=lambda c: c["min_raw_phi"])
    defects.append({
        "id": "D1_negative_raw_sia_phi",
        "title": "Unclamped negative raw sia.phi returned by evaluate_partition/sia",
        "location": "pyphi/new_big_phi/__init__.py:251-256",
        "reproduced": total_neg > 0,
        "count": total_neg,
        "min_raw_phi": min_raw_cell["min_raw_phi"],
        "example": min_raw_cell["neg_example"],
    })

    # D2: Short-circuit early-stop on first non-positive partition causing raw relabeling asymmetry
    total_raw_asym = sum(c["raw_asym"] for c in c2_results)
    total_clamped_asym = sum(c["clamped_asym"] for c in c2_results)
    max_raw_diff = max((c["max_raw_diff"] for c in c2_results), default=0.0)
    example_asym = next((c["example_raw_asym"] for c in c2_results if c["example_raw_asym"]), None)
    exhaustive_check = None
    if example_asym is not None:
        tpm, cm = build_tpm_and_cm(example_asym["alpha"], 1.0, example_asym["rule"], 0.05)
        net = pyphi.Network(tpm, cm=cm, node_labels=NODE_LABELS)
        sub_idx = tuple(NODE_LABELS.index(lbl) for lbl in example_asym["subset"])
        sub = pyphi.Subsystem(net, tuple(example_asym["state"]), sub_idx)
        sys_state = new_big_phi.system_intrinsic_information(sub)
        parts = list(
            new_big_phi.system_partitions(
                sub.node_indices,
                node_labels=sub.node_labels,
                partition_scheme=pyphi.config.SYSTEM_PARTITION_TYPE,
            )
        )
        all_phis = [
            float(new_big_phi.evaluate_partition(p, sub, sys_state).phi)
            for p in parts
        ]
        exhaustive_check = {
            "sia_phi": example_asym["raw_orig"],
            "true_min_partition_phi": min(all_phis),
            "n_total_partitions": len(parts),
            "n_nonpositive_partitions": sum(1 for v in all_phis if v <= 0.0),
        }
    defects.append({
        "id": "D2_shortcircuit_raw_relabeling_asymmetry",
        "title": "MapReduce shortcircuit_func=utils.is_falsy halts on first phi<=0 partition, breaking raw relabeling invariance",
        "location": "pyphi/new_big_phi/__init__.py:115-117,389",
        "reproduced": total_raw_asym > 0,
        "c2_raw_asym_count": total_raw_asym,
        "c2_clamped_asym_count": total_clamped_asym,
        "c2_max_raw_diff": max_raw_diff,
        "example": example_asym,
        "exhaustive_check": exhaustive_check,
    })

    # D3: Dead-code if partitions == "GENERAL": inside if partitions is None:
    src_lines = pathlib.Path(inspect.getfile(new_big_phi)).read_text().splitlines()
    line_350 = src_lines[349].strip()
    line_352 = src_lines[351].strip()
    d3_reproduced = (
        line_350 == "if partitions is None:"
        and line_352 == 'if partitions == "GENERAL":'
    )
    tpm_s, cm_s = build_tpm_and_cm(0.0, 1.0, "XOR", 0.05)
    net_s = pyphi.Network(tpm_s, cm=cm_s, node_labels=NODE_LABELS)
    sub_s = pyphi.Subsystem(net_s, (0, 0, 0, 0), (0, 1, 2))
    gen_parts = list(
        new_big_phi.system_partitions(
            sub_s.node_indices,
            node_labels=sub_s.node_labels,
            partition_scheme="GENERAL",
            filter_func=None,
        )
    )
    n_still_strong = sum(
        1
        for p in gen_parts
        if pyphi.connectivity.is_strong(sub_s.apply_cut(p).proper_cm)
    )
    defects.append({
        "id": "D3_dead_code_partitions_general_guard",
        "title": "Dead-code (if partitions == GENERAL) inside (if partitions is None) skips disconnecting-partition filter",
        "location": "pyphi/new_big_phi/__init__.py:350-352",
        "reproduced": d3_reproduced,
        "line_350": line_350,
        "line_352": line_352,
        "general_partitions_total_n3": len(gen_parts),
        "general_partitions_still_strongly_connected": n_still_strong,
    })

    # D4: Subset StateUnreachableError on externally conditioned effect_tpm at eps = 0.0
    total_unreachable = sum(c["n_unreachable"] for c in all_cells)
    total_unreach_full_ok = sum(c["unreachable_full_reachable"] for c in all_cells)
    eps0_impact = []
    for alpha in (0.0, 1.0):
        for rule in ("AND", "XOR"):
            tpm0, cm0 = build_tpm_and_cm(alpha, 1.0, rule, 0.0)
            net0 = pyphi.Network(tpm0, cm=cm0, node_labels=NODE_LABELS)
            prev_val = pyphi.config.VALIDATE_SUBSYSTEM_STATES
            noval_unreach = 0
            try:
                pyphi.config.VALIDATE_SUBSYSTEM_STATES = False
                win_noval = []
                for st in ALL_STATES:
                    best = 0.0
                    for sub in SUBSETS:
                        try:
                            val = max(0.0, float(new_big_phi.sia(pyphi.Subsystem(net0, st, sub)).phi))
                        except pyphi.exceptions.StateUnreachableError:
                            noval_unreach += 1
                            val = 0.0
                        if val > best:
                            best = val
                    win_noval.append(best)
            finally:
                pyphi.config.VALIDATE_SUBSYSTEM_STATES = prev_val
            match = next(
                c for c in all_cells
                if c["alpha"] == alpha and c["coupling"] == 1.0 and c["rule"] == rule and c["eps"] == 0.0
            )
            eps0_impact.append({
                "alpha": alpha,
                "rule": rule,
                "mean_win_phi_validated": match["mean_win_phi"],
                "mean_win_phi_unvalidated": float(np.mean(win_noval)),
                "n_unreachable_validated": match["n_unreachable"],
                "n_unreachable_with_validate_false": noval_unreach,
                "unreachable_full_reachable": match["unreachable_full_reachable"],
            })
    defects.append({
        "id": "D4_subset_state_unreachable_error_eps0",
        "title": "validate.state_reachable checks conditioned effect_tpm and rejects subsets of reachable full states at eps=0.0",
        "location": "pyphi/validate.py:121-132; pyphi/subsystem.py:110-111",
        "reproduced": total_unreachable > 0,
        "total_unreachable_errors": total_unreachable,
        "unreachable_despite_full_state_reachable": total_unreach_full_ok,
        "eps0_win_phi_impact": eps0_impact,
    })

    # D5: StateUnreachableError pickle message doubling
    total_pickle_doubled = sum(c["pickle_doubled_count"] for c in all_cells)
    pickle_ex = next((c["pickle_example"] for c in all_cells if c["pickle_example"]), None)
    defects.append({
        "id": "D5_state_unreachable_pickle_doubling",
        "title": "StateUnreachableError.__init__ formats message without __reduce__, doubling error text across pickle round-trip",
        "location": "pyphi/exceptions.py:13-19",
        "reproduced": total_pickle_doubled > 0,
        "live_doubled_count": total_pickle_doubled,
        "example": pickle_ex,
    })

    # D6: SystemIrreducibilityAnalysis.to_json() KeyError: '_ties' on NullSIA
    tpm_null, cm_null = build_tpm_and_cm(0.0, 0.0, "AND", 0.05)
    net_null = pyphi.Network(tpm_null, cm=cm_null, node_labels=NODE_LABELS)
    null_sia = new_big_phi.sia(pyphi.Subsystem(net_null, (0, 0, 0, 0), (0, 1, 2, 3)))
    d6_error = None
    try:
        null_sia.to_json()
    except KeyError as exc:
        d6_error = f"{type(exc).__name__}: {exc}"
    defects.append({
        "id": "D6_null_sia_to_json_ties_keyerror",
        "title": "SystemIrreducibilityAnalysis.to_json() unconditionally deletes dct['_ties'], raising KeyError on NullSIA",
        "location": "pyphi/new_big_phi/__init__.py:159-165",
        "reproduced": d6_error == "KeyError: '_ties'",
        "error": d6_error,
    })

    # D7: Missing pyphi.__version__ attribute despite setuptools-scm dist-info
    has_version_attr = hasattr(pyphi, "__version__")
    defects.append({
        "id": "D7_missing_pyphi_dunder_version",
        "title": "pyphi package exposes no __version__ attribute at top level despite dist-info version metadata",
        "location": "pyphi/__init__.py:1-50",
        "reproduced": not has_version_attr,
        "dist_info": c3_result["dist_info"],
    })

    # D8: VALIDATE_SUBSYSTEM_STATES = False bypassed by _backward_tpm
    total_noval_unreach = sum(item["n_unreachable_with_validate_false"] for item in eps0_impact)
    defects.append({
        "id": "D8_validate_false_bypassed_by_backward_tpm",
        "title": "Setting VALIDATE_SUBSYSTEM_STATES=False still raises StateUnreachableError unconditionally inside _backward_tpm",
        "location": "pyphi/subsystem.py:110-113; pyphi/tpm.py:699",
        "reproduced": total_noval_unreach > 0,
        "unreachable_count_with_validate_false": total_noval_unreach,
    })

    n_reproduced = sum(1 for d in defects if d["reproduced"])
    return {
        "pyphi_dist_info": c3_result["dist_info"],
        "pyphi_files_checked": c3_result["checked_py_files"],
        "pyphi_files_modified": c3_result["modified_py_files"],
        "defects_tested": len(defects),
        "defects_reproduced": n_reproduced,
        "defects": defects,
    }


def score_hypotheses(
    main_cells: list[dict],
    corner_cells: list[dict],
    audit: dict,
) -> dict:
    """Evaluate pre-registered H1-H6 strictly against observed numbers."""
    c1_main = [c for c in main_cells if c["coupling"] == 1.0 and c["eps"] == 0.05]

    by_alpha = {
        a: float(np.mean([c["mean_phi4"] for c in c1_main if c["alpha"] == a]))
        for a in ALPHAS
    }
    h1_diff = by_alpha[1.0] - by_alpha[0.0]
    h1_pass = (
        by_alpha[1.0] > by_alpha[0.5] > by_alpha[0.0]
        and h1_diff >= 0.05
    )

    skew_star = float(np.mean([c["hub_skew"] for c in c1_main if c["alpha"] == 0.0]))
    skew_ring = float(np.mean([c["hub_skew"] for c in c1_main if c["alpha"] == 1.0]))
    hum_star = float(np.mean([c["human_inclusion"] for c in c1_main if c["alpha"] == 0.0]))
    hum_ring = float(np.mean([c["human_inclusion"] for c in c1_main if c["alpha"] == 1.0]))
    hub_star = float(np.mean([c["hub_inclusion"] for c in c1_main if c["alpha"] == 0.0]))
    hub_ring = float(np.mean([c["hub_inclusion"] for c in c1_main if c["alpha"] == 1.0]))
    h2_pass = (skew_star - skew_ring >= 0.10) and (hum_ring > hum_star)

    f4_star = float(np.mean([c["full4_win_rate"] for c in c1_main if c["alpha"] == 0.0]))
    f4_ring = float(np.mean([c["full4_win_rate"] for c in c1_main if c["alpha"] == 1.0]))
    f4_hybrid = float(np.mean([c["full4_win_rate"] for c in c1_main if c["alpha"] == 0.5]))
    h3_pass = (f4_ring - f4_star) >= 0.15

    by_rule = {
        r: float(np.mean([c["mean_phi4"] for c in c1_main if c["rule"] == r]))
        for r in RULES
    }
    h4_pass = (
        by_rule["XOR"] - by_rule["AND"] >= 0.10
        and by_rule["AND"] - by_rule["MAJ"] >= 0.02
    )

    mono_details = {}
    all_mono = True
    for a in (0.0, 1.0):
        for r in RULES:
            series = [
                next(c["mean_phi4"] for c in corner_cells if c["alpha"] == a and c["rule"] == r and c["eps"] == e)
                for e in NOISE_GRID
            ]
            ok = all(series[k] >= series[k + 1] - 1e-9 for k in range(len(series) - 1)) and abs(series[-1]) <= 1e-12
            if not ok:
                all_mono = False
            mono_details[f"alpha={a:.1f}_{r}"] = {
                "series": series,
                "monotone_nonincreasing": ok,
            }
    h5_pass = all_mono

    h6_pass = (
        audit["defects_reproduced"] >= 5
        and audit["pyphi_files_modified"] == 0
    )

    return {
        "H1": {
            "verdict": "SUPPORTED" if h1_pass else "REFUTED",
            "phi4_by_alpha": by_alpha,
            "ring_minus_star": h1_diff,
        },
        "H2": {
            "verdict": "SUPPORTED" if h2_pass else "REFUTED",
            "hub_skew_star": skew_star,
            "hub_skew_ring": skew_ring,
            "skew_diff": skew_star - skew_ring,
            "human_inc_star": hum_star,
            "human_inc_ring": hum_ring,
            "hub_inc_star": hub_star,
            "hub_inc_ring": hub_ring,
        },
        "H3": {
            "verdict": "SUPPORTED" if h3_pass else "REFUTED",
            "full4_win_rate_star": f4_star,
            "full4_win_rate_hybrid": f4_hybrid,
            "full4_win_rate_ring": f4_ring,
            "ring_minus_star": f4_ring - f4_star,
        },
        "H4": {
            "verdict": "SUPPORTED" if h4_pass else "REFUTED",
            "phi4_by_rule": by_rule,
            "xor_minus_and": by_rule["XOR"] - by_rule["AND"],
            "and_minus_maj": by_rule["AND"] - by_rule["MAJ"],
        },
        "H5": {
            "verdict": "SUPPORTED" if h5_pass else "REFUTED",
            "series": mono_details,
        },
        "H6": {
            "verdict": "SUPPORTED" if h6_pass else "REFUTED",
            "defects_reproduced": audit["defects_reproduced"],
            "defects_tested": audit["defects_tested"],
            "pyphi_files_modified": audit["pyphi_files_modified"],
        },
    }


def run_quick(jobs: int) -> None:
    """Fast deterministic CI reproduction (< 45 s)."""
    t0 = time.perf_counter()
    c3 = check_c3_pyphi_integrity()
    quick_tasks = [
        (a, 1.0, r, 0.05)
        for a in (0.0, 0.5, 1.0)
        for r in RULES
    ] + [
        (0.0, 1.0, "XOR", 0.50),
        (1.0, 1.0, "XOR", 0.50),
    ]
    if jobs > 1:
        with ProcessPoolExecutor(max_workers=jobs, initializer=_init_worker) as ex:
            rows = list(ex.map(evaluate_cell, quick_tasks))
    else:
        rows = [evaluate_cell(t) for t in quick_tasks]

    c1_rows = [r for r in rows if r["eps"] == 0.50]
    c1_pass = all(r["mean_phi4"] == 0.0 and r["mean_win_phi"] == 0.0 for r in c1_rows)
    c2_row = evaluate_c2_cell((0.5, "MAJ", (3, 2, 1, 0)))

    main_rows = [r for r in rows if r["eps"] == 0.05]
    by_a = {
        a: float(np.mean([r["mean_phi4"] for r in main_rows if r["alpha"] == a]))
        for a in (0.0, 0.5, 1.0)
    }
    f4_star = float(np.mean([r["full4_win_rate"] for r in main_rows if r["alpha"] == 0.0]))
    f4_ring = float(np.mean([r["full4_win_rate"] for r in main_rows if r["alpha"] == 1.0]))
    skew_star = float(np.mean([r["hub_skew"] for r in main_rows if r["alpha"] == 0.0]))
    skew_ring = float(np.mean([r["hub_skew"] for r in main_rows if r["alpha"] == 1.0]))

    dt = time.perf_counter() - t0
    print(f"C1_NULL_PASS={c1_pass} (eps=0.50 max_phi4={max(r['mean_phi4'] for r in c1_rows):.6f})")
    print(f"C2_SAMPLE_CLAMPED_ASYM={c2_row['clamped_asym']} RAW_ASYM={c2_row['raw_asym']} MAX_RAW_DIFF={c2_row['max_raw_diff']:.6f}")
    print(f"C3_PYPHI_INTEGRITY_PASS={c3['pass']} ({c3['modified_py_files']}/{c3['checked_py_files']} modified)")
    print(f"QUICK_PHI4 star={by_a[0.0]:.6f} hybrid={by_a[0.5]:.6f} ring={by_a[1.0]:.6f}")
    print(f"QUICK_FULL4_WIN star={f4_star:.6f} ring={f4_ring:.6f}")
    print(f"QUICK_HUB_SKEW star={skew_star:.6f} ring={skew_ring:.6f}")
    for r in main_rows:
        print(
            f"CELL alpha={r['alpha']:.2f} rule={r['rule']} "
            f"phi4={r['mean_phi4']:.6f} win_phi={r['mean_win_phi']:.6f} "
            f"f4_win={r['full4_win_rate']:.4f} skew={r['hub_skew']:.4f}"
        )
    print(f"QUICK_OK elapsed={dt:.2f}s")


def run_full(jobs: int) -> None:
    t0 = time.perf_counter()
    study_dir = pathlib.Path(__file__).resolve().parent
    results_dir = study_dir / "results"
    results_dir.mkdir(parents=True, exist_ok=True)

    c3 = check_c3_pyphi_integrity()

    main_keys = [
        (a, c, r, 0.05)
        for a in ALPHAS
        for c in COUPLINGS
        for r in RULES
    ]
    corner_keys = [
        (a, 1.0, r, e)
        for a in (0.0, 1.0)
        for r in RULES
        for e in NOISE_GRID
    ]
    unique_keys = list(dict.fromkeys(main_keys + corner_keys))
    assert len(unique_keys) == 105, len(unique_keys)

    if jobs > 1:
        with ProcessPoolExecutor(max_workers=jobs, initializer=_init_worker) as ex:
            unique_rows = list(ex.map(evaluate_cell, unique_keys))
    else:
        unique_rows = [evaluate_cell(k) for k in unique_keys]

    by_key = {
        (r["alpha"], r["coupling"], r["rule"], r["eps"]): r
        for r in unique_rows
    }
    main_cells = [by_key[k] for k in main_keys]
    corner_cells = [by_key[k] for k in corner_keys]

    c1_eps05 = [c for c in corner_cells if c["eps"] == 0.50]
    c1_c0 = [c for c in main_cells if c["coupling"] == 0.0]
    c1_max_eps05 = max(max(c["mean_phi4"], c["mean_win_phi"]) for c in c1_eps05)
    c1_max_c0 = max(max(c["mean_phi4"], c["mean_win_phi"]) for c in c1_c0)
    c1_result = {
        "eps05_cells": len(c1_eps05),
        "eps05_max_phi": c1_max_eps05,
        "c0_cells": len(c1_c0),
        "c0_max_phi": c1_max_c0,
        "pass": c1_max_eps05 <= 1e-12 and c1_max_c0 <= 1e-12,
    }

    perm = (3, 2, 1, 0)
    c2_tasks = [
        (a, r, perm)
        for a in (0.0, 0.5, 1.0)
        for r in RULES
    ]
    if jobs > 1:
        with ProcessPoolExecutor(max_workers=jobs, initializer=_init_worker) as ex:
            c2_rows = list(ex.map(evaluate_c2_cell, c2_tasks))
    else:
        c2_rows = [evaluate_c2_cell(t) for t in c2_tasks]

    c2_summary = {
        "perm": list(perm),
        "n_cells": len(c2_rows),
        "total_pairs": sum(r["n_pairs"] for r in c2_rows),
        "total_raw_asym": sum(r["raw_asym"] for r in c2_rows),
        "total_clamped_asym": sum(r["clamped_asym"] for r in c2_rows),
        "max_raw_diff": max(r["max_raw_diff"] for r in c2_rows),
        "max_clamped_diff": max(r["max_clamped_diff"] for r in c2_rows),
        "clamped_pass": sum(r["clamped_asym"] for r in c2_rows) == 0,
        "raw_pass": sum(r["raw_asym"] for r in c2_rows) == 0,
        "cells": c2_rows,
    }

    audit = run_targeted_pyphi_audit(unique_rows, c2_rows, c3)
    hypotheses = score_hypotheses(main_cells, corner_cells, audit)

    total_sia_calls = sum(r["n_sia_calls"] for r in unique_rows) + 2 * c2_summary["total_pairs"]
    elapsed = time.perf_counter() - t0

    summary = {
        "study": "hub_star_vs_ring_homotopy_n4",
        "elapsed_seconds": elapsed,
        "scale": {
            "n_nodes": N_NODES,
            "node_labels": list(NODE_LABELS),
            "unique_evaluations": len(unique_rows),
            "main_grid_evaluations": len(main_cells),
            "corner_noise_evaluations": len(corner_cells),
            "grid_sia_calls": sum(r["n_sia_calls"] for r in unique_rows),
            "c2_sia_calls": 2 * c2_summary["total_pairs"],
            "total_sia_calls": total_sia_calls,
        },
        "controls": {
            "C1": c1_result,
            "C2": c2_summary,
            "C3": c3,
        },
        "hypotheses": hypotheses,
        "main_cells": main_cells,
        "corner_cells": corner_cells,
    }

    (results_dir / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")
    (results_dir / "pyphi_audit.json").write_text(json.dumps(audit, indent=2) + "\n")

    print(f"DONE full study in {elapsed:.2f}s | unique_evals={len(unique_rows)} | total_sia_calls={total_sia_calls}")
    print(f"C1={c1_result['pass']} C2_clamped={c2_summary['clamped_pass']} (raw_asym={c2_summary['total_raw_asym']}/{c2_summary['total_pairs']}, clamped_asym={c2_summary['total_clamped_asym']}) C3={c3['pass']} ({c3['modified_py_files']}/{c3['checked_py_files']})")
    for h_key, h_val in hypotheses.items():
        print(f"{h_key}: {h_val['verdict']} -> {json.dumps({k: v for k, v in h_val.items() if k != 'series'})}")
    print(f"PyPhi audit: {audit['defects_reproduced']}/{audit['defects_tested']} defects reproduced")


def main() -> None:
    parser = argparse.ArgumentParser(description="Hub Star vs. Ring Homotopy (n = 4)")
    parser.add_argument("--jobs", type=int, default=2, help="Parallel worker processes (max 2)")
    parser.add_argument("--quick", action="store_true", help="Run fast deterministic CI subset")
    args = parser.parse_args()
    jobs = max(1, min(args.jobs, 2))
    if args.quick:
        run_quick(jobs)
    else:
        run_full(jobs)


if __name__ == "__main__":
    main()
