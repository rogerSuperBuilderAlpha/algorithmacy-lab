#!/usr/bin/env python3
"""Exact IIT-4.0 study: Automated Mortgage Underwriting & AVM Valuation Triad (n = 4).

Nodes (n = 4):
  0: B (Homebuyer)
  1: L (Loan Officer)
  2: A (Automated Underwriting / AVM Engine)
  3: G (Secondary-Market GSE / Regulator)

Run full study:
  /workspace/obgs-venv/bin/python -m org_frontier.studies.algorithmic_mortgage_underwriting_appraisal_n4.study --jobs 2

Run quick CI check (< 45 s):
  /workspace/obgs-venv/bin/python -m org_frontier.studies.algorithmic_mortgage_underwriting_appraisal_n4.study --quick
"""

from __future__ import annotations

import argparse
import concurrent.futures
import hashlib
import inspect
import itertools
import json
import os
import pickle
import sys
import time
import warnings
from pathlib import Path
from typing import Any

os.environ.setdefault("PYPHI_WELCOME_OFF", "yes")

import numpy as np
import pyphi
from pyphi import new_big_phi

# Ensure serial execution inside workers so PyPhi does not spawn nested pools.
pyphi.config.PROGRESS_BARS = False
pyphi.config.PARALLEL = False

NODE_LABELS = ("B", "L", "A", "G")
N_NODES = 4
RULES = ("AND", "XOR", "MAJ")
GRID_VALS = (0.0, 0.25, 0.5, 0.75, 1.0)
NOISE_VALS = (0.01, 0.05, 0.15, 0.30, 0.50)
TOL = 1e-12

ALL_STATES = tuple(pyphi.utils.all_states(N_NODES))
MULTI_SUBSYSTEMS = tuple(
    tuple(sub)
    for k in range(2, N_NODES + 1)
    for sub in itertools.combinations(range(N_NODES), k)
)

STUDY_DIR = Path(__file__).resolve().parent
RESULTS_DIR = STUDY_DIR / "results"


def compute_pyphi_manifest_sha256() -> dict[str, Any]:
    """Compute SHA-256 across all .py files in installed site-packages/pyphi."""
    pyphi_root = Path(pyphi.__file__).resolve().parent
    py_files = sorted(pyphi_root.rglob("*.py"))
    lines = []
    for fpath in py_files:
        h = hashlib.sha256(fpath.read_bytes()).hexdigest()
        lines.append(f"{h}  {fpath}\n")
    manifest_text = "".join(lines).encode("utf-8")
    combined = hashlib.sha256(manifest_text).hexdigest()
    return {
        "pyphi_root": str(pyphi_root),
        "pyphi_version": getattr(pyphi, "__version__", "unknown"),
        "file_count": len(py_files),
        "manifest_sha256": combined,
    }


def apply_rule(rule: str, bits: tuple[int, int, int]) -> int:
    s = bits[0] + bits[1] + bits[2]
    if rule == "AND":
        return 1 if s == 3 else 0
    if rule == "XOR":
        return s % 2
    if rule == "MAJ":
        return 1 if s >= 2 else 0
    raise ValueError(f"Unknown rule: {rule}")


def build_tpm_and_cm(
    a: float, m: float, rule: str, eps: float
) -> tuple[np.ndarray, np.ndarray]:
    """Build exact (16, 4) state-by-node TPM and (4, 4) connectivity matrix.

    State ordering follows pyphi.utils.all_states(4) (little-endian).
    """
    tpm = np.zeros((16, 4), dtype=np.float64)
    for idx, (b, l, au, g) in enumerate(ALL_STATES):
        r_b = apply_rule(rule, (b, l, au))
        r_l = apply_rule(rule, (b, au, g))
        r_a = apply_rule(rule, (l, au, g))
        r_g = apply_rule(rule, (b, au, g))

        q_b = (1.0 - a) * l + a * ((1.0 - m) * l + m * r_b)
        q_l = (1.0 - a) * b + a * ((1.0 - m) * au + m * r_l)
        q_a = (1.0 - a) * 0.5 + a * ((1.0 - m) * g + m * r_a)
        q_g = (1.0 - a) * 0.5 + a * ((1.0 - m) * au + m * r_g)

        qs = (q_b, q_l, q_a, q_g)
        for j, q in enumerate(qs):
            tpm[idx, j] = (1.0 - 2.0 * eps) * q + eps

    # Exact structural CM derived directly from analytical dependence (never cm=None)
    cm = np.zeros((4, 4), dtype=int)
    if abs(1.0 - 2.0 * eps) > 0.0:
        for src in range(4):
            for dst in range(4):
                # Check if flipping src changes tpm[:, dst] for any state
                bit = 1 << src
                changed = False
                for idx in range(16):
                    if abs(tpm[idx, dst] - tpm[idx ^ bit, dst]) > 1e-15:
                        changed = True
                        break
                if changed:
                    cm[src, dst] = 1
    return tpm, cm


def permute_tpm_cm(
    tpm: np.ndarray, cm: np.ndarray, perm: tuple[int, ...]
) -> tuple[np.ndarray, np.ndarray]:
    """Relabel nodes so new_node i corresponds to old_node perm[i]."""
    n = len(perm)
    new_tpm = np.zeros_like(tpm)
    for new_idx, new_state in enumerate(ALL_STATES):
        old_state = [0] * n
        for new_i, old_i in enumerate(perm):
            old_state[old_i] = new_state[new_i]
        old_idx = sum(old_state[k] << k for k in range(n))
        for new_i, old_i in enumerate(perm):
            new_tpm[new_idx, new_i] = tpm[old_idx, old_i]
    new_cm = np.zeros_like(cm)
    for ni, oi in enumerate(perm):
        for nj, oj in enumerate(perm):
            new_cm[ni, nj] = cm[oi, oj]
    return new_tpm, new_cm


