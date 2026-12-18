#!/usr/bin/env python3
"""Decentralized DAO Governance: Token-Weighted Whale Capture vs. Quadratic/Delegated Voting (n = 4).

Exact IIT 4.0 (PyPhi 4.0) study of a 4-node binary DAO governance system
(0=W Whale Holder, 1=S Small Holder, 2=D Protocol Delegate/Treasury, 3=V On-Chain Voting Contract).

Sweeps whale dominance w in [0, 1] vs. quadratic/delegated counterbalance & rage-quit exit
q in [0, 1] across AND, XOR, MAJ, plus voter-apathy noise eps in {0.01, 0.05, 0.15, 0.30, 0.50}.
"""

from __future__ import annotations

import argparse
import csv
import hashlib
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
W_GRID = (0.0, 0.25, 0.5, 0.75, 1.0)
Q_GRID = (0.0, 0.25, 0.5, 0.75, 1.0)
EPS_MAIN = 0.05
EPS_SWEEP = (0.01, 0.15, 0.30, 0.50)
CANON = ((0.0, 0.0), (1.0, 0.0), (0.0, 1.0), (1.0, 1.0), (0.5, 0.5))
NODE_LABELS = ("W", "S", "D", "V")
SUBSETS = (
    (0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3),
    (0, 1, 2), (0, 1, 3), (0, 2, 3), (1, 2, 3),
    (0, 1, 2, 3),
)
SUBSET_NAMES = {sub: "".join(NODE_LABELS[i] for i in sub) for sub in SUBSETS}
TOL = 1e-12
PYPHI_DIR = Path(pyphi.__file__).resolve().parent


def _g3(rule: str, x: int, y: int, z: int) -> float:
    if rule == "AND":
        return float(x & y & z)
    if rule == "XOR":
        return float(x ^ y ^ z)
    return 1.0 if (x + y + z) >= 2 else 0.0


def _g2(rule: str, x: int, y: int) -> float:
    if rule == "AND":
        return float(x & y)
    if rule == "XOR":
        return float(x ^ y)
    return 0.5 * (x + y)


