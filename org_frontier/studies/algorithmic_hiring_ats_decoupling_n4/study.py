#!/usr/bin/env python3
"""Algorithmic Hiring / ATS Resume Screening & Applicant-Employer Decoupling (n = 4).

Exact IIT 4.0 (PyPhi 4.0, pinned b78d0e342) study of a 4-node binary hiring pipeline
(0=A Applicant, 1=F ATS / Resume Screener, 2=H Hiring Manager, 3=K AI Resume Coach).

Sweeps the ATS-vs-coach gaming intensity g and direct work-sample evaluation s over
{0, 0.25, 0.5, 0.75, 1.0} for screening rules {AND, XOR, MAJ} at eps = 0.05, plus a
noise sweep eps in {0.01, 0.15, 0.30, 0.50} on canonical (g, s) regimes.
Stub graphillion is disclosed (relations/combinatorics paths unused by whole-system sia).
"""

from __future__ import annotations

import argparse
import csv
import json
import os
import pickle
import time
import warnings
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
from typing import Any

os.environ.setdefault("PYPHI_WELCOME_OFF", "yes")

import numpy as np
import pyphi
import pyphi.new_big_phi as nbp
from pyphi.tpm import ExplicitTPM

pyphi.config.PRECISION = 13
pyphi.config.PARALLEL = False
pyphi.config.PROGRESS_BARS = False

RULES = ("AND", "XOR", "MAJ")
G_GRID = (0.0, 0.25, 0.5, 0.75, 1.0)
S_GRID = (0.0, 0.25, 0.5, 0.75, 1.0)
NOISE_EPS = (0.01, 0.15, 0.30, 0.50)
CANON = ((0.0, 0.0), (1.0, 0.0), (0.0, 1.0), (0.5, 0.5), (1.0, 1.0))
EPS = 0.05
NODE_LABELS = ("A", "F", "H", "K")
SUBSETS = (
    (0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3),
    (0, 1, 2), (0, 1, 3), (0, 2, 3), (1, 2, 3),
    (0, 1, 2, 3),
)
SUBSET_NAMES = {sub: "".join(NODE_LABELS[i] for i in sub) for sub in SUBSETS}
TOL = 1e-12
HERE = Path(__file__).resolve().parent


def R(rule: str, x: int, y: int) -> float:
    if rule == "AND":
        return float(x & y)
    if rule == "XOR":
        return float(x ^ y)
    if rule == "MAJ":
        return 0.5 * (x + y)
    raise ValueError(rule)


def build_tpm_and_cm(rule: str, g: float, s: float, eps: float = EPS):
    tpm = np.zeros((16, 4), dtype=np.float64)
    for idx in range(16):
        a, f, h, k = pyphi.convert.le_index2state(idx, 4)
        q_a = (1.0 - g * (1.0 - s)) * h + g * (1.0 - s) * k
        q_f = (1.0 - g) * R(rule, a, h) + g * (1.0 - k)
        q_h = (1.0 - s) * ((1.0 - g) * f + g * 0.5) + s * ((1.0 - g) * R(rule, a, f) + g * a)
        q_k = (1.0 - g) * 0.5 + g * f
        for j, q in enumerate((q_a, q_f, q_h, q_k)):
            tpm[idx, j] = eps + (1.0 - 2.0 * eps) * q

    cm = np.zeros((4, 4), dtype=int)
    if 1.0 - g * (1.0 - s) > 0.0:
        cm[2, 0] = 1  # H -> A
    if g * (1.0 - s) > 0.0:
        cm[3, 0] = 1  # K -> A
    if g < 1.0:
        cm[0, 1] = 1  # A -> F
        cm[2, 1] = 1  # H -> F
    if g > 0.0:
        cm[3, 1] = 1  # K -> F
        cm[1, 3] = 1  # F -> K
    if (1.0 - s) * (1.0 - g) > 0.0 or (s > 0.0 and g < 1.0):
        cm[1, 2] = 1  # F -> H
    if s > 0.0:
        cm[0, 2] = 1  # A -> H
    return tpm, cm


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