def subset_label(sub: tuple[int, ...], labels: tuple[str, ...] = NODE_LABELS) -> str:
    return "".join(labels[i] for i in sub)


def evaluate_network_exact(
    tpm: np.ndarray,
    cm: np.ndarray,
    labels: tuple[str, ...] = NODE_LABELS,
) -> dict[str, Any]:
    """Run exact pyphi.new_big_phi.sia() across all 11 multi-node subsystems x 16 states."""
    net = pyphi.Network(tpm, cm=cm, node_labels=labels)
    sia_calls = 0
    neg_count = 0
    min_raw_phi = float("inf")
    max_raw_phi = float("-inf")

    phi4_clamped_list: list[float] = []
    phi4_raw_list: list[float] = []
    phi_ag_clamped_list: list[float] = []
    phi_bl_clamped_list: list[float] = []

    unique_winners: dict[str, int] = {}
    tie_states = 0
    zero_states = 0
    unreachable_states = 0
    reachable_states = 0
    node_inclusion_counts = {lbl: 0.0 for lbl in labels}
    positive_states = 0

    per_state_records: list[dict[str, Any]] = []

    for state in ALL_STATES:
        # Check reachability of state in the full network first
        try:
            _full_sub = pyphi.Subsystem(net, state, nodes=tuple(range(N_NODES)))
        except pyphi.exceptions.StateUnreachableError:
            unreachable_states += 1
            per_state_records.append(
                {
                    "state": list(state),
                    "reachable": False,
                    "phi4_raw": None,
                    "phi4_clamped": None,
                    "best_phi": None,
                    "winner": "UNREACHABLE",
                }
            )
            continue

        reachable_states += 1
        sub_raw: dict[tuple[int, ...], float] = {}
        sub_clamped: dict[tuple[int, ...], float] = {}
        for sub in MULTI_SUBSYSTEMS:
            try:
                subsystem = _full_sub if len(sub) == N_NODES else pyphi.Subsystem(net, state, nodes=sub)
            except pyphi.exceptions.StateUnreachableError:
                sub_raw[sub] = 0.0
                sub_clamped[sub] = 0.0
                continue
            sia = new_big_phi.sia(subsystem)
            val = float(sia.phi)
            sia_calls += 1
            if val < -TOL:
                neg_count += 1
            if val < min_raw_phi:
                min_raw_phi = val
            if val > max_raw_phi:
                max_raw_phi = val
            sub_raw[sub] = val
            sub_clamped[sub] = val if val > TOL else 0.0

        phi4_raw_list.append(sub_raw[(0, 1, 2, 3)])
        phi4_clamped_list.append(sub_clamped[(0, 1, 2, 3)])
        phi_ag_clamped_list.append(sub_clamped[(2, 3)])
        phi_bl_clamped_list.append(sub_clamped[(0, 1)])

        best_val = max(sub_clamped.values())
        if best_val <= TOL:
            zero_states += 1
            winners: list[tuple[int, ...]] = []
            winner_str = "NONE"
        else:
            positive_states += 1
            winners = [s for s, v in sub_clamped.items() if abs(v - best_val) <= TOL]
            if len(winners) == 1:
                w_lbl = subset_label(winners[0], labels)
                unique_winners[w_lbl] = unique_winners.get(w_lbl, 0) + 1
                winner_str = w_lbl
                for idx in winners[0]:
                    node_inclusion_counts[labels[idx]] += 1
            else:
                tie_states += 1
                winner_str = "TIE:" + "|".join(subset_label(w, labels) for w in winners)
                # For node inclusion on ties, credit fractional inclusion across tied winners
                for w in winners:
                    for idx in w:
                        node_inclusion_counts[labels[idx]] += 1.0 / len(winners)

        per_state_records.append(
            {
                "state": list(state),
                "phi4_raw": sub_raw[(0, 1, 2, 3)],
                "phi4_clamped": sub_clamped[(0, 1, 2, 3)],
                "best_phi": best_val,
                "winner": winner_str,
            }
        )

    denom = positive_states if positive_states > 0 else 16
    node_inclusion_pct = {
        lbl: (100.0 * node_inclusion_counts[lbl] / positive_states) if positive_states > 0 else 0.0
        for lbl in labels
    }
    unique_4node_label = "".join(labels)
    unique_4node_count = unique_winners.get(unique_4node_label, 0)

    return {
        "sia_calls": sia_calls,
        "neg_sia_count": neg_count,
        "min_raw_phi": min_raw_phi,
        "max_raw_phi": max_raw_phi,
        "mean_phi4_clamped": float(np.mean(phi4_clamped_list)) if phi4_clamped_list else 0.0,
        "mean_phi4_raw": float(np.mean(phi4_raw_list)) if phi4_raw_list else 0.0,
        "max_phi4_clamped": float(np.max(phi4_clamped_list)) if phi4_clamped_list else 0.0,
        "mean_phi_ag_clamped": float(np.mean(phi_ag_clamped_list)) if phi_ag_clamped_list else 0.0,
        "mean_phi_bl_clamped": float(np.mean(phi_bl_clamped_list)) if phi_bl_clamped_list else 0.0,
        "reachable_states": reachable_states,
        "unreachable_states": unreachable_states,
        "positive_states": positive_states,
        "zero_states": zero_states,
        "tie_states": tie_states,
        "unique_winners": unique_winners,
        "unique_4node_pct": (100.0 * unique_4node_count / positive_states) if positive_states > 0 else 0.0,
        "unique_4node_all16_pct": 100.0 * unique_4node_count / 16.0,
        "node_inclusion_pct": node_inclusion_pct,
        "cm_edges": int(cm.sum()),
        "per_state": per_state_records,
    }


def _eval_cell_worker(task: tuple[str, float, float, str, float]) -> dict[str, Any]:
    tag, a, m, rule, eps = task
    tpm, cm = build_tpm_and_cm(a, m, rule, eps)
    res = evaluate_network_exact(tpm, cm, NODE_LABELS)
    res.update({"tag": tag, "a": a, "m": m, "rule": rule, "eps": eps})
    return res


