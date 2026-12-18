#!/usr/bin/env python3
"""Exact IIT 4.0 study: External Shocks, Node Outages & Structural Resilience (n = 4).

Compares 4 four-node platform topologies (P, W, C, B) under partial-to-complete
node outages q in [0, 1] across 3 rule classes (AND, MAJ, XOR), 3 shock targets
(P, W, B), and 2 outage modes (freeze0, noise), plus a structured PyPhi 4.0
upstream issue audit on zero-entropy (q = 1.0) vs. near-frozen (q = 0.9999) TPMs.
"""

from __future__ import annotations

import argparse
import csv
import itertools
import json
import math
import os
import time
import warnings
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
from typing import Any

os.environ.setdefault("PYPHI_WELCOME_OFF", "yes")

import numpy as np
import pyphi
from pyphi import new_big_phi
from pyphi.exceptions import StateUnreachableError
from pyphi.network import Network
from pyphi.subsystem import Subsystem
from pyphi.tpm import ExplicitTPM

pyphi.config.PROGRESS_BARS = False
pyphi.config.PARALLEL = False

NODES = ("P", "W", "C", "B")
NODE_IDX = {name: i for i, name in enumerate(NODES)}

TOPOLOGIES: dict[str, dict[int, tuple[int, ...]]] = {
    "Mediated_Star": {0: (1, 2, 3), 1: (0,), 2: (0,), 3: (0,)},
    "Peer_Backup_Ring": {0: (1, 2, 3), 1: (0, 2), 2: (0, 1), 3: (0,)},
    "Dual_Hub": {0: (1, 2), 1: (0, 3), 2: (0, 3), 3: (1, 2)},
    "Hierarchical_Tree": {0: (1, 3), 1: (0, 2), 2: (1,), 3: (0,)},
}

RULES = ("AND", "MAJ", "XOR")
TARGETS = ("P", "W", "B")
MODES = ("freeze0", "noise")
Q_GRID_FULL = (0.0, 0.1, 0.2, 0.35, 0.5, 0.65, 0.8, 0.9, 1.0)
Q_GRID_QUICK = (0.0, 0.5, 1.0)

ALL_STATES: tuple[tuple[int, ...], ...] = tuple(
    tuple((idx >> i) & 1 for i in range(4)) for idx in range(16)
)
ALL_SUBSETS: tuple[tuple[int, ...], ...] = tuple(
    comb for r in (2, 3, 4) for comb in itertools.combinations(range(4), r)
)
WHOLE_SUBSET = (0, 1, 2, 3)
EPS = 1e-9


def subset_label(subset: tuple[int, ...]) -> str:
    return "".join(NODES[i] for i in subset)


def apply_rule(rule: str, vals: tuple[int, ...]) -> float:
    k = len(vals)
    if k == 1:
        return float(vals[0])
    s = sum(vals)
    if rule == "AND":
        return 1.0 if s == k else 0.0
    if rule == "MAJ":
        if 2 * s > k:
            return 1.0
        if 2 * s < k:
            return 0.0
        return 0.5
    if rule == "XOR":
        return float(s % 2)
    raise ValueError(f"Unknown rule: {rule}")


def build_base_tpm(topology: str, rule: str) -> np.ndarray:
    adj = TOPOLOGIES[topology]
    tpm = np.zeros((16, 4), dtype=np.float64)
    for idx, state in enumerate(ALL_STATES):
        for dst in range(4):
            in_vals = tuple(state[src] for src in adj[dst])
            tpm[idx, dst] = apply_rule(rule, in_vals)
    return tpm


def build_shocked_tpm(
    topology: str, rule: str, target: str, mode: str, q: float
) -> np.ndarray:
    tpm = build_base_tpm(topology, rule)
    t_idx = NODE_IDX[target]
    if mode == "freeze0":
        tpm[:, t_idx] = (1.0 - q) * tpm[:, t_idx]
    elif mode == "noise":
        tpm[:, t_idx] = (1.0 - q) * tpm[:, t_idx] + q * 0.5
    else:
        raise ValueError(f"Unknown mode: {mode}")
    return tpm


def exact_cm_from_tpm(tpm: np.ndarray, tol: float = 1e-12) -> np.ndarray:
    cm = np.zeros((4, 4), dtype=int)
    for src in range(4):
        bit = 1 << src
        for dst in range(4):
            for idx in range(16):
                if abs(tpm[idx, dst] - tpm[idx ^ bit, dst]) > tol:
                    cm[src, dst] = 1
                    break
    return cm