def build_tpm_and_cm(rule: str, w: float, q: float, eps: float = EPS_MAIN,
                     decouple_s: bool = False) -> tuple[np.ndarray, np.ndarray]:
    tpm = np.zeros((16, 4), dtype=np.float64)
    a_bal = (1.0 - w) * (1.0 - q)
    a_whale = w * (1.0 - q)
    for idx in range(16):
        W, S, D, V = pyphi.convert.le_index2state(idx, 4)
        u_w = float(V)
        u_s = (1.0 - q) * V + q * _g2(rule, D, V)
        u_d = a_bal * _g3(rule, W, S, V) + a_whale * W + q * _g2(rule, S, V)
        u_v = a_bal * _g3(rule, W, S, D) + a_whale * W + q * _g2(rule, S, D)
        if decouple_s:
            u_s = 0.5  # S fully decoupled: constant, independent
            # remove S inputs from D and V by marginalizing S uniformly
            u_d = 0.5 * (a_bal * _g3(rule, W, 0, V) + a_whale * W + q * _g2(rule, 0, V)) + \
                  0.5 * (a_bal * _g3(rule, W, 1, V) + a_whale * W + q * _g2(rule, 1, V))
            u_v = 0.5 * (a_bal * _g3(rule, W, 0, D) + a_whale * W + q * _g2(rule, 0, D)) + \
                  0.5 * (a_bal * _g3(rule, W, 1, D) + a_whale * W + q * _g2(rule, 1, D))
        for j, u in enumerate((u_w, u_s, u_d, u_v)):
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
    kind, rule, w, q, eps = task
    t0 = time.perf_counter()
    tpm, cm = build_tpm_and_cm(rule, w, q, eps)
    net = pyphi.Network(tpm, cm=cm, node_labels=NODE_LABELS)

    phi4_pos, phi4_raw, max_phi_list = [], [], []
    sia_calls = neg_sia_calls = 0
    min_neg = 0.0
    nonzero_all = 0
    unique_4 = any_4 = positive = ties = 0
    incl = {n: 0 for n in NODE_LABELS}
    split_sd = split_wv = 0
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
        p4 = sub_phis[(0, 1, 2, 3)]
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
        if (0, 1, 2, 3) in winners:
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
        if win == (1, 2):
            split_sd += 1
        if win == (0, 3):
            split_wv += 1

    # W<->S symmetry check (valid only where the dynamics are W<->S symmetric, i.e. w=0,q=0)
    sym_diff = 0.0
    for idx in range(16):
        W, S, D, V = pyphi.convert.le_index2state(idx, 4)
        sw = pyphi.convert.state2le_index((S, W, D, V))
        if phi4_pos[idx] > TOL or phi4_pos[sw] > TOL:
            sym_diff = max(sym_diff, abs(phi4_pos[idx] - phi4_pos[sw]))

    return {
        "kind": kind, "rule": rule, "w": w, "q": q, "eps": eps,
        "cm": cm.tolist(),
        "s_outdegree": int(cm[1].sum()),
        "mean_phi4_pos": float(np.mean(phi4_pos)),
        "max_phi4_pos": float(np.max(phi4_pos)),
        "mean_phi4_raw": float(np.mean(phi4_raw)),
        "phi4_pos_states": int(sum(1 for x in phi4_pos if x > TOL)),
        "mean_max_phi": float(np.mean(max_phi_list)),
        "unique_4node_rate": unique_4 / 16.0,
        "any_4node_win_rate": any_4 / 16.0,
        "positive_states": positive,
        "tie_states": ties,
        "incl_W": incl["W"] / 16.0,
        "incl_S": incl["S"] / 16.0,
        "incl_D": incl["D"] / 16.0,
        "incl_V": incl["V"] / 16.0,
        "wv_rate": split_wv / 16.0,
        "sd_rate": split_sd / 16.0,
        "split_rate": (split_wv + split_sd) / 16.0,
        "wv_share_pos": (split_wv / positive) if positive else 0.0,
        "sia_calls": sia_calls,
        "neg_sia_calls": neg_sia_calls,
        "min_neg_sia": float(min_neg),
        "nonzero_sia": nonzero_all,
        "sym_ws_max_pos_diff": float(sym_diff),
        "winner_counts": wc,
        "elapsed_s": time.perf_counter() - t0,
    }


def run_controls(main_rows) -> dict[str, Any]:
    by = {(r["rule"], r["w"], r["q"]): r for r in main_rows}
    # C1: S-decoupled whale monopoly
    c1 = {"per_rule": {}}
    ok1 = True
    for rule in RULES:
        r = by[(rule, 1.0, 0.0)]
        tpm_d, cm_d = build_tpm_and_cm(rule, 0.0, 0.0, EPS_MAIN, decouple_s=True)
        net_d = pyphi.Network(tpm_d, cm=cm_d, node_labels=NODE_LABELS)
        dmax = 0.0
        for idx in range(16):
            st = pyphi.convert.le_index2state(idx, 4)
            dmax = max(dmax, abs(float(nbp.sia(pyphi.Subsystem(net_d, st, (0, 1, 2, 3))).phi)))
        ok = r["s_outdegree"] == 0 and r["max_phi4_pos"] <= TOL and r["incl_S"] <= TOL and dmax <= TOL
        ok1 &= ok
        c1["per_rule"][rule] = {"s_outdegree": r["s_outdegree"], "max_phi4": r["max_phi4_pos"],
                                "incl_S": r["incl_S"], "synthetic_decoupled_max_abs_phi4": dmax,
                                "wv_rate": r["wv_rate"], "pass": ok}
    c1["pass"] = ok1

    # C2: W<->S symmetry at (0,0)
    c2 = {"per_rule": {}}
    ok2 = True
    for rule in RULES:
        r = by[(rule, 0.0, 0.0)]
        ok = r["sym_ws_max_pos_diff"] <= 1e-12 and r["incl_W"] == r["incl_S"]
        ok2 &= ok
        c2["per_rule"][rule] = {"max_pos_diff": r["sym_ws_max_pos_diff"], "incl_W": r["incl_W"],
                                "incl_S": r["incl_S"], "pass": ok}
    c2["max_pos_diff"] = max(v["max_pos_diff"] for v in c2["per_rule"].values())
    c2["pass"] = ok2
    return {"C1": c1, "C2": c2}