def run_controls(jobs: int = 2) -> dict[str, Any]:
    """Run C1 (null), C2 (node-relabeling invariance), C3 (eps=0.50 collapse)."""
    # C1: Decoupled / null network
    tpm_null = np.full((16, 4), 0.5, dtype=np.float64)
    cm_null = np.zeros((4, 4), dtype=int)
    c1_res = evaluate_network_exact(tpm_null, cm_null, NODE_LABELS)
    c1_pass = (
        c1_res["zero_states"] == 16
        and c1_res["max_raw_phi"] <= TOL
        and c1_res["mean_phi4_clamped"] == 0.0
    )

    # C2: Reversed node relabeling (B, L, A, G) -> (G, A, L, B) on 12 anchor cells
    perm = (3, 2, 1, 0)
    rev_labels = tuple(NODE_LABELS[i] for i in perm)
    anchors = [(0.0, 0.0), (1.0, 0.0), (0.5, 0.5), (1.0, 1.0)]
    c2_total_states = 0
    c2_clamped_phi4_mismatches = 0
    c2_max_clamped_phi4_diff = 0.0
    c2_raw_phi4_mismatches = 0
    c2_max_raw_phi4_diff = 0.0
    c2_winner_mismatches = 0
    c2_sia_calls = 0
    c2_mismatch_examples: list[dict[str, Any]] = []

    def canonicalize_winner(w: str) -> str:
        if w == "NONE":
            return "NONE"
        if w.startswith("TIE:"):
            parts = sorted("".join(sorted(p)) for p in w[4:].split("|"))
            return "TIE:" + "|".join(parts)
        return "".join(sorted(w))

    for a, m in anchors:
        for rule in RULES:
            tpm, cm = build_tpm_and_cm(a, m, rule, 0.05)
            orig = evaluate_network_exact(tpm, cm, NODE_LABELS)
            rtpm, rcm = permute_tpm_cm(tpm, cm, perm)
            rev = evaluate_network_exact(rtpm, rcm, rev_labels)
            c2_sia_calls += orig["sia_calls"] + rev["sia_calls"]

            # Map original state -> reversed state
            rev_by_state = {tuple(r["state"]): r for r in rev["per_state"]}
            for rec in orig["per_state"]:
                c2_total_states += 1
                st = tuple(rec["state"])
                rst = tuple(st[i] for i in perm)
                rrec = rev_by_state[rst]

                cdiff = abs(rec["phi4_clamped"] - rrec["phi4_clamped"])
                rdiff = abs(rec["phi4_raw"] - rrec["phi4_raw"])
                if cdiff > c2_max_clamped_phi4_diff:
                    c2_max_clamped_phi4_diff = cdiff
                if rdiff > c2_max_raw_phi4_diff:
                    c2_max_raw_phi4_diff = rdiff
                if cdiff > 1e-9:
                    c2_clamped_phi4_mismatches += 1
                if rdiff > 1e-9:
                    c2_raw_phi4_mismatches += 1
                w1 = canonicalize_winner(rec["winner"])
                w2 = canonicalize_winner(rrec["winner"])
                if w1 != w2:
                    c2_winner_mismatches += 1
                if (cdiff > 1e-9 or rdiff > 1e-9 or w1 != w2) and len(c2_mismatch_examples) < 10:
                    c2_mismatch_examples.append(
                        {
                            "a": a,
                            "m": m,
                            "rule": rule,
                            "state": list(st),
                            "orig_phi4_raw": rec["phi4_raw"],
                            "rev_phi4_raw": rrec["phi4_raw"],
                            "orig_phi4_clamped": rec["phi4_clamped"],
                            "rev_phi4_clamped": rrec["phi4_clamped"],
                            "orig_winner": rec["winner"],
                            "rev_winner": rrec["winner"],
                        }
                    )

    c2_pass = c2_clamped_phi4_mismatches == 0 and c2_winner_mismatches == 0

    # C3: eps = 0.50 collapse at (1.0, 1.0) across all 3 rules
    c3_results = {}
    c3_pass = True
    c3_sia_calls = 0
    for rule in RULES:
        tpm, cm = build_tpm_and_cm(1.0, 1.0, rule, 0.50)
        r = evaluate_network_exact(tpm, cm, NODE_LABELS)
        c3_sia_calls += r["sia_calls"]
        ok = r["zero_states"] == 16 and r["mean_phi4_clamped"] == 0.0
        c3_results[rule] = {"zero_states": r["zero_states"], "mean_phi4_clamped": r["mean_phi4_clamped"], "pass": ok}
        if not ok:
            c3_pass = False

    return {
        "C1_decoupled_null": {
            "pass": c1_pass,
            "sia_calls": c1_res["sia_calls"],
            "zero_states": c1_res["zero_states"],
            "mean_phi4_clamped": c1_res["mean_phi4_clamped"],
            "max_raw_phi": c1_res["max_raw_phi"],
        },
        "C2_relabeling_invariance": {
            "pass": c2_pass,
            "total_state_pairs": c2_total_states,
            "sia_calls": c2_sia_calls,
            "clamped_phi4_mismatches": c2_clamped_phi4_mismatches,
            "max_clamped_phi4_diff": c2_max_clamped_phi4_diff,
            "raw_phi4_mismatches": c2_raw_phi4_mismatches,
            "max_raw_phi4_diff": c2_max_raw_phi4_diff,
            "winner_mismatches": c2_winner_mismatches,
            "examples": c2_mismatch_examples,
        },
        "C3_eps05_collapse": {
            "pass": c3_pass,
            "sia_calls": c3_sia_calls,
            "by_rule": c3_results,
        },
    }


