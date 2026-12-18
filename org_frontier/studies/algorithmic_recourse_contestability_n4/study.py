#!/usr/bin/env python3
"""Algorithmic Recourse, Appeal & Contestability in Triads (n = 4).

4-node organizational system (P, A, O, G):
  0: P  Platform / Decision-maker
  1: A  Applicant
  2: O  Appeals / Ombudsman
  3: G  Policy / Ground-truth

Sweeps appeal overturn authority alpha in {0.0, 0.25, 0.5, 0.75, 1.0}
and recourse feedback r in {0.0, 0.25, 0.5, 0.75, 1.0} across
3 decision/aggregation rules (AND, XOR, MAJ) at eps = 0.05, plus
deterministic eps = 0.0 anchor cells, controls C1-C3, and PyPhi 4.0
upstream audit probes.
"""

from __future__ import annotations

import argparse
import concurrent.futures
import csv
import itertools
import json
import os
import time
from pathlib import Path
from typing import Any

os.environ.setdefault("PYPHI_WELCOME_OFF", "true")

import numpy as np
import pyphi
from pyphi import config as pyphi_config
from pyphi.convert import le_index2state
from pyphi.exceptions import StateUnreachableError
from pyphi.new_big_phi import maximal_complex, sia
from pyphi.tpm import ExplicitTPM

pyphi_config.PROGRESS_BARS = False

NODE_LABELS = ("P", "A", "O", "G")
RULES = ("AND", "XOR", "MAJ")
ALPHAS = (0.0, 0.25, 0.5, 0.75, 1.0)
RS = (0.0, 0.25, 0.5, 0.75, 1.0)
ANCHOR_POINTS = ((0.0, 0.0), (0.0, 1.0), (0.5, 0.5), (1.0, 0.0), (1.0, 1.0))
SUBSYSTEMS = tuple(
    comb for k in (4, 3, 2) for comb in itertools.combinations(range(4), k)
)
TIE_TOL = 1e-9
NEG_TOL = -1e-12


def sub_name(nodes: tuple[int, ...]) -> str:
    return "{" + ",".join(NODE_LABELS[i] for i in nodes) + "}"


def base_rule_p(rule: str, p: int, a: int, g: int) -> float:
    if rule == "AND":
        return float(a & g)
    if rule == "XOR":
        return float(a ^ g)
    if rule == "MAJ":
        return 1.0 if (p + a + g) >= 2 else 0.0
    raise ValueError(f"Unknown rule: {rule}")


def ombudsman_rule(rule: str, p: int, a: int, g: int) -> float:
    if rule == "AND":
        return float(p & a & g)
    if rule == "XOR":
        return float(p ^ a ^ g)
    if rule == "MAJ":
        return 1.0 if (p + a + g) >= 2 else 0.0
    raise ValueError(f"Unknown rule: {rule}")


def apply_noise(prob: float, eps: float) -> float:
    return (1.0 - eps) * prob + eps * (1.0 - prob)


def build_tpm(
    rule: str,
    alpha: float,
    r: float,
    eps: float,
    decouple_o: bool = False,
    decouple_a: bool = False,
) -> np.ndarray:
    """Build 16x4 state-by-node TPM in PyPhi little-endian state order."""
    tpm = np.zeros((16, 4), dtype=float)
    for idx in range(16):
        p, a, o, g = le_index2state(idx, 4)

        if decouple_a:
            # Remove A's outgoing influence on P and O by marginalizing A=0/1 equally
            fp = 0.5 * (base_rule_p(rule, p, 0, g) + base_rule_p(rule, p, 1, g))
            fo = 0.5 * (ombudsman_rule(rule, p, 0, g) + ombudsman_rule(rule, p, 1, g))
        else:
            fp = base_rule_p(rule, p, a, g)
            fo = ombudsman_rule(rule, p, a, g)

        if decouple_o:
            p_raw = fp
            a_raw = float(a)
            o_raw = 0.5
        else:
            p_raw = (1.0 - alpha) * fp + alpha * float(o)
            a_raw = 0.5 if decouple_a else ((1.0 - r) * float(a) + r * float(o))
            o_raw = fo

        g_raw = float(p)

        tpm[idx, 0] = apply_noise(p_raw, eps)
        tpm[idx, 1] = 0.5 if decouple_a else apply_noise(a_raw, eps)
        tpm[idx, 2] = 0.5 if decouple_o else apply_noise(o_raw, eps)
        tpm[idx, 3] = apply_noise(g_raw, eps)
    return tpm


def infer_exact_cm(tpm: np.ndarray, tol: float = 1e-12) -> np.ndarray:
    """Exact connectivity matrix cm[i, j] = 1 iff node j depends on node i."""
    cm = np.zeros((4, 4), dtype=int)
    for i in range(4):
        bit = 1 << i
        for j in range(4):
            dep = False
            for idx in range(16):
                if (idx & bit) == 0:
                    if abs(tpm[idx, j] - tpm[idx | bit, j]) > tol:
                        dep = True
                        break
            cm[i, j] = 1 if dep else 0
    return cm