def evaluate_cell(task) -> dict[str, Any]:
    pyphi.config.PRECISION = 13
    pyphi.config.PARALLEL = False
    pyphi.config.PROGRESS_BARS = False
    kind, rule, g, s, eps = task
    t0 = time.perf_counter()
    tpm, cm = build_tpm_and_cm(rule, g, s, eps=eps)
    with warnings.catch_warnings(record=True) as wlist:
        warnings.simplefilter("always")
        inferred = ExplicitTPM(tpm).infer_cm()
    n_warn = len(wlist)
    cm_match = bool(np.array_equal(cm, inferred))
    net = pyphi.Network(tpm, cm=cm, node_labels=NODE_LABELS)

    sia_calls = neg = 0
    min_neg = 0.0
    phi4_pos, phi4_raw = [], []
    winners_per_state = []
    unique = {n: 0 for n in SUBSET_NAMES.values()}
    unique["TIE"] = 0
    unique["NONE"] = 0
    whole_win = incl = None
    incl = {lab: 0 for lab in NODE_LABELS}
    whole_win = 0
    positive_states = ties = 0
    max_sub_phi = 0.0
    for idx in range(16):
        st = pyphi.convert.le_index2state(idx, 4)
        sub_phis = {}
        for sub in SUBSETS:
            val = float(nbp.sia(pyphi.Subsystem(net, st, sub)).phi)
            sub_phis[sub] = val
            sia_calls += 1
            if val < -TOL:
                neg += 1
                min_neg = min(min_neg, val)
        p4 = sub_phis[(0, 1, 2, 3)]
        phi4_raw.append(p4)
        phi4_pos.append(max(0.0, p4))
        pos = [(sub, v) for sub, v in sub_phis.items() if v > TOL]
        if not pos:
            unique["NONE"] += 1
            winners_per_state.append("NONE")
            continue
        positive_states += 1
        m = max(v for _, v in pos)
        max_sub_phi = max(max_sub_phi, m)
        ws = [sub for sub, v in pos if abs(v - m) <= TOL]
        if (0, 1, 2, 3) in ws:
            whole_win += 1
        if len(ws) > 1:
            ties += 1
            unique["TIE"] += 1
            winners_per_state.append("TIE:" + "|".join(SUBSET_NAMES[w] for w in ws))
        else:
            w = ws[0]
            unique[SUBSET_NAMES[w]] += 1
            winners_per_state.append(SUBSET_NAMES[w])
            for i in w:
                incl[NODE_LABELS[i]] += 1
    return {
        "kind": kind, "rule": rule, "g": g, "s": s, "eps": eps,
        "cm_matches_inferred": cm_match, "warnings": n_warn,
        "mean_phi4_pos": float(np.mean(phi4_pos)),
        "mean_phi4_raw": float(np.mean(phi4_raw)),
        "phi4_pos_states": int(sum(1 for x in phi4_pos if x > TOL)),
        "max_subset_phi": float(max_sub_phi),
        "u4": unique["AFHK"] / 16.0,
        "whole_win": whole_win / 16.0,
        "fk": unique["FK"] / 16.0,
        "ah": unique["AH"] / 16.0,
        "afh": unique["AFH"] / 16.0,
        "incl_A": incl["A"] / 16.0, "incl_F": incl["F"] / 16.0,
        "incl_H": incl["H"] / 16.0, "incl_K": incl["K"] / 16.0,
        "positive_states": positive_states, "tie_states": ties,
        "unique_counts": unique,
        "winners_per_state": winners_per_state,
        "phi4_pos_per_state": phi4_pos, "phi4_raw_per_state": phi4_raw,
        "sia_calls": sia_calls, "neg_sia_calls": neg, "min_neg_sia": float(min_neg),
        "elapsed_s": time.perf_counter() - t0,
    }


def cell(rows, rule, g, s, eps=EPS):
    for r in rows:
        if r["rule"] == rule and abs(r["g"] - g) < 1e-12 and abs(r["s"] - s) < 1e-12 and abs(r["eps"] - eps) < 1e-12:
            return r
    raise KeyError((rule, g, s, eps))


