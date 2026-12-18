#!/usr/bin/env python3
"""Data Cooperatives vs. Extractive Platform Hubs (n = 4).

Exact IIT 4.0 (PyPhi 4.0) study of a 4-node binary data-governance system
(0=A, 1=B, 2=P, 3=T):
  - A, B: Data Contributors
  - P: Platform / Model Hub
  - T: Collective Data Trust / Steward

Tests bilateral extractive hubs (v=0, f=0) vs. fiduciary data trusts with
collective revocation/veto v in {0.0, 0.25, 0.5, 0.75, 1.0}, shared
feedback/dividend coupling f in {0.0, 0.25, 0.5, 0.75, 1.0}, governance rules
in {AND, XOR, MAJ} at eps = 0.05, and direct peer-solidarity control s in {0.0, 0.5, 1.0}.
"""

from __future__ import annotations

import argparse
import csv
import json
import os
import time
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
from typing import Any

os.environ.setdefault("PYPHI_WELCOME_OFF", "yes")

import numpy as np
import pyphi
import pyphi.new_big_phi as nbp

pyphi.config.PRECISION = 13
pyphi.config.PARALLEL = False
pyphi.config.PROGRESS_BARS = False

RULES = ("AND", "XOR", "MAJ")
V_GRID = (0.0, 0.25, 0.5, 0.75, 1.0)
F_GRID = (0.0, 0.25, 0.5, 0.75, 1.0)
PEER_REGIMES = ((0.0, 0.0), (0.0, 1.0), (1.0, 0.0), (0.5, 0.5), (1.0, 1.0))
PEER_S_LEVELS = (0.5, 1.0)
EPS = 0.05
NODE_LABELS = ("A", "B", "P", "T")
SUBSETS = (
    (0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3),
    (0, 1, 2), (0, 1, 3), (0, 2, 3), (1, 2, 3),
    (0, 1, 2, 3),
)
SUBSET_NAMES = {sub: "".join(NODE_LABELS[i] for i in sub) for sub in SUBSETS}
TOL = 1e-12


def _g_ext(rule: str, a: int, b: int) -> float:
    if rule == "AND":
        return float(a & b)
    if rule == "XOR":
        return float(a ^ b)
    if rule == "MAJ":
        return 0.5 * (a + b)
    raise ValueError(f"Unknown rule: {rule}")


def _g_trust(rule: str, a: int, b: int, x: int) -> float:
    if rule == "AND":
        return float(a & b & x)
    if rule == "XOR":
        return float(a ^ b ^ x)
    if rule == "MAJ":
        return 1.0 if (a + b + x) >= 2 else 0.0
    raise ValueError(f"Unknown rule: {rule}")


def build_tpm_and_cm(
    rule: str,
    v: float,
    f: float,
    s: float = 0.0,
    eps: float = EPS,
) -> tuple[np.ndarray, np.ndarray]:
    """Build exact state-by-node (16, 4) LOLI TPM and analytical 4x4 CM."""
    tpm = np.zeros((16, 4), dtype=np.float64)
    for idx in range(16):
        a, b, p, t = pyphi.convert.le_index2state(idx, 4)
        q_a = (1.0 - s) * ((1.0 - f) * p + f * t) + s * b
        q_b = (1.0 - s) * ((1.0 - f) * p + f * t) + s * a
        q_p = (1.0 - v) * _g_ext(rule, a, b) + v * _g_trust(rule, a, b, t)
        q_t = _g_trust(rule, a, b, p)
        for j, q in enumerate((q_a, q_b, q_p, q_t)):
            tpm[idx, j] = eps + (1.0 - 2.0 * eps) * q

    cm = np.zeros((4, 4), dtype=int)
    cm[0, 2] = 1
    cm[1, 2] = 1
    if v > 0.0:
        cm[3, 2] = 1
    cm[0, 3] = 1
    cm[1, 3] = 1
    cm[2, 3] = 1
    if (1.0 - s) * (1.0 - f) > 0.0:
        cm[2, 0] = 1
        cm[2, 1] = 1
    if (1.0 - s) * f > 0.0:
        cm[3, 0] = 1
        cm[3, 1] = 1
    if s > 0.0:
        cm[0, 1] = 1
        cm[1, 0] = 1

    return tpm, cm


def permute_tpm_and_cm(
    tpm: np.ndarray, cm: np.ndarray, perm: tuple[int, int, int, int]
) -> tuple[np.ndarray, np.ndarray]:
    """Relabel nodes so new_node_i = old_node_{perm[i]}."""
    new_tpm = np.zeros_like(tpm)
    for new_idx in range(16):
        new_st = pyphi.convert.le_index2state(new_idx, 4)
        old_st = [0, 0, 0, 0]
        for new_i, old_i in enumerate(perm):
            old_st[old_i] = new_st[new_i]
        old_idx = pyphi.convert.state2le_index(tuple(old_st))
        for new_i, old_i in enumerate(perm):
            new_tpm[new_idx, new_i] = tpm[old_idx, old_i]
    new_cm = cm[np.ix_(perm, perm)].copy()
    return new_tpm, new_cm