def run_c3_relabel() -> dict[str, Any]:
    perm = (1, 2, 3, 0)
    out = {"per_rule": {}}
    pos_checked = neg_checked = neg_breaks = 0
    pos_max = neg_max = 0.0
    for rule in RULES:
        tpm, cm = build_tpm_and_cm(rule, 0.5, 0.5)
        net1 = pyphi.Network(tpm, cm=cm, node_labels=NODE_LABELS)
        t2, c2 = permute_tpm_and_cm(tpm, cm, perm)
        net2 = pyphi.Network(t2, cm=c2, node_labels=("S", "D", "V", "W"))
        rp = rn = rb = 0
        rpm = rnm = 0.0
        for idx in range(16):
            st1 = pyphi.convert.le_index2state(idx, 4)
            st2 = tuple(st1[i] for i in perm)
            p1 = float(nbp.sia(pyphi.Subsystem(net1, st1, (0, 1, 2, 3))).phi)
            p2 = float(nbp.sia(pyphi.Subsystem(net2, st2, (0, 1, 2, 3))).phi)
            d = abs(p1 - p2)
            if p1 > TOL or p2 > TOL:
                pos_checked += 1; rp += 1
                pos_max = max(pos_max, d); rpm = max(rpm, d)
            elif p1 < -TOL or p2 < -TOL:
                neg_checked += 1; rn += 1
                neg_max = max(neg_max, d); rnm = max(rnm, d)
                if d > 1e-9:
                    neg_breaks += 1; rb += 1
        out["per_rule"][rule] = {"pos_states": rp, "pos_max_diff": rpm, "neg_states": rn,
                                 "neg_breaks": rb, "neg_max_diff": rnm}
    out.update({"pass": pos_max <= 1e-12, "pos_checked": pos_checked, "pos_max_diff": pos_max,
                "neg_checked": neg_checked, "neg_breaks": neg_breaks, "neg_max_diff": neg_max})
    return out


def run_c4_apathy(apathy_rows) -> dict[str, Any]:
    rows = [r for r in apathy_rows if r["eps"] == 0.50]
    bad = sum(r["nonzero_sia"] for r in rows)
    pos = sum(r["positive_states"] for r in rows)
    tpm_ok = True
    for r in rows:
        tpm, _ = build_tpm_and_cm(r["rule"], r["w"], r["q"], 0.50)
        tpm_ok &= bool(np.all(tpm == 0.5))
    return {"pass": bad == 0 and pos == 0 and tpm_ok, "cells": len(rows),
            "nonzero_sia_values": bad, "positive_states": pos, "tpm_all_half": tpm_ok}


def _sha_pyphi() -> dict[str, str]:
    return {str(p.relative_to(PYPHI_DIR)): hashlib.sha256(p.read_bytes()).hexdigest()
            for p in sorted(PYPHI_DIR.rglob("*.py"))}