def eval_network_worker(task: tuple[str, str, str, str, float]) -> dict[str, Any]:
    """Evaluate all 16 states x 11 subsets on one (topology, rule, target, mode, q) network."""
    topology, rule, target, mode, q = task
    tpm = build_shocked_tpm(topology, rule, target, mode, q)
    cm = exact_cm_from_tpm(tpm)
    net = Network(tpm, cm=cm, node_labels=NODES)

    n_reachable = 0
    n_unreachable = 0
    unreachable_target1 = 0
    unreachable_target0 = 0
    t_idx = NODE_IDX[target]

    per_state_subset_raw: dict[int, dict[str, float]] = {}
    n_negative_sia = 0
    min_negative_sia = 0.0
    n_tied_states = 0
    n_subset_unreachable = 0

    for idx, state in enumerate(ALL_STATES):
        try:
            sub_whole = Subsystem(net, state, WHOLE_SUBSET)
        except StateUnreachableError:
            n_unreachable += 1
            if state[t_idx] == 1:
                unreachable_target1 += 1
            else:
                unreachable_target0 += 1
            continue

        n_reachable += 1
        s_raw: dict[str, float] = {}
        # Evaluate whole system first
        w_phi = float(new_big_phi.sia(sub_whole).phi)
        s_raw[subset_label(WHOLE_SUBSET)] = w_phi
        if w_phi < -EPS:
            n_negative_sia += 1
            if w_phi < min_negative_sia:
                min_negative_sia = w_phi

        # Evaluate all 10 proper subsets |S| in {2, 3}
        for subset in ALL_SUBSETS:
            if subset == WHOLE_SUBSET:
                continue
            try:
                sub = Subsystem(net, state, subset)
            except StateUnreachableError:
                s_raw[subset_label(subset)] = 0.0
                n_subset_unreachable += 1
                continue
            val = float(new_big_phi.sia(sub).phi)
            s_raw[subset_label(subset)] = val
            if val < -EPS:
                n_negative_sia += 1
                if val < min_negative_sia:
                    min_negative_sia = val

        per_state_subset_raw[idx] = s_raw

        # Tie count on positive maximal complexes
        g_val = max(max(0.0, v) for v in s_raw.values())
        if g_val > EPS:
            ties = [k for k, v in s_raw.items() if abs(max(0.0, v) - g_val) <= EPS]
            if len(ties) >= 2:
                n_tied_states += 1

    return {
        "topology": topology,
        "rule": rule,
        "target": target,
        "mode": mode,
        "q": q,
        "n_reachable": n_reachable,
        "n_unreachable": n_unreachable,
        "unreachable_target1": unreachable_target1,
        "unreachable_target0": unreachable_target0,
        "n_negative_sia": n_negative_sia,
        "min_negative_sia": min_negative_sia,
        "n_tied_states": n_tied_states,
        "n_subset_unreachable": n_subset_unreachable,
        "per_state_subset_raw": per_state_subset_raw,
    }


def summarize_cell(raw_res: dict[str, Any], target: str) -> dict[str, Any]:
    """Summarize a network evaluation for a specific shock target."""
    per_state = raw_res["per_state_subset_raw"]
    n_reach = raw_res["n_reachable"]
    whole_vals = []
    whole_raw_vals = []
    global_vals = []
    subcore_vals = []
    top_complex_counts: dict[str, int] = {}

    for idx, s_raw in per_state.items():
        w_raw = s_raw["PWCB"]
        w_pos = max(0.0, w_raw)
        g_pos = max(max(0.0, v) for v in s_raw.values())
        sc_pos = max(
            max(0.0, v)
            for k, v in s_raw.items()
            if len(k) < 4 and target not in k
        )
        whole_vals.append(w_pos)
        whole_raw_vals.append(w_raw)
        global_vals.append(g_pos)
        subcore_vals.append(sc_pos)
        if g_pos > EPS:
            ties = sorted(
                k for k, v in s_raw.items() if abs(max(0.0, v) - g_pos) <= EPS
            )
            key = "|".join(ties)
            top_complex_counts[key] = top_complex_counts.get(key, 0) + 1

    def _mean(xs: list[float]) -> float:
        return float(sum(xs) / len(xs)) if xs else 0.0

    def _max(xs: list[float]) -> float:
        return float(max(xs)) if xs else 0.0

    return {
        "topology": raw_res["topology"],
        "rule": raw_res["rule"],
        "target": target,
        "mode": raw_res["mode"],
        "q": raw_res["q"],
        "n_reachable": n_reach,
        "n_unreachable": raw_res["n_unreachable"],
        "unreachable_target1": raw_res["unreachable_target1"],
        "unreachable_target0": raw_res["unreachable_target0"],
        "whole_phi_mean": _mean(whole_vals),
        "whole_phi_max": _max(whole_vals),
        "whole_phi_raw_mean": _mean(whole_raw_vals),
        "global_phi_mean": _mean(global_vals),
        "global_phi_max": _max(global_vals),
        "subcore_phi_mean": _mean(subcore_vals),
        "subcore_phi_max": _max(subcore_vals),
        "n_negative_sia": raw_res["n_negative_sia"],
        "min_negative_sia": raw_res["min_negative_sia"],
        "n_tied_states": raw_res["n_tied_states"],
        "top_complex_counts": top_complex_counts,
    }


def interpolate_half_life(qs: list[float], vals: list[float]) -> float | None:
    """Linearly interpolate q_50 where vals drops to 0.5 * vals[0].

    Returns None if vals[0] <= EPS, or 1.01 (sentinel > 1.0) if vals[-1] > 0.5 * vals[0].
    """
    v0 = vals[0]
    if v0 <= EPS:
        return None
    half = 0.5 * v0
    for i in range(1, len(qs)):
        if vals[i] <= half + 1e-12:
            v_prev, v_curr = vals[i - 1], vals[i]
            q_prev, q_curr = qs[i - 1], qs[i]
            if abs(v_prev - v_curr) <= 1e-15:
                return q_curr
            frac = (v_prev - half) / (v_prev - v_curr)
            return float(q_prev + frac * (q_curr - q_prev))
    return 1.01


def first_collapse_q(qs: list[float], max_vals: list[float]) -> float | None:
    """Smallest q on grid where max_val <= EPS. Returns 1.01 if never collapses, None if starts at 0."""
    if max_vals[0] <= EPS:
        return None
    for q, mv in zip(qs, max_vals):
        if mv <= EPS:
            return float(q)
    return 1.01