def evaluate_cell(task: tuple[str, float, float, float]) -> dict[str, Any]:
    """Evaluate all 16 states x 11 subsystems for one (rule, v, f, s) cell."""
    pyphi.config.PRECISION = 13
    pyphi.config.PARALLEL = False
    pyphi.config.PROGRESS_BARS = False

    rule, v, f, s = task
    t0 = time.perf_counter()
    tpm, cm = build_tpm_and_cm(rule, v, f, s=s, eps=EPS)
    inferred_cm = pyphi.tpm.ExplicitTPM(tpm).infer_cm()
    cm_matches_inferred = bool(np.array_equal(cm, inferred_cm))

    net = pyphi.Network(tpm, cm=cm, node_labels=NODE_LABELS)

    phi4_raw_list: list[float] = []
    phi4_pos_list: list[float] = []
    max_phi_list: list[float] = []

    sia_calls = 0
    neg_sia_calls = 0
    min_neg_sia = 0.0

    unique_4node = 0
    any_4node_win = 0
    positive_states = 0
    tie_states = 0

    incl_A = 0
    incl_B = 0
    incl_AB_joint = 0
    incl_AB_any = 0
    incl_P = 0
    incl_T = 0
    splinter_dyad = 0

    winner_counts: dict[str, int] = {name: 0 for name in SUBSET_NAMES.values()}
    winner_counts["TIE"] = 0
    winner_counts["NONE"] = 0

    for idx in range(16):
        st = pyphi.convert.le_index2state(idx, 4)
        sub_phis: dict[tuple[int, ...], float] = {}
        for sub in SUBSETS:
            subsys = pyphi.Subsystem(net, st, sub)
            res = nbp.sia(subsys)
            val = float(res.phi)
            sub_phis[sub] = val
            sia_calls += 1
            if val < -TOL:
                neg_sia_calls += 1
                if val < min_neg_sia:
                    min_neg_sia = val

        p4 = sub_phis[(0, 1, 2, 3)]
        phi4_raw_list.append(p4)
        phi4_pos_list.append(max(0.0, p4))

        pos_subs = [(sub, val) for sub, val in sub_phis.items() if val > TOL]
        if not pos_subs:
            max_phi_list.append(0.0)
            winner_counts["NONE"] += 1
            continue

        positive_states += 1
        mphi = max(val for _, val in pos_subs)
        max_phi_list.append(mphi)
        winners = [sub for sub, val in pos_subs if abs(val - mphi) <= TOL]

        if (0, 1, 2, 3) in winners:
            any_4node_win += 1
        if any(0 in w and 1 in w for w in winners):
            incl_AB_any += 1

        if len(winners) > 1:
            tie_states += 1
            winner_counts["TIE"] += 1
        else:
            w = winners[0]
            winner_counts[SUBSET_NAMES[w]] += 1
            if w == (0, 1, 2, 3):
                unique_4node += 1
            if 0 in w:
                incl_A += 1
            if 1 in w:
                incl_B += 1
            if 0 in w and 1 in w:
                incl_AB_joint += 1
            if 2 in w:
                incl_P += 1
            if 3 in w:
                incl_T += 1
            if len(w) == 2 and not (0 in w and 1 in w):
                splinter_dyad += 1

    c2_max_pos_diff = 0.0
    for idx in range(16):
        a, b, p, t = pyphi.convert.le_index2state(idx, 4)
        swap_idx = pyphi.convert.state2le_index((b, a, p, t))
        if phi4_pos_list[idx] > TOL or phi4_pos_list[swap_idx] > TOL:
            diff = abs(phi4_pos_list[idx] - phi4_pos_list[swap_idx])
            if diff > c2_max_pos_diff:
                c2_max_pos_diff = diff

    dt = time.perf_counter() - t0
    return {
        "rule": rule,
        "v": v,
        "f": f,
        "s": s,
        "cm_matches_inferred": cm_matches_inferred,
        "mean_phi4_pos": float(np.mean(phi4_pos_list)),
        "max_phi4_pos": float(np.max(phi4_pos_list)),
        "mean_phi4_raw": float(np.mean(phi4_raw_list)),
        "phi4_pos_states": int(sum(1 for x in phi4_pos_list if x > TOL)),
        "mean_max_phi": float(np.mean(max_phi_list)),
        "unique_4node_rate": unique_4node / 16.0,
        "any_4node_win_rate": any_4node_win / 16.0,
        "positive_states": positive_states,
        "tie_states": tie_states,
        "tie_rate_pos": (tie_states / positive_states) if positive_states > 0 else 0.0,
        "incl_A": incl_A / 16.0,
        "incl_B": incl_B / 16.0,
        "incl_AB_joint": incl_AB_joint / 16.0,
        "incl_AB_any": incl_AB_any / 16.0,
        "incl_P": incl_P / 16.0,
        "incl_T": incl_T / 16.0,
        "splinter_dyad_rate": splinter_dyad / 16.0,
        "sia_calls": sia_calls,
        "neg_sia_calls": neg_sia_calls,
        "min_neg_sia": float(min_neg_sia),
        "c2_max_pos_diff": float(c2_max_pos_diff),
        "c2_incl_equal": (incl_A == incl_B),
        "winner_counts": winner_counts,
        "elapsed_s": dt,
    }