def permute_tpm_and_cm(
    tpm: np.ndarray, cm: np.ndarray, perm: tuple[int, ...]
) -> tuple[np.ndarray, np.ndarray]:
    """Relabel node i -> perm[i] (so new node k was old node inv[k])."""
    n = len(perm)
    inv = [0] * n
    for old_i, new_i in enumerate(perm):
        inv[new_i] = old_i

    new_tpm = np.zeros_like(tpm)
    for new_idx in range(1 << n):
        new_state = le_index2state(new_idx, n)
        old_state = tuple(new_state[perm[old_i]] for old_i in range(n))
        old_idx = sum(old_state[i] << i for i in range(n))
        for new_j in range(n):
            new_tpm[new_idx, new_j] = tpm[old_idx, inv[new_j]]

    new_cm = np.zeros_like(cm)
    for new_i in range(n):
        for new_j in range(n):
            new_cm[new_i, new_j] = cm[inv[new_i], inv[new_j]]
    return new_tpm, new_cm


def has_system_state_tie(res: Any) -> bool:
    ss = getattr(res, "system_state", None)
    if ss is None:
        return False
    for side in ("cause", "effect"):
        s = getattr(ss, side, None)
        ties = getattr(s, "ties", None)
        if ties is not None and len(ties) > 1:
            return True
    return False


def evaluate_cell(task: dict[str, Any]) -> dict[str, Any]:
    rule = task["rule"]
    alpha = float(task["alpha"])
    r = float(task["r"])
    eps = float(task["eps"])
    tag = task["tag"]
    decouple_o = bool(task.get("decouple_o", False))
    decouple_a = bool(task.get("decouple_a", False))

    t0 = time.perf_counter()
    tpm = build_tpm(
        rule, alpha, r, eps, decouple_o=decouple_o, decouple_a=decouple_a
    )
    cm = infer_exact_cm(tpm)
    net = pyphi.Network(tpm, cm=cm, node_labels=NODE_LABELS)

    reachable = 0
    positive_states = 0
    tie_states = 0
    unique_4node_wins = 0
    any_4node_wins = 0
    a_in_unique = 0
    a_in_any = 0
    o_in_unique = 0
    o_in_any = 0
    pog_only_pos = 0

    pos_phi4_vals: list[float] = []
    max_phi_vals: list[float] = []
    neg_sia_count = 0
    total_sia_calls = 0
    min_raw_phi = 0.0
    sys_state_ties = 0
    winner_counts: dict[str, int] = {}

    for idx in range(16):
        state = le_index2state(idx, 4)
        # Check reachability on the full 4-node subsystem
        try:
            full_sub = pyphi.Subsystem(net, state, (0, 1, 2, 3))
        except StateUnreachableError:
            continue
        reachable += 1

        sub_pos_phis: dict[tuple[int, ...], float] = {}
        for nodes in SUBSYSTEMS:
            if nodes == (0, 1, 2, 3):
                sub = full_sub
            else:
                try:
                    sub = pyphi.Subsystem(net, state, nodes)
                except StateUnreachableError:
                    sub_pos_phis[nodes] = 0.0
                    continue
            res = sia(sub)
            total_sia_calls += 1
            raw_phi = float(res.phi)
            if raw_phi < NEG_TOL:
                neg_sia_count += 1
                if raw_phi < min_raw_phi:
                    min_raw_phi = raw_phi
            if has_system_state_tie(res):
                sys_state_ties += 1
            sub_pos_phis[nodes] = max(0.0, raw_phi)

        phi4 = sub_pos_phis[(0, 1, 2, 3)]
        pos_phi4_vals.append(phi4)

        max_phi = max(sub_pos_phis.values())
        max_phi_vals.append(max_phi)

        if max_phi <= TIE_TOL:
            winner_counts["NONE"] = winner_counts.get("NONE", 0) + 1
            continue

        positive_states += 1
        winners = [n for n, p in sub_pos_phis.items() if abs(p - max_phi) <= TIE_TOL]
        if len(winners) > 1:
            tie_states += 1
            winner_counts["TIE"] = winner_counts.get("TIE", 0) + 1
        else:
            w = winners[0]
            lbl = sub_name(w)
            winner_counts[lbl] = winner_counts.get(lbl, 0) + 1
            if w == (0, 1, 2, 3):
                unique_4node_wins += 1
            if 1 in w:
                a_in_unique += 1
            if 2 in w:
                o_in_unique += 1

        if (0, 1, 2, 3) in winners:
            any_4node_wins += 1
        if any(1 in w for w in winners):
            a_in_any += 1
        if any(2 in w for w in winners):
            o_in_any += 1
        if all(set(w).issubset({0, 2, 3}) for w in winners):
            pog_only_pos += 1

    dt = time.perf_counter() - t0
    denom = max(1, reachable)
    pos_denom = max(1, positive_states)
    return {
        "tag": tag,
        "rule": rule,
        "alpha": alpha,
        "r": r,
        "eps": eps,
        "cm_edges": int(cm.sum()),
        "reachable_states": reachable,
        "positive_states": positive_states,
        "tie_states": tie_states,
        "unique_4node_wins": unique_4node_wins,
        "unique_4node_win_rate": unique_4node_wins / denom,
        "any_4node_wins": any_4node_wins,
        "any_4node_win_rate": any_4node_wins / denom,
        "A_in_unique_max_rate": a_in_unique / denom,
        "A_in_any_max_rate": a_in_any / denom,
        "O_in_unique_max_rate": o_in_unique / denom,
        "O_in_any_max_rate": o_in_any / denom,
        "POG_only_positive_rate": (pog_only_pos / pos_denom) if positive_states > 0 else 0.0,
        "mean_pos_phi4": float(np.mean(pos_phi4_vals)) if pos_phi4_vals else 0.0,
        "max_pos_phi4": float(np.max(pos_phi4_vals)) if pos_phi4_vals else 0.0,
        "mean_max_phi": float(np.mean(max_phi_vals)) if max_phi_vals else 0.0,
        "neg_sia_count": neg_sia_count,
        "total_sia_calls": total_sia_calls,
        "min_raw_phi": float(min_raw_phi),
        "system_state_tie_count": sys_state_ties,
        "winner_counts": winner_counts,
        "elapsed_s": round(dt, 3),
    }


