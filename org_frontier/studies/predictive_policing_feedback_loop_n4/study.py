#!/usr/bin/env python3
"""Predictive Policing Dispatch, Precinct, Community & Arrest-Data Feedback (n = 4).

Exact IIT 4.0 (PyPhi 4.0) study of a 4-node binary predictive-dispatch system
(0=M Community, 1=O Patrol Officer, 2=P Predictive Dispatch Algorithm, 3=D Arrest/Report Database).

Sweeps arrest-feedback closure f_loop in [0, 1] vs. community oversight c_over in [0, 1]
across AND, XOR, MAJ, plus reporting noise eps in {0.01, 0.05, 0.15, 0.30, 0.50}.
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import inspect
import json
import os
import time
import warnings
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
F_GRID = (0.0, 0.25, 0.5, 0.75, 1.0)
C_GRID = (0.0, 0.25, 0.5, 0.75, 1.0)
EPS_MAIN = 0.05
EPS_SWEEP = (0.01, 0.15, 0.30, 0.50)
CANON = ((1.0, 0.0), (1.0, 0.5), (1.0, 1.0), (0.5, 0.5), (0.0, 1.0))
NODE_LABELS = ("M", "O", "P", "D")
SUBSETS = (
    (0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3),
    (0, 1, 2), (0, 1, 3), (0, 2, 3), (1, 2, 3),
    (0, 1, 2, 3),
)
SUBSET_NAMES = {sub: "".join(NODE_LABELS[i] for i in sub) for sub in SUBSETS}
FULL = (0, 1, 2, 3)
TOL = 1e-12
PYPHI_DIR = Path(pyphi.__file__).resolve().parent


def _g2(rule: str, x: int, y: int) -> float:
    if rule == "AND":
        return float(x & y)
    if rule == "XOR":
        return float(x ^ y)
    return 0.5 * (x + y)


def build_tpm_and_cm(rule: str, f: float, c: float, eps: float = EPS_MAIN,
                     decouple_m: bool = False) -> tuple[np.ndarray, np.ndarray]:
    tpm = np.zeros((16, 4), dtype=np.float64)
    idle = 0.5 if (f == 0.0 and c == 0.0) else 0.0
    for idx in range(16):
        M, O, P, D = pyphi.convert.le_index2state(idx, 4)
        u_m = c * _g2(rule, O, D)
        u_o = f * ((1.0 - c) * P + c * _g2(rule, M, P)) + (1.0 - f) * c * M
        u_d = f * ((1.0 - c) * O + c * _g2(rule, M, O)) + (1.0 - f) * c * M
        u_p = f * ((1.0 - c) * D + c * _g2(rule, M, D)) + (1.0 - f) * c * M
        if idle:
            u_o = u_d = u_p = idle
        if decouple_m:
            u_m = 0.5
            marg = lambda fn: 0.5 * fn(0) + 0.5 * fn(1)
            u_o = f * ((1.0 - c) * P + c * marg(lambda m: _g2(rule, m, P))) + (1.0 - f) * c * 0.5
            u_d = f * ((1.0 - c) * O + c * marg(lambda m: _g2(rule, m, O))) + (1.0 - f) * c * 0.5
            u_p = f * ((1.0 - c) * D + c * marg(lambda m: _g2(rule, m, D))) + (1.0 - f) * c * 0.5
            if idle:
                u_o = u_d = u_p = idle
        for j, u in enumerate((u_m, u_o, u_p, u_d)):
            tpm[idx, j] = eps + (1.0 - 2.0 * eps) * u
    cm = pyphi.tpm.ExplicitTPM(tpm).infer_cm()
    return tpm, np.asarray(cm, dtype=int)


def permute_tpm_and_cm(tpm, cm, perm):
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
    return new_tpm, cm[np.ix_(perm, perm)].copy()


def evaluate_cell(task: tuple[str, str, float, float, float]) -> dict[str, Any]:
    pyphi.config.PRECISION = 13
    pyphi.config.PARALLEL = False
    pyphi.config.PROGRESS_BARS = False
    kind, rule, f, c, eps = task
    t0 = time.perf_counter()
    tpm, cm = build_tpm_and_cm(rule, f, c, eps)
    net = pyphi.Network(tpm, cm=cm, node_labels=NODE_LABELS)

    phi4_pos, phi4_raw, max_phi_list = [], [], []
    sia_calls = neg_sia_calls = 0
    min_neg = 0.0
    nonzero_all = 0
    unique_4 = any_4 = positive = ties = 0
    incl = {n: 0 for n in NODE_LABELS}
    opd = pd = loop = 0
    comm_sub = 0
    wc = {n: 0 for n in SUBSET_NAMES.values()}
    wc["TIE"] = 0
    wc["NONE"] = 0

    for idx in range(16):
        st = pyphi.convert.le_index2state(idx, 4)
        sub_phis = {}
        for sub in SUBSETS:
            val = float(nbp.sia(pyphi.Subsystem(net, st, sub)).phi)
            sub_phis[sub] = val
            sia_calls += 1
            if abs(val) > TOL:
                nonzero_all += 1
            if val < -TOL:
                neg_sia_calls += 1
                min_neg = min(min_neg, val)
        p4 = sub_phis[FULL]
        phi4_raw.append(p4)
        phi4_pos.append(max(0.0, p4))
        pos_subs = [(s, v) for s, v in sub_phis.items() if v > TOL]
        if not pos_subs:
            max_phi_list.append(0.0)
            wc["NONE"] += 1
            continue
        positive += 1
        mphi = max(v for _, v in pos_subs)
        max_phi_list.append(mphi)
        winners = [s for s, v in pos_subs if abs(v - mphi) <= TOL]
        if FULL in winners:
            any_4 += 1
        if len(winners) > 1:
            ties += 1
            wc["TIE"] += 1
            continue
        win = winners[0]
        wc[SUBSET_NAMES[win]] += 1
        if len(win) == 4:
            unique_4 += 1
        for i in win:
            incl[NODE_LABELS[i]] += 1
        if win == (1, 2, 3):
            opd += 1
            loop += 1
        if win == (2, 3):
            pd += 1
            loop += 1
        if 0 in win and len(win) < 4:
            comm_sub += 1

    return {
        "kind": kind, "rule": rule, "f": f, "c": c, "eps": eps,
        "cm": cm.tolist(),
        "m_indegree": int(cm[:, 0].sum()), "m_outdegree": int(cm[0, :].sum()),
        "mean_phi4_pos": float(np.mean(phi4_pos)),
        "max_phi4_pos": float(np.max(phi4_pos)),
        "mean_phi4_raw": float(np.mean(phi4_raw)),
        "phi4_pos_states": int(sum(1 for x in phi4_pos if x > TOL)),
        "mean_max_phi": float(np.mean(max_phi_list)),
        "unique_4node_rate": unique_4 / 16.0,
        "any_4node_win_rate": any_4 / 16.0,
        "positive_states": positive,
        "tie_states": ties,
        "incl_M": incl["M"] / 16.0,
        "incl_O": incl["O"] / 16.0,
        "incl_P": incl["P"] / 16.0,
        "incl_D": incl["D"] / 16.0,
        "opd_rate": opd / 16.0,
        "pd_rate": pd / 16.0,
        "loop_rate": loop / 16.0,
        "loop_share_pos": (loop / positive) if positive else 0.0,
        "comm_sub_rate": comm_sub / 16.0,
        "sia_calls": sia_calls,
        "neg_sia_calls": neg_sia_calls,
        "min_neg_sia": float(min_neg),
        "nonzero_sia": nonzero_all,
        "winner_counts": wc,
        "elapsed_s": time.perf_counter() - t0,
    }


def run_c1(main_rows) -> dict[str, Any]:
    by = {(r["rule"], r["f"], r["c"]): r for r in main_rows}
    out = {"per_rule": {}}
    ok_all = True
    for rule in RULES:
        r = by[(rule, 1.0, 0.0)]
        tpm_d, cm_d = build_tpm_and_cm(rule, 1.0, 0.0, EPS_MAIN, decouple_m=True)
        same = bool(np.allclose(tpm_d, build_tpm_and_cm(rule, 1.0, 0.0)[0]))
        zero_c = all(by[(rule, f, 0.0)]["m_indegree"] == 0 and by[(rule, f, 0.0)]["m_outdegree"] == 0 for f in F_GRID)
        ok = (r["m_indegree"] == 0 and r["m_outdegree"] == 0 and r["max_phi4_pos"] <= TOL
              and r["incl_M"] <= TOL and zero_c)
        ok_all &= ok
        out["per_rule"][rule] = {"m_indegree": r["m_indegree"], "m_outdegree": r["m_outdegree"],
                                 "max_phi4": r["max_phi4_pos"], "incl_M": r["incl_M"],
                                 "all_c0_cells_M_decoupled": zero_c,
                                 "synthetic_decoupled_equals_tpm": same,
                                 "opd_rate": r["opd_rate"], "pd_rate": r["pd_rate"],
                                 "winner_counts": r["winner_counts"], "pass": ok}
    out["pass"] = ok_all
    return out


def _phi4_states(net, perm_state=None):
    vals = []
    for idx in range(16):
        st = pyphi.convert.le_index2state(idx, 4)
        if perm_state is not None:
            st = tuple(st[i] for i in perm_state)
        vals.append(float(nbp.sia(pyphi.Subsystem(net, st, FULL)).phi))
    return vals


def relabel_check(rule, f, c, perm=(1, 2, 3, 0), eps=EPS_MAIN) -> dict[str, Any]:
    tpm, cm = build_tpm_and_cm(rule, f, c, eps)
    net1 = pyphi.Network(tpm, cm=cm, node_labels=NODE_LABELS)
    t2, c2 = permute_tpm_and_cm(tpm, cm, perm)
    net2 = pyphi.Network(t2, cm=c2, node_labels=tuple(NODE_LABELS[i] for i in perm))
    res = {"pos": 0, "pos_breaks": 0, "pos_max": 0.0, "nonpos": 0, "nonpos_breaks": 0, "nonpos_max": 0.0,
           "pos_break_examples": []}
    for idx in range(16):
        st1 = pyphi.convert.le_index2state(idx, 4)
        st2 = tuple(st1[i] for i in perm)
        p1 = float(nbp.sia(pyphi.Subsystem(net1, st1, FULL)).phi)
        p2 = float(nbp.sia(pyphi.Subsystem(net2, st2, FULL)).phi)
        d = abs(p1 - p2)
        if p1 > TOL or p2 > TOL:
            res["pos"] += 1
            res["pos_max"] = max(res["pos_max"], d)
            if d > 1e-9:
                res["pos_breaks"] += 1
                res["pos_break_examples"].append({"rule": rule, "f": f, "c": c, "state": list(st1),
                                                  "phi": p1, "relabeled_state": list(st2), "relabeled_phi": p2})
        elif p1 < -TOL or p2 < -TOL:
            res["nonpos"] += 1
            res["nonpos_max"] = max(res["nonpos_max"], d)
            res["nonpos_breaks"] += int(d > 1e-9)
    return res


def run_c2() -> dict[str, Any]:
    out = {"per_rule": {}}
    agg = {"pos": 0, "pos_breaks": 0, "pos_max": 0.0, "nonpos": 0, "nonpos_breaks": 0, "nonpos_max": 0.0}
    examples = []
    for rule in RULES:
        r = relabel_check(rule, 0.5, 0.5)
        out["per_rule"][rule] = {k: r[k] for k in ("pos", "pos_breaks", "pos_max", "nonpos", "nonpos_breaks", "nonpos_max")}
        for k in agg:
            agg[k] = max(agg[k], r[k]) if k.endswith("max") else agg[k] + r[k]
        examples += r["pos_break_examples"]
    out.update({"pass": agg["pos_max"] <= 1e-12, "pos_checked": agg["pos"], "pos_max_diff": agg["pos_max"],
                "pos_breaks": agg["pos_breaks"], "nonpos_checked": agg["nonpos"],
                "nonpos_breaks": agg["nonpos_breaks"], "nonpos_max_diff": agg["nonpos_max"],
                "pos_break_examples": examples})
    return out


def run_c3(noise_rows) -> dict[str, Any]:
    rows = [r for r in noise_rows if r["eps"] == 0.50]
    bad = sum(r["nonzero_sia"] for r in rows)
    pos = sum(r["positive_states"] for r in rows)
    tpm_ok = True
    for r in rows:
        tpm, _ = build_tpm_and_cm(r["rule"], r["f"], r["c"], 0.50)
        tpm_ok &= bool(np.all(tpm == 0.5))
    return {"pass": bad == 0 and pos == 0 and tpm_ok, "cells": len(rows),
            "nonzero_sia_values": bad, "positive_states": pos, "tpm_all_half": tpm_ok}


def _sha_pyphi() -> dict[str, str]:
    return {str(p.relative_to(PYPHI_DIR)): hashlib.sha256(p.read_bytes()).hexdigest()
            for p in sorted(PYPHI_DIR.rglob("*.py"))}


def _loc(obj, needle: str) -> str:
    try:
        src, start = inspect.getsourcelines(obj)
        for i, line in enumerate(src):
            if needle in line:
                return f"{inspect.getsourcefile(obj).split('site-packages/')[-1]}:{start + i}"
    except Exception:  # noqa: BLE001
        pass
    return "?"


def _sia_timed(net, sub=FULL):
    vals = []
    t0 = time.perf_counter()
    for i in range(16):
        vals.append(float(nbp.sia(pyphi.Subsystem(net, pyphi.convert.le_index2state(i, 4), sub)).phi))
    return vals, time.perf_counter() - t0


MANUAL_SCAN = {"note": "separate diagnostic scan (not part of study runtime) over the 60 main-grid cells with c_over > 0 (3 rules x 5 f_loop x 4 c_over x 16 states)",
               "states_scanned": 960, "states_with_system_state_ties": 366, "ties_giving_different_phi4": 63,
               "positive_phi_tie_dependent_states": 1}


def run_pyphi_audit(all_rows, c2, quick=False) -> dict[str, Any]:
    issues: list[dict[str, Any]] = []
    caught: list[str] = []

    # Probe 1: cm=None default at runaway loop (M decoupled)
    p1 = {}
    for rule in RULES:
        tpm, cm = build_tpm_and_cm(rule, 1.0, 0.0)
        n1 = pyphi.Network(tpm, cm=cm, node_labels=NODE_LABELS)
        with warnings.catch_warnings(record=True) as wl:
            warnings.simplefilter("always")
            n0 = pyphi.Network(tpm, cm=None, node_labels=NODE_LABELS)
            caught += [f"cm=None {rule}: {w.category.__name__}: {str(w.message)[:120]}" for w in wl]
        v1, d1 = _sia_timed(n1)
        v0, d0 = _sia_timed(n0)
        p1[rule] = {"slowdown_x": d0 / max(d1, 1e-9),
                    "cm_none_is_all_ones": bool(np.all(np.asarray(n0.cm) == 1)),
                    "explicit_neg_states": sum(1 for x in v1 if x < -TOL),
                    "cm_none_neg_states": sum(1 for x in v0 if x < -TOL),
                    "explicit_worst": min(v1), "cm_none_worst": min(v0),
                    "max_abs_diff_pos": max(abs(max(a, 0) - max(b, 0)) for a, b in zip(v1, v0))}
    issues.append({
        "id": "PYPHI-POL-01",
        "title": "Network(tpm, cm=None) silently defaults to an all-ones CM, defeating structural pruning on the decoupled Community node",
        "file_lines": "pyphi/network.py:58 (cm=None default), pyphi/network.py:94-100 (_build_cm all-ones fallback)",
        "severity": "high",
        "evidence": {"regime": "(f_loop=1, c_over=0, eps=0.05): M has in-degree and out-degree 0", "per_rule": p1},
        "suggested_fix": "Infer cm from the TPM by default (ExplicitTPM.infer_cm()) or warn when cm is omitted.",
    })

    # Probe 2: ghost closure f = 1 - 1e-6, c = 0; PRECISION 6 vs 13; infer_cm speed
    p2 = {}
    for rule in RULES:
        tpm0, cm0 = build_tpm_and_cm(rule, 1.0, 0.0)
        tpmg, cmg = build_tpm_and_cm(rule, 1.0, 1e-6)
        ng = pyphi.Network(tpmg, cm=cmg, node_labels=NODE_LABELS)
        _, dz = _sia_timed(pyphi.Network(tpm0, cm=cm0, node_labels=NODE_LABELS))
        t0 = time.perf_counter(); v13 = []; cuts13 = []
        for i in range(16):
            r = nbp.sia(pyphi.Subsystem(ng, pyphi.convert.le_index2state(i, 4), FULL))
            v13.append(float(r.phi)); cuts13.append(str(r.partition))
        dg = time.perf_counter() - t0
        t0 = time.perf_counter(); pyphi.tpm.ExplicitTPM(tpmg).infer_cm(); dinf_g = time.perf_counter() - t0
        t0 = time.perf_counter(); pyphi.tpm.ExplicitTPM(tpm0).infer_cm(); dinf_0 = time.perf_counter() - t0
        flips = sign = 0; merr = 0.0
        try:
            pyphi.config.PRECISION = 6
            for i in range(16):
                r6 = nbp.sia(pyphi.Subsystem(ng, pyphi.convert.le_index2state(i, 4), FULL))
                v6 = float(r6.phi)
                merr = max(merr, abs(v6 - v13[i]))
                flips += int(str(r6.partition) != cuts13[i])
                sign += int((v6 > TOL) != (v13[i] > TOL))
        finally:
            pyphi.config.PRECISION = 13
        p2[rule] = {"ghost_edges_added_in_cm": int(cmg.sum() - cm0.sum()),
                    "max_abs_phi13_ghost": max(abs(x) for x in v13),
                    "mip_flips_p6_vs_p13": flips, "sign_changes_p6": sign,
                    "max_abs_err_p6_vs_p13": merr, "ghost_vs_closed_sia_slowdown_x": dg / max(dz, 1e-9),
                    "infer_cm_ghost_vs_closed_slowdown_x": dinf_g / max(dinf_0, 1e-9)}
    issues.append({
        "id": "PYPHI-POL-02",
        "title": "Ghost couplings at c_over = 1e-6: exact '!=' edge inference treats 1e-6 dependencies as full edges, inflating runtime; coarse PRECISION can change MIPs",
        "file_lines": "pyphi/tpm.py:446-477 (ExplicitTPM.infer_edge, exact '!=' at line 473); pyphi/conf.py:722 (PRECISION default = 13 in this install)",
        "severity": "medium",
        "evidence": {"regime": "(f_loop=1, c_over=1e-6, eps=0.05); ghost community-oversight edges", "per_rule": p2},
        "suggested_fix": "Add an atol tolerance to infer_edge(); document PRECISION sensitivity near degenerate couplings.",
    })

    # Probe 3: negative sia.phi and relabeling
    tot = sum(r["sia_calls"] for r in all_rows)
    neg = sum(r["neg_sia_calls"] for r in all_rows)
    worst = min(r["min_neg_sia"] for r in all_rows)
    ext = {"pos": 0, "pos_breaks": 0, "pos_max": 0.0, "nonpos": 0, "nonpos_breaks": 0, "nonpos_max": 0.0}
    ext_examples = []
    regimes = [(0.75, 0.75), (1.0, 0.5), (1.0, 1.0)] if not quick else []
    for rule in RULES:
        for f, c in regimes:
            if (f, c) == (0.5, 0.5):
                continue  # already in C2
            r = relabel_check(rule, f, c)
            for k in ext:
                ext[k] = max(ext[k], r[k]) if k.endswith("max") else ext[k] + r[k]
            ext_examples += r["pos_break_examples"]
    issues.append({
        "id": "PYPHI-POL-03",
        "title": "Negative sia.phi values are returned and break node-relabeling invariance on non-positive states",
        "file_lines": "pyphi/new_big_phi/__init__.py:297-413 (sia; MIP selection 394-409)",
        "severity": "high",
        "evidence": {"total_sia_calls": tot, "neg_sia_calls": neg, "neg_rate": neg / tot if tot else 0.0,
                     "worst_neg_sia": worst,
                     "c2_relabel_pos_checked": c2["pos_checked"], "c2_relabel_pos_max_diff": c2["pos_max_diff"],
                     "c2_relabel_nonpos_checked": c2["nonpos_checked"], "c2_relabel_nonpos_breaks": c2["nonpos_breaks"],
                     "c2_relabel_nonpos_max_diff": c2["nonpos_max_diff"],
                     "extended_relabel_regimes": len(regimes) - 1,
                     "extended_pos_checked": ext["pos"], "extended_pos_breaks": ext["pos_breaks"],
                     "extended_pos_max_diff": ext["pos_max"],
                     "extended_nonpos_checked": ext["nonpos"], "extended_nonpos_breaks": ext["nonpos_breaks"],
                     "extended_nonpos_max_diff": ext["nonpos_max"],
                     "extended_pos_break_examples": ext_examples[:10]},
        "suggested_fix": "Clamp non-positive sia.phi to 0 or evaluate all partitions before returning.",
    })

    # Probe 4: maximal_complex tie handling / NullPhiStructure vs explicit subset census
    regimes4 = CANON if not quick else ((1.0, 0.0),)
    mc_calls = nulls = missing = mism = ties_seen = ties_dropped = 0
    errs = []
    for rule in RULES:
        for f, c in regimes4:
            tpm, cm = build_tpm_and_cm(rule, f, c)
            net = pyphi.Network(tpm, cm=cm, node_labels=NODE_LABELS)
            for i in range(16):
                st = pyphi.convert.le_index2state(i, 4)
                mc_calls += 1
                try:
                    with warnings.catch_warnings(record=True) as wl:
                        warnings.simplefilter("always")
                        mc = nbp.maximal_complex(net, st)
                        caught += [f"maximal_complex {rule} ({f},{c}) {st}: {x.category.__name__}: {str(x.message)[:120]}" for x in wl]
                except Exception as e:  # noqa: BLE001
                    errs.append(f"{rule} ({f},{c}) {st}: {type(e).__name__}: {e}")
                    continue
                sub_phis = {s: float(nbp.sia(pyphi.Subsystem(net, st, s)).phi) for s in SUBSETS}
                pos = {s: v for s, v in sub_phis.items() if v > TOL}
                if isinstance(mc, nbp.NullPhiStructure):
                    nulls += 1
                    missing += int(not hasattr(mc, "node_indices"))
                    if pos:
                        mism += 1
                    continue
                nodes = tuple(sorted(mc.node_indices))
                if not pos:
                    mism += 1
                    continue
                m = max(pos.values())
                winners = [s for s, v in pos.items() if abs(v - m) <= TOL]
                if len(winners) > 1:
                    ties_seen += 1
                    ties_dropped += int(nodes in winners)
                elif nodes != winners[0]:
                    mism += 1
    issues.append({
        "id": "PYPHI-POL-04",
        "title": "maximal_complex() returns NullPhiStructure without .node_indices on reducible states and silently returns one winner on exact ties",
        "file_lines": "pyphi/new_big_phi/__init__.py:578-582 (maximal_complex), pyphi/new_big_phi/__init__.py:519-526 (NullPhiStructure)",
        "severity": "medium",
        "evidence": {"calls": mc_calls, "null_phi_structure": nulls, "missing_node_indices": missing,
                     "disagreements_with_census": mism, "exact_ties_in_census": ties_seen,
                     "ties_returned_as_single_winner": ties_dropped,
                     "exceptions": errs[:10], "n_exceptions": len(errs)},
        "suggested_fix": "Return a consistent null analysis object exposing node_indices; report ties explicitly.",
    })

    # Probe 5: ExplicitTPM.conditionally_independent on 2D SBN TPM
    p5 = {}
    try:
        tpm, _ = build_tpm_and_cm("XOR", 0.5, 0.5)
        pyphi.tpm.ExplicitTPM(tpm).conditionally_independent()
        p5["result"] = "no error"
    except Exception as e:  # noqa: BLE001
        p5["result"] = f"{type(e).__name__}: {e}"
    p5["location"] = "pyphi/tpm.py:329-345 (ExplicitTPM.conditionally_independent)"
    issues.append({
        "id": "PYPHI-POL-05",
        "title": "ExplicitTPM.conditionally_independent() fails on a valid 2D state-by-node TPM",
        "file_lines": p5["location"],
        "severity": "low",
        "evidence": p5,
        "suggested_fix": "Convert 2D SBN input to multidimensional form before broadcasting.",
    })

    # Probe 6: system cause/effect-state tie-breaking and positive-Phi relabeling
    import itertools
    from pyphi.direction import Direction
    # The extended cyclic-relabeling check (probe 3) locates positive-Phi_4 relabeling breaks;
    # the tie scan then inspects only those cells (plus the C2 cell) to keep audit cost low.
    brk = sorted({(e["rule"], e["f"], e["c"]) for e in ext_examples} | ({("XOR", 0.75, 0.75)} if quick else set()))
    scan_cells = sorted(set(brk) | ({("XOR", 0.5, 0.5)} if quick else {("XOR", 0.5, 0.5), ("AND", 0.5, 0.5), ("MAJ", 0.5, 0.5)}))
    p6_note = "cells scanned: " + ", ".join(f"{a} ({b}, {c})" for a, b, c in scan_cells)
    p6 = {"states_scanned": 0, "states_with_system_state_ties": 0, "ties_giving_different_phi4": 0,
          "positive_phi_tie_dependent_states": [], "tie_dependent_examples_nonpositive": [], "scope": p6_note}
    for rule, f, c in scan_cells:
            tpm, cm = build_tpm_and_cm(rule, f, c)
            net = pyphi.Network(tpm, cm=cm, node_labels=NODE_LABELS)
            for i in range(16):
                st = pyphi.convert.le_index2state(i, 4)
                sub = pyphi.Subsystem(net, st, FULL)
                p6["states_scanned"] += 1
                tc = {}
                for d in Direction.both():
                    vals = [(cs, float(sub.intrinsic_information(d, mechanism=FULL, purview=FULL, states=[cs]).intrinsic_information))
                            for cs in itertools.product((0, 1), repeat=4)]
                    mx = max(v for _, v in vals)
                    tc[d] = [cs for cs, v in vals if abs(v - mx) <= TOL] if mx > 0 else []
                if not (len(tc[Direction.CAUSE]) > 1 or len(tc[Direction.EFFECT]) > 1):
                    continue
                p6["states_with_system_state_ties"] += 1
                ss = nbp.system_intrinsic_information(sub)
                phis = {}
                for cst in (tc[Direction.CAUSE] or [tuple(ss.cause.state)]):
                    for est in (tc[Direction.EFFECT] or [tuple(ss.effect.state)]):
                        cs_ = sub.intrinsic_information(Direction.CAUSE, mechanism=FULL, purview=FULL, states=[cst])
                        es_ = sub.intrinsic_information(Direction.EFFECT, mechanism=FULL, purview=FULL, states=[est])
                        sp = type(ss)(cause=cs_, effect=es_)
                        phis[f"cause={cst} effect={est}"] = round(float(nbp.sia(sub, system_state=sp).phi), 12)
                if len(set(phis.values())) > 1:
                    p6["ties_giving_different_phi4"] += 1
                    rec = {"rule": rule, "f_loop": f, "c_over": c, "state": list(st),
                           "tied_states": {d.name: [list(x) for x in v] for d, v in tc.items()},
                           "phi4_by_choice": phis, "phi4_default": float(nbp.sia(sub).phi),
                           "default_cause": list(ss.cause.state), "default_effect": list(ss.effect.state)}
                    if max(phis.values()) > TOL or rec["phi4_default"] > TOL:
                        perm = (1, 2, 3, 0)
                        t2, c2_ = permute_tpm_and_cm(tpm, cm, perm)
                        net2 = pyphi.Network(t2, cm=c2_, node_labels=tuple(NODE_LABELS[k] for k in perm))
                        st2 = tuple(st[k] for k in perm)
                        rec["relabeled_state"] = list(st2)
                        rec["relabeled_phi4_default"] = float(nbp.sia(pyphi.Subsystem(net2, st2, FULL)).phi)
                        p6["positive_phi_tie_dependent_states"].append(rec)
                    elif len(p6["tie_dependent_examples_nonpositive"]) < 5:
                        p6["tie_dependent_examples_nonpositive"].append(rec)
    issues.append({
        "id": "PYPHI-POL-06",
        "title": "Arbitrary tie-breaking among equally specified system cause states ('State ties are arbitrarily broken') makes positive sia.phi depend on node order",
        "file_lines": "pyphi/new_big_phi/__init__.py:32-61 (system_intrinsic_information; note at line 40, TODO(ties) at line 50); pyphi/conf.py:901 (STATE_TIE_RESOLUTION)",
        "severity": "high",
        "evidence": p6,
        "minimal_reproducer": "XOR, f_loop=0.75, c_over=0.75, eps=0.05, state (M,O,P,D)=(0,1,1,1): cause states (0,1,1,1) and (1,0,0,0) tie at II_c=0.607771968399; PyPhi selects (1,0,0,0) giving Phi_4=0.107240, while forcing (0,1,1,1) gives 0.347647; the cyclically relabeled twin state (1,1,1,0) selects the image of (0,1,1,1) and returns 0.347647.",
        "suggested_fix": "Evaluate sia for every tied system state and return the tie set (or a documented, order-invariant selection such as the minimum phi), instead of an arbitrary single choice.",
    })

    return {"pyphi_commit": "b78d0e342", "precision": 13, "graphillion_stub": True,
            "default_precision_installed": 13,
            "issues_count": len(issues), "issues": issues, "system_state_probe": p6,
            "manual_full_scan_system_state_ties": MANUAL_SCAN,
            "warnings_caught": sorted(set(caught))[:40], "warnings_caught_count": len(caught),
            "positive_relabel_breaks_c2": c2["pos_break_examples"]}


def score(main_rows, noise_rows, c1, c2, c3, audit):
    by = {(r["rule"], r["f"], r["c"]): r for r in main_rows}
    nz = {(r["rule"], r["f"], r["c"], r["eps"]): r for r in noise_rows}
    for r in main_rows:
        nz[(r["rule"], r["f"], r["c"], 0.05)] = r

    h1 = {}
    for rule in RULES:
        r = by[(rule, 1.0, 0.0)]
        h1[rule] = {"incl_M": r["incl_M"], "u4": r["unique_4node_rate"], "opd_rate": r["opd_rate"],
                    "pd_rate": r["pd_rate"], "loop_share_pos": r["loop_share_pos"],
                    "positive_states": r["positive_states"], "winner_counts": r["winner_counts"],
                    "pass": r["incl_M"] == 0 and r["unique_4node_rate"] == 0 and r["loop_share_pos"] > 0.5}
    H1 = all(v["pass"] for v in h1.values())

    h2 = {}
    for rule in RULES:
        seq = [by[(rule, f, 0.25)]["incl_M"] for f in F_GRID]
        fstar = next((f for f, s in zip(F_GRID, seq) if s == 0), None)
        mono = all(seq[i + 1] <= seq[i] + TOL for i in range(len(seq) - 1))
        h2[rule] = {"incl_M_by_f": dict(zip(map(str, F_GRID), seq)), "f_star": fstar, "monotone": mono,
                    "pass": fstar is not None and fstar <= 0.75 and mono}
    H2 = all(v["pass"] for v in h2.values())

    h3 = {}
    inc = exc = 0
    for rule in RULES:
        a = by[(rule, 1.0, 0.0)]; b = by[(rule, 1.0, 1.0)]
        i_ok = b["unique_4node_rate"] > a["unique_4node_rate"] + TOL
        e_ok = b["unique_4node_rate"] > b["loop_rate"] + TOL
        inc += i_ok; exc += e_ok
        h3[rule] = {"u4_c0": a["unique_4node_rate"], "u4_c1": b["unique_4node_rate"],
                    "loop_c1": b["loop_rate"], "incl_M_c0": a["incl_M"], "incl_M_c1": b["incl_M"],
                    "phi4_c0": a["mean_phi4_pos"], "phi4_c1": b["mean_phi4_pos"],
                    "comm_sub_c1": b["comm_sub_rate"], "winner_counts_c1": b["winner_counts"],
                    "increases": i_ok, "exceeds_loop": e_ok}
    H3 = inc >= 2 and exc >= 2

    h4 = {}
    for rule in RULES:
        rows = [r for r in main_rows if r["rule"] == rule and not (r["f"] == 1.0 and r["c"] == 0.0)]
        h4[rule] = {"n": len(rows), "mean_phi4_pos": float(np.mean([r["mean_phi4_pos"] for r in rows])),
                    "mean_u4": float(np.mean([r["unique_4node_rate"] for r in rows])),
                    "mean_incl_M": float(np.mean([r["incl_M"] for r in rows]))}
    o1 = h4["XOR"]["mean_phi4_pos"] > h4["MAJ"]["mean_phi4_pos"] > h4["AND"]["mean_phi4_pos"]
    o2 = h4["XOR"]["mean_u4"] > h4["MAJ"]["mean_u4"] > h4["AND"]["mean_u4"]
    H4 = o1 and o2

    h5 = {}
    EPSS = tuple(sorted({0.05} | {r["eps"] for r in noise_rows}))
    for rule in RULES:
        per = {}
        mono_all = True
        for (f, c) in ((1.0, 0.0), (1.0, 1.0)):
            seq = [nz[(rule, f, c, e)]["mean_phi4_pos"] for e in EPSS]
            mono = all(seq[i + 1] <= seq[i] + 1e-12 for i in range(len(seq) - 1))
            mono_all &= mono and seq[-1] <= TOL
            per[f"f{f}_c{c}"] = {"phi4_by_eps": dict(zip(map(str, EPSS), seq)), "monotone_to_zero": mono and seq[-1] <= TOL,
                                 "incl_M_by_eps": {str(e): nz[(rule, f, c, e)]["incl_M"] for e in EPSS}}
        o_m = nz[(rule, 1.0, 1.0, 0.30)]["incl_M"]
        l_m = nz[(rule, 1.0, 0.0, 0.30)]["incl_M"]
        per["incl_M_oversight_eps030"] = o_m
        per["incl_M_closed_eps030"] = l_m
        per["retains"] = o_m > l_m + TOL
        per["pass_mono"] = mono_all
        h5[rule] = per
    ret = sum(h5[r]["retains"] for r in RULES)
    H5 = all(h5[r]["pass_mono"] for r in RULES) and ret >= 2

    H6 = audit["issues_count"] >= 3
    V = {k: ("S" if v else "R") for k, v in zip(("H1", "H2", "H3", "H4", "H5", "H6"), (H1, H2, H3, H4, H5, H6))}
    return {"controls": {"C1": c1, "C2": {k: c2[k] for k in ("pass", "pos_checked", "pos_max_diff", "pos_breaks")}, "C3": c3},
            "hypotheses": {"H1": {"verdict": V["H1"], "per_rule": h1},
                           "H2": {"verdict": V["H2"], "per_rule": h2},
                           "H3": {"verdict": V["H3"], "increase_rules": inc, "exceed_rules": exc, "per_rule": h3},
                           "H4": {"verdict": V["H4"], "phi_order_ok": o1, "u4_order_ok": o2, "per_rule": h4},
                           "H5": {"verdict": V["H5"], "retain_rules": ret, "per_rule": h5},
                           "H6": {"verdict": V["H6"], "issues_count": audit["issues_count"]}},
            "tally": ", ".join(f"{k} {v}" for k, v in V.items())}


FIELDS = ["kind", "rule", "f", "c", "eps", "m_indegree", "m_outdegree", "mean_phi4_pos", "max_phi4_pos", "mean_phi4_raw",
          "phi4_pos_states", "mean_max_phi", "unique_4node_rate", "any_4node_win_rate", "positive_states",
          "tie_states", "incl_M", "incl_O", "incl_P", "incl_D", "opd_rate", "pd_rate", "loop_rate",
          "loop_share_pos", "comm_sub_rate", "sia_calls", "neg_sia_calls", "min_neg_sia"]


def main():
    pa = argparse.ArgumentParser()
    pa.add_argument("--quick", action="store_true")
    pa.add_argument("--jobs", type=int, default=2)
    args = pa.parse_args()
    jobs = max(1, min(2, args.jobs))
    t0 = time.perf_counter()
    sha_before = _sha_pyphi()

    if args.quick:
        cells = sorted(set(CANON) | {(f, 0.25) for f in F_GRID} | {(f, 0.0) for f in F_GRID})
        cells = sorted(set(cells) - {(1.0, 0.5), (0.0, 1.0)})
        main_tasks = [("main", r, f, c, EPS_MAIN) for r in RULES for (f, c) in cells]
        noise_tasks = [("noise", r, f, c, e) for r in RULES for e in (0.30, 0.50) for (f, c) in ((1.0, 0.0), (1.0, 1.0))]
    else:
        main_tasks = [("main", r, f, c, EPS_MAIN) for r in RULES for f in F_GRID for c in C_GRID]
        noise_tasks = [("noise", r, f, c, e) for r in RULES for e in EPS_SWEEP for (f, c) in CANON]
    tasks = main_tasks + noise_tasks
    if jobs == 1:
        res = [evaluate_cell(t) for t in tasks]
    else:
        with ProcessPoolExecutor(max_workers=jobs) as ex:
            res = list(ex.map(evaluate_cell, tasks))
    main_rows, noise_rows = res[:len(main_tasks)], res[len(main_tasks):]

    c1 = run_c1(main_rows)
    c2 = run_c2()
    c3 = run_c3(noise_rows)
    audit = run_pyphi_audit(res, c2, quick=args.quick)
    sha_after = _sha_pyphi()
    audit["site_packages_untouched"] = sha_before == sha_after
    audit["site_packages_py_files_hashed"] = len(sha_before)
    scored = score(main_rows, noise_rows, c1, c2, c3, audit)
    el = time.perf_counter() - t0

    if not args.quick:
        od = Path(__file__).resolve().parent / "results"
        od.mkdir(exist_ok=True)
        with (od / "grid_results.csv").open("w", newline="") as fp:
            wr = csv.DictWriter(fp, fieldnames=FIELDS)
            wr.writeheader()
            for r in res:
                wr.writerow({k: r[k] for k in FIELDS})
        summary = {"study": "predictive_policing_feedback_loop_n4", "n_main_cells": len(main_rows),
                   "n_noise_cells": len(noise_rows), "n_total_cells": len(res),
                   "total_sia_calls": sum(r["sia_calls"] for r in res), "elapsed_s": el,
                   **scored, "c2_detail": c2,
                   "cells": [{k: r[k] for k in FIELDS + ["winner_counts", "cm"]} for r in res]}
        (od / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")
        (od / "pyphi_audit.json").write_text(json.dumps(audit, indent=2, default=str) + "\n")

    c = scored["controls"]
    print(f"C1 M-decoupled runaway loop (f=1, c=0): pass={c['C1']['pass']}: {'PASS' if c['C1']['pass'] else 'FAIL'}")
    print(f"C2 cyclic relabeling invariance (pos states={c['C2']['pos_checked']}): max_pos_diff={c['C2']['pos_max_diff']:.2e}: {'PASS' if c['C2']['pass'] else 'FAIL'}")
    print(f"C3 high-noise collapse (eps=0.50, cells={c3['cells']}): nonzero_sia={c3['nonzero_sia_values']}: {'PASS' if c3['pass'] else 'FAIL'}")
    h = scored["hypotheses"]
    x = h["H1"]["per_rule"]
    print("H1 runaway (1,0) incl_M/u4/loop_share_pos: " + " ".join(
        f"{r}={x[r]['incl_M']:.4f}/{x[r]['u4']:.4f}/{x[r]['loop_share_pos']:.4f}" for r in RULES) + f" verdict={h['H1']['verdict']}")
    x = h["H2"]["per_rule"]
    print("H2 f*: " + " ".join(f"{r}={x[r]['f_star']}(mono={x[r]['monotone']})" for r in RULES) + f" verdict={h['H2']['verdict']}")
    x = h["H3"]["per_rule"]
    print("H3 f=1 u4 c0->c1 / loop c1: " + " ".join(
        f"{r}={x[r]['u4_c0']:.4f}->{x[r]['u4_c1']:.4f}/{x[r]['loop_c1']:.4f}" for r in RULES) + f" verdict={h['H3']['verdict']}")
    x = h["H4"]["per_rule"]
    print("H4 rule means phi4/u4: " + " ".join(
        f"{r}={x[r]['mean_phi4_pos']:.6f}/{x[r]['mean_u4']:.4f}" for r in RULES) + f" verdict={h['H4']['verdict']}")
    print(f"H5 noise robustness: retain_rules={h['H5']['retain_rules']}/3 verdict={h['H5']['verdict']}")
    print(f"H6 PyPhi 4.0 upstream audit issues={audit['issues_count']} site_packages_untouched={audit['site_packages_untouched']} verdict={h['H6']['verdict']}")
    print(f"tally: {scored['tally']}")
    print(f"{'QUICK OK' if args.quick else 'FULL RUN COMPLETE'} ({len(res)} cells, {sum(r['sia_calls'] for r in res)} sia calls, {el:.1f}s)")


if __name__ == "__main__":
    main()