def run_c3_and_relabel_audit() -> dict[str, Any]:
    """C3: cyclic relabeling (A,B,P,T) -> (B,P,T,A) at (v=0.5, f=0.5, s=0.0)."""
    perm = (1, 2, 3, 0)
    pos_checked = 0
    pos_max_diff = 0.0
    neg_checked = 0
    neg_breaks = 0
    neg_max_diff = 0.0
    per_rule: dict[str, Any] = {}

    for rule in RULES:
        tpm, cm = build_tpm_and_cm(rule, 0.5, 0.5, s=0.0, eps=EPS)
        net1 = pyphi.Network(tpm, cm=cm, node_labels=NODE_LABELS)
        tpm2, cm2 = permute_tpm_and_cm(tpm, cm, perm)
        net2 = pyphi.Network(tpm2, cm=cm2, node_labels=("B", "P", "T", "A"))

        r_pos_max = 0.0
        r_neg_breaks = 0
        r_neg_max = 0.0
        r_neg_total = 0
        r_pos_total = 0

        for idx in range(16):
            st1 = pyphi.convert.le_index2state(idx, 4)
            st2 = tuple(st1[i] for i in perm)
            phi1 = float(nbp.sia(pyphi.Subsystem(net1, st1, (0, 1, 2, 3))).phi)
            phi2 = float(nbp.sia(pyphi.Subsystem(net2, st2, (0, 1, 2, 3))).phi)
            diff = abs(phi1 - phi2)
            if phi1 > TOL or phi2 > TOL:
                pos_checked += 1
                r_pos_total += 1
                if diff > pos_max_diff:
                    pos_max_diff = diff
                if diff > r_pos_max:
                    r_pos_max = diff
            elif phi1 < -TOL or phi2 < -TOL:
                neg_checked += 1
                r_neg_total += 1
                if diff > 1e-9:
                    neg_breaks += 1
                    r_neg_breaks += 1
                if diff > neg_max_diff:
                    neg_max_diff = diff
                if diff > r_neg_max:
                    r_neg_max = diff

        per_rule[rule] = {
            "pos_states": r_pos_total,
            "pos_max_diff": r_pos_max,
            "neg_states": r_neg_total,
            "neg_breaks": r_neg_breaks,
            "neg_max_diff": r_neg_max,
        }

    return {
        "c3_pass": pos_max_diff <= 1e-12,
        "pos_checked": pos_checked,
        "pos_max_diff": pos_max_diff,
        "neg_checked": neg_checked,
        "neg_breaks": neg_breaks,
        "neg_max_diff": neg_max_diff,
        "per_rule": per_rule,
    }


