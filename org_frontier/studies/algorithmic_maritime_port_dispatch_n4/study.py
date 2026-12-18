#!/usr/bin/env python3
"""Automated Container Port & Vessel Dispatch Triad (n=4) — Exact IIT 4.0 study.

Nodes (binary {0, 1}):
  0: V  Vessel / Carrier
  1: C  Crane / Dockworker Crew
  2: T  Terminal Operating System AI (TOS)
  3: D  Drayage / Trucking Dispatcher

Sweeps:
  - Main grid: a in {0, 0.25, 0.5, 0.75, 1.0} x f in {0, 0.25, 0.5, 0.75, 1.0}
               x rule in {AND, XOR, MAJ} at eps = 0.05 (75 cells).
  - Noise sweep: eps in {0.01, 0.05, 0.15, 0.30, 0.50} at 4 regimes
                 {(0,0), (1,0), (0.5,0.5), (1,1)} x 3 rules (48 additional cells).
  - Deterministic anchors: eps = 0.0 at 4 regimes x 3 rules (12 cells).
  - Controls:
      C1: C decoupled (independent fair coin, marginalized out of V, T, D)
      C2: Node relabeling invariance under perm (3, 2, 1, 0) on positive states
      C3: eps = 0.50 noise collapse (Phi = 0 everywhere)
  - Active PyPhi 4.0 upstream audit -> results/pyphi_audit.json
"""

from __future__ import annotations

import argparse
import concurrent.futures
import csv
import hashlib
import inspect
import itertools
import json
import os
import pathlib
import pickle
import time
import warnings
from typing import Any

os.environ.setdefault("PYPHI_WELCOME_OFF", "yes")

import numpy as np
import pyphi
from pyphi import convert, jsonify, new_big_phi
from pyphi.exceptions import StateUnreachableError
from pyphi.tpm import ExplicitTPM

pyphi.config.PROGRESS_BARS = False
pyphi.config.PARALLEL = False

NODE_LABELS = ("V", "C", "T", "D")
RULES = ("AND", "XOR", "MAJ")
GRID_VALS = (0.0, 0.25, 0.50, 0.75, 1.0)
NOISE_VALS = (0.01, 0.05, 0.15, 0.30, 0.50)
CORNER_REGIMES = ((0.0, 0.0), (1.0, 0.0), (0.50, 0.50), (1.0, 1.0))
MULTI_SUBSETS = tuple(
    sub for r in (2, 3, 4) for sub in itertools.combinations(range(4), r)
)
ALL_STATES = tuple(
    tuple((s >> i) & 1 for i in range(4)) for s in range(16)
)  # little-endian PyPhi state order
TIE_TOL = 1e-9
POS_TOL = 1e-9


def pyphi_tree_sha256() -> tuple[int, str]:
    p = pathlib.Path(pyphi.__file__).parent
    files = sorted(p.rglob("*.py"))
    h = hashlib.sha256()
    for f in files:
        h.update(str(f.relative_to(p)).encode())
        h.update(f.read_bytes())
    return len(files), h.hexdigest()


def apply_rule(rule: str, inputs: tuple[int, ...]) -> float:
    s = sum(inputs)
    k = len(inputs)
    if rule == "AND":
        return 1.0 if s == k else 0.0
    if rule == "XOR":
        return float(s % 2)
    if rule == "MAJ":
        if 2 * s > k:
            return 1.0
        if 2 * s < k:
            return 0.0
        return 0.5
    raise ValueError(f"Unknown rule: {rule}")


def build_tpm_and_cm(
    a: float,
    f: float,
    rule: str,
    eps: float,
    decouple_c: bool = False,
) -> tuple[np.ndarray, np.ndarray]:
    """Build exact 2D state-by-node TPM (16, 4) in PyPhi little-endian order and exact CM."""
    tpm = np.zeros((16, 4), dtype=np.float64)
    for idx, (v, c, t, d) in enumerate(ALL_STATES):
        if decouple_c:
            # Marginalize C uniformly over {0, 1}; C itself is an independent fair coin
            pv = 0.5 * sum(
                (1.0 - a) * c_val + a * apply_rule(rule, (t, d)) for c_val in (0, 1)
            )
            pc = 0.5
            pt = 0.5 * sum(
                (1.0 - a) * apply_rule(rule, (v, c_val, d))
                + a * apply_rule(rule, (v, d))
                for c_val in (0, 1)
            )
            pd = 0.5 * sum(
                (1.0 - f)
                * (
                    (1.0 - a) * apply_rule(rule, (v, c_val))
                    + a * apply_rule(rule, (v, t))
                )
                + f * c_val
                for c_val in (0, 1)
            )
        else:
            pv = (1.0 - a) * c + a * apply_rule(rule, (t, d))
            pc = (1.0 - f) * ((1.0 - a) * v + a * t) + f * d
            pt = (1.0 - a) * apply_rule(rule, (v, c, d)) + a * apply_rule(rule, (v, d))
            pd = (1.0 - f) * (
                (1.0 - a) * apply_rule(rule, (v, c)) + a * apply_rule(rule, (v, t))
            ) + f * c

        for j, p_det in enumerate((pv, pc, pt, pd)):
            tpm[idx, j] = (1.0 - eps) * p_det + eps * (1.0 - p_det)

    # Exact connectivity matrix: cm[i, j] = 1 iff node j depends on node i
    cm = np.zeros((4, 4), dtype=int)
    for i in range(4):
        bit = 1 << i
        for s in range(16):
            if (s & bit) == 0:
                diff = np.abs(tpm[s, :] - tpm[s | bit, :])
                for j in range(4):
                    if diff[j] > 1e-12:
                        cm[i, j] = 1
    return tpm, cm


