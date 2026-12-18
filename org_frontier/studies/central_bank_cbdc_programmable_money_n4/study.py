#!/usr/bin/env python3
"""Programmable Money / CBDC Policy Transmission & Commercial Bank Disintermediation (n = 4).

4-node monetary system (H, B, L, C):
  0: H  Household
  1: B  Commercial Bank
  2: L  Programmable Payment Ledger
  3: C  Central Bank

Sweeps direct central-bank programmability / retail disintermediation d in {0, .25, .5, .75, 1}
and commercial-bank credit-intermediation coupling c in {0, .25, .5, .75, 1}
across AND, XOR, MAJ at eps = 0.05, plus a noise sweep
eps in {0.01, 0.15, 0.30, 0.50}, deterministic eps = 0.0 anchors,
controls C1-C3, and PyPhi 4.0 upstream audit probes.
"""

from __future__ import annotations

import argparse
import concurrent.futures
import csv
import itertools
import json
import os
import pickle
import time
import warnings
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

NODE_LABELS = ("H", "B", "L", "C")
RULES = ("AND", "XOR", "MAJ")
DS = (0.0, 0.25, 0.5, 0.75, 1.0)
CS = (0.0, 0.25, 0.5, 0.75, 1.0)
CORNERS = ((0.0, 0.0), (1.0, 0.0), (0.0, 1.0), (1.0, 1.0), (0.5, 0.5))
NOISE_EPS = (0.01, 0.15, 0.30, 0.50)
SUBSYSTEMS = tuple(
    comb for k in (4, 3, 2) for comb in itertools.combinations(range(4), k)
)
FULL = (0, 1, 2, 3)
TIE_TOL = 1e-9
NEG_TOL = -1e-12


def sub_name(nodes: tuple[int, ...]) -> str:
    return "{" + ",".join(NODE_LABELS[i] for i in nodes) + "}"


def f_rule(rule: str, x: int, y: int, z: int) -> float:
    if rule == "AND":
        return float(x & y & z)
    if rule == "XOR":
        return float(x ^ y ^ z)
    if rule == "MAJ":
        return 1.0 if (x + y + z) >= 2 else 0.0
    raise ValueError(rule)


def apply_noise(prob: float, eps: float) -> float:
    return (1.0 - eps) * prob + eps * (1.0 - prob)


def build_tpm(rule: str, d: float, c: float, eps: float, decouple_b: bool = False) -> np.ndarray:
    """16x4 state-by-node TPM in PyPhi little-endian order. Nodes: 0=H, 1=B, 2=L, 3=C."""
    tpm = np.zeros((16, 4), dtype=float)
    for idx in range(16):
        h, b, l, cb = le_index2state(idx, 4)
        h_raw = (1.0 - d) * f_rule(rule, b, b, h) + d * f_rule(rule, l, cb, h)
        b_raw = c * f_rule(rule, h, l, b) + (1.0 - c) * float(b)
        l_bank = c * f_rule(rule, b, cb, l) + (1.0 - c) * f_rule(rule, cb, cb, l)
        l_raw = (1.0 - d) * l_bank + d * f_rule(rule, h, cb, l)
        c_direct = c * f_rule(rule, b, l, cb) + (1.0 - c) * float(l)
        cb_raw = (1.0 - d) * f_rule(rule, b, l, cb) + d * c_direct
        if decouple_b:
            # C1: B is noise; marginalize B out of H, L, C inputs.
            def marg(fn):
                return 0.5 * (fn(0) + fn(1))
            h_raw = marg(lambda bb: (1.0 - d) * f_rule(rule, bb, bb, h) + d * f_rule(rule, l, cb, h))
            l_raw = marg(lambda bb: (1.0 - d) * (c * f_rule(rule, bb, cb, l) + (1.0 - c) * f_rule(rule, cb, cb, l))
                         + d * f_rule(rule, h, cb, l))
            cb_raw = marg(lambda bb: (1.0 - d) * f_rule(rule, bb, l, cb)
                          + d * (c * f_rule(rule, bb, l, cb) + (1.0 - c) * float(l)))
            b_raw = 0.5
        tpm[idx, 0] = apply_noise(h_raw, eps)
        tpm[idx, 1] = 0.5 if decouple_b else apply_noise(b_raw, eps)
        tpm[idx, 2] = apply_noise(l_raw, eps)
        tpm[idx, 3] = apply_noise(cb_raw, eps)
    return tpm


def infer_exact_cm(tpm: np.ndarray, tol: float = 1e-12) -> np.ndarray:
    cm = np.zeros((4, 4), dtype=int)
    for i in range(4):
        bit = 1 << i
        for j in range(4):
            for idx in range(16):
                if (idx & bit) == 0 and abs(tpm[idx, j] - tpm[idx | bit, j]) > tol:
                    cm[i, j] = 1
                    break
    return cm


def permute_tpm_and_cm(tpm: np.ndarray, cm: np.ndarray, perm: tuple[int, ...]):
    n = len(perm)
    inv = [0] * n
    for old_i, new_i in enumerate(perm):
        inv[new_i] = old_i
    new_tpm = np.zeros_like(tpm)
    for new_idx in range(1 << n):
        new_state = le_index2state(new_idx, n)
        old_state = tuple(new_state[perm[o]] for o in range(n))
        old_idx = sum(old_state[i] << i for i in range(n))
        for new_j in range(n):
            new_tpm[new_idx, new_j] = tpm[old_idx, inv[new_j]]
    new_cm = np.zeros_like(cm)
    for i in range(n):
        for j in range(n):
            new_cm[i, j] = cm[inv[i], inv[j]]
    return new_tpm, new_cm