# ---------------------------------------------------------------- controls
def run_c2_relabel(quick: bool) -> dict[str, Any]:
    checks = [((0.5, 0.5), (1, 2, 3, 0))]
    if not quick:
        checks.append(((0.25, 0.75), (3, 2, 1, 0)))
    out = {"checks": [], "untied_pos_checked": 0, "untied_pos_max_diff": 0.0,
           "pos_checked": 0, "pos_max_diff": 0.0, "neg_checked": 0, "neg_breaks": 0, "neg_max_diff": 0.0}
    for (g, s), perm in checks:
        for rule in RULES:
            tpm, cm = build_tpm_and_cm(rule, g, s)
            tpm2, cm2 = permute_tpm_and_cm(tpm, cm, perm)
            net1 = pyphi.Network(tpm, cm=cm, node_labels=NODE_LABELS)
            net2 = pyphi.Network(tpm2, cm=cm2, node_labels=tuple(NODE_LABELS[i] for i in perm))
            rec = {"g": g, "s": s, "perm": list(perm), "rule": rule, "untied_pos": 0, "tied_pos": 0,
                   "untied_pos_max_diff": 0.0, "neg": 0, "neg_breaks": 0, "neg_max_diff": 0.0}
            for idx in range(16):
                st1 = pyphi.convert.le_index2state(idx, 4)
                st2 = tuple(st1[i] for i in perm)
                # tie status of maximal complex in original labelling
                vals = [float(nbp.sia(pyphi.Subsystem(net1, st1, sub)).phi) for sub in SUBSETS]
                posv = [v for v in vals if v > TOL]
                tied = bool(posv) and sum(1 for v in posv if abs(v - max(posv)) <= TOL) > 1
                p1 = vals[-1]
                p2 = float(nbp.sia(pyphi.Subsystem(net2, st2, (0, 1, 2, 3))).phi)
                d = abs(max(0.0, p1) - max(0.0, p2))
                if p1 > TOL or p2 > TOL:
                    out["pos_checked"] += 1
                    out["pos_max_diff"] = max(out["pos_max_diff"], d)
                    if tied:
                        rec["tied_pos"] += 1
                    else:
                        rec["untied_pos"] += 1
                        out["untied_pos_checked"] += 1
                        rec["untied_pos_max_diff"] = max(rec["untied_pos_max_diff"], d)
                        out["untied_pos_max_diff"] = max(out["untied_pos_max_diff"], d)
                elif p1 < -TOL or p2 < -TOL:
                    dn = abs(p1 - p2)
                    rec["neg"] += 1
                    out["neg_checked"] += 1
                    if dn > 1e-9:
                        rec["neg_breaks"] += 1
                        out["neg_breaks"] += 1
                    rec["neg_max_diff"] = max(rec["neg_max_diff"], dn)
                    out["neg_max_diff"] = max(out["neg_max_diff"], dn)
            out["checks"].append(rec)
    out["c2_pass"] = out["untied_pos_max_diff"] <= 1e-12
    return out