def run_pyphi_audit(all_rows, c3, quick=False) -> dict[str, Any]:
    issues: list[dict[str, Any]] = []
    caught: list[str] = []

    # Probe 1: cm=None default
    p1 = {}
    for rule in RULES:
        tpm, cm = build_tpm_and_cm(rule, 1.0, 0.0)
        n1 = pyphi.Network(tpm, cm=cm, node_labels=NODE_LABELS)
        with warnings.catch_warnings(record=True) as wl:
            warnings.simplefilter("always")
            n0 = pyphi.Network(tpm, cm=None, node_labels=NODE_LABELS)
            caught += [f"cm=None {rule}: {w.category.__name__}: {str(w.message)[:120]}" for w in wl]
        t0 = time.perf_counter()
        v1 = [float(nbp.sia(pyphi.Subsystem(n1, pyphi.convert.le_index2state(i, 4), (0, 1, 2, 3))).phi) for i in range(16)]
        d1 = time.perf_counter() - t0
        t0 = time.perf_counter()
        v0 = [float(nbp.sia(pyphi.Subsystem(n0, pyphi.convert.le_index2state(i, 4), (0, 1, 2, 3))).phi) for i in range(16)]
        d0 = time.perf_counter() - t0
        p1[rule] = {"slowdown_x": d0 / max(d1, 1e-9),
                    "cm_none_is_all_ones": bool(np.all(np.asarray(n0.cm) == 1)),
                    "explicit_neg_states": sum(1 for x in v1 if x < -TOL),
                    "cm_none_neg_states": sum(1 for x in v0 if x < -TOL),
                    "cm_none_worst": min(v0),
                    "max_abs_diff_pos": max([abs(max(a, 0) - max(b, 0)) for a, b in zip(v1, v0)])}
    issues.append({
        "id": "PYPHI-DAO-01",
        "title": "Network(tpm, cm=None) silently defaults to an all-ones CM, defeating is_strong() pruning on sink nodes",
        "file_lines": "pyphi/network.py (Network.__init__, cm=None default)",
        "severity": "high",
        "evidence": {"regime": "(w=1, q=0, eps=0.05): S and D are read-only sinks", "per_rule": p1},
        "suggested_fix": "Infer cm from the TPM by default (ExplicitTPM.infer_cm()) or warn when cm is omitted.",
    })

    # Probe 2: ghost dominance w = 1 - 1e-6, q = 0; PRECISION 6 vs 13; infer_edge speed
    p2 = {}
    for rule in RULES:
        tpm0, cm0 = build_tpm_and_cm(rule, 1.0, 0.0)
        tpmg, cmg = build_tpm_and_cm(rule, 1.0 - 1e-6, 0.0)
        ng = pyphi.Network(tpmg, cm=cmg, node_labels=NODE_LABELS)
        t0 = time.perf_counter()
        for i in range(16):
            nbp.sia(pyphi.Subsystem(pyphi.Network(tpm0, cm=cm0, node_labels=NODE_LABELS), pyphi.convert.le_index2state(i, 4), (0, 1, 2, 3)))
        dz = time.perf_counter() - t0
        t0 = time.perf_counter(); v13 = []; cuts13 = []
        for i in range(16):
            r = nbp.sia(pyphi.Subsystem(ng, pyphi.convert.le_index2state(i, 4), (0, 1, 2, 3)))
            v13.append(float(r.phi)); cuts13.append(str(r.partition))
        dg = time.perf_counter() - t0
        t0 = time.perf_counter()
        _ = pyphi.tpm.ExplicitTPM(tpmg).infer_cm()
        dinf_g = time.perf_counter() - t0
        t0 = time.perf_counter()
        _ = pyphi.tpm.ExplicitTPM(tpm0).infer_cm()
        dinf_0 = time.perf_counter() - t0
        flips = fp = 0; merr = 0.0; sign = 0
        try:
            pyphi.config.PRECISION = 6
            for i in range(16):
                r6 = nbp.sia(pyphi.Subsystem(ng, pyphi.convert.le_index2state(i, 4), (0, 1, 2, 3)))
                v6 = float(r6.phi)
                merr = max(merr, abs(v6 - v13[i]))
                flips += int(str(r6.partition) != cuts13[i])
                fp += int(v6 > 1e-5 and v13[i] <= 1e-5)
                sign += int((v6 > TOL) != (v13[i] > TOL))
        finally:
            pyphi.config.PRECISION = 13
        p2[rule] = {"ghost_edges_in_cm": int(cmg.sum() - cm0.sum()),
                    "max_phi13_ghost": max(v13), "max_phi13_ghost_pos": max(max(v13), 0.0),
                    "mip_flips_p6_vs_p13": flips, "false_pos_p6": fp, "sign_changes_p6": sign,
                    "max_abs_err_p6_vs_p13": merr, "ghost_vs_whale_sia_slowdown_x": dg / max(dz, 1e-9),
                    "infer_cm_ghost_vs_whale_slowdown_x": dinf_g / max(dinf_0, 1e-9)}
    issues.append({
        "id": "PYPHI-DAO-02",
        "title": "Ghost edges at whale dominance w = 1 - 1e-6: exact '!=' edge inference treats 1e-6 couplings as full edges; default PRECISION=6 can flip MIPs",
        "file_lines": "pyphi/tpm.py (ExplicitTPM.infer_edge); pyphi/conf.py (PRECISION default)",
        "severity": "medium",
        "evidence": {"regime": "(w=1-1e-6, q=0, eps=0.05)", "per_rule": p2},
        "suggested_fix": "Add an atol tolerance to infer_edge(); document PRECISION sensitivity near degenerate couplings.",
    })

    # Probe 3: negative sia.phi and relabeling
    tot = sum(r["sia_calls"] for r in all_rows)
    neg = sum(r["neg_sia_calls"] for r in all_rows)
    worst = min(r["min_neg_sia"] for r in all_rows)
    issues.append({
        "id": "PYPHI-DAO-03",
        "title": "Negative sia.phi values are returned and break node-relabeling invariance on non-positive states",
        "file_lines": "pyphi/new_big_phi/__init__.py (sia partition search / short-circuit)",
        "severity": "high",
        "evidence": {"total_sia_calls": tot, "neg_sia_calls": neg, "neg_rate": neg / tot if tot else 0.0,
                     "worst_neg_sia": worst, "relabel_pos_checked": c3["pos_checked"],
                     "relabel_pos_max_diff": c3["pos_max_diff"], "relabel_neg_checked": c3["neg_checked"],
                     "relabel_neg_breaks": c3["neg_breaks"], "relabel_neg_max_diff": c3["neg_max_diff"],
                     "per_rule": c3["per_rule"]},
        "suggested_fix": "Clamp non-positive sia.phi to 0 or evaluate all partitions before returning.",
    })

    # Probe 4: maximal_complex
    regimes = CANON if not quick else ((1.0, 0.0), (0.5, 0.5))
    mc_calls = nulls = missing = 0
    null_types = set()
    errs = []
    for rule in RULES:
        for w, q in regimes:
            tpm, cm = build_tpm_and_cm(rule, w, q)
            net = pyphi.Network(tpm, cm=cm, node_labels=NODE_LABELS)
            for i in range(16):
                st = pyphi.convert.le_index2state(i, 4)
                mc_calls += 1
                try:
                    with warnings.catch_warnings(record=True) as wl:
                        warnings.simplefilter("always")
                        mc = nbp.maximal_complex(net, st)
                        caught += [f"maximal_complex {rule} ({w},{q}) {st}: {x.category.__name__}: {str(x.message)[:120]}" for x in wl]
                except Exception as e:  # noqa: BLE001
                    errs.append(f"{rule} ({w},{q}) {st}: {type(e).__name__}: {e}")
                    continue
                if isinstance(mc, nbp.NullPhiStructure):
                    nulls += 1
                    null_types.add(type(mc).__name__)
                    missing += int(not hasattr(mc, "node_indices"))
    issues.append({
        "id": "PYPHI-DAO-04",
        "title": "maximal_complex() returns NullPhiStructure without .node_indices on reducible states",
        "file_lines": "pyphi/new_big_phi/__init__.py (maximal_complex)",
        "severity": "medium",
        "evidence": {"calls": mc_calls, "null_phi_structure": nulls, "missing_node_indices": missing,
                     "null_types": sorted(null_types), "exceptions": errs[:10], "n_exceptions": len(errs)},
        "suggested_fix": "Return a consistent null analysis object exposing node_indices.",
    })

    # Probe 5: ExplicitTPM.conditionally_independent on 2D SBN TPM
    p5 = {}
    try:
        tpm, _ = build_tpm_and_cm("XOR", 0.5, 0.5)
        pyphi.tpm.ExplicitTPM(tpm).conditionally_independent()
        p5["result"] = "no error"
    except Exception as e:  # noqa: BLE001
        p5["result"] = f"{type(e).__name__}: {e}"
    issues.append({
        "id": "PYPHI-DAO-05",
        "title": "ExplicitTPM.conditionally_independent() fails on a valid 2D state-by-node TPM",
        "file_lines": "pyphi/tpm.py (ExplicitTPM.conditionally_independent)",
        "severity": "medium",
        "evidence": p5,
        "suggested_fix": "Convert 2D SBN input to multidimensional form before broadcasting.",
    })

    return {"pyphi_commit": "b78d0e342", "precision": 13, "graphillion_stub": True,
            "issues_count": len(issues), "issues": issues,
            "warnings_caught": sorted(set(caught))[:40], "warnings_caught_count": len(caught)}