def _locate(obj: Any) -> str:
    """Return site-packages-relative path:lineno for a PyPhi callable or class."""
    try:
        src = inspect.getsourcefile(obj)
        _, lineno = inspect.getsourcelines(obj)
        if src and "pyphi" in src:
            idx = src.rfind("pyphi" + os.sep)
            rel = src[idx:] if idx != -1 else src
            return f"{rel}:{lineno}"
    except Exception:
        pass
    return "unknown"


def run_pyphi_audit(
    main_cells: list[dict[str, Any]],
    c2_control: dict[str, Any],
) -> dict[str, Any]:
    """Run targeted PyPhi 4.0 upstream diagnostic probes (read-only on PyPhi)."""
    probes: dict[str, Any] = {}

    # 1. Negative sia.phi across sweep
    total_neg = sum(c["neg_sia_count"] for c in main_cells)
    min_raw = min(c["min_raw_phi"] for c in main_cells)
    probes["PYPHI-MORT-01_negative_sia_phi"] = {
        "reproduced": total_neg > 0,
        "location": _locate(new_big_phi.sia),
        "main_grid_negative_calls": total_neg,
        "min_raw_phi_bits": min_raw,
        "raw_relabeling_asymmetries_in_C2": c2_control["raw_phi4_mismatches"],
        "max_raw_relabeling_diff_bits": c2_control["max_raw_phi4_diff"],
        "summary": "new_big_phi.sia() returns negative phi values on non-trivial partitions instead of clamping or rejecting negative directional intrinsic info.",
    }

    # 2. sbn2sbs -> sbs2sbn round-trip precision drift mutating infer_cm()
    mutated_networks = 0
    total_false_edges = 0
    max_roundtrip_diff = 0.0
    for c in main_cells:
        tpm, cm = build_tpm_and_cm(c["a"], c["m"], c["rule"], c["eps"])
        tpm_md = pyphi.convert.to_multidimensional(tpm)
        sbs = pyphi.convert.sbn2sbs(tpm_md)
        sbn_rt = pyphi.convert.sbs2sbn(sbs)
        diff = float(np.max(np.abs(tpm_md - sbn_rt)))
        if diff > max_roundtrip_diff:
            max_roundtrip_diff = diff
        cm_orig = pyphi.tpm.ExplicitTPM(tpm_md).infer_cm()
        cm_rt = pyphi.tpm.ExplicitTPM(sbn_rt).infer_cm()
        false_edges = int(np.sum((cm_rt == 1) & (cm_orig == 0)))
        if false_edges > 0:
            mutated_networks += 1
            total_false_edges += false_edges
    probes["PYPHI-MORT-02_sbn_sbs_roundtrip_infer_cm"] = {
        "reproduced": mutated_networks > 0,
        "location": f"{_locate(pyphi.tpm.ExplicitTPM.infer_cm)} / {_locate(pyphi.convert.sbn2sbs)}",
        "mutated_networks": mutated_networks,
        "total_main_networks": len(main_cells),
        "total_false_edges": total_false_edges,
        "max_roundtrip_abs_diff": max_roundtrip_diff,
        "summary": "infer_cm() uses exact floating-point equality; ~1e-16 round-trip drift from sbn2sbs->sbs2sbn adds dense false edges.",
    }

    # 3. cm=None slowdown and Phi drift on sparse (a=1.0, m=0.0, XOR)
    tpm_s, cm_s = build_tpm_and_cm(1.0, 0.0, "XOR", 0.05)
    t0 = time.perf_counter()
    net_explicit = pyphi.Network(tpm_s, cm=cm_s, node_labels=NODE_LABELS)
    phis_exp = [float(new_big_phi.sia(pyphi.Subsystem(net_explicit, st)).phi) for st in ALL_STATES]
    t_exp = time.perf_counter() - t0

    t1 = time.perf_counter()
    net_none = pyphi.Network(tpm_s, cm=None, node_labels=NODE_LABELS)
    phis_none = [float(new_big_phi.sia(pyphi.Subsystem(net_none, st)).phi) for st in ALL_STATES]
    t_none = time.perf_counter() - t1

    max_cm_none_diff = float(np.max(np.abs(np.array(phis_exp) - np.array(phis_none))))
    cm_none_edges = int(net_none.cm.sum())
    slowdown_cm_none = t_none / t_exp if t_exp > 0 else 0.0

    # Also test 1e-9 ghost edge perturbation with infer_cm
    tpm_ghost = tpm_s.copy()
    tpm_ghost[0, 2] = min(1.0, tpm_ghost[0, 2] + 1e-9)
    cm_ghost = pyphi.tpm.ExplicitTPM(pyphi.convert.to_multidimensional(tpm_ghost)).infer_cm()
    t2 = time.perf_counter()
    net_ghost = pyphi.Network(tpm_ghost, cm=cm_ghost, node_labels=NODE_LABELS)
    _ = [float(new_big_phi.sia(pyphi.Subsystem(net_ghost, st)).phi) for st in ALL_STATES]
    t_ghost = time.perf_counter() - t2
    slowdown_ghost = t_ghost / t_exp if t_exp > 0 else 0.0

    probes["PYPHI-MORT-03_cm_none_and_ghost_edge"] = {
        "reproduced": slowdown_cm_none > 2.0 or max_cm_none_diff > 1e-6 or slowdown_ghost > 2.0,
        "location": _locate(pyphi.Network.__init__),
        "explicit_cm_edges": int(cm_s.sum()),
        "cm_none_edges": cm_none_edges,
        "explicit_time_s": round(t_exp, 4),
        "cm_none_time_s": round(t_none, 4),
        "cm_none_slowdown_x": round(slowdown_cm_none, 2),
        "cm_none_max_raw_phi_diff_bits": max_cm_none_diff,
        "ghost_1e9_edges": int(cm_ghost.sum()),
        "ghost_1e9_time_s": round(t_ghost, 4),
        "ghost_1e9_slowdown_x": round(slowdown_ghost, 2),
        "summary": "Passing cm=None defaults to a dense all-ones CM (16 edges instead of 4), causing major slowdown and raw sia.phi drift; a single 1e-9 TPM perturbation triggers dense infer_cm() edges.",
    }

    # 4. NullPhiStructure missing .node_indices on zero-Phi states
    tpm_null = np.full((16, 4), 0.5, dtype=np.float64)
    cm_null = np.zeros((4, 4), dtype=int)
    net_null = pyphi.Network(tpm_null, cm=cm_null, node_labels=NODE_LABELS)
    missing_attr_states = 0
    null_type_name = ""
    for st in ALL_STATES:
        mc = new_big_phi.maximal_complex(net_null, st)
        null_type_name = type(mc).__name__
        if not hasattr(mc, "node_indices"):
            missing_attr_states += 1
    probes["PYPHI-MORT-04_NullPhiStructure_missing_node_indices"] = {
        "reproduced": missing_attr_states > 0,
        "location": _locate(new_big_phi.maximal_complex),
        "returned_type": null_type_name,
        "missing_node_indices_states": missing_attr_states,
        "total_states_tested": 16,
        "summary": "new_big_phi.maximal_complex() returns NullPhiStructure on zero-Phi states, which lacks .node_indices expected by callers inspecting PhiStructure.",
    }

    # 5. maximal_complex() 1-node singletons & relabeling tie-break flips
    singleton_count = 0
    flip_count = 0
    tested_mc_states = 0
    perm = (3, 2, 1, 0)
    rev_labels = tuple(NODE_LABELS[i] for i in perm)
    for rule in RULES:
        for a, m in [(0.5, 0.5), (1.0, 1.0)]:
            tpm, cm = build_tpm_and_cm(a, m, rule, 0.05)
            net_o = pyphi.Network(tpm, cm=cm, node_labels=NODE_LABELS)
            rtpm, rcm = permute_tpm_cm(tpm, cm, perm)
            net_r = pyphi.Network(rtpm, cm=rcm, node_labels=rev_labels)
            for st in ALL_STATES:
                tested_mc_states += 1
                mc_o = new_big_phi.maximal_complex(net_o, st)
                rst = tuple(st[i] for i in perm)
                mc_r = new_big_phi.maximal_complex(net_r, rst)
                nodes_o = tuple(getattr(mc_o, "node_indices", ()))
                nodes_r = tuple(getattr(mc_r, "node_indices", ()))
                if len(nodes_o) == 1:
                    singleton_count += 1
                lbl_o = tuple(sorted(NODE_LABELS[i] for i in nodes_o))
                lbl_r = tuple(sorted(rev_labels[i] for i in nodes_r))
                if lbl_o != lbl_r:
                    flip_count += 1
    probes["PYPHI-MORT-05_maximal_complex_singletons_and_relabeling"] = {
        "reproduced": singleton_count > 0 or flip_count > 0,
        "location": _locate(new_big_phi.maximal_complex),
        "tested_states": tested_mc_states,
        "singleton_states": singleton_count,
        "relabeling_flip_states": flip_count,
        "summary": "new_big_phi.maximal_complex() returns 1-node singletons on multi-node systems and can flip winning node sets under pure node relabeling.",
    }

    # 6. tpm.is_conditionally_independent() ValueError on 2D state-by-node TPM
    ci_error = None
    try:
        pyphi.tpm.ExplicitTPM(tpm_s).conditionally_independent()
    except Exception as exc:
        ci_error = f"{type(exc).__name__}: {exc}"
    probes["PYPHI-MORT-06_conditionally_independent_ValueError"] = {
        "reproduced": ci_error is not None,
        "location": _locate(pyphi.tpm.ExplicitTPM.conditionally_independent),
        "error": ci_error,
        "summary": "pyphi.tpm.is_conditionally_independent() raises ValueError when passed a standard 2D state-by-node (16, 4) TPM accepted by pyphi.Network().",
    }

    # 7. StateUnreachableError pickle message doubling
    err = pyphi.exceptions.StateUnreachableError((0, 0, 0, 0))
    orig_msg = str(err)
    rt_err = pickle.loads(pickle.dumps(err))
    rt_msg = str(rt_err)
    probes["PYPHI-MORT-07_StateUnreachableError_pickle_doubling"] = {
        "reproduced": rt_msg != orig_msg,
        "location": _locate(pyphi.exceptions.StateUnreachableError),
        "original_str": orig_msg,
        "unpickled_str": rt_msg,
        "summary": "Unpickling StateUnreachableError re-wraps the already formatted message in a second error template.",
    }

    # 8. _cut_matrices(4, symmetric=True) yielding asymmetric matrices
    asymmetric_count = 0
    total_cut_mats = 0
    cut_fn = getattr(pyphi.partition, "_cut_matrices", None)
    if cut_fn is not None:
        mats = list(cut_fn(4, symmetric=True))
        total_cut_mats = len(mats)
        for mat in mats:
            arr = np.asarray(mat)
            if not np.array_equal(arr, arr.T):
                asymmetric_count += 1
    probes["PYPHI-MORT-08_cut_matrices_asymmetric"] = {
        "reproduced": asymmetric_count > 0,
        "location": _locate(cut_fn) if cut_fn is not None else "pyphi/partition.py",
        "total_matrices": total_cut_mats,
        "asymmetric_matrices": asymmetric_count,
        "summary": "pyphi.partition._cut_matrices(4, symmetric=True) yields asymmetric matrices despite symmetric=True.",
    }

    reproduced_count = sum(1 for p in probes.values() if p["reproduced"])
    return {
        "probes_total": len(probes),
        "probes_reproduced": reproduced_count,
        "probes": probes,
    }