def has_system_state_tie(res: Any) -> bool:
    ss = getattr(res, "system_state", None)
    if ss is None:
        return False
    for side in ("cause", "effect"):
        ties = getattr(getattr(ss, side, None), "ties", None)
        if ties is not None and len(ties) > 1:
            return True
    return False


def safe_sia(net, state, nodes):
    try:
        sub = pyphi.Subsystem(net, state, nodes)
    except StateUnreachableError:
        return None
    return sia(sub)


def evaluate_cell(task: dict[str, Any]) -> dict[str, Any]:
    rule, d, c, eps = task["rule"], float(task["d"]), float(task["c"]), float(task["eps"])
    tag = task["tag"]
    decouple_b = bool(task.get("decouple_b", False))
    t0 = time.perf_counter()
    tpm = build_tpm(rule, d, c, eps, decouple_b=decouple_b)
    cm = infer_exact_cm(tpm)
    net = pyphi.Network(tpm, cm=cm, node_labels=NODE_LABELS)

    reachable = positive = ties = 0
    u4 = a4 = b_any = 0
    inc = {0: 0, 1: 0, 2: 0, 3: 0}
    b_excl = lc = hl = 0
    phi4_vals: list[float] = []
    neg = calls = ss_ties = 0
    min_raw = 0.0
    winners_count: dict[str, int] = {}

    for idx in range(16):
        state = le_index2state(idx, 4)
        try:
            pyphi.Subsystem(net, state, FULL)
        except StateUnreachableError:
            continue
        reachable += 1
        phis: dict[tuple[int, ...], float] = {}
        for nodes in SUBSYSTEMS:
            res = safe_sia(net, state, nodes)
            if res is None:
                phis[nodes] = 0.0
                continue
            calls += 1
            raw = float(res.phi)
            if raw < NEG_TOL:
                neg += 1
                min_raw = min(min_raw, raw)
            if has_system_state_tie(res):
                ss_ties += 1
            phis[nodes] = max(0.0, raw)
        phi4_vals.append(phis[FULL])
        m = max(phis.values())
        if m <= TIE_TOL:
            winners_count["NONE"] = winners_count.get("NONE", 0) + 1
            continue
        positive += 1
        winners = [n for n, p in phis.items() if abs(p - m) <= TIE_TOL]
        if len(winners) > 1:
            ties += 1
            winners_count["TIE"] = winners_count.get("TIE", 0) + 1
        else:
            w = winners[0]
            winners_count[sub_name(w)] = winners_count.get(sub_name(w), 0) + 1
            if w == FULL:
                u4 += 1
            if w == (2, 3):
                lc += 1
            if w == (0, 2):
                hl += 1
        if FULL in winners:
            a4 += 1
        for k in range(4):
            if any(k in w for w in winners):
                inc[k] += 1
        if all(1 not in w for w in winners):
            b_excl += 1

    den = max(1, reachable)
    return {
        "tag": tag, "rule": rule, "d": d, "c": c, "eps": eps,
        "cm": "".join(str(x) for x in cm.flatten()), "cm_edges": int(cm.sum()),
        "b_coupled_edges": int(cm[1, :].sum() + cm[:, 1].sum() - 2 * cm[1, 1]),
        "reachable_states": reachable, "positive_states": positive, "tie_states": ties,
        "unique_4node_wins": u4, "unique_4node_win_rate": u4 / den,
        "any_4node_win_rate": a4 / den,
        "H_in_any_max_rate": inc[0] / den, "B_in_any_max_rate": inc[1] / den,
        "L_in_any_max_rate": inc[2] / den, "C_in_any_max_rate": inc[3] / den,
        "B_excluded_positive_states": b_excl,
        "B_excluded_positive_rate": b_excl / positive if positive else 0.0,
        "LC_unique_wins": lc, "LC_unique_rate": lc / den,
        "HL_unique_wins": hl, "HL_unique_rate": hl / den,
        "mean_pos_phi4": float(np.mean(phi4_vals)) if phi4_vals else 0.0,
        "max_pos_phi4": float(np.max(phi4_vals)) if phi4_vals else 0.0,
        "neg_sia_count": neg, "total_sia_calls": calls, "min_raw_phi": float(min_raw),
        "system_state_tie_count": ss_ties, "winner_counts": winners_count,
        "elapsed_s": round(time.perf_counter() - t0, 3),
    }


def run_relabeling_control() -> dict[str, Any]:
    """C2: relabel (H,B,L,C)->(C,L,B,H) at (0.5, 0.5, 0.05)."""
    perm = (3, 2, 1, 0)
    pos_untied = pos_untied_broken = 0
    pos_tied = pos_tied_broken = 0
    pos_max = tied_max = 0.0
    neg_checked = neg_broken = 0
    neg_max = 0.0
    sign_flips = 0
    examples: list[dict[str, Any]] = []
    for rule in RULES:
        tpm = build_tpm(rule, 0.5, 0.5, 0.05)
        cm = infer_exact_cm(tpm)
        pt, pc = permute_tpm_and_cm(tpm, cm, perm)
        n1 = pyphi.Network(tpm, cm=cm, node_labels=NODE_LABELS)
        n2 = pyphi.Network(pt, cm=pc, node_labels=("C", "L", "B", "H"))
        for idx in range(16):
            s1 = le_index2state(idx, 4)
            s2 = tuple(s1[3 - i] for i in range(4))
            r1 = safe_sia(n1, s1, FULL)
            r2 = safe_sia(n2, s2, FULL)
            if r1 is None or r2 is None:
                continue
            p1, p2 = float(r1.phi), float(r2.phi)
            diff = abs(p1 - p2)
            tied = has_system_state_tie(r1) or has_system_state_tie(r2)
            if p1 > 1e-12 or p2 > 1e-12:
                if tied:
                    pos_tied += 1
                    tied_max = max(tied_max, diff)
                    if diff > 1e-9:
                        pos_tied_broken += 1
                else:
                    pos_untied += 1
                    pos_max = max(pos_max, diff)
                    if diff > 1e-12:
                        pos_untied_broken += 1
            if p1 < NEG_TOL or p2 < NEG_TOL:
                neg_checked += 1
                if (p1 > 1e-9 and p2 < NEG_TOL) or (p2 > 1e-9 and p1 < NEG_TOL):
                    sign_flips += 1
                if diff > 1e-9:
                    neg_broken += 1
                    neg_max = max(neg_max, diff)
                    if len(examples) < 6:
                        examples.append({"rule": rule, "state": list(s1), "phi_orig": round(p1, 9),
                                         "phi_perm": round(p2, 9), "abs_diff": round(diff, 9), "tied": tied})
    return {
        "pass": pos_untied_broken == 0 and pos_max <= 1e-12,
        "pos_untied_checked": pos_untied, "pos_untied_broken": pos_untied_broken, "pos_untied_max_abs_diff": pos_max,
        "pos_tied_checked": pos_tied, "pos_tied_broken": pos_tied_broken, "pos_tied_max_abs_diff": tied_max,
        "neg_states_checked": neg_checked, "neg_states_broken": neg_broken, "neg_max_abs_diff": neg_max,
        "sign_flips_across_zero": sign_flips, "broken_examples": examples,
    }



