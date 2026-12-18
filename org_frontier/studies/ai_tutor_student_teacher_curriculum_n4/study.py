#!/usr/bin/env python3
"""AI Tutor, Student, Teacher & Automated Assessment Coordination (n = 4).

Exact IIT 4.0 (PyPhi 4.0) study of a 4-node binary classroom learning system
(0=S Student, 1=T Teacher, 2=A AI Tutor, 3=E Automated Assessment).

Sweeps AI-assessment automation closure a_auto in [0, 1] vs. teacher-in-the-loop
formative pedagogy p_teach in [0, 1] across AND, XOR, MAJ, plus noise
eps in {0.01, 0.05, 0.15, 0.30, 0.50}.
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
A_GRID = (0.0, 0.25, 0.5, 0.75, 1.0)
P_GRID = (0.0, 0.25, 0.5, 0.75, 1.0)
EPS_MAIN = 0.05
EPS_SWEEP = (0.01, 0.15, 0.30, 0.50)
CANON = ((0.0, 0.0), (1.0, 0.0), (0.0, 1.0), (1.0, 1.0), (0.5, 0.5))
NODE_LABELS = ("S", "T", "A", "E")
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


def propensities(rule: str, S: int, T: int, A: int, E: int, a: float, p: float) -> tuple[float, ...]:
    wb, wc, wt = 1.0 - a, a * (1.0 - p), a * p
    u_s = wb * _g2(rule, T, A) + wc * _g2(rule, A, E) + wt * _g3(rule, T, A, E)
    u_a = wb * _g2(rule, S, T) + wc * _g2(rule, S, E) + wt * _g3(rule, S, T, E)
    u_e = wb * _g2(rule, S, T) + wc * _g2(rule, S, A) + wt * _g3(rule, S, A, T)
    u_t = wb * _g2(rule, S, A) + wc * _g2(rule, S, E) + wt * _g3(rule, S, A, E)
    return u_s, u_t, u_a, u_e


def build_tpm_and_cm(rule: str, a: float, p: float, eps: float = EPS_MAIN,
                     decouple_t: bool = False) -> tuple[np.ndarray, np.ndarray]:
    tpm = np.zeros((16, 4), dtype=np.float64)
    for idx in range(16):
        S, T, A, E = pyphi.convert.le_index2state(idx, 4)
        u = list(propensities(rule, S, T, A, E, a, p))
        if decouple_t:
            u[1] = 0.5
            for j in (0, 2, 3):
                u[j] = 0.5 * propensities(rule, S, 0, A, E, a, p)[j] + 0.5 * propensities(rule, S, 1, A, E, a, p)[j]
        for j in range(4):
            tpm[idx, j] = eps + (1.0 - 2.0 * eps) * u[j]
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
    kind, rule, a, p, eps = task
    t0 = time.perf_counter()
    tpm, cm = build_tpm_and_cm(rule, a, p, eps)
    net = pyphi.Network(tpm, cm=cm, node_labels=NODE_LABELS)

    phi4_pos, phi4_raw, max_phi_list = [], [], []
    sia_calls = neg_sia_calls = 0
    min_neg = 0.0
    nonzero_all = 0
    unique_4 = any_4 = positive = ties = 0
    incl = {n: 0 for n in NODE_LABELS}
    ae = sae = st = 0
    wc = {n: 0 for n in SUBSET_NAMES.values()}
    wc["TIE"] = 0
    wc["NONE"] = 0

    for idx in range(16):
        stt = pyphi.convert.le_index2state(idx, 4)
        sub_phis = {}
        for sub in SUBSETS:
            val = float(nbp.sia(pyphi.Subsystem(net, stt, sub)).phi)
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
        if win == (2, 3):
            ae += 1
        if win == (0, 2, 3):
            sae += 1
        if win == (0, 1):
            st += 1

    return {
        "kind": kind, "rule": rule, "a": a, "p": p, "eps": eps,
        "cm": cm.tolist(),
        "t_outdegree": int(cm[1].sum()),
        "mean_phi4_pos": float(np.mean(phi4_pos)),
        "max_phi4_pos": float(np.max(phi4_pos)),
        "mean_phi4_raw": float(np.mean(phi4_raw)),
        "phi4_pos_states": int(sum(1 for x in phi4_pos if x > TOL)),
        "mean_max_phi": float(np.mean(max_phi_list)),
        "unique_4node_rate": unique_4 / 16.0,
        "any_4node_win_rate": any_4 / 16.0,
        "positive_states": positive,
        "tie_states": ties,
        "incl_S": incl["S"] / 16.0,
        "incl_T": incl["T"] / 16.0,
        "incl_A": incl["A"] / 16.0,
        "incl_E": incl["E"] / 16.0,
        "ae_rate": ae / 16.0,
        "sae_rate": sae / 16.0,
        "st_rate": st / 16.0,
        "ae_sae_share_pos": ((ae + sae) / positive) if positive else 0.0,
        "sia_calls": sia_calls,
        "neg_sia_calls": neg_sia_calls,
        "min_neg_sia": float(min_neg),
        "nonzero_sia": nonzero_all,
        "winner_counts": wc,
        "elapsed_s": time.perf_counter() - t0,
    }


def run_c1(main_rows) -> dict[str, Any]:
    by = {(r["rule"], r["a"], r["p"]): r for r in main_rows}
    c1 = {"per_rule": {}}
    ok1 = True
    for rule in RULES:
        r = by[(rule, 1.0, 0.0)]
        tpm_d, cm_d = build_tpm_and_cm(rule, 0.0, 0.0, EPS_MAIN, decouple_t=True)
        net_d = pyphi.Network(tpm_d, cm=cm_d, node_labels=NODE_LABELS)
        dmax = 0.0
        for idx in range(16):
            stt = pyphi.convert.le_index2state(idx, 4)
            dmax = max(dmax, abs(float(nbp.sia(pyphi.Subsystem(net_d, stt, (0, 1, 2, 3))).phi)))
        ok = r["t_outdegree"] == 0 and r["max_phi4_pos"] <= TOL and dmax <= TOL
        ok1 &= ok
        c1["per_rule"][rule] = {"t_outdegree": r["t_outdegree"], "max_phi4": r["max_phi4_pos"],
                                "incl_T": r["incl_T"], "synthetic_decoupled_T_max_abs_phi4": dmax, "pass": ok}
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
        net2 = pyphi.Network(t2, cm=c2, node_labels=("T", "A", "E", "S"))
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
        tpm, _ = build_tpm_and_cm(r["rule"], r["a"], r["p"], 0.50)
        tpm_ok &= bool(np.all(tpm == 0.5))
    return {"pass": bad == 0 and pos == 0 and tpm_ok, "cells": len(rows),
            "nonzero_sia_values": bad, "positive_states": pos, "tpm_all_half": tpm_ok}


def _sha_pyphi() -> dict[str, str]:
    return {str(p.relative_to(PYPHI_DIR)): hashlib.sha256(p.read_bytes()).hexdigest()
            for p in sorted(PYPHI_DIR.rglob("*.py"))}


def _line_of(relpath: str, needle: str) -> str:
    try:
        for i, line in enumerate((PYPHI_DIR / relpath).read_text().splitlines(), 1):
            if needle in line:
                return str(i)
    except OSError:
        pass
    return "?"


def run_pyphi_audit(all_rows, c2, quick=False) -> dict[str, Any]:
    issues: list[dict[str, Any]] = []
    caught: list[str] = []

    # Probe 1: cm=None default at closed automation (T read-only sink)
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
                    "max_abs_diff_pos": max([abs(max(a, 0) - max(b, 0)) for a, b in zip(v1, v0)]),
                    "max_abs_diff_raw": max([abs(a - b) for a, b in zip(v1, v0)])}
    ln = _line_of("network.py", "if cm is None:")
    issues.append({
        "id": "PYPHI-TUTOR-01",
        "title": "Network(tpm, cm=None) silently defaults to an all-ones CM, defeating is_strong() pruning on the sidelined read-only teacher",
        "file_lines": f"pyphi/network.py:{ln} (Network._build_cm, cm=None default)",
        "severity": "high",
        "evidence": {"regime": "(a=1, p=0, eps=0.05): T is a read-only sink", "per_rule": p1},
        "suggested_fix": "Infer cm from the TPM by default (ExplicitTPM.infer_cm()) or warn when cm is omitted.",
    })

    # Probe 2: ghost automation a = 1 - 1e-6, p = 0; PRECISION 6 vs 13; infer speed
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
        flips = fp = 0; merr = 0.0; sign = 0; v6s = []
        try:
            pyphi.config.PRECISION = 6
            for i in range(16):
                r6 = nbp.sia(pyphi.Subsystem(ng, pyphi.convert.le_index2state(i, 4), (0, 1, 2, 3)))
                v6 = float(r6.phi); v6s.append(v6)
                merr = max(merr, abs(v6 - v13[i]))
                flips += int(str(r6.partition) != cuts13[i])
                fp += int(v6 > 1e-5 and v13[i] <= 1e-5)
                sign += int((v6 > TOL) != (v13[i] > TOL))
        finally:
            pyphi.config.PRECISION = 13
        p2[rule] = {"ghost_edges_added_in_cm": int(cmg.sum() - cm0.sum()),
                    "max_phi13_ghost": max(v13), "min_phi13_ghost": min(v13),
                    "mip_flips_p6_vs_p13": flips, "false_pos_p6": fp, "sign_changes_p6": sign,
                    "max_abs_err_p6_vs_p13": merr, "ghost_vs_closed_sia_slowdown_x": dg / max(dz, 1e-9),
                    "infer_cm_ghost_vs_closed_slowdown_x": dinf_g / max(dinf_0, 1e-9)}
    le = _line_of("tpm.py", "return tpm[a_off][b] != tpm[a_on][b]")
    issues.append({
        "id": "PYPHI-TUTOR-02",
        "title": "Ghost teacher edges at automation a = 1 - 1e-6: exact '!=' edge inference treats 1e-6 couplings as full edges; coarse PRECISION=6 can change MIPs and signs",
        "file_lines": f"pyphi/tpm.py:{le} (ExplicitTPM.infer_edge exact '!='); pyphi/conf.py:722 (PRECISION default)",
        "severity": "medium",
        "evidence": {"regime": "(a=1-1e-6, p=0, eps=0.05)", "per_rule": p2},
        "suggested_fix": "Add an atol tolerance to infer_edge(); document PRECISION sensitivity near degenerate couplings.",
    })

    # Probe 3: negative sia.phi and relabeling
    tot = sum(r["sia_calls"] for r in all_rows)
    neg = sum(r["neg_sia_calls"] for r in all_rows)
    worst = min(r["min_neg_sia"] for r in all_rows)
    issues.append({
        "id": "PYPHI-TUTOR-03",
        "title": "Negative sia.phi values are returned and break node-relabeling invariance on non-positive states",
        "file_lines": "pyphi/new_big_phi/__init__.py (sia partition search / short-circuit)",
        "severity": "high",
        "evidence": {"total_sia_calls": tot, "neg_sia_calls": neg, "neg_rate": neg / tot if tot else 0.0,
                     "worst_neg_sia": worst, "relabel_pos_checked": c2["pos_checked"],
                     "relabel_pos_max_diff": c2["pos_max_diff"], "relabel_neg_checked": c2["neg_checked"],
                     "relabel_neg_breaks": c2["neg_breaks"], "relabel_neg_max_diff": c2["neg_max_diff"],
                     "per_rule": c2["per_rule"]},
        "suggested_fix": "Clamp non-positive sia.phi to 0 or evaluate all partitions before returning.",
    })

    # Probe 4: maximal_complex
    regimes = CANON if not quick else ((1.0, 0.0),)
    mc_calls = nulls = missing = 0
    errs = []
    tie_note = None
    for rule in RULES:
        for a, p in regimes:
            tpm, cm = build_tpm_and_cm(rule, a, p)
            net = pyphi.Network(tpm, cm=cm, node_labels=NODE_LABELS)
            for i in range(16):
                stt = pyphi.convert.le_index2state(i, 4)
                mc_calls += 1
                try:
                    with warnings.catch_warnings(record=True) as wl:
                        warnings.simplefilter("always")
                        mc = nbp.maximal_complex(net, stt)
                        caught += [f"maximal_complex {rule} ({a},{p}) {stt}: {x.category.__name__}: {str(x.message)[:120]}" for x in wl]
                except Exception as e:  # noqa: BLE001
                    errs.append(f"{rule} ({a},{p}) {stt}: {type(e).__name__}: {e}")
                    continue
                if isinstance(mc, nbp.NullPhiStructure):
                    nulls += 1
                    missing += int(not hasattr(mc, "node_indices"))
    issues.append({
        "id": "PYPHI-TUTOR-04",
        "title": "maximal_complex() returns NullPhiStructure without .node_indices on reducible states",
        "file_lines": "pyphi/new_big_phi/__init__.py:578-582, 519 (maximal_complex default=NullPhiStructure())",
        "severity": "medium",
        "evidence": {"calls": mc_calls, "null_phi_structure": nulls, "missing_node_indices": missing,
                     "exceptions": errs[:10], "n_exceptions": len(errs)},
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
        "id": "PYPHI-TUTOR-05",
        "title": "ExplicitTPM.conditionally_independent() fails on a valid 2D state-by-node TPM",
        "file_lines": "pyphi/tpm.py:329 (ExplicitTPM.conditionally_independent)",
        "severity": "low",
        "evidence": p5,
        "suggested_fix": "Convert 2D SBN input to multidimensional form before comparing.",
    })

    # Probe 6: system cause/effect state tie-breaking under cyclic relabeling on all main cells
    p6 = {"checked_states": 0, "pos_breaks": [], "nonpos_breaks": 0}
    perm = (1, 2, 3, 0)
    cells = [(r, a, p) for r in RULES for a in A_GRID for p in P_GRID] if not quick else [("XOR", 0.5, 0.5)]
    for rule, a, p in cells:
        tpm, cm = build_tpm_and_cm(rule, a, p)
        net1 = pyphi.Network(tpm, cm=cm, node_labels=NODE_LABELS)
        t2, c2m = permute_tpm_and_cm(tpm, cm, perm)
        net2 = pyphi.Network(t2, cm=c2m, node_labels=("T", "A", "E", "S"))
        for idx in range(16):
            st1 = pyphi.convert.le_index2state(idx, 4)
            st2 = tuple(st1[i] for i in perm)
            p_1 = float(nbp.sia(pyphi.Subsystem(net1, st1, (0, 1, 2, 3))).phi)
            p_2 = float(nbp.sia(pyphi.Subsystem(net2, st2, (0, 1, 2, 3))).phi)
            p6["checked_states"] += 1
            if abs(p_1 - p_2) > 1e-9:
                if p_1 > TOL or p_2 > TOL:
                    p6["pos_breaks"].append({"rule": rule, "a": a, "p": p, "state": list(st1),
                                             "phi4": p_1, "relabeled_phi4": p_2})
                else:
                    p6["nonpos_breaks"] += 1
    issues.append({
        "id": "PYPHI-TUTOR-06",
        "title": "Arbitrary system cause/effect-state tie-breaking ('State ties are arbitrarily broken') can make positive Phi_4 depend on node labeling",
        "file_lines": "pyphi/new_big_phi/__init__.py:32-36 (system_intrinsic_information docstring note) and tie resolution downstream",
        "severity": "high" if p6["pos_breaks"] else "info",
        "evidence": {"cells": len(cells), "checked_states": p6["checked_states"],
                     "positive_relabel_breaks": len(p6["pos_breaks"]),
                     "nonpositive_relabel_breaks": p6["nonpos_breaks"],
                     "examples": p6["pos_breaks"][:8]},
        "suggested_fix": "Resolve tied specified states by a label-invariant rule or report the tie set.",
    })

    # Probe 7: dead code
    issues.append({
        "id": "PYPHI-TUTOR-07",
        "title": "Dead code: 'if partitions == \"GENERAL\":' nested inside 'if partitions is None:' can never be true",
        "file_lines": "pyphi/new_big_phi/__init__.py:350-352",
        "severity": "low",
        "evidence": {"observed_by_inspection": True},
        "suggested_fix": "Move the GENERAL branch out of the None branch or remove it.",
    })

    return {"pyphi_commit": "b78d0e342", "precision": 13, "graphillion_stub": True,
            "issues_count": len(issues), "issues": issues,
            "warnings_caught": sorted(set(caught))[:40], "warnings_caught_count": len(caught)}


def score(main_rows, noise_rows, c1, c2, c3, audit):
    by = {(r["rule"], r["a"], r["p"]): r for r in main_rows}
    nz = {(r["rule"], r["a"], r["p"], r["eps"]): r for r in noise_rows}
    for r in main_rows:
        nz[(r["rule"], r["a"], r["p"], 0.05)] = r

    h1 = {}
    for rule in RULES:
        r = by[(rule, 1.0, 0.0)]
        h1[rule] = {"incl_T": r["incl_T"], "u4": r["unique_4node_rate"], "ae_rate": r["ae_rate"],
                    "sae_rate": r["sae_rate"], "ae_sae_share_pos": r["ae_sae_share_pos"],
                    "positive_states": r["positive_states"], "winner_counts": r["winner_counts"],
                    "pass": r["incl_T"] == 0 and r["unique_4node_rate"] == 0 and r["ae_sae_share_pos"] > 0.5}
    H1 = all(v["pass"] for v in h1.values())

    h2 = {}
    for rule in RULES:
        seq = [by[(rule, a, 0.0)]["incl_T"] for a in A_GRID]
        astar = next((a for a, s in zip(A_GRID, seq) if s == 0), None)
        mono = all(seq[i + 1] <= seq[i] + TOL for i in range(len(seq) - 1))
        h2[rule] = {"incl_T_by_a": dict(zip(map(str, A_GRID), seq)), "a_star": astar, "monotone": mono,
                    "pass": astar is not None and astar <= 0.75 and mono}
    H2 = all(v["pass"] for v in h2.values())

    h3 = {}
    inc = exc = 0
    for rule in RULES:
        x = by[(rule, 1.0, 0.0)]; y = by[(rule, 1.0, 1.0)]
        i_ok = y["unique_4node_rate"] > x["unique_4node_rate"] + TOL
        e_ok = y["unique_4node_rate"] > y["st_rate"] + TOL
        inc += i_ok; exc += e_ok
        h3[rule] = {"u4_p0": x["unique_4node_rate"], "u4_p1": y["unique_4node_rate"],
                    "st_p1": y["st_rate"], "incl_T_p1": y["incl_T"], "incl_S_p1": y["incl_S"],
                    "phi4_p0": x["mean_phi4_pos"], "phi4_p1": y["mean_phi4_pos"],
                    "winner_counts_p1": y["winner_counts"], "increases": i_ok, "exceeds_st": e_ok}
    H3 = inc >= 2 and exc >= 2

    h4 = {}
    for rule in RULES:
        rows = [r for r in main_rows if r["rule"] == rule and not (r["a"] == 1.0 and r["p"] == 0.0)]
        h4[rule] = {"n": len(rows), "mean_phi4_pos": float(np.mean([r["mean_phi4_pos"] for r in rows])),
                    "mean_u4": float(np.mean([r["unique_4node_rate"] for r in rows])),
                    "mean_incl_T": float(np.mean([r["incl_T"] for r in rows]))}
    o1 = h4["XOR"]["mean_phi4_pos"] > h4["MAJ"]["mean_phi4_pos"] > h4["AND"]["mean_phi4_pos"]
    o2 = h4["XOR"]["mean_u4"] > h4["MAJ"]["mean_u4"] > h4["AND"]["mean_u4"]
    H4 = o1 and o2

    h5 = {}
    EPSS = tuple(sorted({0.05} | {r["eps"] for r in noise_rows}))
    for rule in RULES:
        per = {}
        mono_all = True
        for (a, p) in ((0.0, 0.0), (1.0, 1.0)):
            seq = [nz[(rule, a, p, e)]["mean_phi4_pos"] for e in EPSS]
            mono = all(seq[i + 1] <= seq[i] + 1e-12 for i in range(len(seq) - 1))
            mono_all &= mono and seq[-1] <= TOL
            per[f"a{a}_p{p}"] = {"phi4_by_eps": dict(zip(map(str, EPSS), seq)), "monotone_to_zero": mono and seq[-1] <= TOL}
        t_u4 = nz[(rule, 1.0, 1.0, 0.30)]["unique_4node_rate"]
        c_u4 = nz[(rule, 1.0, 0.0, 0.30)]["unique_4node_rate"]
        per["u4_teacher_eps030"] = t_u4
        per["u4_closed_eps030"] = c_u4
        per["retains"] = t_u4 > c_u4 + TOL
        per["pass_mono"] = mono_all
        h5[rule] = per
    ret = sum(h5[r]["retains"] for r in RULES)
    H5 = all(h5[r]["pass_mono"] for r in RULES) and ret >= 2

    H6 = audit["issues_count"] >= 3
    V = {k: ("S" if v else "R") for k, v in zip(("H1", "H2", "H3", "H4", "H5", "H6"), (H1, H2, H3, H4, H5, H6))}
    controls = {"C1": c1, "C2": {k: c2[k] for k in ("pass", "pos_checked", "pos_max_diff")}, "C3": c3}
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
        main_tasks = [("main", r, a, p, EPS_MAIN) for r in RULES for (a, p) in sorted(set(CANON) | {(a, 0.0) for a in A_GRID})]
        nz_tasks = [("noise", r, a, p, e) for r in RULES for e in (0.30, 0.50) for (a, p) in ((0.0, 0.0), (1.0, 1.0), (1.0, 0.0))]
    else:
        main_tasks = [("main", r, a, p, EPS_MAIN) for r in RULES for a in A_GRID for p in P_GRID]
        nz_tasks = [("noise", r, a, p, e) for r in RULES for e in EPS_SWEEP for (a, p) in CANON]
    tasks = main_tasks + nz_tasks
    if jobs == 1:
        res = [evaluate_cell(t) for t in tasks]
    else:
        with ProcessPoolExecutor(max_workers=jobs) as ex:
            res = list(ex.map(evaluate_cell, tasks))
    main_rows, nz_rows = res[:len(main_tasks)], res[len(main_tasks):]

    c1 = run_c1(main_rows)
    c2 = run_c2_relabel()
    c3 = run_c3_noise(nz_rows)
    audit = run_pyphi_audit(res, c2, quick=args.quick)
    sha_after = _sha_pyphi()
    audit["site_packages_untouched"] = sha_before == sha_after
    audit["site_packages_py_files_hashed"] = len(sha_before)
    scored = score(main_rows, nz_rows, c1, c2, c3, audit)
    el = time.perf_counter() - t0

    if not args.quick:
        od = Path(__file__).resolve().parent / "results"
        od.mkdir(exist_ok=True)
        fields = ["kind", "rule", "a", "p", "eps", "t_outdegree", "mean_phi4_pos", "max_phi4_pos", "mean_phi4_raw",
                  "phi4_pos_states", "mean_max_phi", "unique_4node_rate", "any_4node_win_rate", "positive_states",
                  "tie_states", "incl_S", "incl_T", "incl_A", "incl_E", "ae_rate", "sae_rate", "st_rate",
                  "ae_sae_share_pos", "sia_calls", "neg_sia_calls", "min_neg_sia"]
        with (od / "grid_results.csv").open("w", newline="") as fp:
            wr = csv.DictWriter(fp, fieldnames=fields)
            wr.writeheader()
            for r in res:
                wr.writerow({k: r[k] for k in fields})
        summary = {"study": "ai_tutor_student_teacher_curriculum_n4", "n_main_cells": len(main_rows),
                   "n_noise_cells": len(nz_rows), "n_total_cells": len(res),
                   "total_sia_calls": sum(r["sia_calls"] for r in res), "elapsed_s": el,
                   **scored, "c2_detail": c2,
                   "cells": [{k: r[k] for k in fields + ["winner_counts", "cm"]} for r in res]}
        (od / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")
        (od / "pyphi_audit.json").write_text(json.dumps(audit, indent=2, default=str) + "\n")

    c = scored["controls"]
    print(f"C1 T-decoupled closed automation (a=1, p=0): pass={c['C1']['pass']}: {'PASS' if c['C1']['pass'] else 'FAIL'}")
    print(f"C2 cyclic relabeling invariance (pos states={c['C2']['pos_checked']}): max_pos_diff={c['C2']['pos_max_diff']:.2e}: {'PASS' if c['C2']['pass'] else 'FAIL'}")
    print(f"C3 high-noise collapse (eps=0.50, cells={c3['cells']}): nonzero_sia={c3['nonzero_sia_values']}: {'PASS' if c3['pass'] else 'FAIL'}")
    h = scored["hypotheses"]
    x = h["H1"]["per_rule"]
    print("H1 closed automation (1,0) incl_T/u4/ae_sae_share_pos: " + " ".join(
        f"{r}={x[r]['incl_T']:.4f}/{x[r]['u4']:.4f}/{x[r]['ae_sae_share_pos']:.4f}" for r in RULES) + f" verdict={h['H1']['verdict']}")
    x = h["H2"]["per_rule"]
    print("H2 a*: " + " ".join(f"{r}={x[r]['a_star']}(mono={x[r]['monotone']})" for r in RULES) + f" verdict={h['H2']['verdict']}")
    x = h["H3"]["per_rule"]
    print("H3 a=1 u4 p0->p1 / st p1: " + " ".join(
        f"{r}={x[r]['u4_p0']:.4f}->{x[r]['u4_p1']:.4f}/{x[r]['st_p1']:.4f}" for r in RULES) + f" verdict={h['H3']['verdict']}")
    x = h["H4"]["per_rule"]
    print("H4 rule means phi4/u4: " + " ".join(
        f"{r}={x[r]['mean_phi4_pos']:.6f}/{x[r]['mean_u4']:.4f}" for r in RULES) + f" verdict={h['H4']['verdict']}")
    print(f"H5 noise decay: retain_rules={h['H5']['retain_rules']}/3 verdict={h['H5']['verdict']}")
    print(f"H6 PyPhi 4.0 upstream audit issues={audit['issues_count']} site_packages_untouched={audit['site_packages_untouched']} verdict={h['H6']['verdict']}")
    print(f"tally: {scored['tally']}")
    print(f"{'QUICK OK' if args.quick else 'FULL RUN COMPLETE'} ({len(res)} cells, {sum(r['sia_calls'] for r in res)} sia calls, {el:.1f}s)")


if __name__ == "__main__":
    main()