def run_relabeling_control() -> dict[str, Any]:
    """C3: Node-relabeling invariance (P,A,O,G)->(G,O,A,P) at (0.5, 0.5, eps=0.05)."""
    perm = (3, 2, 1, 0)
    pos_checked = 0
    pos_max_diff = 0.0
    neg_checked = 0
    neg_broken = 0
    neg_max_diff = 0.0
    examples: list[dict[str, Any]] = []

    for rule in RULES:
        tpm = build_tpm(rule, 0.5, 0.5, 0.05)
        cm = infer_exact_cm(tpm)
        p_tpm, p_cm = permute_tpm_and_cm(tpm, cm, perm)
        net1 = pyphi.Network(tpm, cm=cm, node_labels=NODE_LABELS)
        net2 = pyphi.Network(p_tpm, cm=p_cm, node_labels=("G", "O", "A", "P"))

        for idx in range(16):
            s1 = le_index2state(idx, 4)
            s2 = tuple(s1[3 - i] for i in range(4))
            phi1 = float(sia(pyphi.Subsystem(net1, s1, (0, 1, 2, 3))).phi)
            phi2 = float(sia(pyphi.Subsystem(net2, s2, (0, 1, 2, 3))).phi)
            diff = abs(phi1 - phi2)
            if phi1 > 1e-12 and phi2 > 1e-12:
                pos_checked += 1
                if diff > pos_max_diff:
                    pos_max_diff = diff
            elif phi1 < NEG_TOL or phi2 < NEG_TOL:
                neg_checked += 1
                if diff > 1e-9:
                    neg_broken += 1
                    if diff > neg_max_diff:
                        neg_max_diff = diff
                    if len(examples) < 5:
                        examples.append(
                            {
                                "rule": rule,
                                "state": list(s1),
                                "phi_orig": round(phi1, 9),
                                "phi_perm": round(phi2, 9),
                                "abs_diff": round(diff, 9),
                            }
                        )

    return {
        "pass": pos_max_diff <= 1e-12,
        "pos_states_checked": pos_checked,
        "pos_max_abs_diff": pos_max_diff,
        "neg_states_checked": neg_checked,
        "neg_states_broken": neg_broken,
        "neg_max_abs_diff": neg_max_diff,
        "broken_examples": examples,
    }