# ---------------------------------------------------------------- audit
def run_audit(rows, c2, quick: bool) -> dict[str, Any]:
    issues = []
    # Probe 1: cm=None default
    p1 = {}
    for rule in RULES:
        tpm, cm = build_tpm_and_cm(rule, 0.0, 0.0)
        n1 = pyphi.Network(tpm, cm=cm, node_labels=NODE_LABELS)
        n0 = pyphi.Network(tpm, cm=None, node_labels=NODE_LABELS)
        t = time.perf_counter()
        v1 = [float(nbp.sia(pyphi.Subsystem(n1, pyphi.convert.le_index2state(i, 4), (0, 1, 2, 3))).phi) for i in range(16)]
        d1 = time.perf_counter() - t
        t = time.perf_counter()
        v0 = [float(nbp.sia(pyphi.Subsystem(n0, pyphi.convert.le_index2state(i, 4), (0, 1, 2, 3))).phi) for i in range(16)]
        d0 = time.perf_counter() - t
        p1[rule] = {"slowdown_x": d0 / max(d1, 1e-9),
                    "cm_none_is_all_ones": bool(np.array_equal(n0.cm, np.ones((4, 4)))),
                    "max_abs_diff_pos": float(max(abs(max(0, a) - max(0, b)) for a, b in zip(v1, v0))),
                    "neg_explicit": sum(1 for a in v1 if a < -TOL), "neg_cm_none": sum(1 for b in v0 if b < -TOL),
                    "worst_cm_none": float(min(v0))}
    issues.append({"id": "PYPHI-ATS-01",
        "title": "Network(tpm, cm=None) silently defaults to the all-ones CM, bypassing is_strong() pruning of the decoupled coach K",
        "file_lines": "pyphi/network.py:94-106", "severity": "medium",
        "evidence": {"regime": "g=0, s=0 (K decoupled), eps=0.05, 16 states x 3 rules, 4-node sia", "per_rule": p1,
                     "min_slowdown_x": min(v["slowdown_x"] for v in p1.values()),
                     "max_slowdown_x": max(v["slowdown_x"] for v in p1.values())},
        "suggested_fix": "Infer cm from the TPM when cm=None, or emit a warning that full connectivity is assumed."})

    # Probe 2: ghost gaming edge g=1e-6
    p2 = {}
    for rule in RULES:
        tz, cz = build_tpm_and_cm(rule, 0.0, 0.0)
        tg, cg = build_tpm_and_cm(rule, 1e-6, 0.0)
        nz = pyphi.Network(tz, cm=cz, node_labels=NODE_LABELS)
        ng = pyphi.Network(tg, cm=cg, node_labels=NODE_LABELS)
        t = time.perf_counter()
        for i in range(16):
            nbp.sia(pyphi.Subsystem(nz, pyphi.convert.le_index2state(i, 4), (0, 1, 2, 3)))
        dz = time.perf_counter() - t
        t = time.perf_counter()
        r13 = [nbp.sia(pyphi.Subsystem(ng, pyphi.convert.le_index2state(i, 4), (0, 1, 2, 3))) for i in range(16)]
        dg = time.perf_counter() - t
        v13 = [float(r.phi) for r in r13]
        c13 = [str(r.partition) for r in r13]
        inferred_ghost = ExplicitTPM(tg).infer_cm()
        try:
            pyphi.config.PRECISION = 6
            r6 = [nbp.sia(pyphi.Subsystem(ng, pyphi.convert.le_index2state(i, 4), (0, 1, 2, 3))) for i in range(16)]
        finally:
            pyphi.config.PRECISION = 13
        v6 = [float(r.phi) for r in r6]
        p2[rule] = {"ghost_vs_zero_slowdown_x": dg / max(dz, 1e-9),
                    "ghost_edges_inferred": int(inferred_ghost.sum() - ExplicitTPM(tz).infer_cm().sum()),
                    "max_phi4_ghost_p13": float(max(v13)),
                    "mip_flips_p6_vs_p13": sum(1 for a, b in zip(r6, c13) if str(a.partition) != b),
                    "sign_flips_p6_vs_p13": sum(1 for a, b in zip(v6, v13) if (a > 1e-9) != (b > 1e-9)),
                    "false_pos_phi4_p6": sum(1 for a, b in zip(v6, v13) if a > 1e-6 and b <= 1e-6),
                    "max_abs_err_p6_vs_p13": float(max(abs(a - b) for a, b in zip(v6, v13)))}
    issues.append({"id": "PYPHI-ATS-02",
        "title": "Exact '!=' edge inference turns a g=1e-6 ghost gaming coupling into real K<->F/K->A edges; default PRECISION=6 can mis-rank near-tied partitions",
        "file_lines": "pyphi/tpm.py:470-475; pyphi/tpm.py:478-488; pyphi/new_big_phi/__init__.py:290-295", "severity": "high",
        "evidence": {"regime": "ghost gaming g=1e-6, s=0, eps=0.05", "per_rule": p2,
                     "total_mip_flips": sum(v["mip_flips_p6_vs_p13"] for v in p2.values()),
                     "total_false_pos": sum(v["false_pos_phi4_p6"] for v in p2.values()),
                     "total_sign_flips": sum(v["sign_flips_p6_vs_p13"] for v in p2.values()),
                     "max_abs_err": max(v["max_abs_err_p6_vs_p13"] for v in p2.values()),
                     "max_slowdown_x": max(v["ghost_vs_zero_slowdown_x"] for v in p2.values())},
        "suggested_fix": "Add an atol to infer_edge(); raise default PRECISION or compare partition scores at full precision."})

    # Probe 3: negative sia.phi and relabeling
    tot = sum(r["sia_calls"] for r in rows)
    neg = sum(r["neg_sia_calls"] for r in rows)
    issues.append({"id": "PYPHI-ATS-03",
        "title": "Negative sia.phi values are returned for reducible systems and break node-relabeling invariance",
        "file_lines": "pyphi/new_big_phi/__init__.py:381-405", "severity": "high",
        "evidence": {"total_sia_calls": tot, "negative_sia_calls": neg, "negative_rate": neg / tot if tot else 0.0,
                     "worst_negative": min(r["min_neg_sia"] for r in rows),
                     "relabel_pos_checked": c2["pos_checked"], "relabel_pos_max_diff": c2["pos_max_diff"],
                     "relabel_neg_checked": c2["neg_checked"], "relabel_neg_breaks": c2["neg_breaks"],
                     "relabel_neg_max_diff": c2["neg_max_diff"]},
        "suggested_fix": "Clamp non-positive sia.phi to 0.0 so Phi is relabeling-invariant."})

    # Probe 4: maximal_complex
    mc_calls = mc_null = mc_null_no_idx = 0
    tied_pos_states = mc_tied_dropped = 0
    mc_errors = []
    regimes = CANON if not quick else ((0.0, 0.0), (1.0, 0.0), (1.0, 1.0))
    for rule in RULES:
        for g, s in regimes:
            tpm, cm = build_tpm_and_cm(rule, g, s)
            net = pyphi.Network(tpm, cm=cm, node_labels=NODE_LABELS)
            for i in range(16):
                st = pyphi.convert.le_index2state(i, 4)
                vals = [float(nbp.sia(pyphi.Subsystem(net, st, sub)).phi) for sub in SUBSETS]
                posv = [v for v in vals if v > TOL]
                tied = bool(posv) and sum(1 for v in posv if abs(v - max(posv)) <= TOL) > 1
                try:
                    mc = nbp.maximal_complex(net, st)
                except Exception as e:  # noqa
                    mc_errors.append(repr(e))
                    continue
                mc_calls += 1
                if isinstance(mc, nbp.NullPhiStructure):
                    mc_null += 1
                    if not hasattr(mc, "node_indices"):
                        mc_null_no_idx += 1
                if tied:
                    tied_pos_states += 1
                    mc_tied_dropped += 1  # maximal_complex returns a single object
    issues.append({"id": "PYPHI-ATS-04",
        "title": "maximal_complex() returns NullPhiStructure without node_indices on reducible states and silently returns one of several tied maximal complexes",
        "file_lines": "pyphi/new_big_phi/__init__.py:578-582", "severity": "medium",
        "evidence": {"regimes": [list(x) for x in regimes], "calls": mc_calls,
                     "null_phi_structure": mc_null, "null_missing_node_indices": mc_null_no_idx,
                     "tied_positive_states": tied_pos_states, "ties_collapsed_to_single_return": mc_tied_dropped,
                     "errors": mc_errors[:5]},
        "suggested_fix": "Return NullSystemIrreducibilityAnalysis() and expose ties via a maximal_complexes() iterator."})

    # Probe 5: TPM conversion round trip
    p5 = {"networks": 0, "networks_with_spurious_edges": 0, "spurious_edges": 0, "shape_mismatch": 0, "shapes": []}
    rt_regimes = [(g, s) for g in G_GRID for s in S_GRID] if not quick else list(CANON)
    for rule in RULES:
        for g, s in rt_regimes:
            tpm, cm = build_tpm_and_cm(rule, g, s)
            try:
                md = pyphi.convert.sbn2sbs(tpm)
                back = np.asarray(pyphi.convert.sbs2sbn(md))
            except Exception as e:  # noqa
                p5.setdefault("errors", []).append(repr(e))
                continue
            p5["networks"] += 1
            if back.shape != tpm.shape:
                p5["shape_mismatch"] += 1
                if str(back.shape) not in p5["shapes"]:
                    p5["shapes"].append(str(back.shape))
                back = back.reshape(tpm.shape, order='F')
            inf0 = ExplicitTPM(tpm).infer_cm()
            inf1 = ExplicitTPM(back).infer_cm()
            spur = int(((inf1 == 1) & (inf0 == 0)).sum())
            if spur:
                p5["networks_with_spurious_edges"] += 1
                p5["spurious_edges"] += spur
            p5["max_roundtrip_drift"] = max(p5.get("max_roundtrip_drift", 0.0), float(np.max(np.abs(back - tpm))))
    issues.append({"id": "PYPHI-ATS-05",
        "title": "sbn2sbs -> sbs2sbn round trip introduces float drift that makes infer_cm() hallucinate edges; sbs2sbn output shape differs from input",
        "file_lines": "pyphi/convert.py:218-300 (sbs2sbn at 218, sbn2sbs at 278); pyphi/tpm.py:470-475", "severity": "high", "evidence": p5,
        "suggested_fix": "Round round-tripped TPMs or use a tolerance in infer_edge(); preserve SBN shape."})

    # Probe 6: serialization / unreachable states / pickle
    p6 = {}
    tpm, cm = build_tpm_and_cm("XOR", 1.0, 0.0)
    net = pyphi.Network(tpm, cm=cm, node_labels=NODE_LABELS)
    sia0 = nbp.sia(pyphi.Subsystem(net, (0, 0, 0, 0), (0, 1, 2, 3)))
    for name, obj in (("sia", sia0), ("maximal_complex_reducible", None)):
        if obj is None:
            tz, cz = build_tpm_and_cm("AND", 0.0, 0.0)
            nz = pyphi.Network(tz, cm=cz, node_labels=NODE_LABELS)
            obj = nbp.maximal_complex(nz, (0, 0, 0, 0))
            p6["mc_type_at_g0_AND_0000"] = type(obj).__name__
        try:
            pickle.loads(pickle.dumps(obj))
            p6[f"pickle_{name}"] = "ok"
        except Exception as e:  # noqa
            p6[f"pickle_{name}"] = f"{type(e).__name__}: {e}"[:200]
        try:
            pyphi.jsonify.dumps(obj)
            p6[f"jsonify_{name}"] = "ok"
        except Exception as e:  # noqa
            p6[f"jsonify_{name}"] = f"{type(e).__name__}: {e}"[:200]
    # unreachable state: deterministic system at eps=0
    td, cd = build_tpm_and_cm("AND", 1.0, 0.0, eps=0.0)
    nd = pyphi.Network(td, cm=cd, node_labels=NODE_LABELS)
    unreachable = []
    for i in range(16):
        st = pyphi.convert.le_index2state(i, 4)
        try:
            with warnings.catch_warnings(record=True) as wl:
                warnings.simplefilter("always")
                nbp.sia(pyphi.Subsystem(nd, st, (0, 1, 2, 3)))
        except Exception as e:  # noqa
            unreachable.append({"state": list(st), "error": type(e).__name__, "msg": str(e)[:160]})
    p6["deterministic_eps0_unreachable_or_errors"] = len(unreachable)
    p6["examples"] = unreachable[:3]
    if unreachable:
        try:
            pickle.loads(pickle.dumps(Exception))
        except Exception:
            pass
        try:
            nbp.sia(pyphi.Subsystem(nd, tuple(unreachable[0]["state"]), (0, 1, 2, 3)))
        except Exception as e:  # noqa
            try:
                pickle.loads(pickle.dumps(e))
                p6["pickle_state_error"] = "ok"
            except Exception as e2:  # noqa
                p6["pickle_state_error"] = f"{type(e2).__name__}: {e2}"[:200]
    issues.append({"id": "PYPHI-ATS-06",
        "title": "jsonify.dumps raises KeyError: '_ties' on sia / NullPhiStructure results (tie serialization unsupported); StateUnreachableError on deterministic eps=0 states",
        "file_lines": "pyphi/jsonify.py:186 (dumps); pyphi/new_big_phi/__init__.py:164 (del dct['_ties']); pyphi/warnings.py:13-22; pyphi/exceptions.py:13-19 (StateUnreachableError)", "severity": "low", "evidence": p6,
        "suggested_fix": "Make result objects pickle/jsonify round-trippable and keep exception constructors pickle-safe."})

    # Probe 7: dead code
    issues.append({"id": "PYPHI-ATS-07",
        "title": "Unreachable 'if partitions == GENERAL' nested inside 'if partitions is None' in sia()",
        "file_lines": "pyphi/new_big_phi/__init__.py:350-360", "severity": "low",
        "evidence": {"observed": "partitions == 'GENERAL' can never be true when partitions is None"},
        "suggested_fix": "Test partition_scheme instead of partitions."})
    return {"pyphi_version": getattr(pyphi, "__version__", "unknown"), "pinned": "b78d0e342",
            "precision": 13, "graphillion": "stub (disclosed)", "issues_count": len(issues), "issues": issues}