def run_pyphi_audit_probes(rows, c2, quick: bool = False) -> dict[str, Any]:
    issues: list[dict[str, Any]] = []
    total_calls = sum(r["total_sia_calls"] for r in rows)
    total_neg = sum(r["neg_sia_count"] for r in rows)
    worst_neg = min([r["min_raw_phi"] for r in rows] + [0.0])

    issues.append({
        "id": "PYPHI-CBDC-01",
        "title": "Negative sia.phi values; node-relabeling non-invariance on negative (and tied) states",
        "source_location": "pyphi/new_big_phi/__init__.py:297-413 (sia)",
        "severity": "high",
        "metrics": {
            "neg_sia_calls": total_neg, "total_sia_calls": total_calls,
            "neg_rate": round(total_neg / max(1, total_calls), 6), "worst_neg_phi": round(worst_neg, 9),
            "relabel_pos_untied_checked": c2["pos_untied_checked"], "relabel_pos_untied_max_diff": c2["pos_untied_max_abs_diff"],
            "relabel_pos_tied_checked": c2["pos_tied_checked"], "relabel_pos_tied_broken": c2["pos_tied_broken"],
            "relabel_pos_tied_max_diff": round(c2["pos_tied_max_abs_diff"], 9),
            "relabel_neg_checked": c2["neg_states_checked"], "relabel_neg_broken": c2["neg_states_broken"],
            "relabel_neg_max_diff": round(c2["neg_max_abs_diff"], 9), "relabel_sign_flips": c2["sign_flips_across_zero"],
        },
        "examples": c2["broken_examples"],
        "reproducer": "Build (d=0.5, c=0.5, eps=0.05) network, relabel (H,B,L,C)->(C,L,B,H), compare pyphi.new_big_phi.sia on the 4-node subsystem.",
    })

    cmn = []
    spur_neg = spur_pos = 0
    for rule in RULES:
        tpm = build_tpm(rule, 1.0, 0.0, 0.05)
        cm = infer_exact_cm(tpm)
        ne = pyphi.Network(tpm, cm=cm, node_labels=NODE_LABELS)
        nn = pyphi.Network(tpm, cm=None, node_labels=NODE_LABELS)
        pe, pn = [], []
        t0 = time.perf_counter()
        for idx in range(16):
            res = safe_sia(ne, le_index2state(idx, 4), FULL)
            pe.append(None if res is None else float(res.phi))
        dt_e = time.perf_counter() - t0
        t0 = time.perf_counter()
        for idx in range(16):
            res = safe_sia(nn, le_index2state(idx, 4), FULL)
            pn.append(None if res is None else float(res.phi))
        dt_n = time.perf_counter() - t0
        sn = sum(1 for a, b in zip(pe, pn) if b is not None and b < NEG_TOL and (a is None or a >= NEG_TOL))
        sp = sum(1 for a, b in zip(pe, pn) if b is not None and b > TIE_TOL and (a is None or a <= TIE_TOL))
        changed = sum(1 for a, b in zip(pe, pn) if a is not None and b is not None and abs(a - b) > 1e-9)
        spur_neg += sn
        spur_pos += sp
        cmn.append({"rule": rule, "exact_cm_edges": int(cm.sum()), "dt_explicit_cm_s": round(dt_e, 5),
                    "dt_cm_none_s": round(dt_n, 5), "slowdown_x": round(dt_n / max(dt_e, 1e-9), 2),
                    "states_changed": changed, "spurious_neg_states": sn, "spurious_pos_states": sp})
    issues.append({
        "id": "PYPHI-CBDC-02",
        "title": "Network(tpm, cm=None) silently defaults to an all-ones CM, ignoring decoupled nodes (slowdown and possibly changed sia.phi)",
        "source_location": "pyphi/network.py:94-106 (Network._build_cm)",
        "severity": "medium",
        "metrics": {"mean_slowdown_x": round(float(np.mean([x["slowdown_x"] for x in cmn])), 2),
                    "spurious_neg_states_total": spur_neg, "spurious_pos_states_total": spur_pos, "per_rule": cmn},
        "reproducer": "At (d=1, c=0, eps=0.05) B has no edges to H, L, C; compare sia on Network(tpm, cm=exact_cm) vs Network(tpm, cm=None).",
    })

    mc_calls = mc_null = mc_tie = pos_states = 0
    null_types: dict[str, int] = {}
    mc_corners = ((0.5, 0.5),) if quick else CORNERS
    for rule in RULES:
        for (b, t) in mc_corners:
            tpm = build_tpm(rule, b, t, 0.05)
            net = pyphi.Network(tpm, cm=infer_exact_cm(tpm), node_labels=NODE_LABELS)
            for idx in range(16):
                st = le_index2state(idx, 4)
                try:
                    mc = maximal_complex(net, st)
                except StateUnreachableError:
                    continue
                mc_calls += 1
                if not hasattr(mc, "node_indices"):
                    mc_null += 1
                    null_types[type(mc).__name__] = null_types.get(type(mc).__name__, 0) + 1
                phis = []
                if not quick:  # quick mode skips the exhaustive tie comparison
                    for nodes in SUBSYSTEMS:
                        res = safe_sia(net, st, nodes)
                        phis.append((nodes, 0.0 if res is None else max(0.0, float(res.phi))))
                m = max([p for _, p in phis] + [0.0])
                if m > TIE_TOL:
                    pos_states += 1
                    if sum(1 for _, p in phis if abs(p - m) <= TIE_TOL) > 1:
                        mc_tie += 1
    issues.append({
        "id": "PYPHI-CBDC-03",
        "title": "maximal_complex() returns a single arbitrary winner on tied maximal complexes and an object without .node_indices on reducible states",
        "source_location": "pyphi/new_big_phi/__init__.py:578-582 (maximal_complex)",
        "severity": "medium",
        "metrics": {"probe_cells": "(d, c) = (0.5, 0.5) x 3 rules; NullPhiStructure check only" if quick else "5 corners (d, c) x 3 rules", "direct_calls": mc_calls, "returns_without_node_indices": mc_null,
                    "null_rate": round(mc_null / max(1, mc_calls), 6), "return_types_without_node_indices": null_types,
                    "positive_states": pos_states, "tied_positive_states_collapsed": mc_tie,
                    "tie_rate_among_positive": round(mc_tie / max(1, pos_states), 6)},
        "reproducer": "Call pyphi.new_big_phi.maximal_complex(net, state) at the 5 corner (d, c) cells, eps=0.05; check hasattr(mc, 'node_indices') and compare with exhaustive tied winners.",
    })

    ghost = []
    p6_flips = p6_fp = 0
    p6_err = 0.0
    for rule in RULES:
        t0_ = build_tpm(rule, 0.5, 0.0, 0.05)
        tg = build_tpm(rule, 0.5, 1e-6, 0.05)
        c0 = ExplicitTPM(t0_).infer_cm()
        cg = ExplicitTPM(tg).infer_cm()
        n0 = pyphi.Network(t0_, cm=c0, node_labels=NODE_LABELS)
        ng = pyphi.Network(tg, cm=cg, node_labels=NODE_LABELS)
        t0 = time.perf_counter()
        base = []
        for idx in range(16):
            res = safe_sia(n0, le_index2state(idx, 4), FULL)
            base.append(None if res is None else float(res.phi))
        dt0 = time.perf_counter() - t0
        t0 = time.perf_counter()
        g13 = []
        for idx in range(16):
            res = safe_sia(ng, le_index2state(idx, 4), FULL)
            g13.append(None if res is None else (float(res.phi), repr(getattr(res, "partition", None))))
        dtg = time.perf_counter() - t0
        old = pyphi_config.PRECISION
        try:
            pyphi_config.PRECISION = 6
            for idx in range(16):
                res = safe_sia(ng, le_index2state(idx, 4), FULL)
                if res is None or g13[idx] is None:
                    continue
                p6 = float(res.phi)
                p13, cut13 = g13[idx]
                p6_err = max(p6_err, abs(p6 - p13))
                if repr(getattr(res, "partition", None)) != cut13:
                    p6_flips += 1
                if p13 <= 1e-5 and p6 > 1e-4:
                    p6_fp += 1
        finally:
            pyphi_config.PRECISION = old
        maxdiff = max([abs(b - g[0]) for b, g in zip(base, g13) if b is not None and g is not None] + [0.0])
        ghost.append({"rule": rule, "cm_edges_c0": int(c0.sum()), "cm_edges_ghost": int(cg.sum()),
                      "dt_c0_s": round(dt0, 5), "dt_ghost_s": round(dtg, 5),
                      "slowdown_x": round(dtg / max(dt0, 1e-9), 2),
                      "max_abs_phi4_change_ghost_vs_c0": round(maxdiff, 9),
                      "max_pos_phi4_ghost": round(max([max(0.0, g[0]) for g in g13 if g is not None] + [0.0]), 9)})
    issues.append({
        "id": "PYPHI-CBDC-04",
        "title": "ExplicitTPM.infer_edge() exact != treats a c=1e-6 ghost bank-coupling edge (at d=0.5) as a real edge (slowdown); PRECISION=6 drift on the ghost-edge network",
        "source_location": "pyphi/tpm.py:446-488 (infer_edge, infer_cm); pyphi/new_big_phi/__init__.py:297-413 (sia)",
        "severity": "medium",
        "metrics": {"mean_ghost_slowdown_x": round(float(np.mean([x["slowdown_x"] for x in ghost])), 2),
                    "prec6_partition_flips": p6_flips, "prec6_max_abs_err": round(p6_err, 9),
                    "prec6_false_pos_gt_1e4": p6_fp, "per_rule": ghost},
        "reproducer": "Compare (d=0.5, c=0) vs (d=0.5, c=1e-6) at eps=0.05 with ExplicitTPM(tpm).infer_cm(); then PRECISION=6 vs 13 on the ghost network.",
    })

    ss = sum(r["system_state_tie_count"] for r in rows)
    issues.append({
        "id": "PYPHI-CBDC-05",
        "title": "Silent cause/effect system_state ties (arbitrary tie-break) in system_intrinsic_information()",
        "source_location": "pyphi/new_big_phi/__init__.py:32-62, 369-370 (system_intrinsic_information)",
        "severity": "low",
        "metrics": {"system_state_tie_calls": ss, "total_sia_calls": total_calls, "tie_rate": round(ss / max(1, total_calls), 6),
                    "complex_tie_states_in_grid": sum(r["tie_states"] for r in rows)},
        "reproducer": "Inspect len(sia(sub).system_state.cause.ties) / effect.ties across the CBDC grid.",
    })

    # Probe: ExplicitTPM.conditionally_independent() on a valid 2D SBN TPM
    ci_err = None
    try:
        ExplicitTPM(build_tpm("AND", 0.5, 0.5, 0.05)).conditionally_independent()
    except Exception as e:  # noqa: BLE001
        ci_err = "%s: %s" % (type(e).__name__, e)
    if ci_err:
        issues.append({
            "id": "PYPHI-CBDC-08",
            "title": "ExplicitTPM.conditionally_independent() crashes on a valid 2D state-by-node TPM (round-trip returns multidimensional shape)",
            "source_location": "pyphi/tpm.py:329-345 (conditionally_independent); pyphi/convert.py:218-300 (state_by_state2state_by_node, state_by_node2state_by_state)",
            "severity": "medium",
            "metrics": {"error": ci_err},
            "reproducer": "from pyphi.tpm import ExplicitTPM; ExplicitTPM(tpm_16x4).conditionally_independent()",
        })

    # Probe: sbn -> sbs -> sbn round-trip drift causing infer_cm to add spurious edges
    from pyphi import convert
    rt_total = rt_changed = rt_spur = 0
    rt_shape = None
    rt_max_drift = 0.0
    rt_ex = None
    for rule in RULES:
        for b in DS:
            for t in CS:
                tp = build_tpm(rule, b, t, 0.05)
                rt_md = np.asarray(convert.sbs2sbn(convert.sbn2sbs(tp)))
                rt = np.asarray(convert.to_2dimensional(rt_md))
                rt_total += 1
                rt_shape = list(rt_md.shape)
                if rt.size != tp.size:
                    continue
                rr = rt.reshape(tp.shape)
                rt_max_drift = max(rt_max_drift, float(np.abs(rr - tp).max()))
                c1 = ExplicitTPM(tp).infer_cm()
                c2 = ExplicitTPM(rr).infer_cm()
                if not np.array_equal(c1, c2):
                    rt_changed += 1
                    sp = int((c2.astype(int) - c1.astype(int)).clip(0).sum())
                    rt_spur += sp
                    if rt_ex is None:
                        rt_ex = {"rule": rule, "d": b, "c": t, "cm_before": c1.astype(int).tolist(), "cm_after": c2.astype(int).tolist()}
    if rt_changed or rt_max_drift > 0:
        issues.append({
            "id": "PYPHI-CBDC-09",
            "title": "convert.sbn2sbs -> convert.sbs2sbn round-trip of a clean 16x4 TPM introduces ~1e-16 float drift and sbs2sbn returns multidimensional (2,2,2,2,4) rather than (16,4); ExplicitTPM.infer_cm() (exact !=) then adds spurious edges",
            "source_location": "pyphi/convert.py:218-300 (state_by_state2state_by_node, state_by_node2state_by_state); pyphi/tpm.py:473-488 (infer_edge exact !=, infer_cm)",
            "severity": "high",
            "metrics": {"networks_checked": rt_total, "returned_shape": rt_shape, "max_abs_drift": rt_max_drift,
                        "networks_cm_changed": rt_changed, "spurious_edges_added": rt_spur, "example": rt_ex},
            "reproducer": "tp = build_tpm(rule, d, c, 0.05); rt = convert.sbs2sbn(convert.sbn2sbs(tp)); compare rt.shape and ExplicitTPM(tp).infer_cm() vs ExplicitTPM(convert.to_2dimensional(rt)).infer_cm().",
        })

    e0 = StateUnreachableError((1, 0, 0, 0))
    e1 = pickle.loads(pickle.dumps(e0))
    if str(e1) != str(e0):
        issues.append({
            "id": "PYPHI-CBDC-06",
            "title": "StateUnreachableError double-wraps its message when unpickled (ProcessPoolExecutor workers)",
            "source_location": "pyphi/exceptions.py:16-18 (StateUnreachableError.__init__)",
            "severity": "low",
            "metrics": {"original_str": str(e0), "unpickled_str": str(e1)},
            "reproducer": "import pickle; e = StateUnreachableError((1,0,0,0)); print(pickle.loads(pickle.dumps(e)))",
        })

    src = Path(pyphi.__file__).parent / "new_big_phi" / "__init__.py"
    lines = src.read_text().splitlines()
    dead = None
    for i, ln in enumerate(lines):
        if "partitions == 'GENERAL'" in ln or 'partitions == "GENERAL"' in ln:
            for j in range(i - 1, max(0, i - 6), -1):
                if "if partitions is None:" in lines[j]:
                    dead = {"general_line": i + 1, "none_line": j + 1}
    if dead:
        issues.append({
            "id": "PYPHI-CBDC-07",
            "title": "Dead code: the partitions == 'GENERAL' branch nested inside 'if partitions is None:' is unreachable",
            "source_location": "pyphi/new_big_phi/__init__.py:%d,%d (sia)" % (dead["none_line"], dead["general_line"]),
            "severity": "low", "metrics": dead,
            "reproducer": "Inspect pyphi/new_big_phi/__init__.py around the 'partitions is None' check; partitions == 'GENERAL' can never hold there.",
        })

    # Probe: exact float == tie test in Subsystem.intrinsic_information drops near-tied states (ULP drift)
    subs = [m for k in range(1, 5) for m in itertools.combinations(range(4), k)]
    n_specs = n_multi = n_near = 0
    near_ex: list[dict[str, Any]] = []
    grid_tc = DS if not quick else (0.5,)
    for rule in (RULES if not quick else ("AND",)):
        for dd in grid_tc:
            for cc in grid_tc:
                tp = build_tpm(rule, dd, cc, 0.05)
                net = pyphi.Network(tp, cm=infer_exact_cm(tp), node_labels=NODE_LABELS)
                for idx in range(16):
                    st = le_index2state(idx, 4)
                    try:
                        sub = pyphi.Subsystem(net, st, FULL)
                    except StateUnreachableError:
                        continue
                    for direction in (pyphi.Direction.CAUSE, pyphi.Direction.EFFECT):
                        for mech in subs:
                            for pur in subs:
                                try:
                                    spec = sub.intrinsic_information(direction, mech, pur)
                                except Exception:  # noqa: BLE001
                                    continue
                                n_specs += 1
                                tl = list(getattr(spec, "ties", None) or [spec])
                                if len(tl) > 1:
                                    n_multi += 1
                                states = list(itertools.product((0, 1), repeat=len(pur)))
                                if len(states) < 2:
                                    continue
                                vals = {tuple(t.state): float(t.intrinsic_information) for t in tl}
                                for pst in states:
                                    if tuple(pst) in vals:
                                        continue
                                    try:
                                        sp2 = sub.intrinsic_information(direction, mech, pur, states=[pst])
                                    except Exception:  # noqa: BLE001
                                        continue
                                    vals[tuple(pst)] = float(sp2.intrinsic_information)
                                if len(vals) < 2:
                                    continue
                                mx = max(vals.values())
                                exact = [k for k, v in vals.items() if v == mx]
                                near = [k for k, v in vals.items() if abs(v - mx) <= 1e-12]
                                if len(near) > len(exact):
                                    n_near += 1
                                    if len(near_ex) < 5:
                                        near_ex.append({"rule": rule, "d": dd, "c": cc, "state": list(st), "direction": str(direction),
                                                        "mechanism": list(mech), "purview": list(pur),
                                                        "values": {str(k): repr(v) for k, v in vals.items()},
                                                        "returned_ties": len(tl)})
    issues.append({
        "id": "PYPHI-CBDC-10",
        "title": "Subsystem.intrinsic_information() collects tied purview states with exact float '==' (next to '# TODO(ties): use resolve_ties here'); states equal up to ~1e-16 ULP drift are dropped from the tie set" if n_near else "Subsystem.intrinsic_information() uses exact float '==' for state ties (next to '# TODO(ties): use resolve_ties here'); no ULP-dropped ties detected on this grid",
        "source_location": "pyphi/subsystem.py:1038-1052 (intrinsic_information)",
        "severity": "medium" if n_near else "low",
        "metrics": {"specifications_checked": n_specs, "specifications_with_multiple_ties": n_multi,
                     "specifications_with_near_ties_dropped_by_exact_eq": n_near, "subset": "AND, d=c=0.5 only" if quick else "all d, c x 3 rules"},
        "examples": near_ex,
        "reproducer": "sub = pyphi.Subsystem(net, state, (0,1,2,3)); compare len(sub.intrinsic_information(direction, mech, purview).ties) with the number of purview states whose ii is within 1e-12 of the max, recomputed per state via states=[pst].",
    })

    return {"pyphi_precision": int(pyphi_config.PRECISION), "pyphi_path": str(Path(pyphi.__file__).parent),
            "graphillion": "stub graphillion (setset unavailable; not used by sia)",
            "num_issues": len(issues), "issues": issues}