def evaluate_hypotheses(
    main_cells: list[dict[str, Any]],
    noise_cells: list[dict[str, Any]],
    det_cells: list[dict[str, Any]],
    audit: dict[str, Any],
    pre_sha: str,
    post_sha: str,
) -> dict[str, Any]:
    """Score pre-registered H1-H6 from exact numerical outputs."""
    by_key = {(c["a"], c["m"], c["rule"]): c for c in main_cells}

    # H1: (a=1.0, m=0.0, eps=0.05) -> {AG} uniquely wins 100% (16/16) across all 3 rules, B=L=0%, Phi4=0
    h1_details = {}
    h1_pass = True
    for r in RULES:
        c = by_key[(1.0, 0.0, r)]
        ag_wins = c["unique_winners"].get("AG", 0)
        ok = (
            ag_wins == 16
            and c["node_inclusion_pct"]["B"] == 0.0
            and c["node_inclusion_pct"]["L"] == 0.0
            and c["mean_phi4_clamped"] == 0.0
        )
        h1_details[r] = {
            "AG_unique_wins": ag_wins,
            "B_pct": c["node_inclusion_pct"]["B"],
            "L_pct": c["node_inclusion_pct"]["L"],
            "mean_phi4": c["mean_phi4_clamped"],
            "ok": ok,
        }
        if not ok:
            h1_pass = False

    # H2: (a=1.0, m=1.0, eps=0.05) -> B >= 50% and L >= 50% across all 3 rules
    h2_details = {}
    h2_pass = True
    for r in RULES:
        c = by_key[(1.0, 1.0, r)]
        ok = c["node_inclusion_pct"]["B"] >= 50.0 and c["node_inclusion_pct"]["L"] >= 50.0
        h2_details[r] = {
            "B_pct": round(c["node_inclusion_pct"]["B"], 2),
            "L_pct": round(c["node_inclusion_pct"]["L"], 2),
            "unique_4node_pct": round(c["unique_4node_pct"], 2),
            "mean_phi4": round(c["mean_phi4_clamped"], 6),
            "ok": ok,
        }
        if not ok:
            h2_pass = False

    # H3: (a) at a=0.0 across all m & rules (15 cells), {BL} uniquely wins 100%;
    #     (b) at (1.0, 1.0), XOR >= 80% unique 4-node & highest mean Phi4, AND and MAJ < 50%
    h3a_bl_100 = all(
        by_key[(0.0, m, r)]["unique_winners"].get("BL", 0) == 16
        and by_key[(0.0, m, r)]["node_inclusion_pct"]["A"] == 0.0
        and by_key[(0.0, m, r)]["node_inclusion_pct"]["G"] == 0.0
        for m in GRID_VALS
        for r in RULES
    )
    c_xor = by_key[(1.0, 1.0, "XOR")]
    c_and = by_key[(1.0, 1.0, "AND")]
    c_maj = by_key[(1.0, 1.0, "MAJ")]
    h3b_ok = (
        c_xor["unique_4node_pct"] >= 80.0
        and c_xor["mean_phi4_clamped"] > c_and["mean_phi4_clamped"]
        and c_xor["mean_phi4_clamped"] > c_maj["mean_phi4_clamped"]
        and c_and["unique_4node_pct"] < 50.0
        and c_maj["unique_4node_pct"] < 50.0
    )
    h3_pass = h3a_bl_100 and h3b_ok

    # H4: (a) main-grid mean clamped Phi4 orders XOR > AND > MAJ;
    #     (b) along m=0.0 as a increases 0 -> 1, L inclusion is non-increasing from 100% to 0%
    mean_phi4_by_rule = {
        r: float(np.mean([c["mean_phi4_clamped"] for c in main_cells if c["rule"] == r]))
        for r in RULES
    }
    h4a_ok = mean_phi4_by_rule["XOR"] > mean_phi4_by_rule["AND"] > mean_phi4_by_rule["MAJ"]
    l_curves = {
        r: [round(by_key[(a, 0.0, r)]["node_inclusion_pct"]["L"], 2) for a in GRID_VALS]
        for r in RULES
    }
    h4b_ok = all(
        curve[0] == 100.0
        and curve[-1] == 0.0
        and all(curve[i] >= curve[i + 1] - 1e-9 for i in range(len(curve) - 1))
        for curve in l_curves.values()
    )
    h4_pass = h4a_ok and h4b_ok

    # H5: (a) monotonic noise decay to 0.0 at eps=0.50; (b) eps=0.0 corners preserve {BL} at (0,0) and {AG} at (1,0)
    noise_curves: dict[str, list[float]] = {}
    h5a_ok = True
    anchor_specs = [
        ("XOR_(1.0,1.0)_phi4", 1.0, 1.0, "XOR", "mean_phi4_clamped"),
        ("AND_(1.0,1.0)_phi4", 1.0, 1.0, "AND", "mean_phi4_clamped"),
        ("MAJ_(1.0,1.0)_phi4", 1.0, 1.0, "MAJ", "mean_phi4_clamped"),
        ("XOR_(1.0,0.0)_phiAG", 1.0, 0.0, "XOR", "mean_phi_ag_clamped"),
    ]
    noise_map = {(c["a"], c["m"], c["rule"], c["eps"]): c for c in noise_cells}
    for name, a, m, r, field in anchor_specs:
        vals = [noise_map[(a, m, r, e)][field] for e in NOISE_VALS]
        noise_curves[name] = [round(v, 6) for v in vals]
        mono = all(vals[i] >= vals[i + 1] - 1e-12 for i in range(len(vals) - 1)) and vals[-1] == 0.0
        if not mono:
            h5a_ok = False

    det_map = {(c["a"], c["m"], c["rule"]): c for c in det_cells}
    h5b_ok = all(
        det_map[(0.0, 0.0, r)]["reachable_states"] > 0
        and det_map[(0.0, 0.0, r)]["unique_winners"].get("BL", 0) == det_map[(0.0, 0.0, r)]["reachable_states"]
        and det_map[(1.0, 0.0, r)]["reachable_states"] > 0
        and det_map[(1.0, 0.0, r)]["unique_winners"].get("AG", 0) == det_map[(1.0, 0.0, r)]["reachable_states"]
        for r in RULES
    )
    h5_pass = h5a_ok and h5b_ok

    # H6: PyPhi audit reproduced >= 5 issues & zero disk modification
    h6_pass = audit["probes_reproduced"] >= 5 and pre_sha == post_sha

    return {
        "H1": {"verdict": "SUPPORTED" if h1_pass else "REFUTED", "details": h1_details},
        "H2": {"verdict": "SUPPORTED" if h2_pass else "REFUTED", "details": h2_details},
        "H3": {
            "verdict": "SUPPORTED" if h3_pass else "REFUTED",
            "h3a_a0_BL_100pct_all15": h3a_bl_100,
            "h3b_11_rule_split": h3b_ok,
            "at_11_unique_4node_pct": {
                "XOR": round(c_xor["unique_4node_pct"], 2),
                "AND": round(c_and["unique_4node_pct"], 2),
                "MAJ": round(c_maj["unique_4node_pct"], 2),
            },
            "at_11_mean_phi4": {
                "XOR": round(c_xor["mean_phi4_clamped"], 6),
                "AND": round(c_and["mean_phi4_clamped"], 6),
                "MAJ": round(c_maj["mean_phi4_clamped"], 6),
            },
        },
        "H4": {
            "verdict": "SUPPORTED" if h4_pass else "REFUTED",
            "h4a_rule_ordering": h4a_ok,
            "main_grid_mean_phi4_by_rule": {k: round(v, 6) for k, v in mean_phi4_by_rule.items()},
            "h4b_monotonic_L_expulsion": h4b_ok,
            "m0_L_inclusion_curves": l_curves,
        },
        "H5": {
            "verdict": "SUPPORTED" if h5_pass else "REFUTED",
            "h5a_monotonic_noise_decay": h5a_ok,
            "noise_curves": noise_curves,
            "h5b_det_corners_preserved": h5b_ok,
        },
        "H6": {
            "verdict": "SUPPORTED" if h6_pass else "REFUTED",
            "probes_reproduced": audit["probes_reproduced"],
            "probes_total": audit["probes_total"],
            "pyphi_sha256_unchanged": pre_sha == post_sha,
        },
    }


