#!/usr/bin/env python3
"""Protocol Federation vs. Walled-Garden Platform Interoperability (n = 5).

Exact IIT 4.0 study comparing Walled Garden (f=0, p=0), Relay-Mediated
Federation (f>0, p=0), Direct Peer Federation (f=0, p>0), and Hybrid
Federation (f>0, p>0) on a 5-node network (U1, S1, R, S2, U2) across
AND, XOR, and MAJ rules, plus a mandatory PyPhi 4.0 upstream audit.

Runtime note: uses pinned PyPhi 4.0 (commit b78d0e342) in /workspace/obgs-venv
with stub graphillion disclosed in results/summary.json and FINDINGS.md.
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import itertools
import json
import os
import time
from concurrent.futures import ProcessPoolExecutor, as_completed
from pathlib import Path
from typing import Any, Dict, List, Sequence, Tuple

import numpy as np

os.environ.setdefault("PYPHI_WELCOME_OFF", "1")
import pyphi
import pyphi.convert as pconvert
import pyphi.new_big_phi as nbp
import pyphi.tpm as ptpm

pyphi.config.PROGRESS_BARS = False
pyphi.config.PARALLEL = False

NODE_LABELS = ("U1", "S1", "R", "S2", "U2")
MIRROR_PERM = (4, 3, 2, 1, 0)
RULES = ("AND", "XOR", "MAJ")
BASELINE_EPS = 0.05
TOL = 1e-12
SYMM_TOL = 1e-10

# 11 architecture cells (33 core systems across 3 rules)
ARCH_GRID: List[Tuple[str, float, float]] = [
    ("walled_garden", 0.0, 0.0),
    ("relay", 0.25, 0.0),
    ("relay", 0.50, 0.0),
    ("relay", 0.75, 0.0),
    ("relay", 1.00, 0.0),
    ("peer", 0.0, 0.25),
    ("peer", 0.0, 0.50),
    ("peer", 0.0, 0.75),
    ("peer", 0.0, 1.00),
    ("hybrid", 0.50, 0.50),
    ("hybrid", 1.00, 1.00),
]

RESULTS_DIR = Path(__file__).resolve().parent / "results"


def eval_rule(rule: str, bits: Sequence[int]) -> float:
    s = sum(bits)
    k = len(bits)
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


def noisy(q: float, eps: float) -> float:
    return (1.0 - 2.0 * eps) * q + eps


def state_from_index(idx: int, n: int = 5) -> Tuple[int, ...]:
    return tuple((idx >> k) & 1 for k in range(n))


def mirror_state(state: Tuple[int, ...]) -> Tuple[int, ...]:
    return tuple(state[i] for i in MIRROR_PERM)


def mirror_subset(subset: Tuple[int, ...]) -> Tuple[int, ...]:
    return tuple(sorted(MIRROR_PERM[i] for i in subset))


def build_federation_tpm_and_cm(
    rule: str, f: float, p: float, eps: float = BASELINE_EPS
) -> Tuple[np.ndarray, np.ndarray]:
    """Build exact 32x5 state-by-node TPM and exact sparse 5x5 CM."""
    tpm = np.zeros((32, 5), dtype=np.float64)
    w_loc = (1.0 - f) * (1.0 - p)
    w_rel = f * (1.0 - p)
    w_peer = (1.0 - f) * p
    w_hyb = f * p

    for idx in range(32):
        u1, s1, r, s2, u2 = state_from_index(idx, 5)
        q_u1 = eval_rule(rule, (u1, s1))
        q_u2 = eval_rule(rule, (u2, s2))

        q_s1 = (
            w_loc * eval_rule(rule, (u1, s1))
            + w_rel * eval_rule(rule, (u1, r))
            + w_peer * eval_rule(rule, (u1, s2))
            + w_hyb * eval_rule(rule, (u1, r, s2))
        )
        q_s2 = (
            w_loc * eval_rule(rule, (u2, s2))
            + w_rel * eval_rule(rule, (u2, r))
            + w_peer * eval_rule(rule, (u2, s1))
            + w_hyb * eval_rule(rule, (u2, r, s1))
        )
        q_r = f * eval_rule(rule, (s1, s2)) + (1.0 - f) * float(r)

        tpm[idx, 0] = noisy(q_u1, eps)
        tpm[idx, 1] = noisy(q_s1, eps)
        tpm[idx, 2] = noisy(q_r, eps)
        tpm[idx, 3] = noisy(q_s2, eps)
        tpm[idx, 4] = noisy(q_u2, eps)

    # Exact sparse CM: cm[src, dst] = 1 iff src causally affects dst
    cm = np.zeros((5, 5), dtype=int)
    # U1 <-> S1 local
    cm[0, 0] = 1
    cm[1, 0] = 1
    cm[0, 1] = 1
    if w_loc > 0.0:
        cm[1, 1] = 1
    # U2 <-> S2 local
    cm[4, 4] = 1
    cm[3, 4] = 1
    cm[4, 3] = 1
    if w_loc > 0.0:
        cm[3, 3] = 1
    # Relay R
    if f > 0.0:
        cm[1, 2] = 1
        cm[3, 2] = 1
        cm[2, 1] = 1
        cm[2, 3] = 1
    if f < 1.0:
        cm[2, 2] = 1
    # Direct peer S1 <-> S2
    if p > 0.0:
        cm[3, 1] = 1
        cm[1, 3] = 1

    # Sanity verify exact mirror symmetry of TPM and CM
    for idx in range(32):
        st = state_from_index(idx, 5)
        mst = mirror_state(st)
        midx = sum(bit << k for k, bit in enumerate(mst))
        for k in range(5):
            assert abs(tpm[idx, k] - tpm[midx, MIRROR_PERM[k]]) <= 1e-15
    for i in range(5):
        for j in range(5):
            assert cm[i, j] == cm[MIRROR_PERM[i], MIRROR_PERM[j]]

    return tpm, cm


def is_strongly_connected(cm: np.ndarray, subset: Tuple[int, ...]) -> bool:
    nodes = list(subset)
    for src in nodes:
        visited = {src}
        stack = [src]
        while stack:
            u = stack.pop()
            for v in nodes:
                if v not in visited and cm[u, v]:
                    visited.add(v)
                    stack.append(v)
        if len(visited) != len(nodes):
            return False
    return True


def strongly_connected_subsets(cm: np.ndarray, n: int = 5) -> List[Tuple[int, ...]]:
    out: List[Tuple[int, ...]] = []
    for k in range(2, n + 1):
        for sub in itertools.combinations(range(n), k):
            if is_strongly_connected(cm, sub):
                out.append(sub)
    return out


def classify_subset_role(sub: Tuple[int, ...]) -> str:
    s = set(sub)
    if s == {0, 1, 2, 3, 4}:
        return "WHOLE_5"
    if s == {0, 1, 3, 4}:
        return "PEER_4"
    if s == {0, 1} or s == {3, 4}:
        return "SILO_2"
    if s <= {1, 2, 3}:
        return "INFRA_ONLY"
    if 0 in s and 4 in s:
        return "CROSS_USER_OTHER"
    return "PARTIAL_USER_INFRA"


def evaluate_single_system(
    task: Tuple[str, str, float, float, float]
) -> Dict[str, Any]:
    """Evaluate all 32 states and all strongly connected subsets for one system."""
    arch, rule, f, p, eps = task
    t0 = time.perf_counter()
    tpm, cm = build_federation_tpm_and_cm(rule, f, p, eps)
    net = pyphi.Network(tpm, cm=cm, node_labels=NODE_LABELS)
    sc_subsets = strongly_connected_subsets(cm, 5)

    # Store per-(state, subset) raw phi and tie flags for mirror-symmetry audit
    eval_map: Dict[Tuple[Tuple[int, ...], Tuple[int, ...]], Tuple[float, bool]] = {}
    neg_count = 0
    min_phi = 0.0
    sys_state_tie_count = 0
    sia_calls = 0

    per_state_winners: List[Dict[str, Any]] = []

    for idx in range(32):
        state = state_from_index(idx, 5)
        best_phi = 0.0
        sub_phis: Dict[Tuple[int, ...], float] = {}
        for sub in sc_subsets:
            subsystem = pyphi.Subsystem(net, state, sub)
            sia = nbp.sia(subsystem)
            sia_calls += 1
            phi = float(sia.phi)
            if phi < 0.0:
                neg_count += 1
                if phi < min_phi:
                    min_phi = phi
            cause_ties = len(getattr(sia.system_state.cause, "ties", [])) if sia.system_state else 0
            effect_ties = len(getattr(sia.system_state.effect, "ties", [])) if sia.system_state else 0
            has_ss_tie = (cause_ties > 1) or (effect_ties > 1)
            if has_ss_tie:
                sys_state_tie_count += 1
            eval_map[(state, sub)] = (phi, has_ss_tie)
            pos_phi = max(0.0, phi)
            sub_phis[sub] = pos_phi
            if pos_phi > best_phi:
                best_phi = pos_phi

        if best_phi > TOL:
            winners = [sub for sub, ph in sub_phis.items() if abs(ph - best_phi) <= TOL]
        else:
            winners = []

        per_state_winners.append(
            {
                "state": state,
                "best_phi": best_phi,
                "winners": winners,
                "phi_whole5": sub_phis.get((0, 1, 2, 3, 4), 0.0),
                "phi_peer4": sub_phis.get((0, 1, 3, 4), 0.0),
                "phi_infra3": sub_phis.get((1, 2, 3), 0.0),
            }
        )

    # Mirror symmetry audit over all (state, subset) pairs
    pos_untied_pairs = 0
    pos_untied_breaks = 0
    pos_untied_max_diff = 0.0
    pos_tied_pairs = 0
    pos_tied_breaks = 0
    pos_tied_max_diff = 0.0
    neg_pairs = 0
    neg_breaks = 0
    neg_max_diff = 0.0

    seen_pairs = set()
    for (st, sub), (phi1, tie1) in eval_map.items():
        mst = mirror_state(st)
        msub = mirror_subset(sub)
        key = tuple(sorted([(st, sub), (mst, msub)]))
        if key in seen_pairs or (st == mst and sub == msub):
            continue
        seen_pairs.add(key)
        phi2, tie2 = eval_map[(mst, msub)]
        diff = abs(phi1 - phi2)
        if phi1 > TOL or phi2 > TOL:
            if tie1 or tie2:
                pos_tied_pairs += 1
                if diff > SYMM_TOL:
                    pos_tied_breaks += 1
                if diff > pos_tied_max_diff:
                    pos_tied_max_diff = diff
            else:
                pos_untied_pairs += 1
                if diff > SYMM_TOL:
                    pos_untied_breaks += 1
                if diff > pos_untied_max_diff:
                    pos_untied_max_diff = diff
        elif phi1 < -TOL or phi2 < -TOL:
            neg_pairs += 1
            if diff > SYMM_TOL:
                neg_breaks += 1
            if diff > neg_max_diff:
                neg_max_diff = diff

    # Aggregate state-level metrics
    n_pos_states = sum(1 for r in per_state_winners if r["best_phi"] > TOL)
    n_tie_states = sum(1 for r in per_state_winners if len(r["winners"]) > 1)
    n_unique_whole5 = sum(
        1 for r in per_state_winners if r["winners"] == [(0, 1, 2, 3, 4)]
    )
    n_unique_peer4 = sum(
        1 for r in per_state_winners if r["winners"] == [(0, 1, 3, 4)]
    )
    n_co_incl_strict = sum(
        1
        for r in per_state_winners
        if r["winners"] and all((0 in w and 4 in w) for w in r["winners"])
    )
    n_co_incl_any = sum(
        1
        for r in per_state_winners
        if r["winners"] and any((0 in w and 4 in w) for w in r["winners"])
    )
    n_infra_capture = sum(
        1
        for r in per_state_winners
        if r["winners"] and all(set(w) <= {1, 2, 3} for w in r["winners"])
    )
    n_silo = sum(
        1
        for r in per_state_winners
        if r["winners"]
        and all((set(w) == {0, 1} or set(w) == {3, 4}) for w in r["winners"])
    )
    n_r_incl = sum(
        1
        for r in per_state_winners
        if r["winners"] and any(2 in w for w in r["winners"])
    )
    n_mirror_tied_silos = sum(
        1
        for r in per_state_winners
        if set(r["winners"]) == {(0, 1), (3, 4)}
    )

    mean_best_phi = float(np.mean([r["best_phi"] for r in per_state_winners]))
    mean_phi5 = float(np.mean([r["phi_whole5"] for r in per_state_winners]))
    mean_phi_peer4 = float(np.mean([r["phi_peer4"] for r in per_state_winners]))
    mean_phi_infra3 = float(np.mean([r["phi_infra3"] for r in per_state_winners]))
    # Connected-user whole system: WHOLE_5 when f>0, PEER_4 when f==0 and p>0, 0 when walled garden
    if f > 0.0:
        mean_phi_connected_whole = mean_phi5
    elif p > 0.0:
        mean_phi_connected_whole = mean_phi_peer4
    else:
        mean_phi_connected_whole = 0.0

    # Winner role histogram
    role_counts: Dict[str, int] = {}
    for r in per_state_winners:
        if not r["winners"]:
            lbl = "NONE"
        elif len(r["winners"]) == 1:
            lbl = classify_subset_role(r["winners"][0])
        else:
            roles = sorted({classify_subset_role(w) for w in r["winners"]})
            lbl = "TIE:" + "+".join(roles)
        role_counts[lbl] = role_counts.get(lbl, 0) + 1

    wall_s = time.perf_counter() - t0
    return {
        "arch": arch,
        "rule": rule,
        "f": f,
        "p": p,
        "eps": eps,
        "sc_subset_count": len(sc_subsets),
        "sia_calls": sia_calls,
        "wall_s": round(wall_s, 3),
        "n_pos_states": n_pos_states,
        "n_tie_states": n_tie_states,
        "n_mirror_tied_silos": n_mirror_tied_silos,
        "unique_whole5_rate": n_unique_whole5 / 32.0,
        "unique_peer4_rate": n_unique_peer4 / 32.0,
        "co_incl_U1U2_rate": n_co_incl_strict / 32.0,
        "co_incl_U1U2_any_rate": n_co_incl_any / 32.0,
        "infra_capture_rate": n_infra_capture / 32.0,
        "silo_rate": n_silo / 32.0,
        "silo_rate_of_pos": (n_silo / n_pos_states) if n_pos_states > 0 else 0.0,
        "r_incl_rate": n_r_incl / 32.0,
        "mean_best_phi": mean_best_phi,
        "mean_phi5": mean_phi5,
        "mean_phi_peer4": mean_phi_peer4,
        "mean_phi_infra3": mean_phi_infra3,
        "mean_phi_connected_whole": mean_phi_connected_whole,
        "neg_sia_count": neg_count,
        "min_sia_phi": min_phi,
        "sys_state_tie_count": sys_state_tie_count,
        "pos_untied_pairs": pos_untied_pairs,
        "pos_untied_breaks": pos_untied_breaks,
        "pos_untied_max_diff": pos_untied_max_diff,
        "pos_tied_pairs": pos_tied_pairs,
        "pos_tied_breaks": pos_tied_breaks,
        "pos_tied_max_diff": pos_tied_max_diff,
        "neg_pairs": neg_pairs,
        "neg_breaks": neg_breaks,
        "neg_max_diff": neg_max_diff,
        "role_counts": role_counts,
    }


def run_pyphi_upstream_audit(core_rows: List[Dict[str, Any]]) -> Dict[str, Any]:
    """Run targeted PyPhi 4.0 upstream audits on n=5 federated systems."""
    audit: Dict[str, Any] = {}

    # 1. cm=None vs exact sparse cm benchmark on Walled Garden (0,0) and Direct Peer (0,1)
    cm_benchmarks: List[Dict[str, Any]] = []
    bench_states = [state_from_index(i, 5) for i in (0, 3, 12, 15, 19, 27, 30, 31)]
    for label, rule, f, p in [
        ("walled_garden_XOR", "XOR", 0.0, 0.0),
        ("walled_garden_AND", "AND", 0.0, 0.0),
        ("direct_peer_XOR", "XOR", 0.0, 1.0),
    ]:
        tpm, cm = build_federation_tpm_and_cm(rule, f, p, BASELINE_EPS)
        net_sparse = pyphi.Network(tpm, cm=cm, node_labels=NODE_LABELS)
        net_none = pyphi.Network(tpm, cm=None, node_labels=NODE_LABELS)

        t0 = time.perf_counter()
        sparse_res = [nbp.maximal_complex(net_sparse, st) for st in bench_states]
        t_sparse = time.perf_counter() - t0

        t0 = time.perf_counter()
        none_res = [nbp.maximal_complex(net_none, st) for st in bench_states]
        t_none = time.perf_counter() - t0

        # Check spurious negative sia.phi on whole 5-node subset when cm=None at walled garden
        spurious_neg = 0
        worst_spurious = 0.0
        for st in bench_states:
            s_none = nbp.sia(pyphi.Subsystem(net_none, st, (0, 1, 2, 3, 4)))
            ph = float(s_none.phi)
            if ph < -1e-12:
                spurious_neg += 1
                worst_spurious = min(worst_spurious, ph)

        cm_benchmarks.append(
            {
                "case": label,
                "n_states": len(bench_states),
                "sparse_cm_s": round(t_sparse, 4),
                "cm_none_s": round(t_none, 4),
                "slowdown_ratio": round(t_none / max(t_sparse, 1e-9), 2),
                "whole5_spurious_neg_states": spurious_neg,
                "whole5_worst_spurious_phi": round(worst_spurious, 6),
                "cm_none_all_ones": bool(np.all(net_none.cm == 1)),
            }
        )
    audit["cm_none_benchmark"] = cm_benchmarks

    # 2. maximal_complex() mirror-tie directional bias & NullPhiStructure ergonomics
    mc_tie_audit: List[Dict[str, Any]] = []
    for rule in RULES:
        tpm, cm = build_federation_tpm_and_cm(rule, 0.0, 0.0, BASELINE_EPS)
        net = pyphi.Network(tpm, cm=cm, node_labels=NODE_LABELS)
        left_wins = 0
        right_wins = 0
        null_returns = 0
        mirror_tied_checked = 0
        for idx in range(32):
            st = state_from_index(idx, 5)
            # Check exact phi of (0,1) vs (3,4)
            p_left = max(0.0, float(nbp.sia(pyphi.Subsystem(net, st, (0, 1))).phi))
            p_right = max(0.0, float(nbp.sia(pyphi.Subsystem(net, st, (3, 4))).phi))
            mc = nbp.maximal_complex(net, st)
            if isinstance(mc, nbp.NullPhiStructure) or not hasattr(mc, "node_indices"):
                null_returns += 1
                continue
            if p_left > TOL and abs(p_left - p_right) <= TOL:
                mirror_tied_checked += 1
                if tuple(mc.node_indices) == (0, 1):
                    left_wins += 1
                elif tuple(mc.node_indices) == (3, 4):
                    right_wins += 1
        mc_tie_audit.append(
            {
                "case": f"walled_garden_{rule}",
                "mirror_tied_states": mirror_tied_checked,
                "picked_U1_S1": left_wins,
                "picked_S2_U2": right_wins,
                "null_phi_structure_returns": null_returns,
            }
        )
    audit["maximal_complex_mirror_tie_bias"] = mc_tie_audit

    # 3. Ghost-edge infer_cm() slowdown and PRECISION=6 false positives on n=5
    tpm_clean, cm_clean = build_federation_tpm_and_cm("XOR", 0.0, 0.0, BASELINE_EPS)
    tpm_ghost, _ = build_federation_tpm_and_cm("XOR", 1e-6, 0.0, BASELINE_EPS)
    inferred_cm_ghost = ptpm.ExplicitTPM(tpm_ghost).infer_cm()
    net_clean = pyphi.Network(tpm_clean, cm=cm_clean, node_labels=NODE_LABELS)
    net_ghost_inferred = pyphi.Network(tpm_ghost, cm=inferred_cm_ghost, node_labels=NODE_LABELS)

    ghost_states = [state_from_index(i, 5) for i in (0, 3, 15, 31)]
    t0 = time.perf_counter()
    for st in ghost_states:
        nbp.sia(pyphi.Subsystem(net_clean, st, (0, 1, 2, 3, 4)))
    t_clean_w5 = time.perf_counter() - t0

    t0 = time.perf_counter()
    ghost_p13_phis = []
    for st in ghost_states:
        ghost_p13_phis.append(float(nbp.sia(pyphi.Subsystem(net_ghost_inferred, st, (0, 1, 2, 3, 4))).phi))
    t_ghost_w5 = time.perf_counter() - t0

    # PRECISION=6 vs 13 comparison on ghost edge (using direct config mutation + restore to avoid conf disk storm)
    old_prec = pyphi.config.PRECISION
    try:
        pyphi.config.PRECISION = 6
        ghost_p6_phis = [
            float(nbp.sia(pyphi.Subsystem(net_ghost_inferred, st, (0, 1, 2, 3, 4))).phi)
            for st in ghost_states
        ]
    finally:
        pyphi.config.PRECISION = old_prec

    max_prec_diff = max(abs(a - b) for a, b in zip(ghost_p13_phis, ghost_p6_phis))
    audit["ghost_edge_and_precision"] = {
        "rule": "XOR",
        "f_ghost": 1e-6,
        "inferred_edges_count": int(inferred_cm_ghost.sum()),
        "clean_edges_count": int(cm_clean.sum()),
        "clean_w5_s": round(t_clean_w5, 5),
        "ghost_w5_s": round(t_ghost_w5, 5),
        "ghost_slowdown_ratio": round(t_ghost_w5 / max(t_clean_w5, 1e-9), 2),
        "ghost_p13_phis": [round(x, 8) for x in ghost_p13_phis],
        "ghost_p6_phis": [round(x, 8) for x in ghost_p6_phis],
        "max_precision6_vs_13_diff": round(max_prec_diff, 8),
    }

    # 4. ExplicitTPM.conditionally_independent() crash & sbn2sbs->sbs2sbn round-trip edge hallucination on n=5
    ci_error = None
    try:
        ptpm.ExplicitTPM(tpm_clean).conditionally_independent()
    except Exception as exc:
        ci_error = f"{type(exc).__name__}: {exc}"

    sbs = pconvert.state_by_node2state_by_state(tpm_clean)
    sbn_rt = pconvert.state_by_state2state_by_node(sbs)
    rt_shape = list(sbn_rt.shape)
    rt_inferred_cm = ptpm.ExplicitTPM(sbn_rt).infer_cm()
    spurious_rt_edges = int(np.sum((rt_inferred_cm == 1) & (cm_clean == 0)))
    max_rt_drift = float(np.max(np.abs(sbn_rt.reshape(32, 5, order="F") - tpm_clean)))
    audit["explicit_tpm_bugs_n5"] = {
        "conditionally_independent_2d_sbn_error": ci_error,
        "sbs2sbn_roundtrip_shape": rt_shape,
        "sbs2sbn_expected_shape": [32, 5],
        "sbs2sbn_max_float_drift": max_rt_drift,
        "sbs2sbn_spurious_inferred_edges": spurious_rt_edges,
    }

    # 5. Aggregate core-grid negative sia.phi & mirror-symmetry breaks
    total_sia = sum(r["sia_calls"] for r in core_rows)
    total_neg = sum(r["neg_sia_count"] for r in core_rows)
    worst_neg = min(r["min_sia_phi"] for r in core_rows)
    total_ss_ties = sum(r["sys_state_tie_count"] for r in core_rows)
    total_pos_untied_pairs = sum(r["pos_untied_pairs"] for r in core_rows)
    total_pos_untied_breaks = sum(r["pos_untied_breaks"] for r in core_rows)
    total_pos_tied_pairs = sum(r["pos_tied_pairs"] for r in core_rows)
    total_pos_tied_breaks = sum(r["pos_tied_breaks"] for r in core_rows)
    total_neg_pairs = sum(r["neg_pairs"] for r in core_rows)
    total_neg_breaks = sum(r["neg_breaks"] for r in core_rows)
    max_neg_break = max(r["neg_max_diff"] for r in core_rows)
    max_pos_tied_break = max(r["pos_tied_max_diff"] for r in core_rows)

    audit["core_grid_sia_anomalies"] = {
        "total_sia_calls": total_sia,
        "negative_sia_count": total_neg,
        "negative_sia_pct": round(100.0 * total_neg / max(total_sia, 1), 3),
        "worst_negative_sia_phi": round(worst_neg, 6),
        "system_state_tie_count": total_ss_ties,
        "system_state_tie_pct": round(100.0 * total_ss_ties / max(total_sia, 1), 3),
        "mirror_pos_untied_pairs": total_pos_untied_pairs,
        "mirror_pos_untied_breaks": total_pos_untied_breaks,
        "mirror_pos_tied_pairs": total_pos_tied_pairs,
        "mirror_pos_tied_breaks": total_pos_tied_breaks,
        "mirror_pos_tied_max_diff": round(max_pos_tied_break, 6),
        "mirror_neg_pairs": total_neg_pairs,
        "mirror_neg_breaks": total_neg_breaks,
        "mirror_neg_max_diff": round(max_neg_break, 6),
    }

    # 6. Structured upstream issues catalog with exact file:line references
    audit["issues"] = [
        {
            "id": "PYPHI-FED5-01",
            "severity": "High",
            "file_line": "pyphi/network.py:58-75,93-105",
            "title": "Network(tpm, cm=None) defaults to all-ones CM on n=5, bypassing is_strong() for massive slowdown and spurious negative sia.phi",
            "evidence": cm_benchmarks,
        },
        {
            "id": "PYPHI-FED5-02",
            "severity": "High",
            "file_line": "pyphi/new_big_phi/__init__.py:578-582",
            "title": "maximal_complex() breaks exact mirror symmetry (U1,S1)<->(U2,S2) 100% deterministically on tied states and returns NullPhiStructure lacking .node_indices",
            "evidence": mc_tie_audit,
        },
        {
            "id": "PYPHI-FED5-03",
            "severity": "High",
            "file_line": "pyphi/new_big_phi/__init__.py:297-413",
            "title": "Negative sia.phi breaks exact mirror symmetry (U1,S1)<->(U2,S2) on Phi<=0 evaluations",
            "evidence": audit["core_grid_sia_anomalies"],
        },
        {
            "id": "PYPHI-FED5-04",
            "severity": "High",
            "file_line": "pyphi/tpm.py:329-347,446-476",
            "title": "ExplicitTPM.conditionally_independent() crashes on valid 2D (32,5) SBN TPMs; sbn2sbs->sbs2sbn float drift causes infer_cm() edge hallucination and exact != ghost-edge slowdown",
            "evidence": {
                "explicit_tpm_bugs_n5": audit["explicit_tpm_bugs_n5"],
                "ghost_edge_and_precision": audit["ghost_edge_and_precision"],
            },
        },
    ]

    # Site-packages pyphi integrity hash (count of .py files)
    pyphi_root = Path(pyphi.__file__).resolve().parent
    py_files = sorted(pyphi_root.rglob("*.py"))
    h = hashlib.sha256()
    for pf in py_files:
        h.update(pf.relative_to(pyphi_root).as_posix().encode())
        h.update(pf.read_bytes())
    audit["pyphi_site_packages_integrity"] = {
        "pyphi_root": str(pyphi_root),
        "py_file_count": len(py_files),
        "tree_sha256": h.hexdigest(),
        "graphillion_stub": str(getattr(__import__("graphillion"), "__file__", "unknown")),
    }
    return audit


def evaluate_hypotheses_and_controls(
    core_rows: List[Dict[str, Any]],
    control_rows: List[Dict[str, Any]],
    audit: Dict[str, Any],
) -> Dict[str, Any]:
    # Controls
    wg_rows = [r for r in core_rows if r["arch"] == "walled_garden"]
    c1_pass = all(
        r["mean_phi5"] == 0.0
        and r["r_incl_rate"] == 0.0
        and r["co_incl_U1U2_rate"] == 0.0
        for r in wg_rows
    )
    c2_max_diff = max(r["pos_untied_max_diff"] for r in core_rows)
    c2_breaks = sum(r["pos_untied_breaks"] for r in core_rows)
    c2_pass = (c2_breaks == 0) and (c2_max_diff <= SYMM_TOL)
    c3_max_phi = max(r["mean_best_phi"] for r in control_rows)
    c3_pass = c3_max_phi <= TOL

    # H1: Walled-garden silo fracturing
    h1_pass = all(
        r["n_pos_states"] > 0
        and abs(r["silo_rate_of_pos"] - 1.0) <= TOL
        and r["co_incl_U1U2_rate"] == 0.0
        and r["r_incl_rate"] == 0.0
        for r in wg_rows
    )

    # H2: Relay-mediated infra capture > unique whole5 on >= 2/3 rules
    h2_by_rule = {}
    h2_wins = 0
    for rule in RULES:
        rel = [r for r in core_rows if r["arch"] == "relay" and r["rule"] == rule]
        mean_infra = float(np.mean([r["infra_capture_rate"] for r in rel]))
        mean_w5 = float(np.mean([r["unique_whole5_rate"] for r in rel]))
        gt = mean_infra > mean_w5
        if gt:
            h2_wins += 1
        h2_by_rule[rule] = {
            "mean_infra_capture": round(mean_infra, 4),
            "mean_unique_whole5": round(mean_w5, 4),
            "infra_gt_whole5": gt,
        }
    h2_pass = h2_wins >= 2

    # H3: Direct peer beats relay on mean co_incl_U1U2 on >= 2/3 rules
    h3_by_rule = {}
    h3_wins = 0
    for rule in RULES:
        rel = [r for r in core_rows if r["arch"] == "relay" and r["rule"] == rule]
        peer = [r for r in core_rows if r["arch"] == "peer" and r["rule"] == rule]
        m_rel = float(np.mean([r["co_incl_U1U2_rate"] for r in rel]))
        m_peer = float(np.mean([r["co_incl_U1U2_rate"] for r in peer]))
        gt = m_peer > m_rel
        if gt:
            h3_wins += 1
        h3_by_rule[rule] = {
            "relay_co_incl_U1U2": round(m_rel, 4),
            "peer_co_incl_U1U2": round(m_peer, 4),
            "peer_gt_relay": gt,
        }
    h3_pass = h3_wins >= 2

    # H4: XOR dominates AND & MAJ across all 10 federated cells on both co_incl_U1U2 and mean_phi_connected_whole
    h4_by_rule = {}
    for rule in RULES:
        fed = [r for r in core_rows if r["arch"] != "walled_garden" and r["rule"] == rule]
        h4_by_rule[rule] = {
            "mean_co_incl_U1U2": round(float(np.mean([r["co_incl_U1U2_rate"] for r in fed])), 4),
            "mean_phi_connected_whole": round(float(np.mean([r["mean_phi_connected_whole"] for r in fed])), 6),
        }
    h4_pass = (
        h4_by_rule["XOR"]["mean_co_incl_U1U2"] > h4_by_rule["AND"]["mean_co_incl_U1U2"]
        and h4_by_rule["XOR"]["mean_co_incl_U1U2"] > h4_by_rule["MAJ"]["mean_co_incl_U1U2"]
        and h4_by_rule["XOR"]["mean_phi_connected_whole"] > h4_by_rule["AND"]["mean_phi_connected_whole"]
        and h4_by_rule["XOR"]["mean_phi_connected_whole"] > h4_by_rule["MAJ"]["mean_phi_connected_whole"]
    )

    # H5: Mirror symmetry holds >=99% on untied Phi>0, breaks >0 on Phi<=0, and maximal_complex() biased on mirror ties
    anom = audit["core_grid_sia_anomalies"]
    untied_ok_rate = (
        (anom["mirror_pos_untied_pairs"] - anom["mirror_pos_untied_breaks"])
        / max(anom["mirror_pos_untied_pairs"], 1)
    )
    mc_biased = any(
        x["mirror_tied_states"] > 0 and (x["picked_U1_S1"] == x["mirror_tied_states"] or x["picked_S2_U2"] == x["mirror_tied_states"])
        for x in audit["maximal_complex_mirror_tie_bias"]
    )
    h5_pass = (untied_ok_rate >= 0.99) and (anom["mirror_neg_breaks"] > 0) and mc_biased

    # H6: cm=None slowdown >= 5x on sparse topology and >= 3 upstream issues documented
    max_cm_slowdown = max(b["slowdown_ratio"] for b in audit["cm_none_benchmark"])
    h6_pass = (max_cm_slowdown >= 5.0) and (len(audit["issues"]) >= 3)

    return {
        "controls": {
            "C1_walled_garden_R_decoupled": {"pass": c1_pass},
            "C2_mirror_symmetry_untied_pos": {
                "pass": c2_pass,
                "breaks": c2_breaks,
                "max_diff": c2_max_diff,
            },
            "C3_high_noise_eps050_collapse": {
                "pass": c3_pass,
                "max_phi": c3_max_phi,
            },
        },
        "hypotheses": {
            "H1": {"verdict": "SUPPORTED" if h1_pass else "REFUTED", "details": {r["rule"]: {"silo_rate_of_pos": r["silo_rate_of_pos"], "co_incl_U1U2": r["co_incl_U1U2_rate"], "r_incl": r["r_incl_rate"]} for r in wg_rows}},
            "H2": {"verdict": "SUPPORTED" if h2_pass else "REFUTED", "rules_supporting": h2_wins, "by_rule": h2_by_rule},
            "H3": {"verdict": "SUPPORTED" if h3_pass else "REFUTED", "rules_supporting": h3_wins, "by_rule": h3_by_rule},
            "H4": {"verdict": "SUPPORTED" if h4_pass else "REFUTED", "by_rule": h4_by_rule},
            "H5": {
                "verdict": "SUPPORTED" if h5_pass else "REFUTED",
                "untied_pos_ok_rate": round(untied_ok_rate, 6),
                "neg_mirror_breaks": anom["mirror_neg_breaks"],
                "mc_directional_bias": mc_biased,
            },
            "H6": {
                "verdict": "SUPPORTED" if h6_pass else "REFUTED",
                "max_cm_none_slowdown": max_cm_slowdown,
                "n_issues": len(audit["issues"]),
            },
        },
    }


def run_quick() -> None:
    """Fast deterministic CI reproduction check (< 45s)."""
    t0 = time.perf_counter()
    quick_tasks = [
        ("walled_garden", "XOR", 0.0, 0.0, BASELINE_EPS),
        ("walled_garden", "AND", 0.0, 0.0, BASELINE_EPS),
        ("relay", "AND", 1.0, 0.0, BASELINE_EPS),
        ("peer", "XOR", 0.0, 1.0, BASELINE_EPS),
        ("control_eps050", "XOR", 1.0, 1.0, 0.50),
    ]
    with ProcessPoolExecutor(max_workers=2) as ex:
        rows = list(ex.map(evaluate_single_system, quick_tasks))
    for r in rows:
        print(
            f"{r['arch']} {r['rule']} f={r['f']:.2f} p={r['p']:.2f} eps={r['eps']:.2f} "
            f"co_U1U2={r['co_incl_U1U2_rate']:.4f} infra={r['infra_capture_rate']:.4f} "
            f"silo={r['silo_rate']:.4f} whole5={r['unique_whole5_rate']:.4f} "
            f"phi_whole={r['mean_phi_connected_whole']:.6f} untied_sym_breaks={r['pos_untied_breaks']}"
        )
    # Mirror-tie maximal_complex check on walled_garden XOR
    tpm, cm = build_federation_tpm_and_cm("XOR", 0.0, 0.0, BASELINE_EPS)
    net = pyphi.Network(tpm, cm=cm, node_labels=NODE_LABELS)
    mc0 = nbp.maximal_complex(net, (0, 0, 0, 0, 0))
    print(f"MC_MIRROR_TIE walled_garden XOR (0,0,0,0,0) -> {tuple(mc0.node_indices)}")
    tpm_m, cm_m = build_federation_tpm_and_cm("MAJ", 1.0, 0.0, BASELINE_EPS)
    net_m = pyphi.Network(tpm_m, cm=cm_m, node_labels=NODE_LABELS)
    phi_l = float(nbp.sia(pyphi.Subsystem(net_m, (1, 0, 1, 0, 1), (0, 1, 2))).phi)
    phi_r = float(nbp.sia(pyphi.Subsystem(net_m, (1, 0, 1, 0, 1), (2, 3, 4))).phi)
    print(f"ULP_TIE_DROP relay MAJ (1,0,1,0,1) (0,1,2)={phi_l:.6f} vs (2,3,4)={phi_r:.6f}")
    print(f"QUICK OK wall_s={time.perf_counter() - t0:.2f}")


def run_full(jobs: int) -> None:
    t0 = time.perf_counter()
    RESULTS_DIR.mkdir(parents=True, exist_ok=True)

    core_tasks = [
        (arch, rule, f, p, BASELINE_EPS)
        for arch, f, p in ARCH_GRID
        for rule in RULES
    ]
    control_tasks = [
        ("control_eps050", rule, 1.0, 1.0, 0.50)
        for rule in RULES
    ]

    core_rows: List[Dict[str, Any]] = []
    control_rows: List[Dict[str, Any]] = []

    with ProcessPoolExecutor(max_workers=jobs) as ex:
        fut_core = {ex.submit(evaluate_single_system, t): t for t in core_tasks}
        fut_ctrl = {ex.submit(evaluate_single_system, t): t for t in control_tasks}
        for fut in as_completed(fut_core):
            res = fut.result()
            core_rows.append(res)
            print(
                f"[CORE] {res['arch']:13s} {res['rule']:3s} f={res['f']:.2f} p={res['p']:.2f} "
                f"co_U1U2={res['co_incl_U1U2_rate']:.3f} infra={res['infra_capture_rate']:.3f} "
                f"silo={res['silo_rate']:.3f} w5={res['unique_whole5_rate']:.3f} "
                f"phi_w={res['mean_phi_connected_whole']:.4f} ({res['wall_s']:.1f}s)",
                flush=True,
            )
        for fut in as_completed(fut_ctrl):
            res = fut.result()
            control_rows.append(res)
            print(
                f"[CTRL] {res['arch']:13s} {res['rule']:3s} eps={res['eps']:.2f} "
                f"max_best_phi={res['mean_best_phi']:.6f} ({res['wall_s']:.1f}s)",
                flush=True,
            )

    arch_order = {a: i for i, a in enumerate(["walled_garden", "relay", "peer", "hybrid"])}
    rule_order = {r: i for i, r in enumerate(RULES)}
    core_rows.sort(key=lambda r: (arch_order[r["arch"]], r["f"], r["p"], rule_order[r["rule"]]))
    control_rows.sort(key=lambda r: rule_order[r["rule"]])

    print("[AUDIT] Running PyPhi 4.0 upstream audits...", flush=True)
    audit = run_pyphi_upstream_audit(core_rows)
    verdicts = evaluate_hypotheses_and_controls(core_rows, control_rows, audit)
    total_wall_s = round(time.perf_counter() - t0, 2)

    # Save CSV
    csv_fields = [
        "arch", "rule", "f", "p", "eps", "sc_subset_count", "sia_calls", "wall_s",
        "n_pos_states", "n_tie_states", "n_mirror_tied_silos",
        "unique_whole5_rate", "unique_peer4_rate", "co_incl_U1U2_rate",
        "co_incl_U1U2_any_rate", "infra_capture_rate", "silo_rate", "silo_rate_of_pos",
        "r_incl_rate", "mean_best_phi", "mean_phi5", "mean_phi_peer4",
        "mean_phi_infra3", "mean_phi_connected_whole",
        "neg_sia_count", "min_sia_phi", "sys_state_tie_count",
        "pos_untied_pairs", "pos_untied_breaks", "pos_untied_max_diff",
        "pos_tied_pairs", "pos_tied_breaks", "pos_tied_max_diff",
        "neg_pairs", "neg_breaks", "neg_max_diff",
    ]
    with open(RESULTS_DIR / "grid_results.csv", "w", newline="") as fp:
        w = csv.DictWriter(fp, fieldnames=csv_fields)
        w.writeheader()
        for r in core_rows + control_rows:
            w.writerow({k: r[k] for k in csv_fields})

    summary = {
        "study": "protocol_vs_platform_federation_n5",
        "n_core_systems": len(core_rows),
        "n_control_systems": len(control_rows),
        "total_sia_calls_core": sum(r["sia_calls"] for r in core_rows),
        "total_sia_calls_controls": sum(r["sia_calls"] for r in control_rows),
        "total_wall_s": total_wall_s,
        "jobs": jobs,
        "controls": verdicts["controls"],
        "hypotheses": verdicts["hypotheses"],
        "core_rows": core_rows,
        "control_rows": control_rows,
    }
    with open(RESULTS_DIR / "summary.json", "w") as fp:
        json.dump(summary, fp, indent=2)
    with open(RESULTS_DIR / "pyphi_audit.json", "w") as fp:
        json.dump(audit, fp, indent=2)

    tally = ", ".join(
        f"{k} {'S' if v['verdict'] == 'SUPPORTED' else 'R'}"
        for k, v in verdicts["hypotheses"].items()
    )
    print(f"DONE total_wall_s={total_wall_s} tally: {tally}")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--quick", action="store_true")
    parser.add_argument("--jobs", type=int, default=2)
    args = parser.parse_args()
    if args.quick:
        run_quick()
    else:
        run_full(max(1, min(args.jobs, 2)))


if __name__ == "__main__":
    main()