def permute_network(
    tpm: np.ndarray, cm: np.ndarray, perm: tuple[int, ...]
) -> tuple[np.ndarray, np.ndarray]:
    """Relabel nodes so new node k corresponds to old node perm[k]."""
    n = len(perm)
    new_tpm = np.zeros_like(tpm)
    for new_idx in range(1 << n):
        new_state = [(new_idx >> k) & 1 for k in range(n)]
        old_state = [0] * n
        for k, old_node in enumerate(perm):
            old_state[old_node] = new_state[k]
        old_idx = sum(old_state[i] << i for i in range(n))
        for k, old_node in enumerate(perm):
            new_tpm[new_idx, k] = tpm[old_idx, old_node]
    new_cm = np.zeros_like(cm)
    for k1, o1 in enumerate(perm):
        for k2, o2 in enumerate(perm):
            new_cm[k1, k2] = cm[o1, o2]
    return new_tpm, new_cm


def subset_label(sub: tuple[int, ...]) -> str:
    return "{" + ",".join(NODE_LABELS[i] for i in sub) + "}"


def evaluate_cell(task: dict[str, Any]) -> dict[str, Any]:
    """Evaluate all 16 states x 11 multi-node subsets for one (a, f, rule, eps) cell."""
    os.environ.setdefault("PYPHI_WELCOME_OFF", "yes")
    pyphi.config.PROGRESS_BARS = False
    pyphi.config.PARALLEL = False

    a = task["a"]
    f = task["f"]
    rule = task["rule"]
    eps = task["eps"]
    decouple_c = task.get("decouple_c", False)
    perm = task.get("perm", None)

    tpm, cm = build_tpm_and_cm(a, f, rule, eps, decouple_c=decouple_c)
    if perm is not None:
        tpm, cm = permute_network(tpm, cm, tuple(perm))
        labels = tuple(NODE_LABELS[i] for i in perm)
    else:
        labels = NODE_LABELS

    net = pyphi.Network(tpm, cm=cm, node_labels=labels)

    phi4_raw = []
    phi4_clamped = []
    n_neg_phi_all = 0
    min_phi_all = 0.0
    n_unreachable = 0
    n_sia_calls = 0

    n_pos_states = 0
    node_inc_any = [0, 0, 0, 0]
    vtd_wins = 0
    cd_wins = 0
    full4_unique_wins = 0
    full4_any_wins = 0
    winner_counts: dict[str, int] = {}
    state_details: dict[str, dict[str, float]] = {}

    for s_idx, state in enumerate(ALL_STATES):
        sub_phis: dict[tuple[int, ...], float] = {}
        for sub in MULTI_SUBSETS:
            n_sia_calls += 1
            try:
                subsystem = pyphi.Subsystem(net, state, nodes=sub)
                sia_res = new_big_phi.sia(subsystem)
                val = float(sia_res.phi)
            except StateUnreachableError:
                n_unreachable += 1
                val = 0.0
            sub_phis[sub] = val
            if val < -1e-12:
                n_neg_phi_all += 1
                if val < min_phi_all:
                    min_phi_all = val

        p4 = sub_phis[(0, 1, 2, 3)]
        phi4_raw.append(p4)
        phi4_clamped.append(max(0.0, p4))

        max_phi = max(sub_phis.values())
        if max_phi > POS_TOL:
            n_pos_states += 1
            winners = [sub for sub, v in sub_phis.items() if v >= max_phi - TIE_TOL]
            for node_i in range(4):
                if any(node_i in w for w in winners):
                    node_inc_any[node_i] += 1
            if (0, 2, 3) in winners:
                vtd_wins += 1
            if (1, 3) in winners:
                cd_wins += 1
            if (0, 1, 2, 3) in winners:
                full4_any_wins += 1
                if len(winners) == 1:
                    full4_unique_wins += 1
            key = " | ".join(subset_label(w) for w in winners)
            winner_counts[key] = winner_counts.get(key, 0) + 1

        if task.get("keep_state_details", False):
            state_details[str(state)] = {
                str(sub): val for sub, val in sub_phis.items()
            }

    denom = n_pos_states if n_pos_states > 0 else 1
    return {
        "regime": task.get("regime", "main"),
        "a": a,
        "f": f,
        "rule": rule,
        "eps": eps,
        "decouple_c": decouple_c,
        "perm": perm,
        "cm_edges": int(cm.sum()),
        "n_sia_calls": n_sia_calls,
        "n_unreachable": n_unreachable,
        "n_pos_states": n_pos_states,
        "mean_phi4_clamped": float(np.mean(phi4_clamped)),
        "mean_phi4_raw": float(np.mean(phi4_raw)),
        "max_phi4": float(np.max(phi4_clamped)),
        "n_neg_phi4": int(sum(1 for x in phi4_raw if x < -1e-12)),
        "n_neg_phi_all": n_neg_phi_all,
        "min_phi_all": float(min_phi_all),
        "inc_V": node_inc_any[0] / denom if n_pos_states > 0 else 0.0,
        "inc_C": node_inc_any[1] / denom if n_pos_states > 0 else 0.0,
        "inc_T": node_inc_any[2] / denom if n_pos_states > 0 else 0.0,
        "inc_D": node_inc_any[3] / denom if n_pos_states > 0 else 0.0,
        "vtd_win_frac": vtd_wins / denom if n_pos_states > 0 else 0.0,
        "cd_win_frac": cd_wins / denom if n_pos_states > 0 else 0.0,
        "full4_unique_win_frac": full4_unique_wins / denom if n_pos_states > 0 else 0.0,
        "full4_any_win_frac": full4_any_wins / denom if n_pos_states > 0 else 0.0,
        "winner_counts": winner_counts,
        "state_details": state_details if task.get("keep_state_details", False) else {},
    }