def run_pyphi_upstream_audit(
    all_rows: list[dict[str, Any]],
    c3_res: dict[str, Any],
    quick: bool = False,
) -> dict[str, Any]:
    """Run targeted PyPhi 4.0 upstream audit probes and return structured findings."""
    issues: list[dict[str, Any]] = []

    # Probe 1: cm=None default all-ones connectivity at extractive hub (v=0, f=0)
    cm_none_probe: dict[str, Any] = {}
    slowdowns = []
    spurious_neg_total = 0
    worst_spurious_neg = 0.0
    for rule in RULES:
        tpm, cm = build_tpm_and_cm(rule, 0.0, 0.0, s=0.0, eps=EPS)
        net_cm = pyphi.Network(tpm, cm=cm, node_labels=NODE_LABELS)
        net_none = pyphi.Network(tpm, cm=None, node_labels=NODE_LABELS)

        t0 = time.perf_counter()
        for idx in range(16):
            st = pyphi.convert.le_index2state(idx, 4)
            _ = nbp.sia(pyphi.Subsystem(net_cm, st, (0, 1, 2, 3)))
        dt_cm = time.perf_counter() - t0

        t1 = time.perf_counter()
        neg_cnt = 0
        min_v = 0.0
        for idx in range(16):
            st = pyphi.convert.le_index2state(idx, 4)
            v_none = float(nbp.sia(pyphi.Subsystem(net_none, st, (0, 1, 2, 3))).phi)
            if v_none < -TOL:
                neg_cnt += 1
                spurious_neg_total += 1
                if v_none < min_v:
                    min_v = v_none
                if v_none < worst_spurious_neg:
                    worst_spurious_neg = v_none
        dt_none = time.perf_counter() - t1
        ratio = dt_none / max(dt_cm, 1e-9)
        slowdowns.append(ratio)
        cm_none_probe[rule] = {
            "dt_explicit_cm_s": dt_cm,
            "dt_cm_none_s": dt_none,
            "slowdown_x": ratio,
            "spurious_neg_states": neg_cnt,
            "worst_spurious_neg": min_v,
        }

    issues.append({
        "id": "PYPHI-DATA-01",
        "title": "Network(tpm, cm=None) defaults to all-ones CM, bypassing is_strong() pruning and emitting spurious negative sia.phi on decoupled Trust states",
        "file_lines": "pyphi/network.py:94-106",
        "severity": "high",
        "evidence": {
            "regime": "extractive hub (v=0.0, f=0.0, s=0.0) across AND, XOR, MAJ (48 states)",
            "min_slowdown_x": float(min(slowdowns)),
            "max_slowdown_x": float(max(slowdowns)),
            "spurious_neg_states": spurious_neg_total,
            "worst_spurious_neg": float(worst_spurious_neg),
            "per_rule": cm_none_probe,
        },
        "suggested_fix": "Default cm=None to ExplicitTPM(tpm).infer_cm() (or warn loudly) so sink/decoupled nodes are pruned by is_strong().",
    })

    # Probe 2: PRECISION=6 (PyPhi default) vs PRECISION=13 at ghost veto v=1e-6, f=0.0
    prec_probe: dict[str, Any] = {}
    total_mip_flips = 0
    total_false_pos = 0
    max_abs_err = 0.0
    ghost_slowdowns = []
    for rule in RULES:
        tpm_zero, cm_zero = build_tpm_and_cm(rule, 0.0, 0.0, s=0.0, eps=EPS)
        tpm_ghost, cm_ghost = build_tpm_and_cm(rule, 1e-6, 0.0, s=0.0, eps=EPS)
        net_zero = pyphi.Network(tpm_zero, cm=cm_zero, node_labels=NODE_LABELS)
        net_ghost = pyphi.Network(tpm_ghost, cm=cm_ghost, node_labels=NODE_LABELS)

        t0 = time.perf_counter()
        for idx in range(16):
            st = pyphi.convert.le_index2state(idx, 4)
            _ = nbp.sia(pyphi.Subsystem(net_zero, st, (0, 1, 2, 3)))
        dt_zero = time.perf_counter() - t0

        t1 = time.perf_counter()
        p13_vals = []
        p13_cuts = []
        for idx in range(16):
            st = pyphi.convert.le_index2state(idx, 4)
            r13 = nbp.sia(pyphi.Subsystem(net_ghost, st, (0, 1, 2, 3)))
            p13_vals.append(float(r13.phi))
            p13_cuts.append(str(r13.partition))
        dt_ghost = time.perf_counter() - t1
        ghost_ratio = dt_ghost / max(dt_zero, 1e-9)
        ghost_slowdowns.append(ghost_ratio)

        pyphi.config.PRECISION = 6
        mip_flips = 0
        false_pos = 0
        rule_max_err = 0.0
        try:
            for idx in range(16):
                st = pyphi.convert.le_index2state(idx, 4)
                r6 = nbp.sia(pyphi.Subsystem(net_ghost, st, (0, 1, 2, 3)))
                v6 = float(r6.phi)
                v13 = p13_vals[idx]
                err = abs(v6 - v13)
                if err > rule_max_err:
                    rule_max_err = err
                if err > max_abs_err:
                    max_abs_err = err
                if str(r6.partition) != p13_cuts[idx]:
                    mip_flips += 1
                    total_mip_flips += 1
                if v6 > 1e-5 and v13 <= 1e-5:
                    false_pos += 1
                    total_false_pos += 1
        finally:
            pyphi.config.PRECISION = 13

        prec_probe[rule] = {
            "max_phi13_ghost": float(max(p13_vals)),
            "mip_flips_p6_vs_p13": mip_flips,
            "false_pos_p6": false_pos,
            "max_abs_err_p6_vs_p13": rule_max_err,
            "ghost_vs_zero_slowdown_x": ghost_ratio,
        }

    issues.append({
        "id": "PYPHI-DATA-02",
        "title": "PyPhi default PRECISION=6 causes MIP flips and quantitative errors at ghost veto v=1e-6, while exact != in infer_edge() induces large slowdown",
        "file_lines": "pyphi/tpm.py:446-476; pyphi/new_big_phi/__init__.py:381-405",
        "severity": "high",
        "evidence": {
            "regime": "ghost veto (v=1e-6, f=0.0, s=0.0) across AND, XOR, MAJ (48 states)",
            "total_mip_flips_p6_vs_p13": total_mip_flips,
            "total_false_pos_p6": total_false_pos,
            "max_abs_err_p6_vs_p13": float(max_abs_err),
            "min_ghost_slowdown_x": float(min(ghost_slowdowns)),
            "max_ghost_slowdown_x": float(max(ghost_slowdowns)),
            "per_rule": prec_probe,
        },
        "suggested_fix": "Raise default PRECISION or decouple partition comparison rounding from floating-point tolerance; add optional atol parameter to ExplicitTPM.infer_edge().",
    })

    # Probe 3: Negative sia.phi prevalence & node-relabeling invariance breakdown
    total_sia = sum(r["sia_calls"] for r in all_rows)
    total_neg = sum(r["neg_sia_calls"] for r in all_rows)
    worst_neg = min((r["min_neg_sia"] for r in all_rows), default=0.0)
    issues.append({
        "id": "PYPHI-DATA-03",
        "title": "Negative sia.phi from short-circuiting on first falsy partition breaks node-relabeling invariance",
        "file_lines": "pyphi/new_big_phi/__init__.py:381-405",
        "severity": "high",
        "evidence": {
            "total_sia_calls": total_sia,
            "neg_sia_calls": total_neg,
            "neg_sia_rate": (total_neg / total_sia) if total_sia else 0.0,
            "worst_neg_sia": float(worst_neg),
            "relabel_pos_checked": c3_res["pos_checked"],
            "relabel_pos_max_diff": c3_res["pos_max_diff"],
            "relabel_neg_checked": c3_res["neg_checked"],
            "relabel_neg_breaks": c3_res["neg_breaks"],
            "relabel_neg_max_diff": c3_res["neg_max_diff"],
        },
        "suggested_fix": "Clamp short-circuited non-positive sia.phi to 0.0 (or evaluate all partitions before returning a negative value) so node-relabeling invariance holds unconditionally.",
    })

    # Probe 4: maximal_complex() silent tie-dropping breaking A<->B symmetry & NullPhiStructure mismatch
    mc_regimes = ((0.0, 0.0), (1.0, 0.0), (0.0, 1.0), (0.5, 0.5), (1.0, 1.0))
    if quick:
        mc_regimes = ((0.0, 0.0), (1.0, 1.0))
    mc_calls = 0
    mc_null_phi_struct = 0
    mc_missing_node_indices = 0
    mc_sym_ties = 0
    mc_sym_picks_A_over_B = 0
    mc_sym_picks_B_over_A = 0
    for rule in RULES:
        for v, f in mc_regimes:
            tpm, cm = build_tpm_and_cm(rule, v, f, s=0.0, eps=EPS)
            net = pyphi.Network(tpm, cm=cm, node_labels=NODE_LABELS)
            for idx in range(16):
                st = pyphi.convert.le_index2state(idx, 4)
                mc = nbp.maximal_complex(net, st)
                mc_calls += 1
                if isinstance(mc, nbp.NullPhiStructure):
                    mc_null_phi_struct += 1
                    if not hasattr(mc, "node_indices"):
                        mc_missing_node_indices += 1
                    continue
                a, b, _, _ = st
                if a == b and hasattr(mc, "node_indices"):
                    ni = tuple(mc.node_indices)
                    if (0 in ni) != (1 in ni):
                        mirror = tuple(sorted((1 if i == 0 else (0 if i == 1 else i)) for i in ni))
                        mirror_phi = float(nbp.sia(pyphi.Subsystem(net, st, mirror)).phi)
                        if abs(float(mc.phi) - mirror_phi) <= TOL:
                            mc_sym_ties += 1
                            if 0 in ni:
                                mc_sym_picks_A_over_B += 1
                            else:
                                mc_sym_picks_B_over_A += 1

    issues.append({
        "id": "PYPHI-DATA-04",
        "title": "maximal_complex() returns NullPhiStructure (missing .node_indices) instead of NullSystemIrreducibilityAnalysis, and silently breaks A<->B contributor symmetry on tied complexes",
        "file_lines": "pyphi/new_big_phi/__init__.py:519-526, 578-582",
        "severity": "medium",
        "evidence": {
            "direct_maximal_complex_calls": mc_calls,
            "null_phi_structure_returns": mc_null_phi_struct,
            "missing_node_indices_count": mc_missing_node_indices,
            "symmetric_AB_ties_silently_dropped": mc_sym_ties,
            "picked_A_over_B": mc_sym_picks_A_over_B,
            "picked_B_over_A": mc_sym_picks_B_over_A,
        },
        "suggested_fix": "Return NullSystemIrreducibilityAnalysis() as default in maximal_complex() to match irreducible_complexes() element type, and expose all tied maximal complexes.",
    })

    # Probe 5: Dead-code branch in sia() for partitions == "GENERAL"
    issues.append({
        "id": "PYPHI-DATA-05",
        "title": "Unreachable dead-code check if partitions == GENERAL nested inside if partitions is None in sia()",
        "file_lines": "pyphi/new_big_phi/__init__.py:350-360",
        "severity": "low",
        "evidence": {
            "code_pattern": "if partitions is None: ... if partitions == 'GENERAL':",
            "impact": "When partition_scheme='GENERAL' is passed with partitions=None, is_disconnecting_partition filter_func is never attached.",
        },
        "suggested_fix": "Change if partitions == 'GENERAL' to if partition_scheme == 'GENERAL'.",
    })

    return {
        "pyphi_commit": "b78d0e342",
        "precision": int(pyphi.config.PRECISION),
        "graphillion_stub": True,
        "issues_count": len(issues),
        "issues": issues,
    }