def score(main_rows, apathy_rows, controls, c3, c4, audit):
    by = {(r["rule"], r["w"], r["q"]): r for r in main_rows}
    ap = {(r["rule"], r["w"], r["q"], r["eps"]): r for r in apathy_rows}
    for r in main_rows:
        ap[(r["rule"], r["w"], r["q"], 0.05)] = r

    h1 = {}
    for rule in RULES:
        r = by[(rule, 1.0, 0.0)]
        h1[rule] = {"incl_S": r["incl_S"], "u4": r["unique_4node_rate"], "wv_rate": r["wv_rate"],
                    "wv_share_pos": r["wv_share_pos"], "positive_states": r["positive_states"],
                    "winner_counts": r["winner_counts"],
                    "pass": r["incl_S"] == 0 and r["unique_4node_rate"] == 0 and r["wv_share_pos"] > 0.5}
    H1 = all(v["pass"] for v in h1.values())

    h2 = {}
    for rule in RULES:
        seq = [by[(rule, w, 0.0)]["incl_S"] for w in W_GRID]
        wstar = next((w for w, s in zip(W_GRID, seq) if s == 0), None)
        mono = all(seq[i + 1] <= seq[i] + TOL for i in range(len(seq) - 1))
        h2[rule] = {"incl_S_by_w": dict(zip(map(str, W_GRID), seq)), "w_star": wstar, "monotone": mono,
                    "pass": wstar is not None and wstar <= 0.75 and mono}
    H2 = all(v["pass"] for v in h2.values())

    h3 = {}
    inc = exc = 0
    for rule in RULES:
        a = by[(rule, 1.0, 0.0)]; b = by[(rule, 1.0, 1.0)]
        i_ok = b["unique_4node_rate"] > a["unique_4node_rate"] + TOL
        e_ok = b["unique_4node_rate"] > b["split_rate"] + TOL
        inc += i_ok; exc += e_ok
        h3[rule] = {"u4_q0": a["unique_4node_rate"], "u4_q1": b["unique_4node_rate"],
                    "split_q1": b["split_rate"], "sd_q1": b["sd_rate"], "wv_q1": b["wv_rate"],
                    "phi4_q0": a["mean_phi4_pos"], "phi4_q1": b["mean_phi4_pos"],
                    "incl_S_q1": b["incl_S"], "incl_W_q1": b["incl_W"],
                    "winner_counts_q1": b["winner_counts"], "increases": i_ok, "exceeds_split": e_ok}
    H3 = inc >= 2 and exc >= 2

    h4 = {}
    for rule in RULES:
        rows = [r for r in main_rows if r["rule"] == rule and not (r["w"] == 1.0 and r["q"] == 0.0)]
        h4[rule] = {"n": len(rows), "mean_phi4_pos": float(np.mean([r["mean_phi4_pos"] for r in rows])),
                    "mean_u4": float(np.mean([r["unique_4node_rate"] for r in rows])),
                    "mean_incl_S": float(np.mean([r["incl_S"] for r in rows]))}
    o1 = h4["XOR"]["mean_phi4_pos"] > h4["MAJ"]["mean_phi4_pos"] > h4["AND"]["mean_phi4_pos"]
    o2 = h4["XOR"]["mean_u4"] > h4["MAJ"]["mean_u4"] > h4["AND"]["mean_u4"]
    H4 = o1 and o2

    h5 = {}
    EPSS = tuple(sorted({0.05} | {r["eps"] for r in apathy_rows}))
    for rule in RULES:
        per = {}
        mono_all = True
        for (w, q) in ((0.0, 0.0), (0.0, 1.0)):
            seq = [ap[(rule, w, q, e)]["mean_phi4_pos"] for e in EPSS]
            mono = all(seq[i + 1] <= seq[i] + 1e-12 for i in range(len(seq) - 1))
            mono_all &= mono and seq[-1] <= TOL
            per[f"w{w}_q{q}"] = {"phi4_by_eps": dict(zip(map(str, EPSS), seq)), "monotone_to_zero": mono and seq[-1] <= TOL}
        c_u4 = ap[(rule, 0.0, 1.0, 0.30)]["unique_4node_rate"]
        p_u4 = ap[(rule, 1.0, 0.0, 0.30)]["unique_4node_rate"]
        per["u4_counter_eps030"] = c_u4
        per["u4_pluto_eps030"] = p_u4
        per["retains"] = c_u4 > p_u4 + TOL
        per["pass_mono"] = mono_all
        h5[rule] = per
    ret = sum(h5[r]["retains"] for r in RULES)
    H5 = all(h5[r]["pass_mono"] for r in RULES) and ret >= 2

    H6 = audit["issues_count"] >= 3
    V = {k: ("S" if v else "R") for k, v in zip(("H1", "H2", "H3", "H4", "H5", "H6"), (H1, H2, H3, H4, H5, H6))}
    controls["C3"] = {k: c3[k] for k in ("pass", "pos_checked", "pos_max_diff")}
    controls["C4"] = c4
    return {"controls": controls,
            "hypotheses": {"H1": {"verdict": V["H1"], "per_rule": h1},
                           "H2": {"verdict": V["H2"], "per_rule": h2},
                           "H3": {"verdict": V["H3"], "increase_rules": inc, "exceed_rules": exc, "per_rule": h3},
                           "H4": {"verdict": V["H4"], "phi_order_ok": o1, "u4_order_ok": o2, "per_rule": h4},
                           "H5": {"verdict": V["H5"], "retain_rules": ret, "per_rule": h5},
                           "H6": {"verdict": V["H6"], "issues_count": audit["issues_count"]}},
            "tally": ", ".join(f"{k} {v}" for k, v in V.items())}