def check_c2_relabeling(
    orig_rows: list[dict[str, Any]],
    perm_rows: list[dict[str, Any]],
    perm: tuple[int, ...] = (3, 2, 1, 0),
) -> dict[str, Any]:
    """Verify exact Phi invariance on positive states under node relabeling."""
    inv_perm = [0] * 4
    for new_i, old_i in enumerate(perm):
        inv_perm[old_i] = new_i

    orig_map = {(r["a"], r["f"], r["rule"]): r for r in orig_rows}
    perm_map = {(r["a"], r["f"], r["rule"]): r for r in perm_rows}

    total_pos_pairs = 0
    max_abs_diff_pos = 0.0
    max_abs_diff_neg = 0.0
    n_neg_asym = 0
    n_pos_fail = 0
    winner_set_mismatches = 0

    for key, orig in orig_map.items():
        pr = perm_map[key]
        for state in ALL_STATES:
            new_state = tuple(state[perm[k]] for k in range(4))
            o_subs = orig["state_details"][str(state)]
            p_subs = pr["state_details"][str(new_state)]

            o_pos_max = max(o_subs.values())
            p_pos_max = max(p_subs.values())
            if o_pos_max > POS_TOL or p_pos_max > POS_TOL:
                o_win = {
                    sub
                    for sub, v in o_subs.items()
                    if v >= o_pos_max - TIE_TOL
                }
                p_win_mapped = {
                    str(tuple(sorted(perm[k] for k in eval(sub))))
                    for sub, v in p_subs.items()
                    if v >= p_pos_max - TIE_TOL
                }
                if o_win != p_win_mapped:
                    winner_set_mismatches += 1

            for sub in MULTI_SUBSETS:
                new_sub = tuple(sorted(inv_perm[i] for i in sub))
                ov = o_subs[str(sub)]
                pv = p_subs[str(new_sub)]
                diff = abs(ov - pv)
                if ov > POS_TOL or pv > POS_TOL:
                    total_pos_pairs += 1
                    if diff > max_abs_diff_pos:
                        max_abs_diff_pos = diff
                    if diff > 1e-9:
                        n_pos_fail += 1
                elif ov < -1e-12 or pv < -1e-12:
                    if diff > 1e-9:
                        n_neg_asym += 1
                        if diff > max_abs_diff_neg:
                            max_abs_diff_neg = diff

    return {
        "perm": list(perm),
        "n_cells": len(orig_map),
        "total_pos_pairs": total_pos_pairs,
        "max_abs_diff_pos": float(max_abs_diff_pos),
        "n_pos_fail": n_pos_fail,
        "winner_set_mismatches": winner_set_mismatches,
        "n_neg_asym_pairs": n_neg_asym,
        "max_abs_diff_neg": float(max_abs_diff_neg),
        "passed": (n_pos_fail == 0 and winner_set_mismatches == 0),
    }