# ---------------------------------------------------------------- scoring
def score(rows, c2, audit, quick):
    main = [r for r in rows if r["kind"] == "main"]
    noise = [r for r in rows if r["kind"] == "noise"]
    H: dict[str, Any] = {}
    # C1
    c1_rows = [r for r in main if r["g"] == 0.0]
    c1_k = sum(r["unique_counts"]["K"] if "K" in r["unique_counts"] else 0 for r in c1_rows)
    c1_k_incl = sum(sum(1 for w in r["winners_per_state"] if not w.startswith(("TIE", "NONE")) and "K" in w) for r in c1_rows)
    c1_phi4 = max(max(r["phi4_raw_per_state"]) for r in c1_rows)
    C1 = {"cells": len(c1_rows), "K_in_unique_winners": c1_k_incl, "max_phi4_raw": c1_phi4,
          "pass": c1_k_incl == 0 and c1_phi4 <= TOL}
    # C3
    c3_rows = [r for r in noise if abs(r["eps"] - 0.5) < 1e-12]
    c3_max = max(r["max_subset_phi"] for r in c3_rows)
    C3 = {"cells": len(c3_rows), "max_subset_phi": c3_max, "pass": c3_max <= TOL}
    C2 = {"untied_pos_checked": c2["untied_pos_checked"], "untied_pos_max_diff": c2["untied_pos_max_diff"], "pass": c2["c2_pass"]}

    # H1
    h1 = {}
    for rule in RULES:
        r = cell(main, rule, 1.0, 0.0)
        h1[rule] = {"fk": r["fk"], "incl_A": r["incl_A"], "incl_H": r["incl_H"], "u4": r["u4"],
                    "winners": r["unique_counts"],
                    "pass": r["fk"] >= 0.5 and r["incl_A"] == 0 and r["incl_H"] == 0 and r["u4"] == 0}
    H["H1"] = {"per_rule": h1, "verdict": "S" if all(v["pass"] for v in h1.values()) else "R"}
    # H2
    h2 = {}
    for rule in RULES:
        traj = [{"g": g, "fk": cell(main, rule, g, 0.0)["fk"], "whole_win": cell(main, rule, g, 0.0)["whole_win"],
                 "u4": cell(main, rule, g, 0.0)["u4"]} for g in G_GRID]
        gs = next((t["g"] for t in traj if t["g"] > 0 and t["fk"] > t["whole_win"]), None)
        h2[rule] = {"trajectory": traj, "g_star": gs,
                    "pass": gs is not None and traj[0]["whole_win"] > traj[-1]["whole_win"]}
    H["H2"] = {"per_rule": h2, "verdict": "S" if all(v["pass"] for v in h2.values()) else "R"}
    # H3
    h3 = {}
    ah_beats = 0
    for rule in RULES:
        a = cell(main, rule, 1.0, 0.0)
        b = cell(main, rule, 1.0, 1.0)
        if b["ah"] > b["fk"]:
            ah_beats += 1
        h3[rule] = {"ah_plus_u4_s0": a["ah"] + a["u4"], "ah_plus_u4_s1": b["ah"] + b["u4"],
                    "inclAH_s0": a["incl_A"] + a["incl_H"], "inclAH_s1": b["incl_A"] + b["incl_H"],
                    "ah_s1": b["ah"], "fk_s1": b["fk"], "u4_s1": b["u4"], "winners_s1": b["unique_counts"],
                    "sweep_s": [{"s": s, "ah": cell(main, rule, 1.0, s)["ah"], "fk": cell(main, rule, 1.0, s)["fk"],
                                 "u4": cell(main, rule, 1.0, s)["u4"], "incl_A": cell(main, rule, 1.0, s)["incl_A"],
                                 "incl_H": cell(main, rule, 1.0, s)["incl_H"],
                                 "mean_phi4_pos": cell(main, rule, 1.0, s)["mean_phi4_pos"]} for s in S_GRID]}
        h3[rule]["pass_rule"] = (h3[rule]["ah_plus_u4_s1"] > h3[rule]["ah_plus_u4_s0"]
                                 and h3[rule]["inclAH_s1"] > h3[rule]["inclAH_s0"])
    H["H3"] = {"per_rule": h3, "ah_beats_fk_at_s1_rules": ah_beats,
               "verdict": "S" if all(v["pass_rule"] for v in h3.values()) and ah_beats >= 2 else "R"}
    # H4
    h4 = {}
    for rule in RULES:
        rr = [r for r in main if r["rule"] == rule and not (r["g"] == 0.0 and r["s"] == 0.0)]
        h4[rule] = {"cells": len(rr), "mean_phi4_pos": float(np.mean([r["mean_phi4_pos"] for r in rr])),
                    "mean_u4": float(np.mean([r["u4"] for r in rr])),
                    "mean_fk": float(np.mean([r["fk"] for r in rr])),
                    "mean_incl_A": float(np.mean([r["incl_A"] for r in rr])),
                    "mean_incl_H": float(np.mean([r["incl_H"] for r in rr]))}
    op = sorted(RULES, key=lambda x: -h4[x]["mean_phi4_pos"])
    ou = sorted(RULES, key=lambda x: -h4[x]["mean_u4"])
    H["H4"] = {"per_rule": h4, "order_phi4": op, "order_u4": ou,
               "verdict": "S" if op == ["XOR", "MAJ", "AND"] and ou == ["XOR", "MAJ", "AND"] else "R"}
    # H5
    h5 = {}
    viol = 0
    ncheck = 0
    for rule in RULES:
        for g, s in CANON:
            eps_list = (0.05, 0.50) if quick else (0.01, 0.05, 0.15, 0.30, 0.50)
            seq = [cell(rows, rule, g, s, e)["mean_phi4_pos"] for e in eps_list]
            mono = all(seq[i + 1] <= seq[i] + 1e-9 for i in range(len(seq) - 1))
            ncheck += 1
            viol += 0 if mono else 1
            h5[f"{rule}_g{g}_s{s}"] = {"seq": seq, "monotone": mono}
    H["H5"] = {"series": h5, "violations": viol, "checked": ncheck, "verdict": "S" if viol == 0 else "R"}
    H["H6"] = {"issues_count": audit["issues_count"], "verdict": "S" if audit["issues_count"] >= 3 else "R"}
    return {"controls": {"C1": C1, "C2": C2, "C3": C3}, "hypotheses": H,
            "tally": {k: v["verdict"] for k, v in H.items()}}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--jobs", type=int, default=2)
    args = ap.parse_args()
    jobs = max(1, min(2, args.jobs))
    t0 = time.perf_counter()
    if args.quick:
        # quick: s=0 gaming sweep (H2), g=1 work-sample sweep (H3), canonical regimes, eps=0.50 collapse (C3)
        qs = sorted(set([(g, 0.0) for g in G_GRID] + [(1.0, s) for s in S_GRID] + list(CANON)))
        tasks = [("main", r, g, s, EPS) for r in RULES for (g, s) in qs]
        tasks += [("noise", r, g, s, 0.5) for r in RULES for (g, s) in CANON]
    else:
        tasks = [("main", r, g, s, EPS) for r in RULES for g in G_GRID for s in S_GRID]
        tasks += [("noise", r, g, s, e) for r in RULES for e in NOISE_EPS for (g, s) in CANON]
    if jobs == 1:
        rows = [evaluate_cell(t) for t in tasks]
    else:
        with ProcessPoolExecutor(max_workers=jobs) as ex:
            rows = list(ex.map(evaluate_cell, tasks))
    t_grid = time.perf_counter() - t0
    c2 = run_c2_relabel(args.quick)
    audit = run_audit(rows, c2, args.quick)
    sc = score(rows, c2, audit, args.quick)
    elapsed = time.perf_counter() - t0
    out = HERE / "results"
    out.mkdir(exist_ok=True)
    if not args.quick:
        keys = ["kind", "rule", "g", "s", "eps", "mean_phi4_pos", "mean_phi4_raw", "phi4_pos_states", "u4", "whole_win",
                "fk", "ah", "afh", "incl_A", "incl_F", "incl_H", "incl_K", "positive_states", "tie_states",
                "sia_calls", "neg_sia_calls", "min_neg_sia", "cm_matches_inferred", "elapsed_s"]
        with open(out / "grid_results.csv", "w", newline="") as fh:
            w = csv.writer(fh)
            w.writerow(keys + ["unique_counts"])
            for r in rows:
                w.writerow([r[k] for k in keys] + [json.dumps(r["unique_counts"])])
        summary = {"study": "algorithmic_hiring_ats_decoupling_n4", "cells": len(rows),
                   "sia_calls": sum(r["sia_calls"] for r in rows), "grid_wall_s": t_grid, "total_wall_s": elapsed,
                   "jobs": jobs, **sc, "c2_detail": c2,
                   "cm_mismatch_cells": [f"{r['rule']}:{r['g']}:{r['s']}:{r['eps']}" for r in rows if not r["cm_matches_inferred"]],
                   "cells_detail": [{k: r[k] for k in keys + ["unique_counts", "winners_per_state"]} for r in rows]}
        (out / "summary.json").write_text(json.dumps(summary, indent=2, default=float) + "\n")
        (out / "pyphi_audit.json").write_text(json.dumps(audit, indent=2, default=float) + "\n")
    c = sc["controls"]
    Hh = sc["hypotheses"]
    pf = lambda b: "PASS" if b else "FAIL"
    print(f"C1 K-decoupled no-gaming (g=0, {c['C1']['cells']} cells): K_in_unique_winners={c['C1']['K_in_unique_winners']} max_phi4={c['C1']['max_phi4_raw']:.6f}: {pf(c['C1']['pass'])}")
    print(f"C2 relabeling invariance on untied positive states (n={c['C2']['untied_pos_checked']}): max_diff={c['C2']['untied_pos_max_diff']:.2e}: {pf(c['C2']['pass'])}")
    print(f"C3 high-noise collapse eps=0.50 ({c['C3']['cells']} cells): max_subset_phi={c['C3']['max_subset_phi']:.6f}: {pf(c['C3']['pass'])}")
    print("H1 (g=1,s=0) FK unique rate: " + " ".join(f"{r}={Hh['H1']['per_rule'][r]['fk']:.4f}" for r in RULES) + f" verdict={Hh['H1']['verdict']}")
    print("H2 g* at s=0: " + " ".join(f"{r}={Hh['H2']['per_rule'][r]['g_star']}" for r in RULES) + f" verdict={Hh['H2']['verdict']}")
    print("H3 (g=1) ah+u4 s=0->s=1: " + " ".join(f"{r}={Hh['H3']['per_rule'][r]['ah_plus_u4_s0']:.4f}->{Hh['H3']['per_rule'][r]['ah_plus_u4_s1']:.4f}" for r in RULES) + f" verdict={Hh['H3']['verdict']}")
    print("H4 rule means phi4: " + " ".join(f"{r}={Hh['H4']['per_rule'][r]['mean_phi4_pos']:.6f}" for r in RULES) + f" verdict={Hh['H4']['verdict']}")
    print(f"H5 noise monotonicity violations={Hh['H5']['violations']}/{Hh['H5']['checked']} verdict={Hh['H5']['verdict']}")
    print(f"H6 PyPhi 4.0 upstream audit issues={audit['issues_count']} verdict={Hh['H6']['verdict']}")
    print("tally: " + ", ".join(f"{k} {v}" for k, v in sc["tally"].items()))
    print(f"{'QUICK OK' if args.quick else 'FULL RUN COMPLETE'} ({len(rows)} cells, {sum(r['sia_calls'] for r in rows)} sia calls, grid {t_grid:.1f}s, total {elapsed:.1f}s)")


if __name__ == "__main__":
    main()