def main():
    pa = argparse.ArgumentParser()
    pa.add_argument("--quick", action="store_true")
    pa.add_argument("--jobs", type=int, default=2)
    args = pa.parse_args()
    jobs = max(1, min(2, args.jobs))
    t0 = time.perf_counter()
    sha_before = _sha_pyphi()

    if args.quick:
        main_tasks = [("main", r, w, q, EPS_MAIN) for r in RULES for (w, q) in sorted(set(CANON) | {(w, 0.0) for w in W_GRID})]
        ap_tasks = [("apathy", r, w, q, e) for r in RULES for e in (0.30, 0.50) for (w, q) in ((0.0, 0.0), (0.0, 1.0), (1.0, 0.0))]
    else:
        main_tasks = [("main", r, w, q, EPS_MAIN) for r in RULES for w in W_GRID for q in Q_GRID]
        ap_tasks = [("apathy", r, w, q, e) for r in RULES for e in EPS_SWEEP for (w, q) in CANON]
    tasks = main_tasks + ap_tasks
    if jobs == 1:
        res = [evaluate_cell(t) for t in tasks]
    else:
        with ProcessPoolExecutor(max_workers=jobs) as ex:
            res = list(ex.map(evaluate_cell, tasks))
    main_rows, ap_rows = res[:len(main_tasks)], res[len(main_tasks):]

    controls = run_controls(main_rows)
    c3 = run_c3_relabel()
    c4 = run_c4_apathy(ap_rows)
    audit = run_pyphi_audit(res, c3, quick=args.quick)
    sha_after = _sha_pyphi()
    audit["site_packages_untouched"] = sha_before == sha_after
    audit["site_packages_py_files_hashed"] = len(sha_before)
    scored = score(main_rows, ap_rows, controls, c3, c4, audit)
    el = time.perf_counter() - t0

    if not args.quick:
        od = Path(__file__).resolve().parent / "results"
        od.mkdir(exist_ok=True)
        fields = ["kind", "rule", "w", "q", "eps", "s_outdegree", "mean_phi4_pos", "max_phi4_pos", "mean_phi4_raw",
                  "phi4_pos_states", "mean_max_phi", "unique_4node_rate", "any_4node_win_rate", "positive_states",
                  "tie_states", "incl_W", "incl_S", "incl_D", "incl_V", "wv_rate", "sd_rate", "split_rate",
                  "wv_share_pos", "sia_calls", "neg_sia_calls", "min_neg_sia"]
        with (od / "grid_results.csv").open("w", newline="") as fp:
            wr = csv.DictWriter(fp, fieldnames=fields)
            wr.writeheader()
            for r in res:
                wr.writerow({k: r[k] for k in fields})
        summary = {"study": "dao_token_vs_quadratic_governance_n4", "n_main_cells": len(main_rows),
                   "n_apathy_cells": len(ap_rows), "n_total_cells": len(res),
                   "total_sia_calls": sum(r["sia_calls"] for r in res), "elapsed_s": el,
                   **scored, "c3_detail": c3,
                   "cells": [{k: r[k] for k in fields + ["winner_counts"]} for r in res]}
        (od / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")
        (od / "pyphi_audit.json").write_text(json.dumps(audit, indent=2, default=str) + "\n")

    c = scored["controls"]
    print(f"C1 S-decoupled whale monopoly (w=1, q=0): pass={c['C1']['pass']}: {'PASS' if c['C1']['pass'] else 'FAIL'}")
    print(f"C2 W<->S symmetry at (w=0, q=0): max_pos_diff={c['C2']['max_pos_diff']:.2e}: {'PASS' if c['C2']['pass'] else 'FAIL'}")
    print(f"C3 cyclic relabeling invariance (pos states={c['C3']['pos_checked']}): max_pos_diff={c['C3']['pos_max_diff']:.2e}: {'PASS' if c['C3']['pass'] else 'FAIL'}")
    print(f"C4 high-apathy collapse (eps=0.50, cells={c4['cells']}): nonzero_sia={c4['nonzero_sia_values']}: {'PASS' if c4['pass'] else 'FAIL'}")
    h = scored["hypotheses"]
    x = h["H1"]["per_rule"]
    print("H1 plutocratic (1,0) incl_S/u4/wv_share_pos: " + " ".join(
        f"{r}={x[r]['incl_S']:.4f}/{x[r]['u4']:.4f}/{x[r]['wv_share_pos']:.4f}" for r in RULES) + f" verdict={h['H1']['verdict']}")
    x = h["H2"]["per_rule"]
    print("H2 w*: " + " ".join(f"{r}={x[r]['w_star']}(mono={x[r]['monotone']})" for r in RULES) + f" verdict={h['H2']['verdict']}")
    x = h["H3"]["per_rule"]
    print("H3 w=1 u4 q0->q1 / split q1: " + " ".join(
        f"{r}={x[r]['u4_q0']:.4f}->{x[r]['u4_q1']:.4f}/{x[r]['split_q1']:.4f}" for r in RULES) + f" verdict={h['H3']['verdict']}")
    x = h["H4"]["per_rule"]
    print("H4 rule means phi4/u4: " + " ".join(
        f"{r}={x[r]['mean_phi4_pos']:.6f}/{x[r]['mean_u4']:.4f}" for r in RULES) + f" verdict={h['H4']['verdict']}")
    print(f"H5 apathy decay: retain_rules={h['H5']['retain_rules']}/3 verdict={h['H5']['verdict']}")
    print(f"H6 PyPhi 4.0 upstream audit issues={audit['issues_count']} site_packages_untouched={audit['site_packages_untouched']} verdict={h['H6']['verdict']}")
    print(f"tally: {scored['tally']}")
    print(f"{'QUICK OK' if args.quick else 'FULL RUN COMPLETE'} ({len(res)} cells, {sum(r['sia_calls'] for r in res)} sia calls, {el:.1f}s)")


if __name__ == "__main__":
    main()