def run_pyphi_audit(
    main_rows: list[dict[str, Any]],
    c2_result: dict[str, Any],
    sha_before: tuple[int, str],
    quick: bool = False,
) -> dict[str, Any]:
    """Actively audit PyPhi 4.0 b78d0e342 on port-dispatch networks and log reproduced issues."""
    issues: list[dict[str, Any]] = []

    # 1. maximal_complex() searches singletons and returns 1-node complexes over multi-node ones
    singleton_wins = 0
    singleton_tested = 0
    singleton_example = None
    probe_cells = [(1.0, 0.0, "MAJ"), (0.5, 0.5, "MAJ"), (1.0, 1.0, "AND")]
    for a, f, rule in probe_cells:
        tpm, cm = build_tpm_and_cm(a, f, rule, 0.05)
        net = pyphi.Network(tpm, cm=cm, node_labels=NODE_LABELS)
        states_to_check = ALL_STATES[:4] if quick else ALL_STATES
        for st in states_to_check:
            mc = new_big_phi.maximal_complex(net, st)
            if mc.phi > POS_TOL:
                singleton_tested += 1
                if len(mc.node_indices) == 1:
                    singleton_wins += 1
                    if singleton_example is None:
                        singleton_example = {
                            "cell": {"a": a, "f": f, "rule": rule, "eps": 0.05},
                            "state": list(st),
                            "winner_nodes": [NODE_LABELS[i] for i in mc.node_indices],
                            "phi": float(mc.phi),
                        }
    issues.append({
        "id": "PYPHI-PORT-01",
        "severity": "medium",
        "reproduced": singleton_wins > 0,
        "title": "new_big_phi.maximal_complex() searches singleton subsets and returns 1-node complexes",
        "file_line": "pyphi/new_big_phi/__init__.py:565-582",
        "observed": {
            "singleton_wins": singleton_wins,
            "positive_states_tested": singleton_tested,
            "example": singleton_example,
        },
        "reproducer": "new_big_phi.maximal_complex(pyphi.Network(tpm, cm=cm), state) returns len(mc.node_indices)==1 on positive states because all_complexes() iterates powerset(nonempty=True) including singletons.",
    })

    # 2. maximal_complex() tie-breaking flips under node relabeling
    perm = (3, 2, 1, 0)
    relabel_flips = 0
    relabel_ties_checked = 0
    relabel_example = None
    for a, f, rule in ((1.0, 0.0, "AND"), (1.0, 0.0, "XOR"), (1.0, 0.0, "MAJ")):
        tpm, cm = build_tpm_and_cm(a, f, rule, 0.05)
        ptpm, pcm = permute_network(tpm, cm, perm)
        net1 = pyphi.Network(tpm, cm=cm, node_labels=NODE_LABELS)
        net2 = pyphi.Network(ptpm, cm=pcm, node_labels=tuple(NODE_LABELS[i] for i in perm))
        states_to_check = ((1, 0, 0, 1), (1, 1, 0, 1)) if quick else ALL_STATES
        for st in states_to_check:
            pst = tuple(st[perm[k]] for k in range(4))
            mc1 = new_big_phi.maximal_complex(net1, st)
            mc2 = new_big_phi.maximal_complex(net2, pst)
            if mc1.phi > POS_TOL:
                relabel_ties_checked += 1
                mapped_mc2 = tuple(sorted(perm[k] for k in mc2.node_indices))
                if tuple(sorted(mc1.node_indices)) != mapped_mc2:
                    relabel_flips += 1
                    if relabel_example is None:
                        relabel_example = {
                            "cell": {"a": a, "f": f, "rule": rule, "eps": 0.05},
                            "state": list(st),
                            "orig_nodes": [NODE_LABELS[i] for i in mc1.node_indices],
                            "relabeled_mapped_nodes": [NODE_LABELS[i] for i in mapped_mc2],
                            "phi_orig": float(mc1.phi),
                            "phi_relabeled": float(mc2.phi),
                        }
    issues.append({
        "id": "PYPHI-PORT-02",
        "severity": "high",
        "reproduced": relabel_flips > 0,
        "title": "maximal_complex() tie-breaking is node-order dependent and flips winners under relabeling",
        "file_line": "pyphi/new_big_phi/__init__.py:578-582",
        "observed": {
            "flips": relabel_flips,
            "positive_states_tested": relabel_ties_checked,
            "example": relabel_example,
        },
        "reproducer": "Compare maximal_complex(net, state) vs maximal_complex(permuted_net, permuted_state) with perm=(3,2,1,0) at (a=1, f=0, eps=0.05).",
    })

    # 3. Negative sia.phi returned by new_big_phi.sia() and asymmetry under relabeling
    total_neg_main = sum(r["n_neg_phi_all"] for r in main_rows)
    min_phi_main = min((r["min_phi_all"] for r in main_rows), default=0.0)
    issues.append({
        "id": "PYPHI-PORT-03",
        "severity": "high",
        "reproduced": total_neg_main > 0,
        "title": "new_big_phi.sia() returns negative phi values (and negative phi is asymmetric under node relabeling)",
        "file_line": "pyphi/new_big_phi/__init__.py:297-413",
        "observed": {
            "n_negative_sia_calls_main": total_neg_main,
            "min_phi_main": float(min_phi_main),
            "c2_negative_asymmetric_pairs": c2_result["n_neg_asym_pairs"],
            "c2_max_neg_asymmetry": c2_result["max_abs_diff_neg"],
        },
        "reproducer": "Call pyphi.new_big_phi.sia(Subsystem(net, state, nodes)) across the port-dispatch grid; sia.phi < 0 occurs and differs across relabeled copies when early-stopping hits different negative cuts.",
    })

    # 4. sbn2sbs -> sbs2sbn round-trip floating-point drift causes infer_cm() to inject false edges
    n_mutated_nets = 0
    total_false_edges = 0
    max_rt_drift = 0.0
    check_grid = (
        [(a, f, rule) for a in (0.0, 0.5, 1.0) for f in (0.0, 0.5, 1.0) for rule in RULES]
        if quick
        else [(a, f, rule) for a in GRID_VALS for f in GRID_VALS for rule in RULES]
    )
    for a, f, rule in check_grid:
        tpm, cm = build_tpm_and_cm(a, f, rule, 0.05)
        sbs = convert.state_by_node2state_by_state(tpm)
        rt = convert.to_2dimensional(convert.state_by_state2state_by_node(sbs))
        drift = float(np.max(np.abs(tpm - rt)))
        if drift > max_rt_drift:
            max_rt_drift = drift
        cm_orig = ExplicitTPM(tpm).infer_cm()
        cm_rt = ExplicitTPM(rt).infer_cm()
        false_edges = int(np.sum((cm_rt == 1) & (cm_orig == 0)))
        if false_edges > 0:
            n_mutated_nets += 1
            total_false_edges += false_edges
    issues.append({
        "id": "PYPHI-PORT-04",
        "severity": "high",
        "reproduced": total_false_edges > 0,
        "title": "sbn2sbs -> sbs2sbn round-trip adds ~1e-16 drift that causes ExplicitTPM.infer_cm() to inject false edges",
        "file_line": "pyphi/tpm.py:478-488; pyphi/convert.py:218-391",
        "observed": {
            "networks_tested": len(check_grid),
            "networks_mutated": n_mutated_nets,
            "total_false_edges": total_false_edges,
            "max_roundtrip_drift": max_rt_drift,
        },
        "reproducer": "rt = convert.state_by_state2state_by_node(convert.state_by_node2state_by_state(tpm)); compare ExplicitTPM(tpm).infer_cm() vs ExplicitTPM(rt).infer_cm().",
    })

    # 5. Ghost-edge slowdown (cm = all-ones vs exact cm) on sparse corner (a=1, f=0, XOR)
    tpm_g, cm_g = build_tpm_and_cm(1.0, 0.0, "XOR", 0.05)
    net_exact = pyphi.Network(tpm_g, cm=cm_g, node_labels=NODE_LABELS)
    net_dense = pyphi.Network(tpm_g, cm=np.ones((4, 4), dtype=int), node_labels=NODE_LABELS)
    net_none = pyphi.Network(tpm_g, cm=None, node_labels=NODE_LABELS)
    test_states = ALL_STATES[:4] if quick else ALL_STATES[:8]
    t0 = time.perf_counter()
    for st in test_states:
        new_big_phi.sia(pyphi.Subsystem(net_exact, st, nodes=(0, 1, 2, 3)))
    t_exact = time.perf_counter() - t0
    t0 = time.perf_counter()
    for st in test_states:
        new_big_phi.sia(pyphi.Subsystem(net_dense, st, nodes=(0, 1, 2, 3)))
    t_dense = time.perf_counter() - t0
    t0 = time.perf_counter()
    for st in test_states:
        new_big_phi.sia(pyphi.Subsystem(net_none, st, nodes=(0, 1, 2, 3)))
    t_none = time.perf_counter() - t0
    ghost_slowdown = t_dense / max(t_exact, 1e-9)
    none_slowdown = t_none / max(t_exact, 1e-9)
    issues.append({
        "id": "PYPHI-PORT-05",
        "severity": "medium",
        "reproduced": ghost_slowdown > 2.0 or none_slowdown > 2.0,
        "title": "Ghost edges (cm=all-ones or cm=None default) cause severe sia() slowdown on sparse 4-node port networks",
        "file_line": "pyphi/network.py:58-75; pyphi/new_big_phi/__init__.py:297-413",
        "observed": {
            "cell": {"a": 1.0, "f": 0.0, "rule": "XOR", "eps": 0.05},
            "states_benchmarked": len(test_states),
            "exact_cm_edges": int(cm_g.sum()),
            "time_exact_s": round(t_exact, 4),
            "time_dense_cm_s": round(t_dense, 4),
            "time_cm_none_s": round(t_none, 4),
            "dense_slowdown_x": round(ghost_slowdown, 2),
            "cm_none_slowdown_x": round(none_slowdown, 2),
        },
        "reproducer": "Benchmark new_big_phi.sia on Subsystem((0,1,2,3)) at (a=1, f=0, XOR, eps=0.05) with exact cm (7 edges) vs cm=np.ones((4,4)) and cm=None.",
    })

    # 6. PRECISION=6 (default) vs PRECISION=13 drift / sign flips
    prec_drifts = []
    prec_sign_flips = 0
    old_prec = pyphi.config.PRECISION
    try:
        for a, f, rule in ((0.25, 0.25, "AND"), (0.5, 0.5, "MAJ"), (0.75, 0.25, "XOR")):
            tpm_p, cm_p = build_tpm_and_cm(a, f, rule, 0.05)
            net_p = pyphi.Network(tpm_p, cm=cm_p, node_labels=NODE_LABELS)
            for st in (ALL_STATES[:4] if quick else ALL_STATES[:8]):
                pyphi.config.PRECISION = 6
                v6 = float(new_big_phi.sia(pyphi.Subsystem(net_p, st, nodes=(0, 1, 2, 3))).phi)
                pyphi.config.PRECISION = 13
                v13 = float(new_big_phi.sia(pyphi.Subsystem(net_p, st, nodes=(0, 1, 2, 3))).phi)
                d = abs(v6 - v13)
                prec_drifts.append(d)
                if (v6 > 0) != (v13 > 0):
                    prec_sign_flips += 1
    finally:
        pyphi.config.PRECISION = old_prec
    max_prec_drift = max(prec_drifts) if prec_drifts else 0.0
    issues.append({
        "id": "PYPHI-PORT-06",
        "severity": "medium",
        "reproduced": max_prec_drift > 1e-6 or prec_sign_flips > 0,
        "title": "Default PRECISION=6 vs PRECISION=13 causes numerical drift or sign flips in sia.phi",
        "file_line": "pyphi/conf.py; pyphi/new_big_phi/__init__.py:297-413",
        "observed": {
            "states_tested": len(prec_drifts),
            "max_abs_diff": float(max_prec_drift),
            "sign_flips": prec_sign_flips,
        },
        "reproducer": "Compare new_big_phi.sia(Subsystem(net, st, (0,1,2,3))).phi under config.PRECISION=6 vs config.PRECISION=13 on hybrid port cells.",
    })

    # 7. ExplicitTPM.conditionally_independent() crashes with ValueError on 2D state-by-node TPMs
    ci_exc = None
    try:
        tpm_ci, _ = build_tpm_and_cm(0.5, 0.5, "AND", 0.05)
        ExplicitTPM(tpm_ci).conditionally_independent()
    except Exception as exc:
        ci_exc = f"{type(exc).__name__}: {exc}"
    issues.append({
        "id": "PYPHI-PORT-07",
        "severity": "medium",
        "reproduced": ci_exc is not None,
        "title": "ExplicitTPM.conditionally_independent() raises ValueError on valid 2D state-by-node TPMs",
        "file_line": "pyphi/tpm.py:329-347",
        "observed": {"exception": ci_exc},
        "reproducer": "ExplicitTPM(tpm_2d_16x4).conditionally_independent() raises ValueError because it passes a 2D array to a function expecting multidimensional state-by-node shape.",
    })

    # 8. pyphi.jsonify.dumps() / loads() drops tie metadata on SystemIrreducibilityAnalysis
    json_exc = None
    pickle_exc = None
    json_warnings: list[str] = []
    try:
        tpm_j, cm_j = build_tpm_and_cm(0.5, 0.5, "XOR", 0.05)
        net_j = pyphi.Network(tpm_j, cm=cm_j, node_labels=NODE_LABELS)
        sia_j = new_big_phi.sia(pyphi.Subsystem(net_j, (0, 0, 0, 0), nodes=(0, 1, 2, 3)))
        with warnings.catch_warnings(record=True) as caught:
            warnings.simplefilter("always")
            try:
                blob = jsonify.dumps(sia_j)
                jsonify.loads(blob)
            except Exception as exc:
                json_exc = f"{type(exc).__name__}: {exc}"
            json_warnings = [str(w.message) for w in caught]
        try:
            pickle.loads(pickle.dumps(sia_j))
        except Exception as exc:
            pickle_exc = f"{type(exc).__name__}: {exc}"
    except Exception as exc:
        json_exc = f"setup_error: {type(exc).__name__}: {exc}"
    lossy_ties = any("ties" in msg.lower() and "lost" in msg.lower() for msg in json_warnings)
    issues.append({
        "id": "PYPHI-PORT-08",
        "severity": "medium",
        "reproduced": (json_exc is not None or pickle_exc is not None or lossy_ties),
        "title": "pyphi.jsonify.dumps()/loads() on SystemIrreducibilityAnalysis is lossy and drops tie metadata",
        "file_line": "pyphi/jsonify.py:131,186-188,267",
        "observed": {
            "jsonify_error": json_exc,
            "pickle_roundtrip_error": pickle_exc,
            "lossy_tie_warnings_count": len(json_warnings),
            "sample_warnings": json_warnings[:3],
        },
        "reproducer": "sia_res = new_big_phi.sia(Subsystem(net, (0,0,0,0), (0,1,2,3))); pyphi.jsonify.loads(pyphi.jsonify.dumps(sia_res)) emits PyPhiWarning that tie information is lost.",
    })

    sha_after = pyphi_tree_sha256()
    reproduced_count = sum(1 for item in issues if item["reproduced"])
    return {
        "pyphi_pinned_commit": "b78d0e342",
        "graphillion_stub_disclosed": True,
        "pyphi_files_count_before": sha_before[0],
        "pyphi_tree_sha256_before": sha_before[1],
        "pyphi_files_count_after": sha_after[0],
        "pyphi_tree_sha256_after": sha_after[1],
        "pyphi_unmodified": (sha_before == sha_after),
        "issues_tested": len(issues),
        "issues_reproduced": reproduced_count,
        "issues": issues,
    }