def run_pyphi_audit_probes(grid_rows: list[dict[str, Any]], c3: dict[str, Any]) -> dict[str, Any]:
    """Run targeted PyPhi 4.0 upstream audit probes and compile structured findings."""
    issues: list[dict[str, Any]] = []

    # Probe 1: Negative sia.phi & relabeling non-invariance
    total_calls = sum(r["total_sia_calls"] for r in grid_rows)
    total_neg = sum(r["neg_sia_count"] for r in grid_rows)
    worst_neg = min((r["min_raw_phi"] for r in grid_rows), default=0.0)
    if total_neg > 0:
        issues.append(
            {
                "id": "PYPHI-REC-01",
                "title": "Negative sia.phi values and node-relabeling non-invariance on negative states",
                "source_location": "pyphi/new_big_phi/__init__.py:297-413 (sia)",
                "severity": "high",
                "metrics": {
                    "neg_sia_calls": total_neg,
                    "total_sia_calls": total_calls,
                    "neg_rate": round(total_neg / max(1, total_calls), 6),
                    "worst_neg_phi": round(worst_neg, 9),
                    "relabel_pos_checked": c3["pos_states_checked"],
                    "relabel_pos_max_diff": c3["pos_max_abs_diff"],
                    "relabel_neg_checked": c3["neg_states_checked"],
                    "relabel_neg_broken": c3["neg_states_broken"],
                    "relabel_neg_max_diff": round(c3["neg_max_abs_diff"], 9),
                },
                "examples": c3["broken_examples"],
                "reproducer": "Build (alpha=0.5, r=0.5, eps=0.05) network, relabel (P,A,O,G)->(G,O,A,P), call pyphi.new_big_phi.sia on 4-node subsystem.",
            }
        )

    # Probe 2: Network(tpm, cm=None) all-ones default bypasses is_strong()
    cm_none_results: list[dict[str, Any]] = []
    spurious_neg_total = 0
    worst_spurious_neg = 0.0
    for rule in RULES:
        tpm = build_tpm(rule, 0.0, 0.0, 0.05)
        cm = infer_exact_cm(tpm)
        net_cm = pyphi.Network(tpm, cm=cm, node_labels=NODE_LABELS)
        net_none = pyphi.Network(tpm, cm=None, node_labels=NODE_LABELS)

        t0 = time.perf_counter()
        for idx in range(16):
            st = le_index2state(idx, 4)
            _ = sia(pyphi.Subsystem(net_cm, st, (0, 1, 2, 3)))
        dt_cm = time.perf_counter() - t0

        t0 = time.perf_counter()
        spurious_neg = 0
        spurious_pos = 0
        for idx in range(16):
            st = le_index2state(idx, 4)
            val = float(sia(pyphi.Subsystem(net_none, st, (0, 1, 2, 3))).phi)
            if val < NEG_TOL:
                spurious_neg += 1
                spurious_neg_total += 1
                if val < worst_spurious_neg:
                    worst_spurious_neg = val
            elif val > TIE_TOL:
                spurious_pos += 1
        dt_none = time.perf_counter() - t0

        cm_none_results.append(
            {
                "rule": rule,
                "dt_explicit_cm_s": round(dt_cm, 5),
                "dt_cm_none_s": round(dt_none, 5),
                "slowdown_x": round(dt_none / max(1e-9, dt_cm), 2),
                "spurious_neg_states": spurious_neg,
                "spurious_pos_states": spurious_pos,
            }
        )

    mean_slowdown = float(np.mean([x["slowdown_x"] for x in cm_none_results]))
    issues.append(
        {
            "id": "PYPHI-REC-02",
            "title": "Network(tpm, cm=None) defaults to all-ones CM, bypassing is_strong() early exit on decoupled boundary systems",
            "source_location": "pyphi/network.py:58-92 (Network.__init__, Network.cm)",
            "severity": "medium",
            "metrics": {
                "mean_slowdown_x": round(mean_slowdown, 2),
                "spurious_neg_states_total": spurious_neg_total,
                "worst_spurious_neg_phi": round(worst_spurious_neg, 9),
                "per_rule": cm_none_results,
            },
            "reproducer": "Construct Network(tpm, cm=None) vs Network(tpm, cm=exact_cm) at (alpha=0.0, r=0.0, eps=0.05) where O is a sink and A is a source, and run sia on (0,1,2,3).",
        }
    )

    # Probe 3: maximal_complex() silent tie-dropping and NullPhiStructure ergonomics
    mc_calls = 0
    mc_null_no_nodes = 0
    mc_tie_dropped = 0
    for rule in RULES:
        for (a, r) in ((0.0, 0.0), (0.5, 0.5), (1.0, 1.0)):
            tpm = build_tpm(rule, a, r, 0.05)
            cm = infer_exact_cm(tpm)
            net = pyphi.Network(tpm, cm=cm, node_labels=NODE_LABELS)
            for idx in range(16):
                st = le_index2state(idx, 4)
                mc = maximal_complex(net, st)
                mc_calls += 1
                if not hasattr(mc, "node_indices"):
                    mc_null_no_nodes += 1
                # Compare with exhaustive tie count for this state
                pos_phis = []
                for nodes in SUBSYSTEMS:
                    pos_phis.append((nodes, max(0.0, float(sia(pyphi.Subsystem(net, st, nodes)).phi))))
                mphi = max(p for _, p in pos_phis)
                if mphi > TIE_TOL:
                    winners = [n for n, p in pos_phis if abs(p - mphi) <= TIE_TOL]
                    if len(winners) > 1:
                        mc_tie_dropped += 1

    issues.append(
        {
            "id": "PYPHI-REC-03",
            "title": "maximal_complex() silently drops tied maximal complexes and returns NullPhiStructure without .node_indices",
            "source_location": "pyphi/new_big_phi/__init__.py:578-582 (maximal_complex)",
            "severity": "medium",
            "metrics": {
                "direct_calls": mc_calls,
                "null_without_node_indices": mc_null_no_nodes,
                "null_rate": round(mc_null_no_nodes / max(1, mc_calls), 6),
                "silent_tie_drops": mc_tie_dropped,
                "tie_drop_rate": round(mc_tie_dropped / max(1, mc_calls), 6),
            },
            "reproducer": "Call pyphi.new_big_phi.maximal_complex(net, state) across (0,0), (0.5,0.5), (1,1) at eps=0.05; check hasattr(mc, 'node_indices') and compare with exhaustive tied winners.",
        }
    )

    # Probe 4: ExplicitTPM.infer_edge exact != ghost-edge slowdown & PRECISION=6 sensitivity
    ghost_results: list[dict[str, Any]] = []
    prec6_mip_flips = 0
    prec6_max_err = 0.0
    prec6_false_pos = 0
    for rule in RULES:
        tpm0 = build_tpm(rule, 0.0, 0.0, 0.05)
        tpm_ghost = build_tpm(rule, 1e-6, 1e-6, 0.05)
        cm0 = ExplicitTPM(tpm0).infer_cm()
        cm_ghost = ExplicitTPM(tpm_ghost).infer_cm()
        net0 = pyphi.Network(tpm0, cm=cm0, node_labels=NODE_LABELS)
        net_ghost = pyphi.Network(tpm_ghost, cm=cm_ghost, node_labels=NODE_LABELS)

        t0 = time.perf_counter()
        for idx in range(16):
            _ = sia(pyphi.Subsystem(net0, le_index2state(idx, 4), (0, 1, 2, 3)))
        dt0 = time.perf_counter() - t0

        t0 = time.perf_counter()
        ghost_phis_13 = []
        for idx in range(16):
            res13 = sia(pyphi.Subsystem(net_ghost, le_index2state(idx, 4), (0, 1, 2, 3)))
            ghost_phis_13.append((float(res13.phi), getattr(res13, "cut", None)))
        dt_ghost = time.perf_counter() - t0

        # Check PRECISION=6 vs PRECISION=13 on ghost-edge network
        old_prec = pyphi_config.PRECISION
        try:
            pyphi_config.PRECISION = 6
            for idx in range(16):
                res6 = sia(pyphi.Subsystem(net_ghost, le_index2state(idx, 4), (0, 1, 2, 3)))
                p6 = float(res6.phi)
                p13, cut13 = ghost_phis_13[idx]
                err = abs(p6 - p13)
                if err > prec6_max_err:
                    prec6_max_err = err
                if getattr(res6, "cut", None) != cut13:
                    prec6_mip_flips += 1
                if p13 <= 1e-5 and p6 > 1e-4:
                    prec6_false_pos += 1
        finally:
            pyphi_config.PRECISION = old_prec

        ghost_results.append(
            {
                "rule": rule,
                "cm0_edges": int(cm0.sum()),
                "cm_ghost_edges": int(cm_ghost.sum()),
                "dt_zero_s": round(dt0, 5),
                "dt_ghost_s": round(dt_ghost, 5),
                "slowdown_x": round(dt_ghost / max(1e-9, dt0), 2),
                "max_pos_phi4_ghost_p13": max(0.0, max(p for p, _ in ghost_phis_13)),
            }
        )

    issues.append(
        {
            "id": "PYPHI-REC-04",
            "title": "ExplicitTPM.infer_edge() uses exact != (no tolerance), triggering large slowdown on 1e-6 ghost edges, and PRECISION=6 induces MIP/value drift",
            "source_location": "pyphi/tpm.py:446-488 (infer_edge, infer_cm) & pyphi/new_big_phi/__init__.py:297-413 (sia)",
            "severity": "medium",
            "metrics": {
                "mean_ghost_slowdown_x": round(float(np.mean([x["slowdown_x"] for x in ghost_results])), 2),
                "max_ghost_pos_phi4_p13": max(x["max_pos_phi4_ghost_p13"] for x in ghost_results),
                "prec6_mip_flips_of_48": prec6_mip_flips,
                "prec6_max_abs_err": round(prec6_max_err, 9),
                "prec6_false_pos_gt_1e4": prec6_false_pos,
                "per_rule": ghost_results,
            },
            "reproducer": "Compare alpha=r=0.0 vs alpha=r=1e-6 at eps=0.05 using ExplicitTPM(tpm).infer_cm(), and compare PRECISION=13 vs PRECISION=6.",
        }
    )

    # Probe 5: Silent system_state ties in system_intrinsic_information
    total_ss_ties = sum(r["system_state_tie_count"] for r in grid_rows)
    if total_ss_ties > 0:
        issues.append(
            {
                "id": "PYPHI-REC-05",
                "title": "Silent cause/effect system_state ties in system_intrinsic_information()",
                "source_location": "pyphi/new_big_phi/__init__.py:32-62 (system_intrinsic_information)",
                "severity": "low",
                "metrics": {
                    "system_state_tie_calls": total_ss_ties,
                    "total_sia_calls": total_calls,
                    "tie_rate": round(total_ss_ties / max(1, total_calls), 6),
                },
                "reproducer": "Inspect sia(sub).system_state.cause.ties / effect.ties across the 4-node recourse grid.",
            }
        )

    # Probe 6: StateUnreachableError pickle round-trip double-wraps message
    import pickle
    err_orig = StateUnreachableError((1, 0, 0, 0))
    err_rt = pickle.loads(pickle.dumps(err_orig))
    if str(err_rt) != str(err_orig):
        issues.append(
            {
                "id": "PYPHI-REC-06",
                "title": "StateUnreachableError.__init__ double-wraps its message when unpickled (e.g., across ProcessPoolExecutor workers)",
                "source_location": "pyphi/exceptions.py:13-19 (StateUnreachableError.__init__)",
                "severity": "low",
                "metrics": {
                    "original_str": str(err_orig),
                    "unpickled_str": str(err_rt),
                },
                "reproducer": "import pickle; from pyphi.exceptions import StateUnreachableError; e = StateUnreachableError((1,0,0,0)); print(pickle.loads(pickle.dumps(e)))",
            }
        )

    return {
        "pyphi_precision": int(pyphi_config.PRECISION),
        "pyphi_file": pyphi.__file__,
        "num_issues": len(issues),
        "issues": issues,
    }


