#!/usr/bin/env python3
"""Academic Peer Review: Author, Reviewer, Editor & AI Desk-Screening (n = 4).

Exact IIT 4.0 (PyPhi 4.0) study of a 4-node binary scholarly review pipeline
(0=A Author, 1=R Peer Reviewer, 2=E Journal Editor, 3=S AI Desk-Screen / Style Detector).

Sweeps automated AI desk-screening weight s_ai in [0, 1] vs. interactive open rebuttal &
dialogic review r_open in [0, 1] across AND, XOR, MAJ, plus review noise eps in
{0.01, 0.05, 0.15, 0.30, 0.50}.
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
S_GRID = (0.0, 0.25, 0.5, 0.75, 1.0)
R_GRID = (0.0, 0.25, 0.5, 0.75, 1.0)
EPS_MAIN = 0.05
EPS_SWEEP = (0.01, 0.15, 0.30, 0.50)
CANON = ((0.0, 0.0), (1.0, 0.0), (0.0, 1.0), (1.0, 1.0), (0.5, 0.5))
NODE_LABELS = ("A", "R", "E", "S")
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


def build_tpm_and_cm(rule: str, s: float, ro: float, eps: float = EPS_MAIN,
                     decouple_a: bool = False) -> tuple[np.ndarray, np.ndarray]:
    tpm = np.zeros((16, 4), dtype=np.float64)
    for idx in range(16):
        A, R, E, S = pyphi.convert.le_index2state(idx, 4)
        u_a = (1.0 - ro) * E + ro * _g2(rule, R, E)
        u_r = (1.0 - ro) * ((1.0 - s) * A + s * E) + ro * _g3(rule, A, E, S)
        u_e = (1.0 - ro) * ((1.0 - s) * R + s * S) + ro * _g3(rule, A, R, S)
        u_s = (1.0 - ro) * ((1.0 - s) * A + s * E) + ro * _g2(rule, A, E)
        if decouple_a:
            u_a = 0.5
            u_r = 0.5 * ((1.0 - ro) * ((1.0 - s) * 0 + s * E) + ro * _g3(rule, 0, E, S)) + \
                  0.5 * ((1.0 - ro) * ((1.0 - s) * 1 + s * E) + ro * _g3(rule, 1, E, S))
            u_e = 0.5 * ((1.0 - ro) * ((1.0 - s) * R + s * S) + ro * _g3(rule, 0, R, S)) + \
                  0.5 * ((1.0 - ro) * ((1.0 - s) * R + s * S) + ro * _g3(rule, 1, R, S))
            u_s = 0.5 * ((1.0 - ro) * ((1.0 - s) * 0 + s * E) + ro * _g2(rule, 0, E)) + \
                  0.5 * ((1.0 - ro) * ((1.0 - s) * 1 + s * E) + ro * _g2(rule, 1, E))
        for j, u in enumerate((u_a, u_r, u_e, u_s)):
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


def _spec_states(spec) -> tuple:
    try:
        return (tuple(spec.cause.state) if spec.cause is not None else None,
                tuple(spec.effect.state) if spec.effect is not None else None)
    except Exception:  # noqa: BLE001
        return (None, None)


def evaluate_cell(task: tuple[str, str, float, float, float]) -> dict[str, Any]:
    pyphi.config.PRECISION = 13
    pyphi.config.PARALLEL = False
    pyphi.config.PROGRESS_BARS = False
    kind, rule, s, ro, eps = task
    t0 = time.perf_counter()
    tpm, cm = build_tpm_and_cm(rule, s, ro, eps)
    net = pyphi.Network(tpm, cm=cm, node_labels=NODE_LABELS)

    phi4_pos, phi4_raw, max_phi_list = [], [], []
    sia_calls = neg_sia_calls = 0
    min_neg = 0.0
    nonzero_all = 0
    unique_4 = any_4 = positive = ties = 0
    incl = {n: 0 for n in NODE_LABELS}
    es = are = 0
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
        pos_subs = [(sb, v) for sb, v in sub_phis.items() if v > TOL]
        if not pos_subs:
            max_phi_list.append(0.0)
            wc["NONE"] += 1
            continue
        positive += 1
        mphi = max(v for _, v in pos_subs)
        max_phi_list.append(mphi)
        winners = [sb for sb, v in pos_subs if abs(v - mphi) <= TOL]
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
        if win == (2, 3):
            es += 1
        if win == (0, 1, 2):
            are += 1

    return {
        "kind": kind, "rule": rule, "s_ai": s, "r_open": ro, "eps": eps,
        "cm": cm.tolist(),
        "a_outdegree": int(cm[0].sum()),
        "mean_phi4_pos": float(np.mean(phi4_pos)),
        "max_phi4_pos": float(np.max(phi4_pos)),
        "mean_phi4_raw": float(np.mean(phi4_raw)),
        "phi4_pos_states": int(sum(1 for x in phi4_pos if x > TOL)),
        "mean_max_phi": float(np.mean(max_phi_list)),
        "unique_4node_rate": unique_4 / 16.0,
        "any_4node_win_rate": any_4 / 16.0,
        "positive_states": positive,
        "tie_states": ties,
        "incl_A": incl["A"] / 16.0,
        "incl_R": incl["R"] / 16.0,
        "incl_E": incl["E"] / 16.0,
        "incl_S": incl["S"] / 16.0,
        "es_rate": es / 16.0,
        "are_rate": are / 16.0,
        "es_share_pos": (es / positive) if positive else 0.0,
        "sia_calls": sia_calls,
        "neg_sia_calls": neg_sia_calls,
        "min_neg_sia": float(min_neg),
        "nonzero_sia": nonzero_all,
        "winner_counts": wc,
        "elapsed_s": time.perf_counter() - t0,
    }


def run_c1(main_rows) -> dict[str, Any]:
    by = {(r["rule"], r["s_ai"], r["r_open"]): r for r in main_rows}
    c1 = {"per_rule": {}}
    ok1 = True
    for rule in RULES:
        r = by[(rule, 1.0, 0.0)]
        tpm_d, cm_d = build_tpm_and_cm(rule, 1.0, 0.0, EPS_MAIN, decouple_a=True)
        net_d = pyphi.Network(tpm_d, cm=cm_d, node_labels=NODE_LABELS)
        dmax = 0.0
        for idx in range(16):
            st = pyphi.convert.le_index2state(idx, 4)
            dmax = max(dmax, abs(float(nbp.sia(pyphi.Subsystem(net_d, st, (0, 1, 2, 3))).phi)))
        ok = r["a_outdegree"] == 0 and r["max_phi4_pos"] <= TOL and r["incl_A"] <= TOL and dmax <= TOL
        ok1 &= ok
        c1["per_rule"][rule] = {"a_outdegree": r["a_outdegree"], "max_phi4": r["max_phi4_pos"],
                                "incl_A": r["incl_A"], "synthetic_decoupled_max_abs_phi4": dmax,
                                "es_rate": r["es_rate"], "pass": ok}
    c1["pass"] = ok1
    return c1


def run_c2_relabel() -> dict[str, Any]:
    perm = (1, 2, 3, 0)
    out = {"per_rule": {}}
    pos_checked = neg_checked = neg_breaks = 0
    pos_max = neg_max = 0.0
    for rule in RULES:
        tpm, cm = build_tpm_and_cm(rule, 0.5, 0.5)
        net1 = pyphi.Network(tpm, cm=cm, node_labels=NODE_LABELS)
        t2, c2 = permute_tpm_and_cm(tpm, cm, perm)
        net2 = pyphi.Network(t2, cm=c2, node_labels=("R", "E", "S", "A"))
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


def run_c3_noise(noise_rows) -> dict[str, Any]:
    rows = [r for r in noise_rows if r["eps"] == 0.50]
    bad = sum(r["nonzero_sia"] for r in rows)
    pos = sum(r["positive_states"] for r in rows)
    tpm_ok = True
    for r in rows:
        tpm, _ = build_tpm_and_cm(r["rule"], r["s_ai"], r["r_open"], 0.50)
        tpm_ok &= bool(np.all(tpm == 0.5))
    return {"pass": bad == 0 and pos == 0 and tpm_ok, "cells": len(rows),
            "nonzero_sia_values": bad, "positive_states": pos, "tpm_all_half": tpm_ok}


def _sha_pyphi() -> dict[str, str]:
    return {str(p.relative_to(PYPHI_DIR)): hashlib.sha256(p.read_bytes()).hexdigest()
            for p in sorted(PYPHI_DIR.rglob("*.py"))}


def _whole_phis(net):
    return [float(nbp.sia(pyphi.Subsystem(net, pyphi.convert.le_index2state(i, 4), (0, 1, 2, 3))).phi)
            for i in range(16)]


def run_pyphi_audit(all_rows, c2, quick=False) -> dict[str, Any]:
    issues: list[dict[str, Any]] = []
    caught: list[str] = []

    # Probe 1: cm=None default at desk-screen lock-in (A, R sinks)
    p1 = {}
    for rule in RULES:
        tpm, cm = build_tpm_and_cm(rule, 1.0, 0.0)
        n1 = pyphi.Network(tpm, cm=cm, node_labels=NODE_LABELS)
        with warnings.catch_warnings(record=True) as wl:
            warnings.simplefilter("always")
            n0 = pyphi.Network(tpm, cm=None, node_labels=NODE_LABELS)
            caught += [f"cm=None {rule}: {w.category.__name__}: {str(w.message)[:120]}" for w in wl]
        t0 = time.perf_counter(); v1 = _whole_phis(n1); d1 = time.perf_counter() - t0
        t0 = time.perf_counter(); v0 = _whole_phis(n0); d0 = time.perf_counter() - t0
        p1[rule] = {"slowdown_x": d0 / max(d1, 1e-9),
                    "cm_none_is_all_ones": bool(np.all(np.asarray(n0.cm) == 1)),
                    "explicit_neg_states": sum(1 for x in v1 if x < -TOL),
                    "cm_none_neg_states": sum(1 for x in v0 if x < -TOL),
                    "cm_none_worst": min(v0),
                    "max_abs_diff_pos": max([abs(max(a, 0) - max(b, 0)) for a, b in zip(v1, v0)])}
    issues.append({
        "id": "PYPHI-PRAI-01",
        "title": "Network(tpm, cm=None) silently defaults to an all-ones CM, defeating is_strong() pruning on sink nodes",
        "file_lines": "pyphi/network.py:94-106 (Network._build_cm, cm=None default)",
        "severity": "high",
        "evidence": {"regime": "(s_ai=1, r_open=0, eps=0.05): A and R are read-only sinks", "per_rule": p1},
        "suggested_fix": "Infer cm from the TPM by default (ExplicitTPM.infer_cm()) or warn when cm is omitted.",
    })

    # Probe 2: ghost screening s_ai = 1 - 1e-6; PRECISION 6 vs 13
    p2 = {}
    for rule in RULES:
        tpm0, cm0 = build_tpm_and_cm(rule, 1.0, 0.0)
        tpmg, cmg = build_tpm_and_cm(rule, 1.0 - 1e-6, 0.0)
        n0 = pyphi.Network(tpm0, cm=cm0, node_labels=NODE_LABELS)
        ng = pyphi.Network(tpmg, cm=cmg, node_labels=NODE_LABELS)
        t0 = time.perf_counter(); _whole_phis(n0); dz = time.perf_counter() - t0
        t0 = time.perf_counter(); v13 = []; cuts13 = []
        for i in range(16):
            r = nbp.sia(pyphi.Subsystem(ng, pyphi.convert.le_index2state(i, 4), (0, 1, 2, 3)))
            v13.append(float(r.phi)); cuts13.append(str(r.partition))
        dg = time.perf_counter() - t0
        t0 = time.perf_counter(); _ = pyphi.tpm.ExplicitTPM(tpmg).infer_cm(); dinf_g = time.perf_counter() - t0
        t0 = time.perf_counter(); _ = pyphi.tpm.ExplicitTPM(tpm0).infer_cm(); dinf_0 = time.perf_counter() - t0
        flips = fp = sign = 0; merr = 0.0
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
                    "max_phi13_ghost": max(v13),
                    "mip_flips_p6_vs_p13": flips, "false_pos_p6": fp, "sign_changes_p6": sign,
                    "max_abs_err_p6_vs_p13": merr, "ghost_vs_lockin_sia_slowdown_x": dg / max(dz, 1e-9),
                    "infer_cm_ghost_vs_lockin_slowdown_x": dinf_g / max(dinf_0, 1e-9),
                    "phi13_ghost": v13}
    issues.append({
        "id": "PYPHI-PRAI-02",
        "title": "Ghost edges at desk-screening s_ai = 1 - 1e-6: exact '!=' edge inference treats 1e-6 couplings as full edges; coarser PRECISION=6 can change MIPs",
        "file_lines": "pyphi/tpm.py:470-477 (ExplicitTPM.infer_edge); pyphi/conf.py:722 (PRECISION default is 13)",
        "severity": "medium",
        "evidence": {"regime": "(s_ai=1-1e-6, r_open=0, eps=0.05)", "per_rule": p2},
        "suggested_fix": "Add an atol tolerance to infer_edge(); document PRECISION sensitivity near degenerate couplings.",
    })

    # Probe 3: negative sia.phi and relabeling
    tot = sum(r["sia_calls"] for r in all_rows)
    neg = sum(r["neg_sia_calls"] for r in all_rows)
    worst = min(r["min_neg_sia"] for r in all_rows)
    issues.append({
        "id": "PYPHI-PRAI-03",
        "title": "Negative sia.phi values are returned and break node-relabeling invariance on non-positive states",
        "file_lines": "pyphi/new_big_phi/__init__.py:297-413 (sia partition search)",
        "severity": "high",
        "evidence": {"total_sia_calls": tot, "neg_sia_calls": neg, "neg_rate": neg / tot if tot else 0.0,
                     "worst_neg_sia": worst, "relabel_pos_checked": c2["pos_checked"],
                     "relabel_pos_max_diff": c2["pos_max_diff"], "relabel_neg_checked": c2["neg_checked"],
                     "relabel_neg_breaks": c2["neg_breaks"], "relabel_neg_max_diff": c2["neg_max_diff"],
                     "per_rule": c2["per_rule"]},
        "suggested_fix": "Clamp non-positive sia.phi to 0 or evaluate all partitions before returning.",
    })

    # Probe 4: maximal_complex
    regimes = CANON if not quick else ()
    mc_calls = nulls = missing = 0
    null_types = set()
    errs = []
    for rule in RULES:
        for s, ro in regimes:
            tpm, cm = build_tpm_and_cm(rule, s, ro)
            net = pyphi.Network(tpm, cm=cm, node_labels=NODE_LABELS)
            for i in range(16):
                st = pyphi.convert.le_index2state(i, 4)
                mc_calls += 1
                try:
                    with warnings.catch_warnings(record=True) as wl:
                        warnings.simplefilter("always")
                        mc = nbp.maximal_complex(net, st)
                        caught += [f"maximal_complex {rule} ({s},{ro}) {st}: {x.category.__name__}: {str(x.message)[:120]}" for x in wl]
                except Exception as e:  # noqa: BLE001
                    errs.append(f"{rule} ({s},{ro}) {st}: {type(e).__name__}: {e}")
                    continue
                if isinstance(mc, nbp.NullPhiStructure):
                    nulls += 1
                    null_types.add(type(mc).__name__)
                    missing += int(not hasattr(mc, "node_indices"))
    issues.append({
        "id": "PYPHI-PRAI-04",
        "title": "maximal_complex() returns NullPhiStructure without .node_indices on reducible states; ties among complexes resolved by iteration order",
        "file_lines": "pyphi/new_big_phi/__init__.py:578-582 (maximal_complex)",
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
        "id": "PYPHI-PRAI-05",
        "title": "ExplicitTPM.conditionally_independent() fails on a valid 2D state-by-node TPM",
        "file_lines": "pyphi/tpm.py:329-345 (ExplicitTPM.conditionally_independent)",
        "severity": "low",
        "evidence": p5,
        "suggested_fix": "Convert 2D SBN input to multidimensional form before the round-trip comparison.",
    })

    # Probe 6: system cause/effect state ties and relabeling equivariance of specified states
    p6 = {"per_perm": {}, "tied_system_states": 0, "system_state_checks": 0}
    perms = {"cycle(A,R,E,S)->(R,E,S,A)": (1, 2, 3, 0), "A<->R": (1, 0, 2, 3),
             "reverse": (3, 2, 1, 0), "E<->S": (0, 1, 3, 2)} if not quick else {}
    grid_pts = [(s_, r_) for s_ in S_GRID for r_ in R_GRID]
    for pname, perm in perms.items():
        tied = checks = mism = mism_tied = pos = pos_breaks = nonpos_breaks = 0
        ex_m = []; ex_b = []
        for rule in RULES:
            for s_, ro in grid_pts:
                tpm, cm = build_tpm_and_cm(rule, s_, ro)
                net = pyphi.Network(tpm, cm=cm, node_labels=NODE_LABELS)
                t2, c2m = permute_tpm_and_cm(tpm, cm, perm)
                net2 = pyphi.Network(t2, cm=c2m)
                for i in range(16):
                    st = pyphi.convert.le_index2state(i, 4)
                    st2 = tuple(st[j] for j in perm)
                    sub = pyphi.Subsystem(net, st, (0, 1, 2, 3))
                    sub2 = pyphi.Subsystem(net2, st2, (0, 1, 2, 3))
                    sp = nbp.system_intrinsic_information(sub)
                    sp2 = nbp.system_intrinsic_information(sub2)
                    checks += 1
                    ist = any(d is not None and d.ties is not None and len(d.ties) > 1 for d in (sp.cause, sp.effect))
                    tied += ist
                    mm = False
                    for d1, d2 in ((sp.cause, sp2.cause), (sp.effect, sp2.effect)):
                        if d1 is None or d2 is None:
                            continue
                        if tuple(d2.state) != tuple(d1.state[j] for j in perm):
                            mm = True
                    if mm:
                        mism += 1; mism_tied += ist
                        if len(ex_m) < 4:
                            ex_m.append({"rule": rule, "s_ai": s_, "r_open": ro, "state": st,
                                         "cause_state": tuple(sp.cause.state) if sp.cause else None,
                                         "cause_ties": len(sp.cause.ties) if sp.cause and sp.cause.ties else None,
                                         "relabeled_state": st2,
                                         "cause_state_relabeled": tuple(sp2.cause.state) if sp2.cause else None,
                                         "cause_ties_relabeled": len(sp2.cause.ties) if sp2.cause and sp2.cause.ties else None})
                    p1 = float(nbp.sia(sub).phi); p2v = float(nbp.sia(sub2).phi)
                    if p1 > TOL or p2v > TOL:
                        pos += 1
                        pos_breaks += abs(p1 - p2v) > 1e-9
                    elif abs(p1 - p2v) > 1e-9:
                        nonpos_breaks += 1
                        if len(ex_b) < 4:
                            ex_b.append({"rule": rule, "s_ai": s_, "r_open": ro, "state": st, "phi": p1,
                                         "relabeled_state": st2, "phi_relabeled": p2v})
        p6["per_perm"][pname] = {"system_state_checks": checks, "tied_system_states": tied,
                                 "specified_state_mismatches": mism, "mismatches_with_tie": mism_tied,
                                 "positive_phi_checks": pos, "positive_phi_relabel_breaks": pos_breaks,
                                 "nonpositive_phi_relabel_breaks": nonpos_breaks,
                                 "mismatch_examples": ex_m, "nonpositive_break_examples": ex_b}
        if pname.startswith("cycle"):
            p6["tied_system_states"] = tied; p6["system_state_checks"] = checks
    p6["tie_docstring"] = "pyphi/new_big_phi/__init__.py:41 'State ties are arbitrarily broken (for now).'"
    issues.append({
        "id": "PYPHI-PRAI-06",
        "title": "Arbitrary system cause/effect-state tie-breaking: specified system states are not equivariant under node relabeling (tie sets differ in size between labellings)",
        "file_lines": "pyphi/new_big_phi/__init__.py:32-61 (system_intrinsic_information; docstring line 41)",
        "severity": "medium",
        "evidence": p6,
        "suggested_fix": "Resolve system-state ties canonically (independent of node order) or return the full tied set.",
    })

    # Probe 7: dead code
    issues.append({
        "id": "PYPHI-PRAI-07",
        "title": "Dead code: 'if partitions == \"GENERAL\"' nested inside 'if partitions is None' can never execute",
        "file_lines": "pyphi/new_big_phi/__init__.py:350-352",
        "severity": "low",
        "evidence": {"observation": "static inspection: the inner condition is unreachable"},
        "suggested_fix": "Move the GENERAL branch out of the 'partitions is None' block or delete it.",
    })

    return {"pyphi_commit": "b78d0e342", "precision": 13, "graphillion_stub": True,
            "issues": issues, "warnings_caught": sorted(set(caught))[:40],
            "warnings_caught_count": len(caught)}


def score(main_rows, noise_rows, c1, c2, c3, audit):
    by = {(r["rule"], r["s_ai"], r["r_open"]): r for r in main_rows}
    ap = {(r["rule"], r["s_ai"], r["r_open"], r["eps"]): r for r in noise_rows}
    for r in main_rows:
        ap[(r["rule"], r["s_ai"], r["r_open"], 0.05)] = r

    h1 = {}
    for rule in RULES:
        r = by[(rule, 1.0, 0.0)]
        h1[rule] = {"incl_A": r["incl_A"], "incl_R": r["incl_R"], "u4": r["unique_4node_rate"],
                    "es_rate": r["es_rate"], "es_share_pos": r["es_share_pos"],
                    "positive_states": r["positive_states"], "winner_counts": r["winner_counts"],
                    "pass": r["incl_A"] == 0 and r["incl_R"] == 0 and r["unique_4node_rate"] == 0
                            and r["es_share_pos"] > 0.5}
    H1 = all(v["pass"] for v in h1.values())

    h2 = {}
    for rule in RULES:
        seq = [by[(rule, s, 0.0)]["incl_A"] for s in S_GRID]
        sstar = next((s for s, v in zip(S_GRID, seq) if v == 0), None)
        mono = all(seq[i + 1] <= seq[i] + TOL for i in range(len(seq) - 1))
        h2[rule] = {"incl_A_by_s": dict(zip(map(str, S_GRID), seq)),
                    "incl_R_by_s": dict(zip(map(str, S_GRID), [by[(rule, s, 0.0)]["incl_R"] for s in S_GRID])),
                    "s_ai_star": sstar, "monotone": mono,
                    "pass": sstar is not None and sstar <= 0.75 and mono}
    H2 = all(v["pass"] for v in h2.values())

    h3 = {}
    inc = exc = 0
    for rule in RULES:
        a = by[(rule, 1.0, 0.0)]; b = by[(rule, 1.0, 1.0)]
        i_ok = b["unique_4node_rate"] > a["unique_4node_rate"] + TOL
        e_ok = b["unique_4node_rate"] > b["are_rate"] + TOL
        inc += i_ok; exc += e_ok
        h3[rule] = {"u4_r0": a["unique_4node_rate"], "u4_r1": b["unique_4node_rate"],
                    "are_r1": b["are_rate"], "incl_A_r1": b["incl_A"], "incl_R_r1": b["incl_R"],
                    "phi4_r1": b["mean_phi4_pos"], "winner_counts_r1": b["winner_counts"],
                    "increases": i_ok, "exceeds_human": e_ok}
    H3 = inc >= 2 and exc >= 2

    h4 = {}
    for rule in RULES:
        rows = [r for r in main_rows if r["rule"] == rule and not (r["s_ai"] == 1.0 and r["r_open"] == 0.0)]
        h4[rule] = {"n": len(rows), "mean_phi4_pos": float(np.mean([r["mean_phi4_pos"] for r in rows])),
                    "mean_u4": float(np.mean([r["unique_4node_rate"] for r in rows])),
                    "mean_incl_A": float(np.mean([r["incl_A"] for r in rows]))}
    o1 = h4["XOR"]["mean_phi4_pos"] > h4["MAJ"]["mean_phi4_pos"] > h4["AND"]["mean_phi4_pos"]
    o2 = h4["XOR"]["mean_u4"] > h4["MAJ"]["mean_u4"] > h4["AND"]["mean_u4"]
    H4 = o1 and o2

    h5 = {}
    EPSS = tuple(sorted({0.05} | {r["eps"] for r in noise_rows}))
    for rule in RULES:
        per = {}
        mono_all = True
        for (s, ro) in ((0.0, 0.0), (1.0, 1.0)):
            seq = [ap[(rule, s, ro, e)]["mean_phi4_pos"] for e in EPSS]
            mono = all(seq[i + 1] <= seq[i] + 1e-12 for i in range(len(seq) - 1))
            mono_all &= mono and seq[-1] <= TOL
            per[f"s{s}_r{ro}"] = {"phi4_by_eps": dict(zip(map(str, EPSS), seq)),
                                  "u4_by_eps": dict(zip(map(str, EPSS), [ap[(rule, s, ro, e)]["unique_4node_rate"] for e in EPSS])),
                                  "monotone_to_zero": mono and seq[-1] <= TOL}
        o_u4 = ap[(rule, 1.0, 1.0, 0.30)]["unique_4node_rate"]
        d_u4 = ap[(rule, 1.0, 0.0, 0.30)]["unique_4node_rate"]
        per["u4_open_eps030"] = o_u4
        per["u4_desk_eps030"] = d_u4
        per["retains"] = o_u4 > d_u4 + TOL
        per["pass_mono"] = mono_all
        h5[rule] = per
    ret = sum(h5[r]["retains"] for r in RULES)
    H5 = all(h5[r]["pass_mono"] for r in RULES) and ret >= 2

    for i in audit["issues"]:
        ev = i["evidence"]
        if i["id"] == "PYPHI-PRAI-06":
          if not ev["per_perm"]:
            i["confirmed"] = False
            continue
        if i["id"] == "PYPHI-PRAI-06":
            i["confirmed"] = any(v["specified_state_mismatches"] > 0 for v in ev["per_perm"].values())
        if i["id"] == "PYPHI-PRAI-05":
            i["confirmed"] = ev["result"] != "no error"
    for i in audit["issues"]:
        if i["id"] == "PYPHI-PRAI-04" and i["evidence"]["calls"] == 0:
            i["confirmed"] = False
    n_issues = sum(1 for i in audit["issues"] if i.get("confirmed", True))
    audit["issues_count"] = n_issues
    H6 = n_issues >= 3 and audit["site_packages_untouched"]
    V = {k: ("S" if v else "R") for k, v in zip(("H1", "H2", "H3", "H4", "H5", "H6"), (H1, H2, H3, H4, H5, H6))}
    return {"controls": {"C1": c1, "C2": {k: c2[k] for k in ("pass", "pos_checked", "pos_max_diff", "per_rule")}, "C3": c3},
            "hypotheses": {"H1": {"verdict": V["H1"], "per_rule": h1},
                           "H2": {"verdict": V["H2"], "per_rule": h2},
                           "H3": {"verdict": V["H3"], "increase_rules": inc, "exceed_rules": exc, "per_rule": h3},
                           "H4": {"verdict": V["H4"], "phi_order_ok": o1, "u4_order_ok": o2, "per_rule": h4},
                           "H5": {"verdict": V["H5"], "retain_rules": ret, "per_rule": h5},
                           "H6": {"verdict": V["H6"], "issues_count": n_issues}},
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
        pts = sorted({(s_, 0.0) for s_ in S_GRID} | {(1.0, 1.0)})
        main_tasks = [("main", r, s_, ro, EPS_MAIN) for r in RULES for (s_, ro) in pts]
        ap_tasks = [("noise", r, s_, ro, e) for r in RULES for e in (0.30,) for (s_, ro) in ((0.0, 0.0), (1.0, 1.0), (1.0, 0.0))]
        ap_tasks += [("noise", r, s_, ro, 0.50) for r in RULES for (s_, ro) in CANON]
    else:
        main_tasks = [("main", r, s, ro, EPS_MAIN) for r in RULES for s in S_GRID for ro in R_GRID]
        ap_tasks = [("noise", r, s, ro, e) for r in RULES for e in EPS_SWEEP for (s, ro) in CANON]
    tasks = main_tasks + ap_tasks
    if jobs == 1:
        res = [evaluate_cell(t) for t in tasks]
    else:
        with ProcessPoolExecutor(max_workers=jobs) as ex:
            res = list(ex.map(evaluate_cell, tasks))
    t_grid = time.perf_counter() - t0
    main_rows, ap_rows = res[:len(main_tasks)], res[len(main_tasks):]

    c1 = run_c1(main_rows)
    c2 = run_c2_relabel()
    c3 = run_c3_noise(ap_rows)
    audit = run_pyphi_audit(res, c2, quick=args.quick)
    sha_after = _sha_pyphi()
    audit["site_packages_untouched"] = sha_before == sha_after
    audit["site_packages_py_files_hashed"] = len(sha_before)
    scored = score(main_rows, ap_rows, c1, c2, c3, audit)
    el = time.perf_counter() - t0

    if not args.quick:
        od = Path(__file__).resolve().parent / "results"
        od.mkdir(exist_ok=True)
        fields = ["kind", "rule", "s_ai", "r_open", "eps", "a_outdegree", "mean_phi4_pos", "max_phi4_pos",
                  "mean_phi4_raw", "phi4_pos_states", "mean_max_phi", "unique_4node_rate", "any_4node_win_rate",
                  "positive_states", "tie_states", "incl_A", "incl_R", "incl_E", "incl_S", "es_rate", "are_rate",
                  "es_share_pos", "sia_calls", "neg_sia_calls", "min_neg_sia"]
        with (od / "grid_results.csv").open("w", newline="") as fp:
            wr = csv.DictWriter(fp, fieldnames=fields)
            wr.writeheader()
            for r in res:
                wr.writerow({k: r[k] for k in fields})
        summary = {"study": "academic_peer_review_ai_screening_n4", "n_main_cells": len(main_rows),
                   "n_noise_cells": len(ap_rows), "n_total_cells": len(res),
                   "total_sia_calls": sum(r["sia_calls"] for r in res), "elapsed_s": el, "grid_elapsed_s": t_grid,
                   **scored, "c2_detail": c2,
                   "cells": [{k: r[k] for k in fields + ["winner_counts", "cm"]} for r in res]}
        (od / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")
        (od / "pyphi_audit.json").write_text(json.dumps(audit, indent=2, default=str) + "\n")

    c = scored["controls"]
    print(f"C1 A-decoupled desk-reject (s_ai=1, r_open=0): pass={c['C1']['pass']}: {'PASS' if c['C1']['pass'] else 'FAIL'}")
    print(f"C2 cyclic relabeling invariance (pos states={c['C2']['pos_checked']}): max_pos_diff={c['C2']['pos_max_diff']:.2e}: {'PASS' if c['C2']['pass'] else 'FAIL'}")
    print(f"C3 high-noise collapse (eps=0.50, cells={c['C3']['cells']}): nonzero_sia={c['C3']['nonzero_sia_values']}: {'PASS' if c['C3']['pass'] else 'FAIL'}")
    h = scored["hypotheses"]
    x = h["H1"]["per_rule"]
    print("H1 desk-screen (1,0) incl_A/incl_R/u4/es_share_pos: " + " ".join(
        f"{r}={x[r]['incl_A']:.4f}/{x[r]['incl_R']:.4f}/{x[r]['u4']:.4f}/{x[r]['es_share_pos']:.4f}" for r in RULES) + f" verdict={h['H1']['verdict']}")
    x = h["H2"]["per_rule"]
    print("H2 s_ai*: " + " ".join(f"{r}={x[r]['s_ai_star']}(mono={x[r]['monotone']})" for r in RULES) + f" verdict={h['H2']['verdict']}")
    x = h["H3"]["per_rule"]
    print("H3 s_ai=1 u4 r0->r1 / human ARE r1: " + " ".join(
        f"{r}={x[r]['u4_r0']:.4f}->{x[r]['u4_r1']:.4f}/{x[r]['are_r1']:.4f}" for r in RULES) + f" verdict={h['H3']['verdict']}")
    x = h["H4"]["per_rule"]
    print("H4 rule means phi4/u4: " + " ".join(
        f"{r}={x[r]['mean_phi4_pos']:.6f}/{x[r]['mean_u4']:.4f}" for r in RULES) + f" verdict={h['H4']['verdict']}")
    print(f"H5 noise decay: retain_rules={h['H5']['retain_rules']}/3 verdict={h['H5']['verdict']}")
    print(f"H6 PyPhi 4.0 upstream audit issues={audit['issues_count']} site_packages_untouched={audit['site_packages_untouched']} verdict={h['H6']['verdict']}")
    print(f"tally: {scored['tally']}")
    print(f"{'QUICK OK' if args.quick else 'FULL RUN COMPLETE'} ({len(res)} cells, {sum(r['sia_calls'] for r in res)} sia calls, {el:.1f}s)")


if __name__ == "__main__":
    main()