def evaluate_hypotheses(
    main_rows: list[dict[str, Any]],
    noise_rows: list[dict[str, Any]],
    audit: dict[str, Any],
) -> dict[str, dict[str, Any]]:
    by_key = {(r["a"], r["f"], r["rule"]): r for r in main_rows}

    # H1: at (a=1, f=0, eps=0.05), inc_C == 0% in all 3 rules AND vtd_win_frac >= 0.75 in all 3 rules
    h1_details = {}
    h1_ok = True
    for rule in RULES:
        r = by_key[(1.0, 0.0, rule)]
        ok_r = (r["inc_C"] == 0.0) and (r["n_pos_states"] > 0) and (r["vtd_win_frac"] >= 0.75)
        h1_details[rule] = {
            "inc_C": r["inc_C"],
            "vtd_win_frac": r["vtd_win_frac"],
            "n_pos_states": r["n_pos_states"],
            "pass": ok_r,
        }
        h1_ok = h1_ok and ok_r

    # H2: at (a=1, f=1, eps=0.05), inc_C == 1.0 in all 3 rules AND full4_unique_win_frac < 0.25 in all 3 rules
    h2_details = {}
    h2_ok = True
    for rule in RULES:
        r = by_key[(1.0, 1.0, rule)]
        ok_r = (r["inc_C"] >= 1.0 - 1e-12) and (r["n_pos_states"] > 0) and (r["full4_unique_win_frac"] < 0.25)
        h2_details[rule] = {
            "inc_C": r["inc_C"],
            "cd_win_frac": r["cd_win_frac"],
            "full4_unique_win_frac": r["full4_unique_win_frac"],
            "n_pos_states": r["n_pos_states"],
            "pass": ok_r,
        }
        h2_ok = h2_ok and ok_r

    # H3: max mean_phi4_clamped occurs at interior (0<a<1 and 0<f<1) for >= 2 of 3 rules
    h3_details = {}
    h3_interior_count = 0
    for rule in RULES:
        rows_r = [r for r in main_rows if r["rule"] == rule]
        best = max(rows_r, key=lambda x: x["mean_phi4_clamped"])
        is_interior = (0.0 < best["a"] < 1.0) and (0.0 < best["f"] < 1.0) and (best["mean_phi4_clamped"] > 1e-9)
        if is_interior:
            h3_interior_count += 1
        h3_details[rule] = {
            "best_a": best["a"],
            "best_f": best["f"],
            "max_mean_phi4_clamped": best["mean_phi4_clamped"],
            "is_interior": is_interior,
        }
    h3_ok = h3_interior_count >= 2

    # H4: mean clamped Phi_4 across 25 cells strictly follows XOR > AND > MAJ
    rule_means = {
        rule: float(np.mean([r["mean_phi4_clamped"] for r in main_rows if r["rule"] == rule]))
        for rule in RULES
    }
    h4_ok = rule_means["XOR"] > rule_means["AND"] > rule_means["MAJ"]

    # H5: monotonic non-increasing in eps across 12 (corner, rule) trajectories & 0 at eps=0.50
    noise_map = {(r["a"], r["f"], r["rule"], r["eps"]): r for r in noise_rows}
    # Include eps=0.05 from main_rows as well
    for r in main_rows:
        if (r["a"], r["f"]) in CORNER_REGIMES:
            noise_map[(r["a"], r["f"], r["rule"], r["eps"])] = r
    h5_trajectories = {}
    h5_ok = True
    for a, f in CORNER_REGIMES:
        for rule in RULES:
            vals = [noise_map[(a, f, rule, eps)]["mean_phi4_clamped"] for eps in NOISE_VALS]
            mono = all(vals[i] >= vals[i + 1] - 1e-9 for i in range(len(vals) - 1))
            zero_end = abs(vals[-1]) < 1e-12
            ok_t = mono and zero_end
            h5_trajectories[f"({a},{f})-{rule}"] = {
                "values": vals,
                "monotonic": mono,
                "zero_at_0.5": zero_end,
                "pass": ok_t,
            }
            h5_ok = h5_ok and ok_t

    # H6: >= 5 reproduced PyPhi 4.0 upstream issues AND site-packages/pyphi unmodified
    h6_ok = (audit["issues_reproduced"] >= 5) and audit["pyphi_unmodified"]

    return {
        "H1": {"verdict": "SUPPORTED" if h1_ok else "REFUTED", "details": h1_details},
        "H2": {"verdict": "SUPPORTED" if h2_ok else "REFUTED", "details": h2_details},
        "H3": {"verdict": "SUPPORTED" if h3_ok else "REFUTED", "interior_rules": h3_interior_count, "details": h3_details},
        "H4": {"verdict": "SUPPORTED" if h4_ok else "REFUTED", "rule_means": rule_means},
        "H5": {"verdict": "SUPPORTED" if h5_ok else "REFUTED", "trajectories": h5_trajectories},
        "H6": {
            "verdict": "SUPPORTED" if h6_ok else "REFUTED",
            "issues_reproduced": audit["issues_reproduced"],
            "issues_tested": audit["issues_tested"],
            "pyphi_unmodified": audit["pyphi_unmodified"],
        },
    }