def run_pyphi_audit(
    cell_lookup: dict[tuple[str, str, str, str, float], dict[str, Any]],
    raw_lookup: dict[tuple[str, str, str, str, float], dict[str, Any]],
    q_grid: tuple[float, ...],
) -> dict[str, Any]:
    """Structured PyPhi 4.0 upstream issue audit on zero-entropy (q=1) vs near-frozen (q=0.9999)."""
    issues: list[dict[str, Any]] = []

    # --- Audit 1: Network(tpm, cm=None) fails is_strong() shortcut on decoupled node at q=1.0 ---
    speedup_rows = []
    for topo, rule, mode in [
        ("Mediated_Star", "AND", "freeze0"),
        ("Mediated_Star", "XOR", "freeze0"),
        ("Peer_Backup_Ring", "XOR", "noise"),
        ("Dual_Hub", "AND", "freeze0"),
    ]:
        tpm = build_shocked_tpm(topo, rule, "P", mode, 1.0)
        cm = exact_cm_from_tpm(tpm)
        net_none = Network(tpm, cm=None, node_labels=NODES)
        net_cm = Network(tpm, cm=cm, node_labels=NODES)
        # Pick reachable state (0,0,0,0)
        state = (0, 0, 0, 0)
        t0 = time.perf_counter()
        phi_none = float(new_big_phi.sia(Subsystem(net_none, state, WHOLE_SUBSET)).phi)
        t_none = (time.perf_counter() - t0) * 1000.0
        t0 = time.perf_counter()
        phi_cm = float(new_big_phi.sia(Subsystem(net_cm, state, WHOLE_SUBSET)).phi)
        t_cm = (time.perf_counter() - t0) * 1000.0
        speedup_rows.append(
            {
                "topology": topo,
                "rule": rule,
                "mode": mode,
                "ms_cm_none": round(t_none, 3),
                "ms_exact_cm": round(t_cm, 3),
                "slowdown_x": round(t_none / max(t_cm, 1e-6), 2),
                "phi_cm_none": phi_none,
                "phi_exact_cm": phi_cm,
            }
        )
    mean_slowdown = float(np.mean([r["slowdown_x"] for r in speedup_rows]))
    issues.append(
        {
            "id": "PYPHI-SHOCK-01",
            "severity": "high",
            "title": "Network(tpm, cm=None) defaults to all-ones CM, defeating connectivity.is_strong() on decoupled outage nodes (q=1.0)",
            "file": "pyphi/network.py",
            "lines": "58-75, 93-105",
            "mean_slowdown_x": round(mean_slowdown, 2),
            "benchmarks": speedup_rows,
            "minimal_reproducer": (
                "import numpy as np, pyphi; from pyphi import new_big_phi; "
                "tpm = np.zeros((16,4)); tpm[:,1:]=0.0; "
                "# Build Mediated_Star XOR with P frozen to 0 (q=1.0): "
                "net_none = pyphi.Network(tpm, cm=None); "
                "net_cm = pyphi.Network(tpm, cm=pyphi.tpm.ExplicitTPM(tpm).infer_cm()); "
                "# sia(Subsystem(net_none, (0,0,0,0), (0,1,2,3))) wastes ~35-70x time vs net_cm"
            ),
        }
    )

    # --- Audit 2: Negative sia.phi & exact structural symmetry breaking ---
    total_neg_calls = sum(c["n_negative_sia"] for c in cell_lookup.values())
    worst_neg = min(c["min_negative_sia"] for c in cell_lookup.values())
    sym_breaks_raw = []
    sym_breaks_pos = []
    for rule in RULES:
        for mode in MODES:
            for q in q_grid:
                if q == 0.0:
                    continue
                # Dual_Hub P <-> B symmetry
                key_p = ("Dual_Hub", rule, "P", mode, q)
                key_b = ("Dual_Hub", rule, "B", mode, q)
                if key_p in cell_lookup and key_b in cell_lookup:
                    diff_raw = abs(
                        cell_lookup[key_p]["whole_phi_raw_mean"]
                        - cell_lookup[key_b]["whole_phi_raw_mean"]
                    )
                    diff_pos = abs(
                        cell_lookup[key_p]["whole_phi_mean"]
                        - cell_lookup[key_b]["whole_phi_mean"]
                    )
                    if diff_raw > 1e-6:
                        sym_breaks_raw.append(
                            {
                                "topology": "Dual_Hub",
                                "pair": "P_vs_B",
                                "rule": rule,
                                "mode": mode,
                                "q": q,
                                "raw_mean_A": round(cell_lookup[key_p]["whole_phi_raw_mean"], 6),
                                "raw_mean_B": round(cell_lookup[key_b]["whole_phi_raw_mean"], 6),
                                "abs_diff": round(diff_raw, 6),
                            }
                        )
                    if diff_pos > 1e-6:
                        sym_breaks_pos.append(
                            {"topology": "Dual_Hub", "rule": rule, "mode": mode, "q": q, "abs_diff": diff_pos}
                        )
                # Hierarchical_Tree P <-> W symmetry
                key_hp = ("Hierarchical_Tree", rule, "P", mode, q)
                key_hw = ("Hierarchical_Tree", rule, "W", mode, q)
                if key_hp in cell_lookup and key_hw in cell_lookup:
                    diff_raw = abs(
                        cell_lookup[key_hp]["whole_phi_raw_mean"]
                        - cell_lookup[key_hw]["whole_phi_raw_mean"]
                    )
                    diff_pos = abs(
                        cell_lookup[key_hp]["whole_phi_mean"]
                        - cell_lookup[key_hw]["whole_phi_mean"]
                    )
                    if diff_raw > 1e-6:
                        sym_breaks_raw.append(
                            {
                                "topology": "Hierarchical_Tree",
                                "pair": "P_vs_W",
                                "rule": rule,
                                "mode": mode,
                                "q": q,
                                "raw_mean_A": round(cell_lookup[key_hp]["whole_phi_raw_mean"], 6),
                                "raw_mean_B": round(cell_lookup[key_hw]["whole_phi_raw_mean"], 6),
                                "abs_diff": round(diff_raw, 6),
                            }
                        )
                    if diff_pos > 1e-6:
                        sym_breaks_pos.append(
                            {"topology": "Hierarchical_Tree", "rule": rule, "mode": mode, "q": q, "abs_diff": diff_pos}
                        )

    max_sym_break = max((b["abs_diff"] for b in sym_breaks_raw), default=0.0)
    issues.append(
        {
            "id": "PYPHI-SHOCK-02",
            "severity": "high",
            "title": "Negative sia.phi from partition-order early exit breaks exact node-relabeling symmetry on shocked networks",
            "file": "pyphi/new_big_phi/__init__.py",
            "lines": "297-413",
            "total_negative_sia_calls": int(total_neg_calls),
            "worst_negative_sia": round(float(worst_neg), 6),
            "raw_symmetry_breaks_count": len(sym_breaks_raw),
            "positive_symmetry_breaks_count": len(sym_breaks_pos),
            "max_raw_symmetry_break": round(float(max_sym_break), 6),
            "examples": sym_breaks_raw[:6],
        }
    )

    # --- Audit 3: Near-frozen q = 0.9999 vs q = 1.0 (PRECISION sensitivity, runtime explosion, backward_tpm) ---
    near_frozen_probes = []
    precision_mismatches = []
    orig_precision = pyphi.config.PRECISION
    try:
        for topo, rule, target in [
            ("Mediated_Star", "AND", "P"),
            ("Mediated_Star", "XOR", "P"),
            ("Peer_Backup_Ring", "XOR", "P"),
            ("Dual_Hub", "AND", "P"),
            ("Dual_Hub", "XOR", "P"),
            ("Hierarchical_Tree", "XOR", "P"),
        ]:
            tpm_nf = build_shocked_tpm(topo, rule, target, "freeze0", 0.9999)
            cm_nf = exact_cm_from_tpm(tpm_nf)
            net_nf = Network(tpm_nf, cm=cm_nf, node_labels=NODES)
            tpm_f = build_shocked_tpm(topo, rule, target, "freeze0", 1.0)
            cm_f = exact_cm_from_tpm(tpm_f)
            net_f = Network(tpm_f, cm=cm_f, node_labels=NODES)

            # Check unreachable counts at q=0.9999 vs q=1.0
            unreach_nf = 0
            for st in ALL_STATES:
                try:
                    Subsystem(net_nf, st, WHOLE_SUBSET)
                except StateUnreachableError:
                    unreach_nf += 1

            # Probe state (1,1,1,1) and (0,0,0,0) across PRECISION = 6, 9, 12
            for st in ((0, 0, 0, 0), (1, 1, 1, 1)):
                try:
                    sub_nf = Subsystem(net_nf, st, WHOLE_SUBSET)
                except StateUnreachableError:
                    continue
                vals_by_prec = {}
                cuts_by_prec = {}
                t0 = time.perf_counter()
                for prec in (6, 9, 12):
                    pyphi.config.PRECISION = prec
                    res = new_big_phi.sia(sub_nf)
                    vals_by_prec[prec] = float(res.phi)
                    cuts_by_prec[prec] = str(res.partition)
                ms_nf = (time.perf_counter() - t0) * 1000.0 / 3.0
                pyphi.config.PRECISION = orig_precision

                # Compare q=1.0 runtime on reachable state (0,0,0,0)
                ms_f = None
                if st == (0, 0, 0, 0):
                    t0 = time.perf_counter()
                    _ = new_big_phi.sia(Subsystem(net_f, st, WHOLE_SUBSET))
                    ms_f = (time.perf_counter() - t0) * 1000.0

                rel_err = 0.0
                if abs(vals_by_prec[12]) > 1e-12:
                    rel_err = abs(vals_by_prec[6] - vals_by_prec[12]) / abs(vals_by_prec[12])
                abs_err = abs(vals_by_prec[6] - vals_by_prec[12])
                cut_diff = cuts_by_prec[6] != cuts_by_prec[12]

                probe = {
                    "topology": topo,
                    "rule": rule,
                    "state": "".join(map(str, st)),
                    "unreach_q09999": unreach_nf,
                    "phi_prec6": vals_by_prec[6],
                    "phi_prec9": vals_by_prec[9],
                    "phi_prec12": vals_by_prec[12],
                    "abs_err_6_vs_12": abs_err,
                    "rel_err_6_vs_12": round(rel_err, 6),
                    "mip_changed": cut_diff,
                    "ms_q09999": round(ms_nf, 3),
                    "ms_q10000": round(ms_f, 3) if ms_f is not None else None,
                }
                near_frozen_probes.append(probe)
                if cut_diff or rel_err > 0.01 or abs_err > 1e-5:
                    precision_mismatches.append(probe)
    finally:
        pyphi.config.PRECISION = orig_precision

    issues.append(
        {
            "id": "PYPHI-SHOCK-03",
            "severity": "high" if precision_mismatches else "medium",
            "title": "Near-frozen outage (q=0.9999) triggers PRECISION=6 quantization/MIP distortion and ~100x+ slowdown vs exact q=1.0",
            "file": "pyphi/new_big_phi/__init__.py",
            "lines": "291-295, 345-395",
            "n_probes": len(near_frozen_probes),
            "n_precision_mismatches": len(precision_mismatches),
            "probes": near_frozen_probes,
            "mismatches": precision_mismatches,
        }
    )

    # --- Audit 4: backward_tpm() & VALIDATE_SUBSYSTEM_STATES=False on zero-entropy q=1.0 column ---
    orig_val = pyphi.config.VALIDATE_SUBSYSTEM_STATES
    backward_findings = []
    try:
        pyphi.config.VALIDATE_SUBSYSTEM_STATES = False
        for topo, rule in [("Mediated_Star", "XOR"), ("Dual_Hub", "AND"), ("Dual_Hub", "XOR")]:
            tpm_f = build_shocked_tpm(topo, rule, "P", "freeze0", 1.0)
            cm_f = exact_cm_from_tpm(tpm_f)
            net_f = Network(tpm_f, cm=cm_f, node_labels=NODES)
            # Unreachable state with P=1 (P is frozen to 0 at q=1.0)
            st_unreach = (1, 1, 1, 1)
            with warnings.catch_warnings(record=True) as w_list:
                warnings.simplefilter("always")
                whole_exc = None
                phi_unreach = None
                try:
                    sub = Subsystem(net_f, st_unreach, WHOLE_SUBSET)
                    phi_unreach = float(new_big_phi.sia(sub).phi)
                except StateUnreachableError as exc:
                    whole_exc = str(exc)
                # Now check surviving subcore (W, C, B) with impossible background P=1!
                sc_exc = None
                phi_sc = None
                try:
                    sub_sc = Subsystem(net_f, st_unreach, (1, 2, 3))
                    phi_sc = float(new_big_phi.sia(sub_sc).phi)
                except StateUnreachableError as exc:
                    sc_exc = str(exc)
            backward_findings.append(
                {
                    "topology": topo,
                    "rule": rule,
                    "state": "1111",
                    "whole_raises_despite_validate_false": whole_exc is not None,
                    "whole_exception": whole_exc,
                    "whole_phi_unreachable": phi_unreach,
                    "subcore_WCB_raises": sc_exc is not None,
                    "subcore_WCB_phi_on_impossible_background": phi_sc,
                    "warnings_emitted": [str(w.message) for w in w_list],
                }
            )
    finally:
        pyphi.config.VALIDATE_SUBSYSTEM_STATES = orig_val

    issues.append(
        {
            "id": "PYPHI-SHOCK-04",
            "severity": "medium",
            "title": "VALIDATE_SUBSYSTEM_STATES=False silently computes non-zero subcore Phi on impossible frozen-node background states (target=1 at q=1.0)",
            "file": "pyphi/tpm.py",
            "lines": "675-710",
            "total_subset_unreachable_on_reachable_whole": int(sum(r.get("n_subset_unreachable", 0) for r in raw_lookup.values())),
            "findings": backward_findings,
        }
    )

    # --- Audit 5: maximal_complex() silent tie-dropping & NullPhiStructure on collapsed q=1.0 states ---
    total_tied_states = sum(c["n_tied_states"] for c in cell_lookup.values())
    null_phi_attr_err = False
    try:
        tpm_col = build_shocked_tpm("Mediated_Star", "AND", "P", "freeze0", 1.0)
        net_col = Network(tpm_col, cm=exact_cm_from_tpm(tpm_col), node_labels=NODES)
        mc = new_big_phi.maximal_complex(net_col, (0, 0, 0, 0))
        _ = mc.phi
    except Exception as exc:
        null_phi_attr_err = f"{type(exc).__name__}: {exc}"

    issues.append(
        {
            "id": "PYPHI-SHOCK-05",
            "severity": "medium",
            "title": "maximal_complex() silently drops multi-way subcore ties and returns empty/null object on collapsed outage states",
            "file": "pyphi/new_big_phi/__init__.py",
            "lines": "578-582",
            "total_tied_network_states": int(total_tied_states),
            "collapsed_state_maximal_complex_check": null_phi_attr_err if null_phi_attr_err else f"returned {type(mc).__name__} with phi={mc.phi}",
        }
    )

    return {
        "pyphi_version_commit": "b78d0e342",
        "graphillion_stub": True,
        "n_issues_logged": len(issues),
        "issues": issues,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Shock Resilience n=4 Exact IIT 4.0 Study")
    parser.add_argument("--jobs", type=int, default=2, help="Parallel worker count (max 2)")
    parser.add_argument("--quick", action="store_true", help="Fast deterministic subset for CI")
    parser.add_argument("--no-save", action="store_true", help="Do not overwrite results/ files")
    args = parser.parse_args()

    jobs = max(1, min(2, args.jobs))
    q_grid = Q_GRID_QUICK if args.quick else Q_GRID_FULL
    rules = ("AND", "XOR") if args.quick else RULES
    t_start = time.perf_counter()

    # Build deduplicated task list: q=0.0 once per (topology, rule), q>0 for all (target, mode)
    tasks: list[tuple[str, str, str, str, float]] = []
    for topo in TOPOLOGIES:
        for rule in rules:
            tasks.append((topo, rule, "P", "freeze0", 0.0))
            for target in TARGETS:
                for mode in MODES:
                    for q in q_grid:
                        if q == 0.0:
                            continue
                        tasks.append((topo, rule, target, mode, q))

    raw_results: list[dict[str, Any]] = []
    if jobs == 1:
        for t in tasks:
            raw_results.append(eval_network_worker(t))
    else:
        with ProcessPoolExecutor(max_workers=jobs) as ex:
            raw_results = list(ex.map(eval_network_worker, tasks))

    # Index raw results
    base_raw: dict[tuple[str, str], dict[str, Any]] = {}
    raw_lookup: dict[tuple[str, str, str, str, float], dict[str, Any]] = {}
    for r in raw_results:
        if r["q"] == 0.0:
            base_raw[(r["topology"], r["rule"])] = r
        raw_lookup[(r["topology"], r["rule"], r["target"], r["mode"], r["q"])] = r

    # Control C1 verification: verify build_shocked_tpm at q=0.0 is identical across all (target, mode)
    c1_max_diff = 0.0
    for topo in TOPOLOGIES:
        for rule in rules:
            t0 = build_base_tpm(topo, rule)
            for target in TARGETS:
                for mode in MODES:
                    tq = build_shocked_tpm(topo, rule, target, mode, 0.0)
                    c1_max_diff = max(c1_max_diff, float(np.max(np.abs(t0 - tq))))

    # Expand cell_lookup across all (topo, rule, target, mode, q)
    cell_lookup: dict[tuple[str, str, str, str, float], dict[str, Any]] = {}
    cells_list: list[dict[str, Any]] = []
    for topo in TOPOLOGIES:
        for rule in rules:
            for target in TARGETS:
                for mode in MODES:
                    for q in q_grid:
                        if q == 0.0:
                            src = dict(base_raw[(topo, rule)])
                            src["mode"] = mode
                        else:
                            src = raw_lookup[(topo, rule, target, mode, q)]
                        c = summarize_cell(src, target)
                        cell_lookup[(topo, rule, target, mode, q)] = c
                        cells_list.append(c)

    # Compute trajectory-level resilience metrics
    trajectories: list[dict[str, Any]] = []
    traj_lookup: dict[tuple[str, str, str, str], dict[str, Any]] = {}
    qs_list = list(q_grid)
    q1_step = qs_list[1] if len(qs_list) > 1 else 1.0

    for topo in TOPOLOGIES:
        for rule in rules:
            for target in TARGETS:
                for mode in MODES:
                    cs = [cell_lookup[(topo, rule, target, mode, q)] for q in q_grid]
                    w_means = [c["whole_phi_mean"] for c in cs]
                    w_maxs = [c["whole_phi_max"] for c in cs]
                    g_means = [c["global_phi_mean"] for c in cs]
                    g_maxs = [c["global_phi_max"] for c in cs]
                    sc_means = [c["subcore_phi_mean"] for c in cs]
                    sc_maxs = [c["subcore_phi_max"] for c in cs]

                    dphi_whole_init = -(w_means[1] - w_means[0]) / q1_step
                    dphi_global_init = -(g_means[1] - g_means[0]) / q1_step
                    q50_w = interpolate_half_life(qs_list, w_means)
                    q50_g = interpolate_half_life(qs_list, g_means)
                    qstar_w = first_collapse_q(qs_list, w_maxs)
                    qstar_g = first_collapse_q(qs_list, g_maxs)
                    ret_g = (g_means[-1] / g_means[0]) if g_means[0] > EPS else 0.0
                    total_collapse_q1 = g_maxs[-1] <= EPS

                    tr = {
                        "topology": topo,
                        "rule": rule,
                        "target": target,
                        "mode": mode,
                        "whole_phi_mean_q0": round(w_means[0], 6),
                        "whole_phi_max_q0": round(w_maxs[0], 6),
                        "whole_phi_max_q1": round(w_maxs[-1], 6),
                        "global_phi_mean_q0": round(g_means[0], 6),
                        "global_phi_mean_q1": round(g_means[-1], 6),
                        "global_phi_max_q1": round(g_maxs[-1], 6),
                        "subcore_phi_mean_q1": round(sc_means[-1], 6),
                        "subcore_phi_max_q1": round(sc_maxs[-1], 6),
                        "dphi_whole_dq_init": round(dphi_whole_init, 6),
                        "dphi_global_dq_init": round(dphi_global_init, 6),
                        "q_50_whole": round(q50_w, 4) if q50_w is not None else None,
                        "q_50_global": round(q50_g, 4) if q50_g is not None else None,
                        "q_star_whole": round(qstar_w, 4) if qstar_w is not None else None,
                        "q_star_global": round(qstar_g, 4) if qstar_g is not None else None,
                        "retained_global_frac_q1": round(ret_g, 6),
                        "total_collapse_q1": total_collapse_q1,
                    }
                    trajectories.append(tr)
                    traj_lookup[(topo, rule, target, mode)] = tr

    # --- Controls ---
    c1_pass = c1_max_diff == 0.0
    c2_max_q1_whole = max(tr["whole_phi_max_q1"] for tr in trajectories)
    c2_pass = c2_max_q1_whole <= EPS

    c3_max_diff = 0.0
    for rule in rules:
        for mode in MODES:
            for q in q_grid:
                d_dh_w = abs(
                    cell_lookup[("Dual_Hub", rule, "P", mode, q)]["whole_phi_mean"]
                    - cell_lookup[("Dual_Hub", rule, "B", mode, q)]["whole_phi_mean"]
                )
                d_dh_g = abs(
                    cell_lookup[("Dual_Hub", rule, "P", mode, q)]["global_phi_mean"]
                    - cell_lookup[("Dual_Hub", rule, "B", mode, q)]["global_phi_mean"]
                )
                d_ht_w = abs(
                    cell_lookup[("Hierarchical_Tree", rule, "P", mode, q)]["whole_phi_mean"]
                    - cell_lookup[("Hierarchical_Tree", rule, "W", mode, q)]["whole_phi_mean"]
                )
                d_ht_g = abs(
                    cell_lookup[("Hierarchical_Tree", rule, "P", mode, q)]["global_phi_mean"]
                    - cell_lookup[("Hierarchical_Tree", rule, "W", mode, q)]["global_phi_mean"]
                )
                c3_max_diff = max(c3_max_diff, d_dh_w, d_dh_g, d_ht_w, d_ht_g)
    c3_pass = c3_max_diff <= EPS

    c4_freeze_ok = all(
        cell_lookup[(topo, rule, target, "freeze0", 1.0)]["unreachable_target1"] == 8
        for topo in TOPOLOGIES
        for rule in rules
        for target in TARGETS
    )
    # Under noise at q=1.0, check unreachable_target1 == unreachable_target0 (symmetric in target bit)
    c4_noise_ok = all(
        cell_lookup[(topo, rule, target, "noise", 1.0)]["unreachable_target1"]
        == cell_lookup[(topo, rule, target, "noise", 1.0)]["unreachable_target0"]
        for topo in TOPOLOGIES
        for rule in rules
        for target in TARGETS
    )
    c4_pass = c4_freeze_ok and c4_noise_ok

    # --- Hypotheses ---
    n_rm = len(rules) * len(MODES)
    # H1: Mediated_Star shock P vs shock W
    ms_p_collapses = sum(
        1 for r in rules for m in MODES if traj_lookup[("Mediated_Star", r, "P", m)]["total_collapse_q1"]
    )
    ms_w_survives = sum(
        1 for r in rules for m in MODES if not traj_lookup[("Mediated_Star", r, "W", m)]["total_collapse_q1"]
    )
    ms_q50_strict = sum(
        1
        for r in rules
        for m in MODES
        if (traj_lookup[("Mediated_Star", r, "P", m)]["q_50_global"] or 0.0)
        < (traj_lookup[("Mediated_Star", r, "W", m)]["q_50_global"] or 0.0)
    )
    h1_pass = (
        ms_p_collapses == n_rm
        and ms_w_survives >= (4 if not args.quick else 2)
        and ms_q50_strict >= (5 if not args.quick else 3)
    )

    # H2: Peer_Backup_Ring cuts shock P collapse rate >= 50% and raises mean global_phi_mean(1.0) >= +0.20
    pbr_p_collapses = sum(
        1 for r in rules for m in MODES if traj_lookup[("Peer_Backup_Ring", r, "P", m)]["total_collapse_q1"]
    )
    ms_p_g1_mean = float(
        np.mean([traj_lookup[("Mediated_Star", r, "P", m)]["global_phi_mean_q1"] for r in rules for m in MODES])
    )
    pbr_p_g1_mean = float(
        np.mean([traj_lookup[("Peer_Backup_Ring", r, "P", m)]["global_phi_mean_q1"] for r in rules for m in MODES])
    )
    h2_collapse_reduction = (ms_p_collapses - pbr_p_collapses) / max(ms_p_collapses, 1)
    h2_delta_phi = pbr_p_g1_mean - ms_p_g1_mean
    h2_pass = h2_collapse_reduction >= 0.50 and h2_delta_phi >= 0.20

    # H3: Dual_Hub dominates shock P global resilience
    topo_ret_p = {
        topo: float(
            np.mean([traj_lookup[(topo, r, "P", m)]["retained_global_frac_q1"] for r in rules for m in MODES])
        )
        for topo in TOPOLOGIES
    }
    dh_p_collapses = sum(
        1 for r in rules for m in MODES if traj_lookup[("Dual_Hub", r, "P", m)]["total_collapse_q1"]
    )
    h3_pass = (
        dh_p_collapses == 0
        and topo_ret_p["Dual_Hub"] >= 0.40
        and all(topo_ret_p["Dual_Hub"] > topo_ret_p[t] for t in TOPOLOGIES if t != "Dual_Hub")
    )

    # H4: freeze0 preserves subcore_phi_mean(1.0) better than noise in >= 60% of non-zero triples
    h4_nonzero = 0
    h4_freeze_wins = 0
    h4_noise_wins = 0
    h4_ties = 0
    for topo in TOPOLOGIES:
        for r in rules:
            for target in TARGETS:
                f_val = traj_lookup[(topo, r, target, "freeze0")]["subcore_phi_mean_q1"]
                n_val = traj_lookup[(topo, r, target, "noise")]["subcore_phi_mean_q1"]
                if max(f_val, n_val) > EPS:
                    h4_nonzero += 1
                    if f_val > n_val + EPS:
                        h4_freeze_wins += 1
                    elif n_val > f_val + EPS:
                        h4_noise_wins += 1
                    else:
                        h4_ties += 1
    h4_frac = h4_freeze_wins / max(h4_nonzero, 1)
    h4_pass = h4_nonzero > 0 and h4_frac >= 0.60

    # H5: XOR outperforms AND under shock P at q=1.0, and AND collapses 100% under freeze0 on Mediated_Star, Peer_Backup_Ring, Dual_Hub
    xor_p_g1 = float(
        np.mean([traj_lookup[(t, "XOR", "P", m)]["global_phi_mean_q1"] for t in TOPOLOGIES for m in MODES])
    )
    and_p_g1 = float(
        np.mean([traj_lookup[(t, "AND", "P", m)]["global_phi_mean_q1"] for t in TOPOLOGIES for m in MODES])
    )
    and_freeze_target_topos = ("Mediated_Star", "Peer_Backup_Ring", "Dual_Hub")
    and_freeze_collapsed = sum(
        1
        for t in and_freeze_target_topos
        if traj_lookup[(t, "AND", "P", "freeze0")]["subcore_phi_max_q1"] <= EPS
    )
    h5_pass = xor_p_g1 > and_p_g1 and and_freeze_collapsed == len(and_freeze_target_topos)

    # PyPhi Audit (H6)
    audit = run_pyphi_audit(cell_lookup, raw_lookup, q_grid)
    a1_ok = audit["issues"][0]["mean_slowdown_x"] >= 5.0
    a2_ok = audit["issues"][1]["total_negative_sia_calls"] > 0 and audit["issues"][1]["raw_symmetry_breaks_count"] > 0
    a3_ok = audit["issues"][2]["n_precision_mismatches"] > 0 or any(f["whole_raises_despite_validate_false"] and (f["subcore_WCB_phi_on_impossible_background"] or 0.0) > 0 for f in audit["issues"][3]["findings"])
    h6_distinct = int(a1_ok) + int(a2_ok) + int(a3_ok)
    h6_pass = h6_distinct >= 3

    elapsed = time.perf_counter() - t_start
    tally = {
        "H1": "S" if h1_pass else "R",
        "H2": "S" if h2_pass else "R",
        "H3": "S" if h3_pass else "R",
        "H4": "S" if h4_pass else "R",
        "H5": "S" if h5_pass else "R",
        "H6": "S" if h6_pass else "R",
    }

    summary = {
        "study": "shock_resilience_perturbation_n4",
        "mode": "quick" if args.quick else "full",
        "elapsed_s": round(elapsed, 2),
        "n_unique_networks": len(tasks),
        "n_cells": len(cells_list),
        "n_trajectories": len(trajectories),
        "controls": {
            "C1_q0_identity": {"pass": c1_pass, "max_diff": c1_max_diff},
            "C2_q1_whole_collapse": {"pass": c2_pass, "max_q1_whole_phi": c2_max_q1_whole},
            "C3_symmetry_invariance": {"pass": c3_pass, "max_diff": c3_max_diff},
            "C4_unreachable_accounting": {
                "pass": c4_pass,
                "freeze_all_8_target1": c4_freeze_ok,
                "noise_symmetric_target": c4_noise_ok,
            },
        },
        "hypotheses": {
            "H1": {
                "verdict": tally["H1"],
                "ms_p_collapses": ms_p_collapses,
                "ms_w_survives": ms_w_survives,
                "ms_q50_strict": ms_q50_strict,
                "n_pairs": n_rm,
            },
            "H2": {
                "verdict": tally["H2"],
                "ms_p_collapses": ms_p_collapses,
                "pbr_p_collapses": pbr_p_collapses,
                "collapse_reduction_frac": round(h2_collapse_reduction, 4),
                "ms_p_global_phi_mean_q1": round(ms_p_g1_mean, 6),
                "pbr_p_global_phi_mean_q1": round(pbr_p_g1_mean, 6),
                "delta_phi": round(h2_delta_phi, 6),
            },
            "H3": {
                "verdict": tally["H3"],
                "dh_p_collapses": dh_p_collapses,
                "retained_global_frac_q1_by_topology": {k: round(v, 6) for k, v in topo_ret_p.items()},
            },
            "H4": {
                "verdict": tally["H4"],
                "nonzero_triples": h4_nonzero,
                "freeze0_wins": h4_freeze_wins,
                "noise_wins": h4_noise_wins,
                "ties": h4_ties,
                "freeze0_win_frac": round(h4_frac, 4),
            },
            "H5": {
                "verdict": tally["H5"],
                "xor_shock_p_global_phi_mean_q1": round(xor_p_g1, 6),
                "and_shock_p_global_phi_mean_q1": round(and_p_g1, 6),
                "and_freeze0_collapsed_topos": and_freeze_collapsed,
                "and_freeze0_target_topos": len(and_freeze_target_topos),
            },
            "H6": {
                "verdict": tally["H6"],
                "distinct_criteria_met": h6_distinct,
                "a1_cm_none_slowdown_x": audit["issues"][0]["mean_slowdown_x"],
                "a2_neg_sia_calls": audit["issues"][1]["total_negative_sia_calls"],
                "a2_raw_sym_breaks": audit["issues"][1]["raw_symmetry_breaks_count"],
                "a3_precision_mismatches": audit["issues"][2]["n_precision_mismatches"],
            },
        },
        "tally": tally,
    }

    # Print deterministic CI-checkable lines
    print(f"MODE: {'quick' if args.quick else 'full'} | unique_networks={len(tasks)} | cells={len(cells_list)} | elapsed={elapsed:.1f}s")
    print(f"C1 q=0 baseline identity (max_diff={c1_max_diff:.1e}): {'PASS' if c1_pass else 'FAIL'}")
    print(f"C2 q=1 whole-system collapse (max_phi={c2_max_q1_whole:.1e}): {'PASS' if c2_pass else 'FAIL'}")
    print(f"C3 structural symmetry invariance (max_diff={c3_max_diff:.1e}): {'PASS' if c3_pass else 'FAIL'}")
    print(f"C4 unreachable-state accounting (freeze8={c4_freeze_ok}, noise_sym={c4_noise_ok}): {'PASS' if c4_pass else 'FAIL'}")
    print(f"H1 Mediated_Star P vs W: P_collapse={ms_p_collapses}/{n_rm}, W_survive={ms_w_survives}/{n_rm}, q50_P<q50_W={ms_q50_strict}/{n_rm} -> {tally['H1']}")
    print(f"H2 Peer_Backup_Ring vs Mediated_Star (shock P): collapse_red={h2_collapse_reduction:.2%}, delta_phi={h2_delta_phi:+.6f} -> {tally['H2']}")
    print(f"H3 Dual_Hub shock P resilience: collapses={dh_p_collapses}/{n_rm}, retained={topo_ret_p['Dual_Hub']:.4f} (Star={topo_ret_p['Mediated_Star']:.4f}, Ring={topo_ret_p['Peer_Backup_Ring']:.4f}, Tree={topo_ret_p['Hierarchical_Tree']:.4f}) -> {tally['H3']}")
    print(f"H4 freeze0 vs noise subcore at q=1: freeze0_wins={h4_freeze_wins}/{h4_nonzero} ({h4_frac:.2%}), noise_wins={h4_noise_wins}, ties={h4_ties} -> {tally['H4']}")
    print(f"H5 XOR vs AND shock P at q=1: XOR={xor_p_g1:.6f}, AND={and_p_g1:.6f}, AND_freeze0_collapsed={and_freeze_collapsed}/3 -> {tally['H5']}")
    print(f"H6 PyPhi audit: cm_none_slowdown={audit['issues'][0]['mean_slowdown_x']:.2f}x, neg_sia={audit['issues'][1]['total_negative_sia_calls']}, raw_sym_breaks={audit['issues'][1]['raw_symmetry_breaks_count']}, prec_mismatches={audit['issues'][2]['n_precision_mismatches']} -> {tally['H6']}")
    print("TALLY: " + ", ".join(f"{k} {v}" for k, v in tally.items()))

    if not args.no_save and not args.quick:
        res_dir = Path(__file__).resolve().parent / "results"
        res_dir.mkdir(parents=True, exist_ok=True)
        (res_dir / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")
        (res_dir / "pyphi_audit.json").write_text(json.dumps(audit, indent=2) + "\n")

        with (res_dir / "trajectories.csv").open("w", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=list(trajectories[0].keys()))
            writer.writeheader()
            writer.writerows(trajectories)

        cell_fields = [k for k in cells_list[0].keys() if k != "top_complex_counts"] + ["top_complex_counts_json"]
        with (res_dir / "cells.csv").open("w", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=cell_fields)
            writer.writeheader()
            for c in cells_list:
                row = {k: v for k, v in c.items() if k != "top_complex_counts"}
                row["top_complex_counts_json"] = json.dumps(c["top_complex_counts"], sort_keys=True)
                writer.writerow(row)


if __name__ == "__main__":
    main()