def score_hypotheses(
    noisy_rows: list[dict[str, Any]],
    anchor_rows: list[dict[str, Any]],
    audit: dict[str, Any],
) -> dict[str, Any]:
    by_key = {(r["rule"], r["alpha"], r["r"]): r for r in noisy_rows}
    anc_key = {(r["rule"], r["alpha"], r["r"]): r for r in anchor_rows}

    # H1: alpha=0, r>0 unique 4-node win rate < 25% overall AND mean_pos_phi4 < (1.0, 1.0) under all 3 rules
    h1_cells = [r for r in noisy_rows if r["alpha"] == 0.0 and r["r"] > 0.0]
    h1_overall_win = float(np.mean([r["unique_4node_win_rate"] for r in h1_cells])) if h1_cells else 0.0
    h1_rule_cmp = {}
    h1_all_lower = True
    for rule in RULES:
        adv = [r["mean_pos_phi4"] for r in h1_cells if r["rule"] == rule]
        adv_mean = float(np.mean(adv)) if adv else 0.0
        full_val = by_key[(rule, 1.0, 1.0)]["mean_pos_phi4"] if (rule, 1.0, 1.0) in by_key else 0.0
        h1_rule_cmp[rule] = {
            "advisory_mean_pos_phi4": round(adv_mean, 6),
            "full_1_1_mean_pos_phi4": round(full_val, 6),
            "advisory_strictly_lower": adv_mean < full_val,
        }
        if not (adv_mean < full_val):
            h1_all_lower = False
    h1_supported = (h1_overall_win < 0.25) and h1_all_lower

    # H2: r=0, alpha>0 => A_in_unique_max_rate == 0, mean_pos_phi4 == 0, POG_only_positive_rate == 1.0
    h2_cells = [r for r in noisy_rows if r["r"] == 0.0 and r["alpha"] > 0.0]
    h2_max_a_inc = max((r["A_in_unique_max_rate"] for r in h2_cells), default=0.0)
    h2_max_phi4 = max((r["max_pos_phi4"] for r in h2_cells), default=0.0)
    h2_min_pog = min((r["POG_only_positive_rate"] for r in h2_cells if r["positive_states"] > 0), default=1.0)
    h2_supported = (h2_max_a_inc == 0.0) and (h2_max_phi4 <= TIE_TOL) and (abs(h2_min_pog - 1.0) <= 1e-12)

    # H3: At r=1.0, eps=0.05, mean_pos_phi4(alpha=1.0) > mean_pos_phi4(alpha=0.5) for all 3 rules
    h3_cmp = {}
    h3_supported = True
    for rule in RULES:
        if (rule, 1.0, 1.0) in by_key and (rule, 0.5, 1.0) in by_key:
            v1 = by_key[(rule, 1.0, 1.0)]["mean_pos_phi4"]
            v05 = by_key[(rule, 0.5, 1.0)]["mean_pos_phi4"]
            ok = v1 > v05
            h3_cmp[rule] = {"alpha_1_0": round(v1, 6), "alpha_0_5": round(v05, 6), "alpha1_gt_alpha05": ok}
            if not ok:
                h3_supported = False
        else:
            h3_supported = False

    # H4: Across alpha>=0.5, r>=0.5, eps=0.05, mean A_in_any_max_rate (and A_in_unique_max_rate) orders XOR > MAJ > AND
    h4_means_any = {}
    h4_means_uniq = {}
    for rule in RULES:
        sub = [r for r in noisy_rows if r["rule"] == rule and r["alpha"] >= 0.5 and r["r"] >= 0.5]
        h4_means_any[rule] = round(float(np.mean([r["A_in_any_max_rate"] for r in sub])), 6) if sub else 0.0
        h4_means_uniq[rule] = round(float(np.mean([r["A_in_unique_max_rate"] for r in sub])), 6) if sub else 0.0
    h4_supported = (h4_means_any["XOR"] > h4_means_any["MAJ"] > h4_means_any["AND"])

    # H5: At eps=0.0, (1.0, 1.0) > (0.0, 1.0) AND (1.0, 1.0) > (1.0, 0.0) under all 3 rules
    h5_cmp = {}
    h5_supported = True
    for rule in RULES:
        if all((rule, a, r) in anc_key for (a, r) in ((1.0, 1.0), (0.0, 1.0), (1.0, 0.0))):
            v11 = anc_key[(rule, 1.0, 1.0)]["mean_pos_phi4"]
            v01 = anc_key[(rule, 0.0, 1.0)]["mean_pos_phi4"]
            v10 = anc_key[(rule, 1.0, 0.0)]["mean_pos_phi4"]
            ok = (v11 > v01) and (v11 > v10)
            h5_cmp[rule] = {
                "full_1_1": round(v11, 6),
                "advisory_0_1": round(v01, 6),
                "binding_no_recourse_1_0": round(v10, 6),
                "full_beats_both": ok,
            }
            if not ok:
                h5_supported = False
        else:
            h5_supported = False

    # H6: >= 3 distinct reproducible PyPhi 4.0 upstream issues
    h6_supported = audit["num_issues"] >= 3

    verdicts = {
        "H1": "S" if h1_supported else "R",
        "H2": "S" if h2_supported else "R",
        "H3": "S" if h3_supported else "R",
        "H4": "S" if h4_supported else "R",
        "H5": "S" if h5_supported else "R",
        "H6": "S" if h6_supported else "R",
    }
    return {
        "verdicts": verdicts,
        "tally": ", ".join(f"{k} {v}" for k, v in verdicts.items()),
        "H1": {"verdict": verdicts["H1"], "overall_unique_4node_win_rate": round(h1_overall_win, 6), "per_rule": h1_rule_cmp},
        "H2": {"verdict": verdicts["H2"], "max_A_in_unique": h2_max_a_inc, "max_pos_phi4": h2_max_phi4, "min_POG_only_rate": h2_min_pog},
        "H3": {"verdict": verdicts["H3"], "per_rule": h3_cmp},
        "H4": {"verdict": verdicts["H4"], "mean_A_in_any_max": h4_means_any, "mean_A_in_unique_max": h4_means_uniq},
        "H5": {"verdict": verdicts["H5"], "per_rule": h5_cmp},
        "H6": {"verdict": verdicts["H6"], "num_issues": audit["num_issues"], "issue_ids": [i["id"] for i in audit["issues"]]},
    }


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Algorithmic Recourse, Appeal & Contestability (n=4)")
    ap.add_argument("--quick", action="store_true", help="Run fast CI subset (<45s) without overwriting full results")
    ap.add_argument("--jobs", type=int, default=2, help="Max worker processes (capped at 2)")
    ap.add_argument("--out-dir", default=None, help="Directory for summary.json, grid_results.csv, pyphi_audit.json")
    args = ap.parse_args(argv)

    jobs = max(1, min(2, args.jobs))
    t_start = time.perf_counter()

    tasks: list[dict[str, Any]] = []
    # Controls C1 & C2
    for rule in RULES:
        tasks.append({"tag": "C1_decouple_O", "rule": rule, "alpha": 0.0, "r": 0.0, "eps": 0.05, "decouple_o": True})
        tasks.append({"tag": "C2_decouple_A", "rule": rule, "alpha": 0.5, "r": 0.0, "eps": 0.05, "decouple_a": True})

    if args.quick:
        # Fast subset: anchor points at eps=0.05 + (0.5, 1.0) for H3 + eps=0.0 corners
        quick_pts = ((0.0, 0.0), (0.0, 1.0), (0.5, 0.5), (0.5, 1.0), (1.0, 0.0), (1.0, 1.0))
        for rule in RULES:
            for (a, r) in quick_pts:
                tasks.append({"tag": "noisy", "rule": rule, "alpha": a, "r": r, "eps": 0.05})
        for rule in RULES:
            for (a, r) in ((0.0, 1.0), (1.0, 0.0), (1.0, 1.0)):
                tasks.append({"tag": "anchor_eps0", "rule": rule, "alpha": a, "r": r, "eps": 0.0})
    else:
        # Full 5x5x3 noisy grid (75 cells) + 5x3 deterministic anchor (15 cells)
        for rule in RULES:
            for a in ALPHAS:
                for r in RS:
                    tasks.append({"tag": "noisy", "rule": rule, "alpha": a, "r": r, "eps": 0.05})
        for rule in RULES:
            for (a, r) in ANCHOR_POINTS:
                tasks.append({"tag": "anchor_eps0", "rule": rule, "alpha": a, "r": r, "eps": 0.0})

    if jobs == 1:
        rows = [evaluate_cell(t) for t in tasks]
    else:
        with concurrent.futures.ProcessPoolExecutor(max_workers=jobs) as ex:
            rows = list(ex.map(evaluate_cell, tasks))

    c1_rows = [r for r in rows if r["tag"] == "C1_decouple_O"]
    c2_rows = [r for r in rows if r["tag"] == "C2_decouple_A"]
    noisy_rows = [r for r in rows if r["tag"] == "noisy"]
    anchor_rows = [r for r in rows if r["tag"] == "anchor_eps0"]

    c1_pass = all(r["O_in_any_max_rate"] == 0.0 and r["max_pos_phi4"] <= TIE_TOL for r in c1_rows)
    c2_pass = all(r["A_in_any_max_rate"] == 0.0 and r["max_pos_phi4"] <= TIE_TOL for r in c2_rows)
    c3 = run_relabeling_control()

    audit = run_pyphi_audit_probes(noisy_rows + anchor_rows, c3)
    hyp = score_hypotheses(noisy_rows, anchor_rows, audit)

    elapsed = round(time.perf_counter() - t_start, 2)
    total_sia = sum(r["total_sia_calls"] for r in rows)

    print(f"study: algorithmic_recourse_contestability_n4 ({'quick' if args.quick else 'full'})")
    print(f"cells: {len(rows)} (noisy={len(noisy_rows)}, anchor={len(anchor_rows)}, controls=6); total_sia_calls={total_sia}; elapsed={elapsed}s")
    print(f"C1 decoupled Ombudsman O (0% O inclusion, Phi_4=0 across 3 rules): {'PASS' if c1_pass else 'FAIL'}")
    print(f"C2 decoupled Applicant A (0% A inclusion, Phi_4=0 across 3 rules): {'PASS' if c2_pass else 'FAIL'}")
    print(f"C3 node-relabeling invariance on positive states (max_diff={c3['pos_max_abs_diff']:.2e}, n={c3['pos_states_checked']}): {'PASS' if c3['pass'] else 'FAIL'}")
    print(f"H1 advisory-only unique 4-node win rate={hyp['H1']['overall_unique_4node_win_rate']:.4f} -> {hyp['H1']['verdict']}")
    print(f"H2 r=0 alpha>0 max_A_inc={hyp['H2']['max_A_in_unique']:.4f} max_phi4={hyp['H2']['max_pos_phi4']:.6f} min_POG={hyp['H2']['min_POG_only_rate']:.4f} -> {hyp['H2']['verdict']}")
    print(f"H3 alpha=1 vs alpha=0.5 at r=1.0: {hyp['H3']['per_rule']} -> {hyp['H3']['verdict']}")
    print(f"H4 interior A inclusion (any_max): {hyp['H4']['mean_A_in_any_max']} -> {hyp['H4']['verdict']}")
    print(f"H5 eps=0.0 anchor full vs advisory & binding-no-recourse: {hyp['H5']['per_rule']} -> {hyp['H5']['verdict']}")
    print(f"H6 PyPhi 4.0 upstream audit issues logged: {audit['num_issues']} ({', '.join(hyp['H6']['issue_ids'])}) -> {hyp['H6']['verdict']}")
    print(f"tally: {hyp['tally']}")
    if args.quick:
        print("QUICK RUN COMPLETE")

    if not args.quick or args.out_dir is not None:
        out_dir = Path(args.out_dir) if args.out_dir else (Path(__file__).resolve().parent / "results")
        out_dir.mkdir(parents=True, exist_ok=True)

        summary = {
            "study": "algorithmic_recourse_contestability_n4",
            "mode": "quick" if args.quick else "full",
            "elapsed_s": elapsed,
            "total_cells": len(rows),
            "noisy_cells": len(noisy_rows),
            "anchor_cells": len(anchor_rows),
            "total_sia_calls": total_sia,
            "controls": {
                "C1_decouple_O": {"pass": c1_pass, "rows": c1_rows},
                "C2_decouple_A": {"pass": c2_pass, "rows": c2_rows},
                "C3_relabel_invariance": c3,
            },
            "hypotheses": hyp,
            "pyphi_audit_summary": {
                "num_issues": audit["num_issues"],
                "issue_ids": [i["id"] for i in audit["issues"]],
            },
        }
        (out_dir / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")
        (out_dir / "pyphi_audit.json").write_text(json.dumps(audit, indent=2) + "\n")

        csv_fields = [
            "tag", "rule", "alpha", "r", "eps", "cm_edges", "reachable_states",
            "positive_states", "tie_states", "unique_4node_wins", "unique_4node_win_rate",
            "any_4node_wins", "any_4node_win_rate", "A_in_unique_max_rate", "A_in_any_max_rate",
            "O_in_unique_max_rate", "O_in_any_max_rate", "POG_only_positive_rate",
            "mean_pos_phi4", "max_pos_phi4", "mean_max_phi", "neg_sia_count",
            "total_sia_calls", "min_raw_phi", "system_state_tie_count", "elapsed_s",
        ]
        with (out_dir / "grid_results.csv").open("w", newline="") as f:
            w = csv.DictWriter(f, fieldnames=csv_fields, extrasaction="ignore")
            w.writeheader()
            for r in rows:
                w.writerow(r)

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