def run_quick(jobs: int) -> None:
    t_start = time.perf_counter()
    sha_before = pyphi_tree_sha256()

    tasks = []
    # 4 corners x 3 rules at eps=0.05 (keep state details for C2 on (1,0) and (1,1))
    for a, f in CORNER_REGIMES:
        for rule in RULES:
            tasks.append({
                "regime": "quick_corner",
                "a": a, "f": f, "rule": rule, "eps": 0.05,
                "keep_state_details": (a == 1.0),
            })
    # C1 decoupled at (1.0, 1.0) x 3 rules
    for rule in RULES:
        tasks.append({"regime": "c1", "a": 1.0, "f": 1.0, "rule": rule, "eps": 0.05, "decouple_c": True})
    # C2 relabeled at (1.0, 0.0) and (1.0, 1.0) x 3 rules
    for a, f in ((1.0, 0.0), (1.0, 1.0)):
        for rule in RULES:
            tasks.append({
                "regime": "c2", "a": a, "f": f, "rule": rule, "eps": 0.05,
                "perm": (3, 2, 1, 0), "keep_state_details": True,
            })
    # C3 noise collapse at (0.5, 0.5) x 3 rules, eps=0.50
    for rule in RULES:
        tasks.append({"regime": "c3", "a": 0.5, "f": 0.5, "rule": rule, "eps": 0.50})

    with concurrent.futures.ProcessPoolExecutor(max_workers=jobs) as ex:
        rows = list(ex.map(evaluate_cell, tasks))

    corners = [r for r in rows if r["regime"] == "quick_corner"]
    c1_rows = [r for r in rows if r["regime"] == "c1"]
    c2_orig = [r for r in corners if r["a"] == 1.0]
    c2_perm = [r for r in rows if r["regime"] == "c2"]
    c3_rows = [r for r in rows if r["regime"] == "c3"]

    c1_pass = all(r["inc_C"] == 0.0 and r["mean_phi4_clamped"] == 0.0 for r in c1_rows)
    c2_res = check_c2_relabeling(c2_orig, c2_perm)
    c3_pass = all(r["mean_phi4_clamped"] == 0.0 and r["n_pos_states"] == 0 for r in c3_rows)

    audit = run_pyphi_audit(corners, c2_res, sha_before, quick=True)
    elapsed = time.perf_counter() - t_start

    by_k = {(r["a"], r["f"], r["rule"]): r for r in corners}
    print(f"C1_DECOUPLED: {'PASS' if c1_pass else 'FAIL'} (cells={len(c1_rows)})")
    print(
        f"C2_RELABELING: {'PASS' if c2_res['passed'] else 'FAIL'} "
        f"(pos_pairs={c2_res['total_pos_pairs']}, max_diff={c2_res['max_abs_diff_pos']:.2e}, "
        f"neg_asym={c2_res['n_neg_asym_pairs']})"
    )
    print(f"C3_NOISE_COLLAPSE: {'PASS' if c3_pass else 'FAIL'} (cells={len(c3_rows)})")
    for rule in RULES:
        r10 = by_k[(1.0, 0.0, rule)]
        r11 = by_k[(1.0, 1.0, rule)]
        r55 = by_k[(0.5, 0.5, rule)]
        print(
            f"RULE={rule} "
            f"(1,0): inc_C={r10['inc_C']:.3f} vtd={r10['vtd_win_frac']:.3f} phi4={r10['mean_phi4_clamped']:.6f} | "
            f"(1,1): inc_C={r11['inc_C']:.3f} cd={r11['cd_win_frac']:.3f} full4_uniq={r11['full4_unique_win_frac']:.3f} | "
            f"(0.5,0.5): phi4={r55['mean_phi4_clamped']:.6f}"
        )
    print(
        f"PYPHI_AUDIT: reproduced={audit['issues_reproduced']}/{audit['issues_tested']} "
        f"unmodified={audit['pyphi_unmodified']} sha256={audit['pyphi_tree_sha256_after'][:16]}"
    )
    print(f"ELAPSED_S: {elapsed:.2f}")
    assert c1_pass and c2_res["passed"] and c3_pass and audit["pyphi_unmodified"]
    print("QUICK OK")


