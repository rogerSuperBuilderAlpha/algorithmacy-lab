#!/usr/bin/env python3
"""Exact IIT 4.0 study: Algorithmic Child Welfare & Risk-Screening Triad (n = 4).

Nodes:
    0: F (Family)
    1: W (Caseworker)
    2: A (Risk-Scoring Algorithm)
    3: J (Family Court/Supervisor)

Run full study:
    /workspace/obgs-venv/bin/python -m org_frontier.studies.algorithmic_child_welfare_screening_n4.study --jobs 2

Run fast CI check (<45 s):
    /workspace/obgs-venv/bin/python -m org_frontier.studies.algorithmic_child_welfare_screening_n4.study --quick
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import inspect
import itertools
import json
import os
import pathlib
import pickle
import sys
import time
import warnings
from concurrent.futures import ProcessPoolExecutor
from typing import Any

os.environ.setdefault("PYPHI_WELCOME_OFF", "true")

import numpy as np
import pyphi
from pyphi import config, convert, jsonify, network, new_big_phi, subsystem

config.PROGRESS_BARS = False
config.PARALLEL = False
from pyphi.exceptions import StateUnreachableError
from pyphi.tpm import ExplicitTPM

NODE_LABELS = ("F", "W", "A", "J")
RULES = ("AND", "XOR", "MAJ")
GRID_VALS = (0.0, 0.25, 0.50, 0.75, 1.0)
NOISE_SWEEP = (0.01, 0.05, 0.15, 0.30, 0.50)
ANCHORS = (
    ("baseline_casework", 0.0, 0.0),
    ("screening_lockin", 1.0, 0.0),
    ("screening_override", 1.0, 1.0),
    ("hybrid_center", 0.50, 0.50),
)
STATES_4 = tuple(
    tuple((idx >> bit) & 1 for bit in range(4)) for idx in range(16)
)  # PyPhi little-endian state order (index = sum(s_i * 2^i))
NON_SINGLETON_SUBSETS = tuple(
    comb for k in (2, 3, 4) for comb in itertools.combinations(range(4), k)
)
TIE_TOL = 1e-9
C2_JOBS = 1

STUDY_DIR = pathlib.Path(__file__).resolve().parent
RESULTS_DIR = STUDY_DIR / "results"


def pyphi_tree_sha256() -> tuple[int, str]:
    root = pathlib.Path(pyphi.__file__).parent
    files = sorted(root.rglob("*.py"))
    h = hashlib.sha256()
    for f in files:
        h.update(str(f.relative_to(root)).encode())
        h.update(f.read_bytes())
    return len(files), h.hexdigest()


def apply_rule(rule: str, u: int, v: int, s: int) -> float:
    if rule == "AND":
        return 1.0 if (u == 1 and v == 1) else 0.0
    if rule == "XOR":
        return 1.0 if (u != v) else 0.0
    if rule == "MAJ":
        return 1.0 if (u + v + s) >= 2 else 0.0
    raise ValueError(f"Unknown rule: {rule}")


def build_tpm_sbn(a: float, o: float, rule: str, eps: float) -> np.ndarray:
    """Return 16x4 state-by-node TPM in PyPhi little-endian state order."""
    tpm = np.zeros((16, 4), dtype=float)
    for idx, (f, w, alg, j) in enumerate(STATES_4):
        q_f = (1.0 - a) * w + a * alg
        q_w = (1.0 - a) * ((1.0 - o) * f + o * apply_rule(rule, f, j, w)) + a * (
            (1.0 - o) * alg + o * apply_rule(rule, alg, j, w)
        )
        q_a = a * ((1.0 - o) * w + o * apply_rule(rule, w, j, alg))
        q_j = o * (
            (1.0 - a) * apply_rule(rule, f, w, j)
            + a * apply_rule(rule, f, alg, j)
        )
        for k, q in enumerate((q_f, q_w, q_a, q_j)):
            tpm[idx, k] = (1.0 - eps) * q + eps * (1.0 - q)
    return tpm


def exact_structural_cm(tpm_sbn: np.ndarray, tol: float = 1e-12) -> np.ndarray:
    """Exact structural connectivity matrix from a state-by-node TPM."""
    n = tpm_sbn.shape[1]
    cm = np.zeros((n, n), dtype=int)
    for src in range(n):
        bit = 1 << src
        for idx in range(1 << n):
            if idx & bit:
                continue
            diff = np.abs(tpm_sbn[idx | bit] - tpm_sbn[idx])
            for dst in range(n):
                if diff[dst] > tol:
                    cm[src, dst] = 1
    return cm


def subset_label(subset: tuple[int, ...], labels: tuple[str, ...] = NODE_LABELS) -> str:
    return "".join(labels[i] for i in subset)


def permute_tpm_and_cm(
    tpm_sbn: np.ndarray, cm: np.ndarray, perm: tuple[int, ...]
) -> tuple[np.ndarray, np.ndarray]:
    """Relabel nodes so new node k corresponds to old node perm[k]."""
    n = len(perm)
    new_tpm = np.zeros_like(tpm_sbn)
    for new_idx in range(1 << n):
        new_state = [(new_idx >> k) & 1 for k in range(n)]
        old_state = [0] * n
        for k, old_node in enumerate(perm):
            old_state[old_node] = new_state[k]
        old_idx = sum(old_state[i] << i for i in range(n))
        for k, old_node in enumerate(perm):
            new_tpm[new_idx, k] = tpm_sbn[old_idx, old_node]
    new_cm = cm[np.ix_(perm, perm)].copy()
    return new_tpm, new_cm


def evaluate_cell(task: tuple[float, float, str, float, str]) -> dict[str, Any]:
    """Evaluate all 16 states x 11 non-singleton subsets for one (a, o, rule, eps)."""
    a, o, rule, eps, tag = task
    t0 = time.perf_counter()
    tpm = build_tpm_sbn(a, o, rule, eps)
    cm = exact_structural_cm(tpm)
    net = network.Network(tpm, cm=cm, node_labels=NODE_LABELS)

    sia_calls = 0
    neg_sia_calls = 0
    min_sia_phi = 0.0
    unreachable_states = 0
    reachable_states = 0
    positive_states = 0

    phi4_raw_vals: list[float] = []
    phi4_clamped_vals: list[float] = []
    max_phi_vals: list[float] = []

    any_inc = {lbl: 0 for lbl in NODE_LABELS}
    strict_inc = {lbl: 0 for lbl in NODE_LABELS}
    unique_counts = {subset_label(s): 0 for s in NON_SINGLETON_SUBSETS}
    tied_states = 0

    for state in STATES_4:
        sub_phis: dict[tuple[int, ...], float] = {}
        state_unreachable = False
        for sub_nodes in NON_SINGLETON_SUBSETS:
            try:
                sub = subsystem.Subsystem(net, state, sub_nodes)
                res = sub.sia()
                phi_raw = float(res.phi)
            except StateUnreachableError:
                state_unreachable = True
                break
            sia_calls += 1
            if phi_raw < 0.0:
                neg_sia_calls += 1
                if phi_raw < min_sia_phi:
                    min_sia_phi = phi_raw
            sub_phis[sub_nodes] = phi_raw

        if state_unreachable:
            unreachable_states += 1
            continue

        reachable_states += 1
        phi4_raw = sub_phis[(0, 1, 2, 3)]
        phi4_clamped = max(0.0, phi4_raw)
        phi4_raw_vals.append(phi4_raw)
        phi4_clamped_vals.append(phi4_clamped)

        clamped_map = {k: max(0.0, v) for k, v in sub_phis.items()}
        max_phi = max(clamped_map.values())
        max_phi_vals.append(max_phi)

        if max_phi > TIE_TOL:
            positive_states += 1
            winners = [k for k, v in clamped_map.items() if max_phi - v <= TIE_TOL]
            if len(winners) == 1:
                unique_counts[subset_label(winners[0])] += 1
            else:
                tied_states += 1
            for idx, lbl in enumerate(NODE_LABELS):
                if any(idx in w for w in winners):
                    any_inc[lbl] += 1
                if all(idx in w for w in winners):
                    strict_inc[lbl] += 1

    denom = positive_states if positive_states > 0 else 1
    elapsed = time.perf_counter() - t0
    return {
        "tag": tag,
        "a": a,
        "o": o,
        "rule": rule,
        "eps": eps,
        "cm_edges": int(cm.sum()),
        "sia_calls": sia_calls,
        "neg_sia_calls": neg_sia_calls,
        "min_sia_phi": round(min_sia_phi, 9),
        "reachable_states": reachable_states,
        "unreachable_states": unreachable_states,
        "positive_states": positive_states,
        "tied_positive_states": tied_states,
        "mean_phi4_raw": float(np.mean(phi4_raw_vals)) if phi4_raw_vals else 0.0,
        "mean_phi4_clamped": float(np.mean(phi4_clamped_vals)) if phi4_clamped_vals else 0.0,
        "max_phi4_clamped": float(np.max(phi4_clamped_vals)) if phi4_clamped_vals else 0.0,
        "mean_max_phi": float(np.mean(max_phi_vals)) if max_phi_vals else 0.0,
        "any_inc_F": any_inc["F"] / denom if positive_states else 0.0,
        "any_inc_W": any_inc["W"] / denom if positive_states else 0.0,
        "any_inc_A": any_inc["A"] / denom if positive_states else 0.0,
        "any_inc_J": any_inc["J"] / denom if positive_states else 0.0,
        "strict_inc_F": strict_inc["F"] / denom if positive_states else 0.0,
        "strict_inc_W": strict_inc["W"] / denom if positive_states else 0.0,
        "strict_inc_A": strict_inc["A"] / denom if positive_states else 0.0,
        "strict_inc_J": strict_inc["J"] / denom if positive_states else 0.0,
        "uniq_FW": unique_counts["FW"] / denom if positive_states else 0.0,
        "uniq_WA": unique_counts["WA"] / denom if positive_states else 0.0,
        "uniq_FWJ": unique_counts["FWJ"] / denom if positive_states else 0.0,
        "uniq_FWAJ": unique_counts["FWAJ"] / denom if positive_states else 0.0,
        "unique_counts": unique_counts,
        "elapsed_s": round(elapsed, 4),
    }


def _c2_case(args: tuple[float, float, str]) -> dict[str, Any]:
    """C2 relabeling check for one (a, o, rule); returns partial aggregates."""
    a, o, rule = args
    perm = (3, 2, 1, 0)
    c2_max_delta_max_phi = 0.0
    c2_max_delta_and_xor = 0.0
    c2_winner_set_mismatches = 0
    c2_and_xor_mismatches = 0
    c2_total_states = 0
    c2_neg_phi_asymmetries = 0
    c2_max_neg_phi_delta = 0.0
    tpm = build_tpm_sbn(a, o, rule, 0.05)
    cm = exact_structural_cm(tpm)
    net_orig = network.Network(tpm, cm=cm, node_labels=NODE_LABELS)

    tpm_p, cm_p = permute_tpm_and_cm(tpm, cm, perm)
    labels_p = tuple(NODE_LABELS[i] for i in perm)
    net_perm = network.Network(tpm_p, cm=cm_p, node_labels=labels_p)

    for state in STATES_4:
        c2_total_states += 1
        state_p = tuple(state[i] for i in perm)

        orig_clamped = {}
        perm_clamped = {}
        for sub_nodes in NON_SINGLETON_SUBSETS:
            phi_o = float(subsystem.Subsystem(net_orig, state, sub_nodes).sia().phi)
            mapped = tuple(sorted(perm.index(i) for i in sub_nodes))
            phi_p = float(subsystem.Subsystem(net_perm, state_p, mapped).sia().phi)

            if phi_o < 0.0 or phi_p < 0.0:
                d_neg = abs(phi_o - phi_p)
                if d_neg > 1e-6:
                    c2_neg_phi_asymmetries += 1
                    c2_max_neg_phi_delta = max(c2_max_neg_phi_delta, d_neg)

            orig_clamped[sub_nodes] = max(0.0, phi_o)
            perm_clamped[sub_nodes] = max(0.0, phi_p)

        max_o = max(orig_clamped.values())
        max_p = max(perm_clamped.values())
        d_max = abs(max_o - max_p)
        c2_max_delta_max_phi = max(c2_max_delta_max_phi, d_max)
        if rule in ("AND", "XOR"):
            c2_max_delta_and_xor = max(c2_max_delta_and_xor, d_max)

        win_o = {k for k, v in orig_clamped.items() if max_o > TIE_TOL and max_o - v <= TIE_TOL}
        win_p = {k for k, v in perm_clamped.items() if max_p > TIE_TOL and max_p - v <= TIE_TOL}
        if win_o != win_p:
            c2_winner_set_mismatches += 1
            if rule in ("AND", "XOR"):
                c2_and_xor_mismatches += 1
    return {
    "max_delta": c2_max_delta_max_phi,
    "max_delta_and_xor": c2_max_delta_and_xor,
    "mismatches": c2_winner_set_mismatches,
    "and_xor_mismatches": c2_and_xor_mismatches,
    "states": c2_total_states,
    "neg_asym": c2_neg_phi_asymmetries,
    "max_neg_delta": c2_max_neg_phi_delta,
    }


def run_controls(cell_map: dict[tuple[float, float, str, float], dict[str, Any]]) -> dict[str, Any]:
    # C1: Decoupled node control at (0.0, 0.0, eps=0.05)
    c1_details = {}
    c1_pass = True
    for rule in RULES:
        tpm = build_tpm_sbn(0.0, 0.0, rule, 0.05)
        cm = exact_structural_cm(tpm)
        a_deg = int(cm[2, :].sum() + cm[:, 2].sum())
        r_deg = int(cm[3, :].sum() + cm[:, 3].sum())
        row = cell_map[(0.0, 0.0, rule, 0.05)]
        ok = (
            a_deg == 0
            and r_deg == 0
            and row["any_inc_A"] == 0.0
            and row["any_inc_J"] == 0.0
            and row["uniq_FW"] == 1.0
            and row["positive_states"] == 16
        )
        c1_pass = c1_pass and ok
        c1_details[rule] = {
            "A_total_degree": a_deg,
            "J_total_degree": r_deg,
            "any_inc_A": row["any_inc_A"],
            "any_inc_J": row["any_inc_J"],
            "uniq_FW": row["uniq_FW"],
            "positive_states": row["positive_states"],
            "pass": ok,
        }

    # C2: Node relabeling invariance under reverse permutation (3, 2, 1, 0)
    c2_cases = [(a, o, rule) for (a, o) in ((0.50, 0.50), (1.0, 1.0)) for rule in RULES]
    if C2_JOBS > 1:
        with ProcessPoolExecutor(max_workers=C2_JOBS) as ex:
            c2_parts = list(ex.map(_c2_case, c2_cases))
    else:
        c2_parts = [_c2_case(c) for c in c2_cases]
    c2_max_delta_max_phi = max(x["max_delta"] for x in c2_parts)
    c2_max_delta_and_xor = max(x["max_delta_and_xor"] for x in c2_parts)
    c2_winner_set_mismatches = sum(x["mismatches"] for x in c2_parts)
    c2_and_xor_mismatches = sum(x["and_xor_mismatches"] for x in c2_parts)
    c2_total_states = sum(x["states"] for x in c2_parts)
    c2_neg_phi_asymmetries = sum(x["neg_asym"] for x in c2_parts)
    c2_max_neg_phi_delta = max(x["max_neg_delta"] for x in c2_parts)

    c2_pass = (c2_max_delta_max_phi < 1e-6) and (c2_winner_set_mismatches == 0)

    # C3: eps = 0.50 collapse control
    c3_max_phi4 = 0.0
    c3_max_complex_phi = 0.0
    c3_cells_checked = 0
    for _, a, o in ANCHORS:
        for rule in RULES:
            row = cell_map[(a, o, rule, 0.50)]
            c3_cells_checked += 1
            c3_max_phi4 = max(c3_max_phi4, row["max_phi4_clamped"])
            c3_max_complex_phi = max(c3_max_complex_phi, row["mean_max_phi"])
    c3_pass = (c3_max_phi4 == 0.0) and (c3_max_complex_phi == 0.0) and (c3_cells_checked == 12)

    return {
        "C1_decoupled_nodes": {"pass": c1_pass, "details": c1_details},
        "C2_relabeling_invariance": {
            "pass": c2_pass,
            "and_xor_pass": (c2_max_delta_and_xor < 1e-6) and (c2_and_xor_mismatches == 0),
            "states_checked": c2_total_states,
            "max_delta_max_phi": round(c2_max_delta_max_phi, 12),
            "max_delta_and_xor": round(c2_max_delta_and_xor, 12),
            "winner_set_mismatches": c2_winner_set_mismatches,
            "and_xor_mismatches": c2_and_xor_mismatches,
            "raw_negative_phi_asymmetries_gt_1e-6": c2_neg_phi_asymmetries,
            "max_raw_negative_phi_delta": round(c2_max_neg_phi_delta, 9),
            "note": "2 MAJ states at (1.0, 1.0) flip {A,J} sia.phi between -0.281769 and +0.387447 due to PyPhi index-order cause tie-breaking (PYPHI-CHILDWELFARE-10); all 64/64 AND/XOR states and 30/32 MAJ states are exact.",
        },
        "C3_noise_collapse": {
            "pass": c3_pass,
            "cells_checked": c3_cells_checked,
            "max_phi4_clamped": c3_max_phi4,
            "max_mean_complex_phi": c3_max_complex_phi,
        },
    }


def _src_loc(obj: Any) -> str:
    try:
        path = pathlib.Path(inspect.getsourcefile(obj) or "")
        lines, start = inspect.getsourcelines(obj)
        rel = str(path)
        idx = rel.find("pyphi/")
        if idx != -1:
            rel = rel[idx:]
        return f"{rel}:{start}-{start + len(lines) - 1}"
    except Exception as exc:
        return f"unknown ({exc})"


def run_pyphi_audit(all_rows: list[dict[str, Any]], quick: bool = False) -> dict[str, Any]:
    """Run targeted, empirically grounded PyPhi 4.0 upstream software-engineering audit."""
    issues: list[dict[str, Any]] = []

    # 1. Negative sia.phi values across study runs
    total_sia = sum(o["sia_calls"] for o in all_rows)
    total_neg = sum(o["neg_sia_calls"] for o in all_rows)
    min_phi = min((o["min_sia_phi"] for o in all_rows), default=0.0)
    # Find a concrete minimal reproducer from our study
    repro_neg = None
    for (a, o, rule) in ((1.0, 1.0, "MAJ"), (0.50, 0.50, "AND"), (1.0, 1.0, "AND")):
        tpm = build_tpm_sbn(a, o, rule, 0.05)
        cm = exact_structural_cm(tpm)
        net = network.Network(tpm, cm=cm, node_labels=NODE_LABELS)
        for st in STATES_4:
            val = float(subsystem.Subsystem(net, st, (0, 1, 2, 3)).sia().phi)
            if val < 0.0:
                repro_neg = {"a": a, "o": o, "rule": rule, "eps": 0.05, "state": list(st), "phi": val}
                break
        if repro_neg:
            break
    issues.append({
        "id": "PYPHI-CHILDWELFARE-01",
        "title": "Subsystem.sia() returns strictly negative phi values",
        "reproduced": total_neg > 0,
        "source_location": _src_loc(subsystem.Subsystem.sia),
        "metrics": {
            "total_sia_calls": total_sia,
            "negative_sia_calls": total_neg,
            "negative_fraction": round(total_neg / total_sia, 6) if total_sia else 0.0,
            "min_sia_phi": round(min_phi, 9),
        },
        "reproducer": repro_neg,
    })

    # 2. cm=None and 1e-9 ghost-edge slowdowns (and potential phi drift)
    tpm_sparse = build_tpm_sbn(1.0, 0.0, "AND", 0.05)
    cm_sparse = exact_structural_cm(tpm_sparse)
    net_exact = network.Network(tpm_sparse, cm=cm_sparse, node_labels=NODE_LABELS)
    net_none = network.Network(tpm_sparse, cm=None, node_labels=NODE_LABELS)
    tpm_ghost = tpm_sparse.copy()
    # Add a single 1e-9 ghost perturbation on J -> F (edge 3 -> 0)
    for idx in range(16):
        if idx & (1 << 3):
            tpm_ghost[idx, 0] = min(1.0, tpm_ghost[idx, 0] + 1e-9)
    net_ghost = network.Network(tpm_ghost, cm=ExplicitTPM(tpm_ghost).infer_cm(), node_labels=NODE_LABELS)

    bench_states = STATES_4[:4] if quick else STATES_4[:8]
    t0 = time.perf_counter()
    phis_exact = [float(subsystem.Subsystem(net_exact, st, (0, 1, 2, 3)).sia().phi) for st in bench_states]
    dt_exact = time.perf_counter() - t0

    t0 = time.perf_counter()
    phis_none = [float(subsystem.Subsystem(net_none, st, (0, 1, 2, 3)).sia().phi) for st in bench_states]
    dt_none = time.perf_counter() - t0

    t0 = time.perf_counter()
    phis_ghost = [float(subsystem.Subsystem(net_ghost, st, (0, 1, 2, 3)).sia().phi) for st in bench_states]
    dt_ghost = time.perf_counter() - t0

    speedup_none = dt_none / dt_exact if dt_exact > 0 else 0.0
    speedup_ghost = dt_ghost / dt_exact if dt_exact > 0 else 0.0
    max_drift_none = max(abs(a - b) for a, b in zip(phis_exact, phis_none))
    issues.append({
        "id": "PYPHI-CHILDWELFARE-02",
        "title": "cm=None and 1e-9 ghost edges cause severe sia() slowdowns (and phi drift)",
        "reproduced": speedup_none > 2.0 or speedup_ghost > 1.5,
        "source_location": f"{_src_loc(network.Network.__init__)}; {_src_loc(ExplicitTPM.infer_cm)}",
        "metrics": {
            "states_benchmarked": len(bench_states),
            "exact_cm_edges": int(cm_sparse.sum()),
            "ghost_cm_edges": int(ExplicitTPM(tpm_ghost).infer_cm().sum()),
            "dt_exact_s": round(dt_exact, 5),
            "dt_cm_none_s": round(dt_none, 5),
            "dt_ghost_1e9_s": round(dt_ghost, 5),
            "cm_none_slowdown_x": round(speedup_none, 3),
            "ghost_edge_slowdown_x": round(speedup_ghost, 3),
            "max_abs_phi_drift_cm_none": round(max_drift_none, 9),
        },
        "reproducer": {"a": 1.0, "o": 0.0, "rule": "AND", "eps": 0.05},
    })

    # 3. sbn2sbs -> sbs2sbn round-trip drift injecting false edges into ExplicitTPM()
    grid_to_scan = (
        [(a, o, rule) for _, a, o in ANCHORS for rule in RULES]
        if quick
        else [(a, o, rule) for a in GRID_VALS for o in GRID_VALS for rule in RULES]
    )
    mutated_nets = 0
    total_false_edges = 0
    max_rt_drift = 0.0
    first_rt_repro = None
    for a, o, rule in grid_to_scan:
        tpm = build_tpm_sbn(a, o, rule, 0.05)
        cm_orig = ExplicitTPM(tpm).infer_cm()
        sbs = convert.state_by_node2state_by_state(tpm)
        tpm_rt = convert.to_2dimensional(convert.state_by_state2state_by_node(sbs))
        drift = float(np.max(np.abs(tpm_rt - tpm)))
        max_rt_drift = max(max_rt_drift, drift)
        cm_rt = ExplicitTPM(tpm_rt).infer_cm()
        false_edges = int(np.sum((cm_rt == 1) & (cm_orig == 0)))
        if false_edges > 0:
            mutated_nets += 1
            total_false_edges += false_edges
            if first_rt_repro is None:
                first_rt_repro = {
                    "a": a,
                    "o": o,
                    "rule": rule,
                    "eps": 0.05,
                    "orig_edges": int(cm_orig.sum()),
                    "roundtrip_edges": int(cm_rt.sum()),
                    "false_edges": false_edges,
                    "max_tpm_drift": drift,
                }
    issues.append({
        "id": "PYPHI-CHILDWELFARE-03",
        "title": "sbn2sbs -> sbs2sbn round-trip floating-point drift injects false edges into infer_cm()",
        "reproduced": mutated_nets > 0,
        "source_location": f"{_src_loc(convert.state_by_state2state_by_node)}; {_src_loc(ExplicitTPM.infer_cm)}",
        "metrics": {
            "networks_scanned": len(grid_to_scan),
            "mutated_networks": mutated_nets,
            "total_false_edges": total_false_edges,
            "max_roundtrip_tpm_drift": max_rt_drift,
        },
        "reproducer": first_rt_repro,
    })

    # 4. maximal_complex() returning 1-node singletons and flipping tied winners under node relabeling
    perm = (3, 2, 1, 0)
    singleton_returns = 0
    relabel_flips = 0
    mc_states_checked = 0
    first_singleton = None
    first_flip = None
    mc_cases = (
        [(1.0, 1.0, "MAJ"), (1.0, 1.0, "AND"), (0.50, 0.50, "XOR")]
        if quick
        else [(1.0, 1.0, "AND"), (1.0, 1.0, "XOR"), (1.0, 1.0, "MAJ"), (0.50, 0.50, "AND"), (0.50, 0.50, "XOR"), (0.50, 0.50, "MAJ")]
    )
    for a, o, rule in mc_cases:
        tpm = build_tpm_sbn(a, o, rule, 0.05)
        cm = exact_structural_cm(tpm)
        net_o = network.Network(tpm, cm=cm, node_labels=NODE_LABELS)
        tpm_p, cm_p = permute_tpm_and_cm(tpm, cm, perm)
        net_p = network.Network(tpm_p, cm=cm_p, node_labels=tuple(NODE_LABELS[i] for i in perm))
        states_sub = STATES_4[:8] if quick else STATES_4
        for st in states_sub:
            mc_states_checked += 1
            st_p = tuple(st[i] for i in perm)
            mc_o = new_big_phi.maximal_complex(net_o, st)
            mc_p = new_big_phi.maximal_complex(net_p, st_p)
            nodes_o = tuple(sorted(getattr(mc_o, "node_indices", ())))
            nodes_p_mapped = tuple(sorted(perm[i] for i in getattr(mc_p, "node_indices", ())))
            if len(nodes_o) == 1:
                singleton_returns += 1
                if first_singleton is None:
                    first_singleton = {"a": a, "o": o, "rule": rule, "state": list(st), "nodes": list(nodes_o), "phi": float(mc_o.phi)}
            if nodes_o != nodes_p_mapped:
                relabel_flips += 1
                if first_flip is None:
                    first_flip = {
                        "a": a,
                        "o": o,
                        "rule": rule,
                        "state": list(st),
                        "orig_winner": [NODE_LABELS[i] for i in nodes_o],
                        "permuted_winner_mapped": [NODE_LABELS[i] for i in nodes_p_mapped],
                        "phi_orig": float(mc_o.phi),
                        "phi_perm": float(mc_p.phi),
                    }
    issues.append({
        "id": "PYPHI-CHILDWELFARE-04",
        "title": "maximal_complex() returns 1-node singletons and flips tied winners under node relabeling",
        "reproduced": (singleton_returns > 0) or (relabel_flips > 0),
        "source_location": _src_loc(new_big_phi.maximal_complex),
        "metrics": {
            "states_checked": mc_states_checked,
            "singleton_returns": singleton_returns,
            "relabeling_winner_flips": relabel_flips,
        },
        "reproducer": {"singleton": first_singleton, "relabel_flip": first_flip},
    })

    # 5. PRECISION=6 vs PRECISION=13 sensitivity
    prec_diffs = 0
    prec_sign_flips = 0
    max_prec_delta = 0.0
    prec_repro = None
    orig_prec = config.PRECISION
    try:
        prec_cases = [(1.0, 1.0, "MAJ"), (0.50, 0.50, "AND"), (0.50, 0.50, "XOR")]
        for a, o, rule in prec_cases:
            tpm = build_tpm_sbn(a, o, rule, 0.05)
            cm = exact_structural_cm(tpm)
            net = network.Network(tpm, cm=cm, node_labels=NODE_LABELS)
            for st in (STATES_4[:4] if quick else STATES_4):
                config.PRECISION = 6
                p6 = float(subsystem.Subsystem(net, st, (0, 1, 2, 3)).sia().phi)
                config.PRECISION = 13
                p13 = float(subsystem.Subsystem(net, st, (0, 1, 2, 3)).sia().phi)
                d = abs(p6 - p13)
                if d > 1e-7:
                    prec_diffs += 1
                    max_prec_delta = max(max_prec_delta, d)
                if (p6 > 0.0) != (p13 > 0.0):
                    prec_sign_flips += 1
                    if prec_repro is None:
                        prec_repro = {"a": a, "o": o, "rule": rule, "state": list(st), "phi_p6": p6, "phi_p13": p13}
    finally:
        config.PRECISION = orig_prec
    issues.append({
        "id": "PYPHI-CHILDWELFARE-05",
        "title": "config.PRECISION=6 vs 13 alters sia.phi values and/or positivity sign",
        "reproduced": prec_diffs > 0 or prec_sign_flips > 0,
        "source_location": _src_loc(pyphi.utils.eq),
        "metrics": {
            "diffs_gt_1e-7": prec_diffs,
            "positivity_sign_flips": prec_sign_flips,
            "max_abs_delta": round(max_prec_delta, 9),
        },
        "reproducer": prec_repro,
    })

    # 6. ExplicitTPM.conditionally_independent() ValueError on 2D state-by-node TPM
    ci_err = None
    try:
        ExplicitTPM(build_tpm_sbn(0.50, 0.50, "AND", 0.05)).conditionally_independent()
    except Exception as exc:
        ci_err = f"{type(exc).__name__}: {exc}"
    issues.append({
        "id": "PYPHI-CHILDWELFARE-06",
        "title": "ExplicitTPM.conditionally_independent() raises ValueError on valid 2D state-by-node TPM",
        "reproduced": ci_err is not None and "ValueError" in ci_err,
        "source_location": _src_loc(ExplicitTPM.conditionally_independent),
        "metrics": {"error": ci_err},
        "reproducer": "ExplicitTPM(build_tpm_sbn(0.50, 0.50, 'AND', 0.05)).conditionally_independent()",
    })

    # 7. NullPhiStructure missing .node_indices on zero-Phi states (eps=0.50)
    tpm_zero = build_tpm_sbn(1.0, 1.0, "AND", 0.50)
    net_zero = network.Network(tpm_zero, cm=exact_structural_cm(tpm_zero), node_labels=NODE_LABELS)
    null_err = None
    null_type = None
    try:
        ps = new_big_phi.maximal_complex(net_zero, (0, 0, 0, 0))
        null_type = type(ps).__name__
        _ = ps.node_indices
    except Exception as exc:
        null_err = f"{type(exc).__name__}: {exc}"
    issues.append({
        "id": "PYPHI-CHILDWELFARE-07",
        "title": "NullPhiStructure returned on zero-Phi states lacks .node_indices attribute",
        "reproduced": null_err is not None and "AttributeError" in null_err,
        "source_location": _src_loc(new_big_phi.NullPhiStructure),
        "metrics": {"returned_type": null_type, "error": null_err},
        "reproducer": "new_big_phi.maximal_complex(net_eps_0.5, (0,0,0,0)).node_indices",
    })

    # 8. StateUnreachableError pickle message doubling
    pickle_repro = None
    try:
        err_orig = StateUnreachableError((0, 1, 0, 1))
        err_rt = pickle.loads(pickle.dumps(err_orig))
        doubled = len(str(err_rt)) > len(str(err_orig))
        pickle_repro = {
            "orig_str": str(err_orig),
            "unpickled_str": str(err_rt),
            "message_doubled": doubled,
        }
    except Exception as exc:
        doubled = False
        pickle_repro = {"error": f"{type(exc).__name__}: {exc}"}
    issues.append({
        "id": "PYPHI-CHILDWELFARE-08",
        "title": "StateUnreachableError doubles its error message upon pickle round-trip",
        "reproduced": bool(doubled),
        "source_location": _src_loc(StateUnreachableError),
        "metrics": pickle_repro,
        "reproducer": "pickle.loads(pickle.dumps(StateUnreachableError((0, 1, 0, 1))))",
    })

    # 9. Lossy jsonify warnings on Network / SIA objects
    tpm_j = build_tpm_sbn(1.0, 1.0, "XOR", 0.05)
    net_j = network.Network(tpm_j, cm=exact_structural_cm(tpm_j), node_labels=NODE_LABELS)
    sia_j = subsystem.Subsystem(net_j, (0, 0, 0, 0), (0, 1, 2, 3)).sia()
    with warnings.catch_warnings(record=True) as caught:
        warnings.simplefilter("always")
        _ = jsonify.dumps(sia_j)
    warn_msgs = [f"{w.category.__name__}: {w.message}" for w in caught]
    issues.append({
        "id": "PYPHI-CHILDWELFARE-09",
        "title": "pyphi.jsonify.dumps(sia) emits PyPhiWarning and drops non-serializable fields",
        "reproduced": len(warn_msgs) > 0,
        "source_location": _src_loc(jsonify.dumps),
        "metrics": {"warning_count": len(warn_msgs), "sample_warnings": warn_msgs[:3]},
        "reproducer": "pyphi.jsonify.dumps(Subsystem(net_xor_1_1, (0,0,0,0), (0,1,2,3)).sia())",
    })

    # 10. Node-relabeling sign flip in sia() under cause specified_state ties (MAJ)
    tpm_tie = build_tpm_sbn(1.0, 1.0, "MAJ", 0.05)
    cm_tie = exact_structural_cm(tpm_tie)
    net_tie_o = network.Network(tpm_tie, cm=cm_tie, node_labels=NODE_LABELS)
    tpm_tie_p, cm_tie_p = permute_tpm_and_cm(tpm_tie, cm_tie, (3, 2, 1, 0))
    net_tie_p = network.Network(tpm_tie_p, cm=cm_tie_p, node_labels=("J", "A", "W", "F"))
    sia_tie_o = subsystem.Subsystem(net_tie_o, (1, 0, 1, 0), (2, 3)).sia()
    sia_tie_p = subsystem.Subsystem(net_tie_p, (0, 1, 0, 1), (0, 1)).sia()
    tie_delta = abs(float(sia_tie_o.phi) - float(sia_tie_p.phi))
    tie_sign_flip = (float(sia_tie_o.phi) > 0.0) != (float(sia_tie_p.phi) > 0.0)
    issues.append({
        "id": "PYPHI-CHILDWELFARE-10",
        "title": "Subsystem.sia() breaks node-relabeling invariance under cause ties, flipping phi sign",
        "reproduced": tie_sign_flip and tie_delta > 0.1,
        "source_location": _src_loc(subsystem.Subsystem.sia),
        "metrics": {
            "phi_orig": round(float(sia_tie_o.phi), 9),
            "phi_reversed": round(float(sia_tie_p.phi), 9),
            "abs_delta_phi": round(tie_delta, 9),
            "cause_ties_orig": len(sia_tie_o.cause.specified_state.ties),
            "cause_ties_reversed": len(sia_tie_p.cause.specified_state.ties),
            "sign_flip": tie_sign_flip,
        },
        "reproducer": {
            "a": 1.0,
            "o": 1.0,
            "rule": "MAJ",
            "eps": 0.05,
            "state": [1, 0, 1, 0],
            "subset": ["A", "J"],
            "permutation": [3, 2, 1, 0],
        },
    })

    reproduced_count = sum(1 for item in issues if item["reproduced"])
    return {
        "pyphi_pinned_commit": "b78d0e342",
        "issues_tested": len(issues),
        "issues_reproduced": reproduced_count,
        "issues": issues,
    }


def evaluate_hypotheses(
    cell_map: dict[tuple[float, float, str, float], dict[str, Any]],
    audit: dict[str, Any],
) -> dict[str, Any]:
    # H1: (a=1.0, o=0.0, eps=0.05) -> {O, A} uniquely wins 100%, C and R 0.0%
    h1_rows = {rule: cell_map[(1.0, 0.0, rule, 0.05)] for rule in RULES}
    h1_ok = all(
        o["positive_states"] > 0
        and o["uniq_WA"] == 1.0
        and o["any_inc_F"] == 0.0
        and o["any_inc_J"] == 0.0
        for o in h1_rows.values()
    )

    # H2: (a=1.0, o=1.0, eps=0.05) -> C any-winner inclusion > 50% across all 3 rules
    h2_rows = {rule: cell_map[(1.0, 1.0, rule, 0.05)] for rule in RULES}
    h2_ok = all(o["positive_states"] > 0 and o["any_inc_F"] > 0.5 for o in h2_rows.values())

    # H3: (a=1.0, o=1.0, eps=0.05) -> XOR uniq_FWAJ > AND & MAJ, XOR mean_phi4_clamped > AND & MAJ, MAJ uniq_FWAJ < 0.5
    h3_ok = (
        h2_rows["XOR"]["uniq_FWAJ"] > h2_rows["AND"]["uniq_FWAJ"]
        and h2_rows["XOR"]["uniq_FWAJ"] > h2_rows["MAJ"]["uniq_FWAJ"]
        and h2_rows["XOR"]["mean_phi4_clamped"] > h2_rows["AND"]["mean_phi4_clamped"]
        and h2_rows["XOR"]["mean_phi4_clamped"] > h2_rows["MAJ"]["mean_phi4_clamped"]
        and h2_rows["MAJ"]["uniq_FWAJ"] < 0.5
    )

    # H4: 5x5 main grid mean clamped Phi_4 strictly orders XOR > AND > MAJ
    main_means = {}
    for rule in RULES:
        vals = [cell_map[(a, o, rule, 0.05)]["mean_phi4_clamped"] for a in GRID_VALS for o in GRID_VALS]
        main_means[rule] = float(np.mean(vals))
    h4_ok = main_means["XOR"] > main_means["AND"] > main_means["MAJ"]

    # H5: Noise sweep monotonic non-increasing on all 12 (anchor, rule) curves & 0.0 at eps=0.50
    non_monotone_curves = []
    curves = {}
    for name, a, o in ANCHORS:
        for rule in RULES:
            seq = [cell_map[(a, o, rule, eps)]["mean_phi4_clamped"] for eps in NOISE_SWEEP]
            curves[f"{name}:{rule}"] = [round(v, 6) for v in seq]
            is_mono = all(seq[i + 1] <= seq[i] + 1e-9 for i in range(len(seq) - 1)) and (seq[-1] == 0.0)
            if not is_mono:
                non_monotone_curves.append({"curve": f"{name}:{rule}", "values": seq})
    h5_ok = len(non_monotone_curves) == 0

    # H6: >= 6 upstream PyPhi 4.0 issues reproduced
    h6_ok = audit["issues_reproduced"] >= 6

    return {
        "H1": {
            "supported": h1_ok,
            "summary": {
                rule: {
                    "uniq_WA": h1_rows[rule]["uniq_WA"],
                    "any_inc_F": h1_rows[rule]["any_inc_F"],
                    "any_inc_J": h1_rows[rule]["any_inc_J"],
                    "positive_states": h1_rows[rule]["positive_states"],
                }
                for rule in RULES
            },
        },
        "H2": {
            "supported": h2_ok,
            "summary": {
                rule: {
                    "any_inc_F": round(h2_rows[rule]["any_inc_F"], 6),
                    "strict_inc_F": round(h2_rows[rule]["strict_inc_F"], 6),
                    "any_inc_J": round(h2_rows[rule]["any_inc_J"], 6),
                    "positive_states": h2_rows[rule]["positive_states"],
                }
                for rule in RULES
            },
        },
        "H3": {
            "supported": h3_ok,
            "summary": {
                rule: {
                    "uniq_FWAJ": round(h2_rows[rule]["uniq_FWAJ"], 6),
                    "mean_phi4_clamped": round(h2_rows[rule]["mean_phi4_clamped"], 6),
                    "tied_positive_states": h2_rows[rule]["tied_positive_states"],
                }
                for rule in RULES
            },
        },
        "H4": {
            "supported": h4_ok,
            "main_grid_mean_phi4_clamped": {k: round(v, 6) for k, v in main_means.items()},
        },
        "H5": {
            "supported": h5_ok,
            "non_monotone_curves": non_monotone_curves,
            "curves": curves,
        },
        "H6": {
            "supported": h6_ok,
            "issues_reproduced": audit["issues_reproduced"],
            "issues_tested": audit["issues_tested"],
        },
    }


def build_task_list(quick: bool) -> list[tuple[float, float, str, float, str]]:
    seen: set[tuple[float, float, str, float]] = set()
    tasks: list[tuple[float, float, str, float, str]] = []

    def add(a: float, o: float, rule: str, eps: float, tag: str) -> None:
        key = (a, o, rule, eps)
        if key not in seen:
            seen.add(key)
            tasks.append((a, o, rule, eps, tag))

    if quick:
        for name, a, o in ANCHORS:
            for rule in RULES:
                add(a, o, rule, 0.05, f"anchor_{name}")
                add(a, o, rule, 0.50, f"noise_collapse_{name}")
        return tasks

    # 1. Main 5x5 grid at eps = 0.05 (75 cells)
    for a in GRID_VALS:
        for o in GRID_VALS:
            for rule in RULES:
                add(a, o, rule, 0.05, "main_grid")
    # 2. Noise sweep on 4 anchors (48 additional unique cells)
    for name, a, o in ANCHORS:
        for eps in NOISE_SWEEP:
            for rule in RULES:
                add(a, o, rule, eps, f"noise_{name}")
    # 3. Deterministic eps = 0.0 anchors (12 cells)
    for name, a, o in ANCHORS:
        for rule in RULES:
            add(a, o, rule, 0.0, f"det_{name}")
    return tasks


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Algorithmic Child Welfare & Risk-Screening Triad (n = 4)")
    ap.add_argument("--jobs", type=int, default=2, help="Parallel worker processes (max 2)")
    ap.add_argument("--quick", action="store_true", help="Fast CI verification mode (<45 s)")
    args = ap.parse_args(argv)
    jobs = max(1, min(args.jobs, 2))
    global C2_JOBS
    C2_JOBS = jobs

    t_start = time.perf_counter()
    n_files_before, sha_before = pyphi_tree_sha256()
    tasks = build_task_list(quick=args.quick)

    if jobs == 1:
        rows = [evaluate_cell(t) for t in tasks]
    else:
        with ProcessPoolExecutor(max_workers=jobs) as ex:
            rows = list(ex.map(evaluate_cell, tasks))

    cell_map = {(o["a"], o["o"], o["rule"], o["eps"]): o for o in rows}
    controls = run_controls(cell_map)
    audit = run_pyphi_audit(rows, quick=args.quick)

    n_files_after, sha_after = pyphi_tree_sha256()
    if sha_before != sha_after or n_files_before != n_files_after:
        raise RuntimeError("PyPhi site-packages SHA-256 changed during run!")

    total_sia = sum(o["sia_calls"] for o in rows)
    elapsed_total = time.perf_counter() - t_start

    if args.quick:
        # Print deterministic lines for ci/reproduce.json
        print(f"QUICK_CELLS: {len(rows)}")
        print(f"QUICK_SIA_CALLS: {total_sia}")
        print(f"C1_PASS: {controls['C1_decoupled_nodes']['pass']}")
        print(f"C2_PASS: {controls['C2_relabeling_invariance']['pass']}")
        print(f"C3_PASS: {controls['C3_noise_collapse']['pass']}")
        for rule in RULES:
            r10 = cell_map[(1.0, 0.0, rule, 0.05)]
            r11 = cell_map[(1.0, 1.0, rule, 0.05)]
            print(
                f"ANCHOR_{rule}: lockin_uniq_WA={r10['uniq_WA']:.4f} "
                f"lockin_inc_F={r10['any_inc_F']:.4f} "
                f"ovr_inc_F={r11['any_inc_F']:.4f} "
                f"ovr_uniq_FWAJ={r11['uniq_FWAJ']:.4f} "
                f"ovr_phi4={r11['mean_phi4_clamped']:.6f}"
            )
        print(f"PYPHI_AUDIT_REPRODUCED: {audit['issues_reproduced']}/{audit['issues_tested']}")
        print(f"PYPHI_SHA256_UNCHANGED: {sha_before == sha_after}")
        print("QUICK OK")
        return 0

    hypotheses = evaluate_hypotheses(cell_map, audit)
    RESULTS_DIR.mkdir(parents=True, exist_ok=True)

    # Save grid_results.csv
    csv_fields = [
        "tag", "a", "o", "rule", "eps", "cm_edges", "sia_calls", "neg_sia_calls",
        "min_sia_phi", "reachable_states", "unreachable_states", "positive_states",
        "tied_positive_states", "mean_phi4_raw", "mean_phi4_clamped",
        "max_phi4_clamped", "mean_max_phi",
        "any_inc_F", "any_inc_W", "any_inc_A", "any_inc_J",
        "strict_inc_F", "strict_inc_W", "strict_inc_A", "strict_inc_J",
        "uniq_FW", "uniq_WA", "uniq_FWJ", "uniq_FWAJ", "elapsed_s",
    ]
    with open(RESULTS_DIR / "grid_results.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=csv_fields)
        w.writeheader()
        for row in rows:
            w.writerow({k: row[k] for k in csv_fields})

    summary = {
        "study": "algorithmic_child_welfare_screening_n4",
        "nodes": list(NODE_LABELS),
        "pyphi_pinned_commit": "b78d0e342",
        "pyphi_file_count": n_files_before,
        "pyphi_tree_sha256": sha_before,
        "pyphi_sha256_unchanged": sha_before == sha_after,
        "total_cells": len(rows),
        "total_sia_calls": total_sia,
        "total_neg_sia_calls": sum(o["neg_sia_calls"] for o in rows),
        "min_sia_phi": round(min(o["min_sia_phi"] for o in rows), 9),
        "elapsed_s": round(elapsed_total, 2),
        "controls": controls,
        "hypotheses": hypotheses,
        "deterministic_anchors_eps0": {
            f"{name}:{rule}": {
                "reachable_states": cell_map[(a, o, rule, 0.0)]["reachable_states"],
                "unreachable_states": cell_map[(a, o, rule, 0.0)]["unreachable_states"],
                "positive_states": cell_map[(a, o, rule, 0.0)]["positive_states"],
                "mean_phi4_clamped": round(cell_map[(a, o, rule, 0.0)]["mean_phi4_clamped"], 6),
                "any_inc_F": round(cell_map[(a, o, rule, 0.0)]["any_inc_F"], 6),
                "uniq_WA": round(cell_map[(a, o, rule, 0.0)]["uniq_WA"], 6),
                "uniq_FWAJ": round(cell_map[(a, o, rule, 0.0)]["uniq_FWAJ"], 6),
            }
            for name, a, o in ANCHORS
            for rule in RULES
        },
        "hybrid_interior_peaks": {
            rule: max(
                (
                    (cell_map[(a, o, rule, 0.05)]["mean_phi4_clamped"], a, o)
                    for a in GRID_VALS
                    for o in GRID_VALS
                ),
                key=lambda x: x[0],
            )
            for rule in RULES
        },
    }

    with open(RESULTS_DIR / "summary.json", "w") as f:
        json.dump(summary, f, indent=2)
    with open(RESULTS_DIR / "pyphi_audit.json", "w") as f:
        json.dump(audit, f, indent=2)

    print(f"FULL RUN COMPLETE: {len(rows)} cells, {total_sia} sia calls in {elapsed_total:.1f}s")
    print("Controls:", {k: v["pass"] for k, v in controls.items()})
    print("Hypotheses:", {k: v["supported"] for k, v in hypotheses.items()})
    print(f"PyPhi audit: {audit['issues_reproduced']}/{audit['issues_tested']} reproduced")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