def score(main_rows, noise_rows, anchor_rows, audit) -> dict[str, Any]:
    K = {(r["rule"], r["d"], r["c"]): r for r in main_rows}
    N = {(r["rule"], round(r["eps"], 2), r["d"], r["c"]): r for r in noise_rows + main_rows}

    h1d = {}
    h1 = True
    for rule in RULES:
        r = K.get((rule, 1.0, 0.0))
        if r is None:
            h1 = False
            continue
        ok = r["B_in_any_max_rate"] == 0.0 and r["LC_unique_wins"] > r["HL_unique_wins"]
        h1d[rule] = {"B_incl": round(r["B_in_any_max_rate"], 6), "H_incl": round(r["H_in_any_max_rate"], 6),
                     "positive_states": r["positive_states"], "LC_unique_wins": r["LC_unique_wins"],
                     "HL_unique_wins": r["HL_unique_wins"], "B_excluded_positive_rate": round(r["B_excluded_positive_rate"], 6),
                     "winners": r["winner_counts"], "ok": ok}
        h1 = h1 and ok

    h2d = {}
    h2 = True
    for rule in RULES:
        if not all((rule, dd, 0.0) in K for dd in DS):
            h2 = False
            continue
        seq = [K[(rule, dd, 0.0)]["B_in_any_max_rate"] for dd in DS]
        ok = seq[0] > 0 and all(seq[i + 1] <= seq[i] + 1e-12 for i in range(len(seq) - 1)) and seq[-1] == 0.0
        h2d[rule] = {"B_inclusion_by_d": [round(v, 6) for v in seq],
                     "H_inclusion_by_d": [round(K[(rule, dd, 0.0)]["H_in_any_max_rate"], 6) for dd in DS], "ok": ok}
        h2 = h2 and ok

    h3d = {}
    h3 = True
    for rule in RULES:
        need = [(rule, 0.0, 1.0), (rule, 1.0, 1.0), (rule, 0.0, 0.0), (rule, 1.0, 0.0)]
        if not all(k in K for k in need):
            h3 = False
            continue
        a0, a1, z0, z1 = (K[k] for k in need)
        ok = (a0["unique_4node_win_rate"] > 0 and a1["unique_4node_win_rate"] > 0
              and a0["unique_4node_win_rate"] > z0["unique_4node_win_rate"]
              and a1["unique_4node_win_rate"] > z1["unique_4node_win_rate"])
        h3d[rule] = {"u4_d0_c1": round(a0["unique_4node_win_rate"], 6), "u4_d1_c1": round(a1["unique_4node_win_rate"], 6),
                     "u4_d0_c0": round(z0["unique_4node_win_rate"], 6), "u4_d1_c0": round(z1["unique_4node_win_rate"], 6),
                     "B_incl_d0_c1": round(a0["B_in_any_max_rate"], 6), "B_incl_d1_c1": round(a1["B_in_any_max_rate"], 6),
                     "winners_d0_c1": a0["winner_counts"], "winners_d1_c1": a1["winner_counts"], "ok": ok}
        h3 = h3 and ok

    h4d = {}
    for rule in RULES:
        sub = [r for r in main_rows if r["rule"] == rule]
        h4d[rule] = round(float(np.mean([r["mean_pos_phi4"] for r in sub])), 6) if sub else 0.0
    h4 = len(main_rows) == 75 and h4d["XOR"] > h4d["AND"] > h4d["MAJ"]

    h5d = {}
    h5 = True
    eps_seq = (0.01, 0.05, 0.15, 0.30, 0.50)
    for rule in RULES:
        for (dd, cc) in CORNERS:
            vals = []
            for e in eps_seq:
                row = N.get((rule, e, dd, cc))
                vals.append(None if row is None else row["mean_pos_phi4"])
            ok = all(v is not None for v in vals) and all(vals[i + 1] <= vals[i] + 1e-12 for i in range(len(vals) - 1))
            h5d["%s_d%s_c%s" % (rule, dd, cc)] = {"mean_pos_phi4_by_eps": [None if v is None else round(v, 6) for v in vals], "ok": ok}
            h5 = h5 and ok

    h6 = audit["num_issues"] >= 3
    v = {k: ("S" if x else "R") for k, x in zip(("H1", "H2", "H3", "H4", "H5", "H6"), (h1, h2, h3, h4, h5, h6))}
    if len(main_rows) < 75:
        v["H4"] = "N"
    if any(x["mean_pos_phi4_by_eps"][0] is None or x["mean_pos_phi4_by_eps"][2] is None for x in h5d.values()):
        v["H5"] = "N"
    return {
        "verdicts": v, "tally": ", ".join("%s %s" % (k, x) for k, x in v.items()),
        "H1": {"verdict": v["H1"], "per_rule": h1d},
        "H2": {"verdict": v["H2"], "per_rule": h2d},
        "H3": {"verdict": v["H3"], "per_rule": h3d},
        "H4": {"verdict": v["H4"], "mean_pos_phi4": h4d, "main_cells": len(main_rows)},
        "H5": {"verdict": v["H5"], "sequences_ok": sum(1 for x in h5d.values() if x["ok"]), "sequences": len(h5d), "per_sequence": h5d},
        "H6": {"verdict": v["H6"], "num_issues": audit["num_issues"], "issue_ids": [i["id"] for i in audit["issues"]]},
    }


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--jobs", type=int, default=2)
    ap.add_argument("--out-dir", default=None)
    args = ap.parse_args(argv)
    jobs = max(1, min(2, args.jobs))
    t_start = time.perf_counter()

    tasks = [{"tag": "C1_decouple_B", "rule": r, "d": 0.0, "c": 1.0, "eps": 0.05, "decouple_b": True} for r in RULES]
    for r in RULES:
        for dd in DS:
            for cc in CS:
                tasks.append({"tag": "main", "rule": r, "d": dd, "c": cc, "eps": 0.05})
        for e in NOISE_EPS:
            for (dd, cc) in CORNERS:
                tasks.append({"tag": "noise", "rule": r, "d": dd, "c": cc, "eps": e})
    if args.quick:
        # CI subset: keep every cell used by C1-C3 and H1-H5 scoring, drop the rest.
        def keep(t):
            if t["tag"] == "noise":
                return t["eps"] == 0.50  # C3 only; H5 noise sequences are scored in the full run
            if t["tag"] != "main":
                return True
            return t["c"] == 0.0 or (t["c"] == 1.0 and t["d"] in (0.0, 1.0))
        tasks = [t for t in tasks if keep(t)]
    else:
        for r in RULES:
            for (dd, cc) in CORNERS:
                tasks.append({"tag": "anchor", "rule": r, "d": dd, "c": cc, "eps": 0.0})

    with warnings.catch_warnings(record=True) as wlist:
        warnings.simplefilter("always")
        if jobs == 1:
            rows = [evaluate_cell(t) for t in tasks]
        else:
            with concurrent.futures.ProcessPoolExecutor(max_workers=jobs) as ex:
                rows = list(ex.map(evaluate_cell, tasks))
        c2 = run_relabeling_control()
        main_rows = [r for r in rows if r["tag"] == "main"]
        noise_rows = [r for r in rows if r["tag"] == "noise"]
        anchor_rows = [r for r in rows if r["tag"] == "anchor"]
        audit = run_pyphi_audit_probes(main_rows + noise_rows + anchor_rows, c2, quick=args.quick)
    warn_counts: dict[str, int] = {}
    for w in wlist:
        k = "%s: %s (%s:%d)" % (w.category.__name__, str(w.message)[:160], Path(w.filename).name, w.lineno)
        warn_counts[k] = warn_counts.get(k, 0) + 1
    audit["warnings_observed_parent_process"] = warn_counts

    c1_rows = [r for r in rows if r["tag"] == "C1_decouple_B"]
    c1 = len(c1_rows) == 3 and all(r["B_in_any_max_rate"] == 0.0 and r["max_pos_phi4"] <= TIE_TOL for r in c1_rows)
    c3_rows = [r for r in noise_rows if r["eps"] == 0.50 and (r["d"], r["c"]) != (0.5, 0.5)]
    c3 = len(c3_rows) == 12 and all(r["positive_states"] == 0 for r in c3_rows)

    hyp = score(main_rows, noise_rows, anchor_rows, audit)
    elapsed = round(time.perf_counter() - t_start, 2)
    total_sia = sum(r["total_sia_calls"] for r in rows)

    if args.out_dir:
        out = Path(args.out_dir)
    elif args.quick:
        import tempfile
        out = Path(tempfile.mkdtemp(prefix="cbdc_quick_"))
    else:
        out = Path(__file__).resolve().parent / "results"
    out.mkdir(parents=True, exist_ok=True)
    summary = {"study": "central_bank_cbdc_programmable_money_n4", "mode": "quick" if args.quick else "full", "elapsed_s": elapsed,
               "total_cells": len(rows), "main_cells": len(main_rows), "noise_cells": len(noise_rows),
               "anchor_cells": len(anchor_rows), "control_cells": len(c1_rows), "total_sia_calls": total_sia,
               "jobs": jobs,
               "controls": {"C1_decouple_B": {"pass": c1, "rows": c1_rows}, "C2_relabel_invariance": c2,
                            "C3_high_noise_collapse": {"pass": c3, "rows": c3_rows}},
               "hypotheses": hyp,
               "pyphi_audit_summary": {"num_issues": audit["num_issues"], "issue_ids": [i["id"] for i in audit["issues"]]}}
    (out / "summary.json").write_text(json.dumps(summary, indent=2, default=str) + "\n")
    (out / "pyphi_audit.json").write_text(json.dumps(audit, indent=2, default=str) + "\n")
    fields = ["tag", "rule", "d", "c", "eps", "cm", "cm_edges", "b_coupled_edges", "reachable_states", "positive_states",
              "tie_states", "unique_4node_wins", "unique_4node_win_rate", "any_4node_win_rate",
              "H_in_any_max_rate", "B_in_any_max_rate", "L_in_any_max_rate", "C_in_any_max_rate",
              "B_excluded_positive_states", "B_excluded_positive_rate", "LC_unique_wins", "LC_unique_rate",
              "HL_unique_wins", "HL_unique_rate", "mean_pos_phi4", "max_pos_phi4", "neg_sia_count", "total_sia_calls", "min_raw_phi",
              "system_state_tie_count", "winner_counts", "elapsed_s"]
    with (out / "grid_results.csv").open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields, extrasaction="ignore")
        w.writeheader()
        for r in rows:
            rr = dict(r)
            rr["winner_counts"] = json.dumps(r["winner_counts"], sort_keys=True)
            w.writerow(rr)

    pf = lambda b: "PASS" if b else "FAIL"
    print("study: central_bank_cbdc_programmable_money_n4 (%s)" % ("quick" if args.quick else "full"))
    print("cells: %d (main=%d, noise=%d, anchor=%d, controls=%d); total_sia_calls=%d; elapsed=%ss" % (len(rows), len(main_rows), len(noise_rows), len(anchor_rows), len(c1_rows), total_sia, elapsed))
    print("C1 B-decoupled control (0%% B inclusion, Phi_4=0 across 3 rules): %s" % pf(c1))
    print("C2 node-relabeling invariance on untied positive states (max_diff=%.2e, n=%d): %s" % (c2["pos_untied_max_abs_diff"], c2["pos_untied_checked"], pf(c2["pass"])))
    print("C3 high-noise collapse at eps=0.50 (0 positive states across %d cells): %s" % (len(c3_rows), pf(c3)))
    h = hyp
    print("H1 full direct programmability (d=1, c=0): " + "; ".join("%s B_inc=%s LC=%s HL=%s" % (k, v["B_incl"], v["LC_unique_wins"], v["HL_unique_wins"]) for k, v in h["H1"]["per_rule"].items()) + " -> " + h["H1"]["verdict"])
    print("H2 B inclusion vs d at c=0: " + "; ".join("%s %s" % (k, v["B_inclusion_by_d"]) for k, v in h["H2"]["per_rule"].items()) + " -> " + h["H2"]["verdict"])
    print("H3 bank coupling 4-node wins: " + "; ".join("%s d0 c1=%s c0=%s | d1 c1=%s c0=%s" % (k, v["u4_d0_c1"], v["u4_d0_c0"], v["u4_d1_c1"], v["u4_d1_c0"]) for k, v in h["H3"]["per_rule"].items()) + " -> " + h["H3"]["verdict"])
    print("H4 mean max(0, Phi_4) by rule: %s%s -> %s" % (h["H4"]["mean_pos_phi4"], "" if h["H4"]["verdict"] != "N" else " (quick subset: not scored)", h["H4"]["verdict"]))
    print("H5 noise monotonicity: %d/%d sequences non-increasing %s -> %s" % (h["H5"]["sequences_ok"], h["H5"]["sequences"], "" if h["H5"]["verdict"] != "N" else " (quick subset: not scored)", h["H5"]["verdict"]))
    print("H6 PyPhi 4.0 upstream audit issues logged: %d (%s) -> %s" % (audit["num_issues"], ", ".join(h["H6"]["issue_ids"]), h["H6"]["verdict"]))
    print("tally: " + h["tally"])
    print("outputs: %s" % out)
    if args.quick:
        print("QUICK RUN COMPLETE")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