def run_full(jobs: int) -> None:
    t_start = time.perf_counter()
    sha_before = pyphi_tree_sha256()

    tasks: list[dict[str, Any]] = []
    c2_regimes = {(1.0, 0.0), (0.50, 0.50), (1.0, 1.0)}

    # 1. Main grid: 75 cells
    for rule in RULES:
        for a in GRID_VALS:
            for f in GRID_VALS:
                tasks.append({
                    "regime": "main",
                    "a": a, "f": f, "rule": rule, "eps": 0.05,
                    "keep_state_details": ((a, f) in c2_regimes),
                })

    # 2. Noise sweep (excluding eps=0.05 already in main): 48 cells
    for rule in RULES:
        for a, f in CORNER_REGIMES:
            for eps in NOISE_VALS:
                if eps == 0.05:
                    continue
                tasks.append({
                    "regime": "noise",
                    "a": a, "f": f, "rule": rule, "eps": eps,
                })

    # 3. Deterministic anchors (eps=0.0): 12 cells
    for rule in RULES:
        for a, f in CORNER_REGIMES:
            tasks.append({
                "regime": "deterministic",
                "a": a, "f": f, "rule": rule, "eps": 0.0,
            })

    # 4. Control C1 (C decoupled): 6 cells
    for rule in RULES:
        for a, f in ((0.50, 0.50), (1.0, 1.0)):
            tasks.append({
                "regime": "control_c1",
                "a": a, "f": f, "rule": rule, "eps": 0.05,
                "decouple_c": True,
            })

    # 5. Control C2 (Relabeling invariance): 9 cells
    for rule in RULES:
        for a, f in sorted(c2_regimes):
            tasks.append({
                "regime": "control_c2",
                "a": a, "f": f, "rule": rule, "eps": 0.05,
                "perm": (3, 2, 1, 0),
                "keep_state_details": True,
            })

    with concurrent.futures.ProcessPoolExecutor(max_workers=jobs) as ex:
        all_rows = list(ex.map(evaluate_cell, tasks))

    main_rows = [r for r in all_rows if r["regime"] == "main"]
    noise_rows = [r for r in all_rows if r["regime"] == "noise"]
    det_rows = [r for r in all_rows if r["regime"] == "deterministic"]
    c1_rows = [r for r in all_rows if r["regime"] == "control_c1"]
    c2_perm_rows = [r for r in all_rows if r["regime"] == "control_c2"]
    c2_orig_rows = [r for r in main_rows if (r["a"], r["f"]) in c2_regimes]
    c3_rows = [r for r in noise_rows if r["eps"] == 0.50]

    c1_pass = all(r["inc_C"] == 0.0 and r["mean_phi4_clamped"] == 0.0 for r in c1_rows)
    c2_res = check_c2_relabeling(c2_orig_rows, c2_perm_rows)
    c3_pass = all(r["mean_phi4_clamped"] == 0.0 and r["n_pos_states"] == 0 for r in c3_rows)

    audit = run_pyphi_audit(main_rows, c2_res, sha_before, quick=False)
    verdicts = evaluate_hypotheses(main_rows, noise_rows, audit)
    elapsed = time.perf_counter() - t_start

    out_dir = pathlib.Path(__file__).parent / "results"
    out_dir.mkdir(parents=True, exist_ok=True)

    # Save CSV
    csv_fields = [
        "regime", "rule", "a", "f", "eps", "decouple_c", "cm_edges",
        "n_sia_calls", "n_unreachable", "n_pos_states",
        "mean_phi4_clamped", "mean_phi4_raw", "max_phi4",
        "n_neg_phi4", "n_neg_phi_all", "min_phi_all",
        "inc_V", "inc_C", "inc_T", "inc_D",
        "vtd_win_frac", "cd_win_frac", "full4_unique_win_frac", "full4_any_win_frac",
    ]
    with open(out_dir / "grid_results.csv", "w", newline="") as fp:
        w = csv.DictWriter(fp, fieldnames=csv_fields)
        w.writeheader()
        for r in all_rows:
            w.writerow({k: r[k] for k in csv_fields})

    # Save pyphi_audit.json
    with open(out_dir / "pyphi_audit.json", "w") as fp:
        json.dump(audit, fp, indent=2)

    # Strip verbose state_details before saving summary.json
    def compact(rows: list[dict[str, Any]]) -> list[dict[str, Any]]:
        return [{k: v for k, v in r.items() if k != "state_details"} for r in rows]

    total_sia_calls = sum(r["n_sia_calls"] for r in all_rows)
    summary = {
        "study": "algorithmic_maritime_port_dispatch_n4",
        "nodes": list(NODE_LABELS),
        "rules": list(RULES),
        "total_cells": len(all_rows),
        "main_cells": len(main_rows),
        "noise_extra_cells": len(noise_rows),
        "deterministic_cells": len(det_rows),
        "c1_cells": len(c1_rows),
        "c2_cells": len(c2_perm_rows),
        "total_sia_calls": total_sia_calls,
        "elapsed_s": round(elapsed, 2),
        "controls": {
            "C1_decoupled": {"passed": c1_pass, "cells": len(c1_rows)},
            "C2_relabeling": c2_res,
            "C3_noise_collapse": {"passed": c3_pass, "cells": len(c3_rows)},
        },
        "verdicts": verdicts,
        "pyphi_integrity": {
            "files_count": audit["pyphi_files_count_after"],
            "sha256_before": audit["pyphi_tree_sha256_before"],
            "sha256_after": audit["pyphi_tree_sha256_after"],
            "unmodified": audit["pyphi_unmodified"],
            "graphillion_stub_disclosed": True,
        },
        "deterministic_anchors": compact(det_rows),
        "corner_highlights": compact([r for r in main_rows if (r["a"], r["f"]) in CORNER_REGIMES]),
    }
    with open(out_dir / "summary.json", "w") as fp:
        json.dump(summary, fp, indent=2)

    print(f"FULL RUN COMPLETE in {elapsed:.2f}s | cells={len(all_rows)} | sia_calls={total_sia_calls}")
    print(f"Controls: C1={c1_pass}, C2={c2_res['passed']}, C3={c3_pass}")
    for h, v in verdicts.items():
        print(f"  {h}: {v['verdict']}")
    print(f"PyPhi audit: {audit['issues_reproduced']}/{audit['issues_tested']} reproduced, unmodified={audit['pyphi_unmodified']}")


def main() -> None:
    parser = argparse.ArgumentParser(description="Automated Container Port & Vessel Dispatch Triad (n=4)")
    parser.add_argument("--quick", action="store_true", help="Run fast CI subset (<40s)")
    parser.add_argument("--jobs", type=int, default=2, help="Max worker processes (capped at 2)")
    args = parser.parse_args()
    jobs = max(1, min(2, args.jobs))
    if args.quick:
        run_quick(jobs=jobs)
    else:
        run_full(jobs=jobs)


if __name__ == "__main__":
    main()