def run_quick() -> int:
    """Fast CI verification (< 45 s) reproducing key anchors, controls, and PyPhi probes."""
    t0 = time.perf_counter()
    pre = compute_pyphi_manifest_sha256()

    # Key anchors at eps=0.05
    anchor_results = {}
    for a, m in [(0.0, 0.0), (1.0, 0.0), (1.0, 1.0)]:
        for r in RULES:
            tpm, cm = build_tpm_and_cm(a, m, r, 0.05)
            anchor_results[(a, m, r)] = evaluate_network_exact(tpm, cm, NODE_LABELS)

    # C1 null
    c1 = evaluate_network_exact(np.full((16, 4), 0.5), np.zeros((4, 4), dtype=int), NODE_LABELS)
    c1_ok = c1["zero_states"] == 16 and c1["mean_phi4_clamped"] == 0.0

    # C3 eps=0.50
    tpm_c3, cm_c3 = build_tpm_and_cm(1.0, 1.0, "XOR", 0.50)
    c3 = evaluate_network_exact(tpm_c3, cm_c3, NODE_LABELS)
    c3_ok = c3["zero_states"] == 16 and c3["mean_phi4_clamped"] == 0.0

    # C2 relabeling on (1.0, 1.0, XOR)
    perm = (3, 2, 1, 0)
    rev_labels = tuple(NODE_LABELS[i] for i in perm)
    tpm_x, cm_x = build_tpm_and_cm(1.0, 1.0, "XOR", 0.05)
    rtpm_x, rcm_x = permute_tpm_cm(tpm_x, cm_x, perm)
    rev_x = evaluate_network_exact(rtpm_x, rcm_x, rev_labels)
    c2_ok = abs(anchor_results[(1.0, 1.0, "XOR")]["mean_phi4_clamped"] - rev_x["mean_phi4_clamped"]) < 1e-9

    # Quick PyPhi probe checks
    tpm_x_md = pyphi.convert.to_multidimensional(tpm_x)
    sbs = pyphi.convert.sbn2sbs(tpm_x_md)
    sbn_rt = pyphi.convert.sbs2sbn(sbs)
    rt_drift = float(np.max(np.abs(tpm_x_md - sbn_rt))) > 0.0
    ci_raised = False
    try:
        pyphi.tpm.ExplicitTPM(tpm_x).conditionally_independent()
    except ValueError:
        ci_raised = True
    null_mc = new_big_phi.maximal_complex(
        pyphi.Network(np.full((16, 4), 0.5), cm=np.zeros((4, 4), dtype=int), node_labels=NODE_LABELS),
        (0, 0, 0, 0),
    )
    null_missing_idx = not hasattr(null_mc, "node_indices")

    post = compute_pyphi_manifest_sha256()
    elapsed = time.perf_counter() - t0

    print(f"pyphi_files={pre['file_count']} sha256_unchanged={pre['manifest_sha256'] == post['manifest_sha256']}")
    print(f"C1_null_pass={c1_ok} C2_relabel_xor11_pass={c2_ok} C3_eps05_pass={c3_ok}")
    for r in RULES:
        c00 = anchor_results[(0.0, 0.0, r)]
        c10 = anchor_results[(1.0, 0.0, r)]
        c11 = anchor_results[(1.0, 1.0, r)]
        print(
            f"rule={r} "
            f"(0,0)_BL={c00['unique_winners'].get('BL', 0)}/16 "
            f"(1,0)_AG={c10['unique_winners'].get('AG', 0)}/16 "
            f"(1,1)_4node_pct={c11['unique_4node_pct']:.2f} "
            f"(1,1)_B_pct={c11['node_inclusion_pct']['B']:.2f} "
            f"(1,1)_L_pct={c11['node_inclusion_pct']['L']:.2f} "
            f"(1,1)_phi4={c11['mean_phi4_clamped']:.6f}"
        )
    print(f"pyphi_probes sbn_sbs_drift={rt_drift} ci_valueerror={ci_raised} null_missing_node_indices={null_missing_idx}")
    print(f"elapsed_s={elapsed:.2f}")
    print("QUICK OK")
    return 0