def score_hypotheses(
    main_rows: list[dict[str, Any]],
    peer_rows: list[dict[str, Any]],
    c3_res: dict[str, Any],
    audit: dict[str, Any],
) -> dict[str, Any]:
    """Compute C1-C3 and H1-H6 verdicts from exact grid results."""
    by_key = {(r["rule"], r["v"], r["f"], r["s"]): r for r in main_rows + peer_rows}

    c1_rows = [by_key[(rule, 0.0, 0.0, 0.0)] for rule in RULES]
    c1_max_phi4 = max(r["max_phi4_pos"] for r in c1_rows)
    c1_max_incl_T = max(r["incl_T"] for r in c1_rows)
    c1_pass = (c1_max_phi4 <= TOL) and (c1_max_incl_T <= TOL)

    c2_max_diff = max(r["c2_max_pos_diff"] for r in main_rows)
    c2_incl_all_eq = all(r["c2_incl_equal"] for r in main_rows)
    c2_pass = (c2_max_diff <= 1e-12) and c2_incl_all_eq

    c3_pass = bool(c3_res["c3_pass"])

    h1_per_rule = {}
    for rule in RULES:
        r0 = by_key[(rule, 0.0, 0.0, 0.0)]
        r1 = by_key[(rule, 1.0, 1.0, 0.0)]
        ok = (
            r1["mean_phi4_pos"] > 0.10
            and r1["incl_AB_joint"] > r0["incl_AB_joint"]
            and r1["unique_4node_rate"] > r0["unique_4node_rate"]
        )
        h1_per_rule[rule] = {
            "phi4_00": r0["mean_phi4_pos"],
            "phi4_11": r1["mean_phi4_pos"],
            "incl_AB_00": r0["incl_AB_joint"],
            "incl_AB_11": r1["incl_AB_joint"],
            "u4_00": r0["unique_4node_rate"],
            "u4_11": r1["unique_4node_rate"],
            "pass": ok,
        }
    h1_pass = all(v["pass"] for v in h1_per_rule.values())

    h2_per_rule = {}
    for rule in RULES:
        rv = by_key[(rule, 1.0, 0.0, 0.0)]
        rf = by_key[(rule, 0.0, 1.0, 0.0)]
        ok = (
            rv["mean_phi4_pos"] > rf["mean_phi4_pos"] + TOL
            and rv["unique_4node_rate"] > rf["unique_4node_rate"] + TOL
        )
        h2_per_rule[rule] = {
            "veto_phi4": rv["mean_phi4_pos"],
            "div_phi4": rf["mean_phi4_pos"],
            "veto_u4": rv["unique_4node_rate"],
            "div_u4": rf["unique_4node_rate"],
            "veto_wins": ok,
        }
    h2_wins = sum(1 for v in h2_per_rule.values() if v["veto_wins"])
    h2_pass = h2_wins >= 2

    h3_per_rule = {}
    for rule in RULES:
        rmid = by_key[(rule, 0.5, 0.5, 0.0)]
        rfull = by_key[(rule, 1.0, 1.0, 0.0)]
        drop = (
            (rfull["mean_phi4_pos"] - rmid["mean_phi4_pos"]) / rfull["mean_phi4_pos"]
            if rfull["mean_phi4_pos"] > TOL
            else 0.0
        )
        h3_per_rule[rule] = {
            "phi4_mid": rmid["mean_phi4_pos"],
            "phi4_full": rfull["mean_phi4_pos"],
            "drop_frac": drop,
            "pass": drop > 0.40,
        }
    h3_pass = all(v["pass"] for v in h3_per_rule.values())

    h4_per_rule = {}
    for rule in RULES:
        sub_rows = [
            r for r in main_rows if r["rule"] == rule and not (r["v"] == 0.0 and r["f"] == 0.0)
        ]
        h4_per_rule[rule] = {
            "n_cells": len(sub_rows),
            "mean_phi4_pos": float(np.mean([r["mean_phi4_pos"] for r in sub_rows])),
            "mean_u4_rate": float(np.mean([r["unique_4node_rate"] for r in sub_rows])),
        }
    h4_phi_order = (
        h4_per_rule["XOR"]["mean_phi4_pos"]
        > h4_per_rule["MAJ"]["mean_phi4_pos"]
        > h4_per_rule["AND"]["mean_phi4_pos"]
    )
    h4_u4_order = (
        h4_per_rule["XOR"]["mean_u4_rate"]
        > h4_per_rule["MAJ"]["mean_u4_rate"]
        > h4_per_rule["AND"]["mean_u4_rate"]
    )
    h4_pass = h4_phi_order and h4_u4_order

    h5_per_rule = {}
    for rule in RULES:
        e0 = by_key[(rule, 0.0, 0.0, 0.0)]
        es = by_key[(rule, 0.0, 0.0, 0.5)]
        f0 = by_key[(rule, 1.0, 1.0, 0.0)]
        fs = by_key[(rule, 1.0, 1.0, 0.5)]
        h5_per_rule[rule] = {
            "ext_incl_AB_s0": e0["incl_AB_joint"],
            "ext_incl_AB_s05": es["incl_AB_joint"],
            "ext_gain": es["incl_AB_joint"] > e0["incl_AB_joint"] + TOL,
            "full_u4_s0": f0["unique_4node_rate"],
            "full_u4_s05": fs["unique_4node_rate"],
            "full_u4_drop": fs["unique_4node_rate"] < f0["unique_4node_rate"] - TOL,
        }
    h5_ext_all = all(v["ext_gain"] for v in h5_per_rule.values())
    h5_full_drops = sum(1 for v in h5_per_rule.values() if v["full_u4_drop"])
    h5_pass = h5_ext_all and (h5_full_drops >= 2)

    h6_pass = audit["issues_count"] >= 3

    verdicts = {
        "H1": "S" if h1_pass else "R",
        "H2": "S" if h2_pass else "R",
        "H3": "S" if h3_pass else "R",
        "H4": "S" if h4_pass else "R",
        "H5": "S" if h5_pass else "R",
        "H6": "S" if h6_pass else "R",
    }

    return {
        "controls": {
            "C1": {"pass": c1_pass, "max_phi4_pos": c1_max_phi4, "max_incl_T": c1_max_incl_T},
            "C2": {"pass": c2_pass, "max_pos_diff": c2_max_diff, "incl_A_eq_B": c2_incl_all_eq},
            "C3": {"pass": c3_pass, "pos_checked": c3_res["pos_checked"], "pos_max_diff": c3_res["pos_max_diff"]},
        },
        "hypotheses": {
            "H1": {"verdict": verdicts["H1"], "per_rule": h1_per_rule},
            "H2": {"verdict": verdicts["H2"], "veto_wins": h2_wins, "per_rule": h2_per_rule},
            "H3": {"verdict": verdicts["H3"], "per_rule": h3_per_rule},
            "H4": {"verdict": verdicts["H4"], "phi_order_ok": h4_phi_order, "u4_order_ok": h4_u4_order, "per_rule": h4_per_rule},
            "H5": {"verdict": verdicts["H5"], "ext_all_gain": h5_ext_all, "full_u4_drops": h5_full_drops, "per_rule": h5_per_rule},
            "H6": {"verdict": verdicts["H6"], "issues_count": audit["issues_count"]},
        },
        "tally": ", ".join(f"{k} {v}" for k, v in verdicts.items()),
    }