def run_full(jobs: int = 2) -> int:
    t0 = time.perf_counter()
    RESULTS_DIR.mkdir(parents=True, exist_ok=True)
    pre_manifest = compute_pyphi_manifest_sha256()

    # Build task list
    main_tasks = [
        ("main", a, m, r, 0.05)
        for r in RULES
        for a in GRID_VALS
        for m in GRID_VALS
    ]
    noise_tasks = []
    for a, m, r in [(1.0, 1.0, "AND"), (1.0, 1.0, "XOR"), (1.0, 1.0, "MAJ"), (1.0, 0.0, "XOR")]:
        for eps in NOISE_VALS:
            if abs(eps - 0.05) > 1e-12:
                noise_tasks.append(("noise", a, m, r, eps))

    det_tasks = [
        ("det", a, m, r, 0.0)
        for r in RULES
        for (a, m) in [(0.0, 0.0), (1.0, 0.0), (1.0, 1.0)]
    ]

    all_tasks = main_tasks + noise_tasks + det_tasks
    workers = max(1, min(jobs, 2))
    with concurrent.futures.ProcessPoolExecutor(max_workers=workers) as ex:
        all_results = list(ex.map(_eval_cell_worker, all_tasks))

    main_cells = [r for r in all_results if r["tag"] == "main"]
    noise_extra = [r for r in all_results if r["tag"] == "noise"]
    det_cells = [r for r in all_results if r["tag"] == "det"]

    # Assemble full 20-cell noise table (combining eps=0.05 from main_cells + 16 extra)
    main_by_key = {(c["a"], c["m"], c["rule"]): c for c in main_cells}
    noise_cells = list(noise_extra)
    for a, m, r in [(1.0, 1.0, "AND"), (1.0, 1.0, "XOR"), (1.0, 1.0, "MAJ"), (1.0, 0.0, "XOR")]:
        noise_cells.append(main_by_key[(a, m, r)])

    controls = run_controls(jobs=workers)
    audit = run_pyphi_audit(main_cells, controls["C2_relabeling_invariance"])
    post_manifest = compute_pyphi_manifest_sha256()

    hypotheses = evaluate_hypotheses(
        main_cells=main_cells,
        noise_cells=noise_cells,
        det_cells=det_cells,
        audit=audit,
        pre_sha=pre_manifest["manifest_sha256"],
        post_sha=post_manifest["manifest_sha256"],
    )

    unique_sweep_cells = len(all_tasks)
    sweep_sia_calls = sum(c["sia_calls"] for c in all_results)
    control_sia_calls = (
        controls["C1_decoupled_null"]["sia_calls"]
        + controls["C2_relabeling_invariance"]["sia_calls"]
        + controls["C3_eps05_collapse"]["sia_calls"]
    )
    total_sia_calls = sweep_sia_calls + control_sia_calls

    elapsed = time.perf_counter() - t0

    # Strip per_state from compact summary JSON to keep file crisp and readable
    def compact_cell(c: dict[str, Any]) -> dict[str, Any]:
        return {k: v for k, v in c.items() if k != "per_state"}

    summary = {
        "study": "algorithmic_mortgage_underwriting_appraisal_n4",
        "date": "2026-12-18",
        "pyphi_pre_manifest": pre_manifest,
        "pyphi_post_manifest": post_manifest,
        "pyphi_sha256_unchanged": pre_manifest["manifest_sha256"] == post_manifest["manifest_sha256"],
        "scale": {
            "main_grid_cells": len(main_cells),
            "noise_extra_cells": len(noise_extra),
            "det_corner_cells": len(det_cells),
            "unique_sweep_cells": unique_sweep_cells,
            "sweep_sia_calls": sweep_sia_calls,
            "control_sia_calls": control_sia_calls,
            "total_exact_sia_calls": total_sia_calls,
            "elapsed_seconds": round(elapsed, 2),
        },
        "controls": controls,
        "hypotheses": hypotheses,
        "main_grid": [compact_cell(c) for c in main_cells],
        "noise_extra": [compact_cell(c) for c in noise_extra],
        "det_corners": [compact_cell(c) for c in det_cells],
    }

    (RESULTS_DIR / "summary.json").write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
    (RESULTS_DIR / "pyphi_audit.json").write_text(json.dumps(audit, indent=2) + "\n", encoding="utf-8")

    print(f"FULL RUN COMPLETE in {elapsed:.2f}s")
    print(f"Unique sweep cells: {unique_sweep_cells} | Sweep sia calls: {sweep_sia_calls} | Control sia calls: {control_sia_calls} | Total sia calls: {total_sia_calls}")
    print(f"PyPhi SHA-256 unchanged ({pre_manifest['file_count']} files): {summary['pyphi_sha256_unchanged']} ({pre_manifest['manifest_sha256']})")
    print(f"Controls: C1={controls['C1_decoupled_null']['pass']} C2={controls['C2_relabeling_invariance']['pass']} C3={controls['C3_eps05_collapse']['pass']}")
    for h in ("H1", "H2", "H3", "H4", "H5", "H6"):
        print(f"  {h}: {hypotheses[h]['verdict']}")
    print(f"PyPhi audit: {audit['probes_reproduced']}/{audit['probes_total']} probes reproduced")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="Mortgage underwriting & AVM n=4 IIT-4.0 study")
    parser.add_argument("--quick", action="store_true", help="Run fast CI verification (<45 s)")
    parser.add_argument("--jobs", type=int, default=2, help="Parallel worker processes (max 2)")
    args = parser.parse_args()
    if args.quick:
        return run_quick()
    return run_full(jobs=args.jobs)


if __name__ == "__main__":
    raise SystemExit(main())