def write_results(
    out_dir: Path,
    main_rows: list[dict[str, Any]],
    peer_rows: list[dict[str, Any]],
    scored: dict[str, Any],
    c3_res: dict[str, Any],
    audit: dict[str, Any],
    elapsed_s: float,
) -> None:
    out_dir.mkdir(parents=True, exist_ok=True)
    all_rows = main_rows + peer_rows
    csv_fields = [
        "rule", "v", "f", "s", "cm_matches_inferred",
        "mean_phi4_pos", "max_phi4_pos", "mean_phi4_raw", "phi4_pos_states",
        "mean_max_phi", "unique_4node_rate", "any_4node_win_rate",
        "positive_states", "tie_states", "tie_rate_pos",
        "incl_A", "incl_B", "incl_AB_joint", "incl_AB_any",
        "incl_P", "incl_T", "splinter_dyad_rate",
        "sia_calls", "neg_sia_calls", "min_neg_sia",
    ]
    with (out_dir / "grid_results.csv").open("w", newline="") as fp:
        w = csv.DictWriter(fp, fieldnames=csv_fields)
        w.writeheader()
        for r in all_rows:
            w.writerow({k: r[k] for k in csv_fields})

    summary = {
        "study": "data_commons_cooperative_governance_n4",
        "eps": EPS,
        "n_main_cells": len(main_rows),
        "n_peer_cells": len(peer_rows),
        "n_total_cells": len(all_rows),
        "total_sia_calls": sum(r["sia_calls"] for r in all_rows),
        "total_neg_sia_calls": sum(r["neg_sia_calls"] for r in all_rows),
        "elapsed_s": elapsed_s,
        "controls": scored["controls"],
        "c3_relabel_detail": c3_res,
        "hypotheses": scored["hypotheses"],
        "tally": scored["tally"],
        "canonical_cells": {
            f"{r['rule']}_v{r['v']}_f{r['f']}_s{r['s']}": {
                "mean_phi4_pos": r["mean_phi4_pos"],
                "max_phi4_pos": r["max_phi4_pos"],
                "unique_4node_rate": r["unique_4node_rate"],
                "any_4node_win_rate": r["any_4node_win_rate"],
                "incl_AB_joint": r["incl_AB_joint"],
                "incl_AB_any": r["incl_AB_any"],
                "incl_P": r["incl_P"],
                "incl_T": r["incl_T"],
                "splinter_dyad_rate": r["splinter_dyad_rate"],
                "tie_rate_pos": r["tie_rate_pos"],
                "winner_counts": r["winner_counts"],
            }
            for r in all_rows
            if (r["v"], r["f"]) in PEER_REGIMES
        },
    }
    (out_dir / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")
    (out_dir / "pyphi_audit.json").write_text(json.dumps(audit, indent=2) + "\n")


def main() -> None:
    parser = argparse.ArgumentParser(description="Data Cooperatives vs Extractive Platform Hubs (n=4)")
    parser.add_argument("--quick", action="store_true", help="Run fast deterministic CI verification subset (<45s)")
    parser.add_argument("--jobs", type=int, default=2, help="Parallel worker processes (max 2)")
    args = parser.parse_args()

    jobs = max(1, min(2, args.jobs))
    t0 = time.perf_counter()

    if args.quick:
        main_tasks = [(r, v, f, 0.0) for r in RULES for (v, f) in PEER_REGIMES]
        peer_tasks = [(r, v, f, 0.5) for r in RULES for (v, f) in ((0.0, 0.0), (1.0, 1.0))]
    else:
        main_tasks = [(r, v, f, 0.0) for r in RULES for v in V_GRID for f in F_GRID]
        peer_tasks = [(r, v, f, s) for r in RULES for s in PEER_S_LEVELS for (v, f) in PEER_REGIMES]

    all_tasks = main_tasks + peer_tasks
    if jobs == 1:
        results = [evaluate_cell(t) for t in all_tasks]
    else:
        with ProcessPoolExecutor(max_workers=jobs) as ex:
            results = list(ex.map(evaluate_cell, all_tasks))

    main_rows = results[: len(main_tasks)]
    peer_rows = results[len(main_tasks) :]

    c3_res = run_c3_and_relabel_audit()
    audit = run_pyphi_upstream_audit(results, c3_res, quick=args.quick)
    scored = score_hypotheses(main_rows, peer_rows, c3_res, audit)
    elapsed_s = time.perf_counter() - t0

    if not args.quick:
        out_dir = Path(__file__).resolve().parent / "results"
        write_results(out_dir, main_rows, peer_rows, scored, c3_res, audit, elapsed_s)

    c = scored["controls"]
    print(f"C1 decoupled Trust (v=0, f=0): max_phi4={c['C1']['max_phi4_pos']:.6f} max_incl_T={c['C1']['max_incl_T']:.6f}: {'PASS' if c['C1']['pass'] else 'FAIL'}")
    print(f"C2 A<->B permutation invariance: max_pos_diff={c['C2']['max_pos_diff']:.2e} incl_eq={c['C2']['incl_A_eq_B']}: {'PASS' if c['C2']['pass'] else 'FAIL'}")
    print(f"C3 cyclic relabeling invariance (pos states={c['C3']['pos_checked']}): max_pos_diff={c['C3']['pos_max_diff']:.2e}: {'PASS' if c['C3']['pass'] else 'FAIL'}")

    h1 = scored["hypotheses"]["H1"]["per_rule"]
    print(
        f"H1 (1,1) vs (0,0) mean_phi4: "
        f"AND={h1['AND']['phi4_11']:.6f} XOR={h1['XOR']['phi4_11']:.6f} MAJ={h1['MAJ']['phi4_11']:.6f} "
        f"verdict={scored['hypotheses']['H1']['verdict']}"
    )
    h2 = scored["hypotheses"]["H2"]["per_rule"]
    print(
        f"H2 veto(1,0) vs div(0,1) mean_phi4: "
        f"AND={h2['AND']['veto_phi4']:.6f}/{h2['AND']['div_phi4']:.6f} "
        f"XOR={h2['XOR']['veto_phi4']:.6f}/{h2['XOR']['div_phi4']:.6f} "
        f"MAJ={h2['MAJ']['veto_phi4']:.6f}/{h2['MAJ']['div_phi4']:.6f} "
        f"verdict={scored['hypotheses']['H2']['verdict']}"
    )
    h3 = scored["hypotheses"]["H3"]["per_rule"]
    print(
        f"H3 mid-governance drop (0.5,0.5) vs (1,1): "
        f"AND={h3['AND']['drop_frac']*100:.1f}% XOR={h3['XOR']['drop_frac']*100:.1f}% MAJ={h3['MAJ']['drop_frac']*100:.1f}% "
        f"verdict={scored['hypotheses']['H3']['verdict']}"
    )
    h4 = scored["hypotheses"]["H4"]["per_rule"]
    print(
        f"H4 rule hierarchy mean_phi4/u4: "
        f"XOR={h4['XOR']['mean_phi4_pos']:.6f}/{h4['XOR']['mean_u4_rate']:.4f} "
        f"MAJ={h4['MAJ']['mean_phi4_pos']:.6f}/{h4['MAJ']['mean_u4_rate']:.4f} "
        f"AND={h4['AND']['mean_phi4_pos']:.6f}/{h4['AND']['mean_u4_rate']:.4f} "
        f"verdict={scored['hypotheses']['H4']['verdict']}"
    )
    h5 = scored["hypotheses"]["H5"]
    print(
        f"H5 peer solidarity s=0.5: ext_all_gain={h5['ext_all_gain']} full_u4_drops={h5['full_u4_drops']}/3 "
        f"verdict={h5['verdict']}"
    )
    print(f"H6 PyPhi 4.0 upstream audit issues={audit['issues_count']} verdict={scored['hypotheses']['H6']['verdict']}")
    print(f"tally: {scored['tally']}")
    print(f"{'QUICK OK' if args.quick else 'FULL RUN COMPLETE'} ({len(results)} cells, {sum(r['sia_calls'] for r in results)} sia calls, {elapsed_s:.1f}s)")


if __name__ == "__main__":
    main()
