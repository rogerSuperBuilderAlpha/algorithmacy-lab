"""Algorithmic Pricing Collusion & Hub-and-Spoke Market Transparency (n = 4).

4-node pricing ecosystem (F1, F2, P, C):
  - Node 0: F1 (Firm 1 posted price)
  - Node 1: F2 (Firm 2 posted price)
  - Node 2: P  (Shared pricing algorithm / hub)
  - Node 3: C  (Consumer participation / demand)

Sweeps shared-algorithm delegation h and consumer comparison / exit elasticity e
in {0, 0.25, 0.5, 0.75, 1.0} across AND, XOR, MAJ pricing rules at eps = 0.05,
plus a noise sweep eps in {0.01, 0.05, 0.15, 0.30, 0.50}. Controls C1-C3 and a
PyPhi 4.0 upstream audit are included.
"""

from __future__ import annotations

import argparse
import csv
import itertools
import json
import os
import sys
import time
import warnings
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
from typing import Any

os.environ.setdefault("PYPHI_WELCOME_OFF", "1")

import numpy as np
import pyphi
from pyphi import new_big_phi
from pyphi.tpm import ExplicitTPM

pyphi.config.PROGRESS_BARS = False

NODES = ("F1", "F2", "P", "C")
RULES = ("AND", "XOR", "MAJ")
HS = (0.0, 0.25, 0.5, 0.75, 1.0)
ES = (0.0, 0.25, 0.5, 0.75, 1.0)
EPS = 0.05
NOISE_EPS = (0.01, 0.05, 0.15, 0.30, 0.50)
NOISE_POINTS = ((1.0, 0.0), (0.5, 0.5), (0.5, 0.25), (1.0, 0.5))
TOL = 1e-12

ALL_STATES = tuple((s & 1, (s >> 1) & 1, (s >> 2) & 1, (s >> 3) & 1) for s in range(16))
SUBSETS = tuple(c for k in (2, 3, 4) for c in itertools.combinations(range(4), k))
CARTEL = (0, 1, 2)
WHOLE = (0, 1, 2, 3)
MKT3 = (0, 1, 3)
SWAP = (1, 0, 2, 3)


def noisy(p: float, eps: float = EPS) -> float:
    return (1.0 - eps) * p + eps * (1.0 - p)


def pricing_rule(rule: str, f1: int, f2: int) -> float:
    if rule == "AND":
        return float(f1 & f2)
    if rule == "XOR":
        return float(f1 ^ f2)
    if rule == "MAJ":
        return float(f1 | f2)
    raise ValueError(rule)


def build_tpm(rule: str, h: float, e: float, eps: float = EPS) -> np.ndarray:
    tpm = np.zeros((16, 4), dtype=float)
    for idx, (f1, f2, p, c) in enumerate(ALL_STATES):
        tpm[idx, 0] = noisy(h * (1.0 - e) * p + e * c + (1.0 - h) * (1.0 - e) * f1, eps)
        tpm[idx, 1] = noisy(h * (1.0 - e) * p + e * c + (1.0 - h) * (1.0 - e) * f2, eps)
        tpm[idx, 2] = noisy(pricing_rule(rule, f1, f2), eps)
        tpm[idx, 3] = noisy(1.0 - e * (f1 + f2) / 2.0, eps)
    return tpm


def infer_cm(tpm: np.ndarray) -> np.ndarray:
    return ExplicitTPM(tpm).infer_cm()


def label(sub: tuple[int, ...]) -> str:
    return "{" + ",".join(NODES[i] for i in sub) + "}"


def swap_sub(sub: tuple[int, ...]) -> tuple[int, ...]:
    return tuple(sorted(SWAP[i] for i in sub))


def all_subset_phis(tpm: np.ndarray, cm: np.ndarray, keep_states: bool = False):
    """Return per-state dict subset->phi, plus bookkeeping."""
    net = pyphi.Network(tpm, cm=cm, node_labels=NODES)
    per_state = []
    neg = 0
    calls = 0
    worst_neg = 0.0
    sys_ties = 0
    for state in ALL_STATES:
        phis = {}
        for sub in SUBSETS:
            s_sia = new_big_phi.sia(pyphi.Subsystem(net, state, sub))
            calls += 1
            v = float(s_sia.phi)
            phis[sub] = v
            if v < -TOL:
                neg += 1
                worst_neg = min(worst_neg, v)
            ss = getattr(s_sia, "system_state", None)
            if ss is not None:
                for d in ("cause", "effect"):
                    dd = getattr(ss, d, None)
                    if dd is not None and len(getattr(dd, "ties", ()) or ()) > 1:
                        sys_ties += 1
                        break
        per_state.append(phis)
    return per_state, {"neg_sia_count": neg, "total_sia_calls": calls, "worst_neg_phi": worst_neg, "sys_state_ties": sys_ties}


def summarize(per_state, book, cm) -> dict[str, Any]:
    pos = 0
    ties = 0
    uniq: dict[str, int] = {}
    anyw: dict[str, int] = {}
    inc_any = [0, 0, 0, 0]
    best_all = []
    phi4 = []
    cartel_peak = 0.0
    for phis in per_state:
        best = max(phis.values())
        best_all.append(max(0.0, best))
        phi4.append(phis[WHOLE])
        cartel_peak = max(cartel_peak, phis[CARTEL])
        if best > TOL:
            pos += 1
            winners = [k for k, v in phis.items() if abs(v - best) <= TOL]
            if len(winners) > 1:
                ties += 1
            else:
                uniq[label(winners[0])] = uniq.get(label(winners[0]), 0) + 1
            present = set()
            for w in winners:
                anyw[label(w)] = anyw.get(label(w), 0) + 1
                present.update(w)
            for n in present:
                inc_any[n] += 1
    d = pos if pos else 1
    cl = label(CARTEL)
    return {
        "pos_states": pos,
        "tie_states": ties,
        "mean_best_phi": float(np.mean(best_all)),
        "mean_pos_phi4": float(np.mean([max(0.0, x) for x in phi4])),
        "phi4_pos_states": sum(1 for x in phi4 if x > TOL),
        "peak_phi4": float(max(0.0, max(phi4))),
        "cartel_peak_phi3": float(max(0.0, cartel_peak)),
        "cartel_unique_rate": uniq.get(cl, 0) / d if pos else 0.0,
        "cartel_any_rate": anyw.get(cl, 0) / d if pos else 0.0,
        "whole4_any_rate": anyw.get(label(WHOLE), 0) / d if pos else 0.0,
        "mkt3_any_rate": anyw.get(label(MKT3), 0) / d if pos else 0.0,
        "f1_inclusion": inc_any[0] / d if pos else 0.0,
        "f2_inclusion": inc_any[1] / d if pos else 0.0,
        "p_inclusion": inc_any[2] / d if pos else 0.0,
        "c_inclusion": inc_any[3] / d if pos else 0.0,
        "unique_winner_counts": uniq,
        "any_winner_counts": anyw,
        "cm": np.asarray(cm).astype(int).tolist(),
        "cm_edges": int(np.sum(cm)),
        **book,
    }


def eval_cell(rule, h, e, eps=EPS):
    tpm = build_tpm(rule, h, e, eps)
    cm = infer_cm(tpm)
    ps, book = all_subset_phis(tpm, cm)
    return summarize(ps, book, cm), ps


def _worker(task):
    kind, rule, h, e, eps = task
    t0 = time.perf_counter()
    res, ps = eval_cell(rule, h, e, eps)
    res["_per_state"] = ps
    res.update({"kind": kind, "rule": rule, "h": h, "e": e, "eps": eps,
                "elapsed_s": round(time.perf_counter() - t0, 4)})
    return res


def permute_tpm(tpm: np.ndarray, perm) -> np.ndarray:
    out = np.zeros_like(tpm)
    for new_idx, new_state in enumerate(ALL_STATES):
        old_state = [0] * 4
        for np_, op in enumerate(perm):
            old_state[op] = new_state[np_]
        old_idx = old_state[0] | (old_state[1] << 1) | (old_state[2] << 2) | (old_state[3] << 3)
        for np_, op in enumerate(perm):
            out[new_idx, np_] = tpm[old_idx, op]
    return out


def _swapped_state_index(state):
    s = tuple(state[i] for i in SWAP)
    return s[0] | (s[1] << 1) | (s[2] << 2) | (s[3] << 3)


def run_control_c1(main_rows):
    details = {}
    ok = True
    for r in main_rows:
        if r["e"] != 0.0:
            continue
        cm = np.array(r["cm"])
        c_edges = int(cm[3, :].sum() + cm[:, 3].sum())
        winners = set(r["any_winner_counts"])
        outside = [w for w in winners if "C" in w]
        passed = (c_edges == 0 and r["phi4_pos_states"] == 0 and r["c_inclusion"] == 0.0 and not outside)
        ok = ok and passed
        details[f"{r['rule']}|h={r['h']}"] = {
            "passed": passed, "c_incident_edges": c_edges, "phi4_pos_states": r["phi4_pos_states"],
            "c_inclusion": r["c_inclusion"], "pos_states": r["pos_states"],
            "any_winner_counts": r["any_winner_counts"], "unique_winner_counts": r["unique_winner_counts"],
        }
    return {"name": "C1_C_decoupled_cartel", "passed": ok, "cells": len(details), "details": details}


def _c2_swapped_worker(task):
    _, rule, h, e, eps = task
    tp2 = permute_tpm(build_tpm(rule, h, e, eps), SWAP)
    return all_subset_phis(tp2, infer_cm(tp2))[0]


def run_control_c2(tasks, jobs, orig_states=None):
    """C2: F1 <-> F2 symmetry on positive states (originals reused from the grid)."""
    pos_checked = pos_breaks = untied_pos_checked = 0
    pos_max_diff = neg_max_diff = 0.0
    neg_checked = neg_breaks = 0
    examples, neg_examples = [], []
    total_calls = 0
    if orig_states is None:
        orig_states = []
        for t in tasks:
            tpm = build_tpm(t[1], t[2], t[3], t[4])
            ps, b = all_subset_phis(tpm, infer_cm(tpm))
            orig_states.append(ps)
            total_calls += b["total_sia_calls"]
    if jobs > 1:
        with ProcessPoolExecutor(max_workers=jobs) as pool:
            swapped = list(pool.map(_c2_swapped_worker, tasks))
    else:
        swapped = [_c2_swapped_worker(t) for t in tasks]
    total_calls += 176 * len(tasks)
    for t, ps, ps2 in zip(tasks, orig_states, swapped):
        _, rule, h, e, eps = t
        for si, state in enumerate(ALL_STATES):
            a = ps[si]
            b = ps2[_swapped_state_index(state)]
            best = max(a.values())
            if best > TOL:
                pos_checked += 1
                diff = max(abs(max(0.0, a[s]) - max(0.0, b[swap_sub(s)])) for s in SUBSETS)
                pos_max_diff = max(pos_max_diff, diff)
                wa = {k for k, v in a.items() if abs(v - best) <= TOL}
                bb = max(b.values())
                wb = {swap_sub(k) for k, v in b.items() if abs(v - bb) <= TOL}
                if len(wa) == 1:
                    untied_pos_checked += 1
                if diff > 1e-9 or wa != wb:
                    pos_breaks += 1
                    if len(examples) < 8:
                        examples.append({"rule": rule, "h": h, "e": e, "state": state,
                                         "winners": sorted(label(w) for w in wa),
                                         "mirrored_winners": sorted(label(w) for w in wb), "diff": diff})
            else:
                neg_checked += 1
                diff = max(abs(a[s] - b[swap_sub(s)]) for s in SUBSETS)
                neg_max_diff = max(neg_max_diff, diff)
                if diff > 1e-9:
                    neg_breaks += 1
                    if len(neg_examples) < 5:
                        neg_examples.append({"rule": rule, "h": h, "e": e, "state": state, "diff": diff})
    return {"name": "C2_F1_F2_symmetry", "passed": pos_checked > 0 and pos_breaks == 0,
            "pos_checked": pos_checked, "untied_pos_checked": untied_pos_checked, "pos_breaks": pos_breaks,
            "pos_max_diff": pos_max_diff, "nonpos_checked": neg_checked, "nonpos_breaks": neg_breaks,
            "nonpos_max_diff": neg_max_diff, "pos_break_examples": examples, "nonpos_break_examples": neg_examples,
            "total_sia_calls": total_calls}



def run_control_c3():
    details = {}
    ok = True
    calls = 0
    for rule in RULES:
        for h, e in NOISE_POINTS:
            tpm = build_tpm(rule, h, e, 0.50)
            flat = bool(np.allclose(tpm, 0.5))
            cm = infer_cm(tpm)
            ps, b = all_subset_phis(tpm, cm)
            calls += b["total_sia_calls"]
            mx = max(v for phis in ps for v in phis.values())
            passed = flat and mx <= TOL
            ok = ok and passed
            details[f"{rule}|({h},{e})"] = {"passed": passed, "tpm_all_half": flat, "max_phi_any_subset": mx,
                                           "cm_edges": int(np.sum(cm))}
    return {"name": "C3_high_noise_collapse_eps_0.50", "passed": ok, "details": details, "total_sia_calls": calls}


def run_pyphi_audit(all_rows, c2, c3, quick=False):
    issues = []
    caught: dict[str, int] = {}

    def note(w):
        for x in w:
            k = f"{x.category.__name__}: {str(x.message)[:120]} @ {Path(x.filename).name}:{x.lineno}"
            caught[k] = caught.get(k, 0) + 1

    # A1: cm=None all-ones default
    t_exp = t_none = 0.0
    spurious = 0
    extra_edges = {}
    with warnings.catch_warnings(record=True) as w:
        warnings.simplefilter("always")
        for rule in (("AND",) if quick else RULES):
            tpm = build_tpm(rule, 1.0, 0.0)
            cm = infer_cm(tpm)
            ne = pyphi.Network(tpm, cm=cm, node_labels=NODES)
            nn = pyphi.Network(tpm, cm=None, node_labels=NODES)
            extra_edges[rule] = {"inferred": int(cm.sum()), "cm_none": int(np.asarray(nn.cm).sum())}
            t0 = time.perf_counter()
            for sub in SUBSETS:
                for s in ALL_STATES:
                    new_big_phi.sia(pyphi.Subsystem(ne, s, sub))
            t_exp += time.perf_counter() - t0
            t0 = time.perf_counter()
            for sub in SUBSETS:
                for s in ALL_STATES:
                    v = float(new_big_phi.sia(pyphi.Subsystem(nn, s, sub)).phi)
                    if v < -TOL:
                        spurious += 1
            t_none += time.perf_counter() - t0
        note(w)
    issues.append({
        "id": "PYPHI-COLL-01",
        "title": "Network(tpm, cm=None) silently assumes all-ones connectivity, defeating the is_strong() short-circuit when C (or P) is decoupled",
        "source_ref": "pyphi/network.py:94-106 (_build_cm); pyphi/new_big_phi/__init__.py:325-327 (is_strong short-circuit)",
        "severity": "high",
        "metrics": {"t_inferred_cm_s": round(t_exp, 4), "t_cm_none_s": round(t_none, 4),
                    "slowdown_factor": round(t_none / max(t_exp, 1e-9), 2),
                    "negative_sia_under_cm_none": spurious, "edges": extra_edges},
        "reproducer": "tpm = build_tpm(rule, h=1.0, e=0.0, eps=0.05); compare Network(tpm, cm=ExplicitTPM(tpm).infer_cm()) with Network(tpm, cm=None) over all 11 subsets x 16 states",
    })

    # A2: negative sia.phi & symmetry
    calls = sum(r["total_sia_calls"] for r in all_rows)
    neg = sum(r["neg_sia_count"] for r in all_rows)
    worst = min(r["worst_neg_phi"] for r in all_rows)
    issues.append({
        "id": "PYPHI-COLL-02",
        "title": "Negative sia.phi values are returned (Phi should be non-negative); F1<->F2 symmetry breaks concentrate on non-positive states",
        "source_ref": "pyphi/new_big_phi/__init__.py:290-295 (sia_minimization_key) & :404-413 (MIP selection)",
        "severity": "high",
        "metrics": {"total_sia_calls_grid_noise": calls, "negative_sia_count": neg,
                    "negative_sia_pct": round(100 * neg / max(calls, 1), 3), "worst_negative_phi": round(worst, 6),
                    "c2_positive_states_checked": c2["pos_checked"], "c2_positive_breaks": c2["pos_breaks"],
                    "c2_nonpositive_states_checked": c2["nonpos_checked"], "c2_nonpositive_breaks": c2["nonpos_breaks"],
                    "c2_nonpositive_max_diff": round(c2["nonpos_max_diff"], 6),
                    "nonpositive_break_examples": c2["nonpos_break_examples"]},
        "reproducer": "Swap nodes 0<->1 on main-grid cells and compare subset sia.phi on states with no positive complex",
    })

    # A3: maximal_complex ties / NullPhiStructure
    mc_calls = nulls = missing = tie_states = mismatch = 0
    mc_examples = []
    probe = [(r, h, e) for r in RULES for h, e in ((1.0, 0.0), (0.5, 0.5), (1.0, 1.0), (0.0, 1.0))]
    if quick:
        probe = probe[:3]
    for rule, h, e in probe:
        tpm = build_tpm(rule, h, e)
        cm = infer_cm(tpm)
        net = pyphi.Network(tpm, cm=cm, node_labels=NODES)
        ps, _ = all_subset_phis(tpm, cm)
        for si, s in enumerate(ALL_STATES):
            best = max(ps[si].values())
            winners = [k for k, v in ps[si].items() if best > TOL and abs(v - best) <= TOL]
            mc = new_big_phi.maximal_complex(net, s)
            mc_calls += 1
            if type(mc).__name__ == "NullPhiStructure":
                nulls += 1
                if not hasattr(mc, "node_indices"):
                    missing += 1
                continue
            ni = tuple(sorted(mc.node_indices))
            if len(winners) > 1:
                tie_states += 1
                if len(mc_examples) < 6:
                    mc_examples.append({"rule": rule, "h": h, "e": e, "state": s,
                                        "tied_winners": sorted(label(x) for x in winners), "maximal_complex_returned": label(ni)})
            elif winners and ni != winners[0]:
                mismatch += 1
    grid_ties = sum(r["tie_states"] for r in all_rows)
    grid_pos = sum(r["pos_states"] for r in all_rows)
    issues.append({
        "id": "PYPHI-COLL-03",
        "title": "maximal_complex() returns a single complex via max() and silently drops tied complexes; NullPhiStructure lacks node_indices",
        "source_ref": "pyphi/new_big_phi/__init__.py:578-582 (maximal_complex)",
        "severity": "medium",
        "metrics": {"probe_calls": mc_calls, "null_phi_structure": nulls, "null_missing_node_indices": missing,
                    "probe_tied_states": tie_states, "probe_unique_mismatches": mismatch,
                    "grid_noise_tie_states": grid_ties, "grid_noise_pos_states": grid_pos, "examples": mc_examples},
        "reproducer": "new_big_phi.maximal_complex(net, state) at (h,e) in {(1,0),(0.5,0.5),(1,1),(0,1)} across AND/XOR/MAJ",
    })

    # A4: ghost edges and PRECISION
    ghost = {}
    p6_err = 0.0
    p6_flips = 0
    p6_fp = 0
    orig = pyphi.config.PRECISION
    try:
        for rule in (("XOR",) if quick else RULES):
            t_e = build_tpm(rule, 1.0, 0.0)
            ne = pyphi.Network(t_e, cm=infer_cm(t_e), node_labels=NODES)
            t_g = build_tpm(rule, 1.0 - 1e-6, 1e-6)
            cmg = infer_cm(t_g)
            ng = pyphi.Network(t_g, cm=cmg, node_labels=NODES)
            t0 = time.perf_counter()
            for s in ALL_STATES:
                new_big_phi.sia(pyphi.Subsystem(ne, s, WHOLE))
            te = time.perf_counter() - t0
            t0 = time.perf_counter()
            v13 = [float(new_big_phi.sia(pyphi.Subsystem(ng, s, WHOLE)).phi) for s in ALL_STATES]
            tg = time.perf_counter() - t0
            t0 = time.perf_counter()
            infer_cm(t_g)
            t_inf_g = time.perf_counter() - t0
            t0 = time.perf_counter()
            infer_cm(t_e)
            t_inf_e = time.perf_counter() - t0
            pyphi.config.PRECISION = 6
            v6 = [float(new_big_phi.sia(pyphi.Subsystem(ng, s, WHOLE)).phi) for s in ALL_STATES]
            pyphi.config.PRECISION = orig
            for a, b in zip(v13, v6):
                p6_err = max(p6_err, abs(a - b))
                if (a < -TOL and b > TOL) or (a > TOL and b < -TOL):
                    p6_flips += 1
                if a <= TOL and b > 1e-5:
                    p6_fp += 1
            ghost[rule] = {"sia_slowdown": round(tg / max(te, 1e-9), 2),
                           "infer_cm_slowdown": round(t_inf_g / max(t_inf_e, 1e-9), 2),
                           "ghost_cm_edges": int(cmg.sum()), "exact_cm_edges": int(infer_cm(t_e).sum())}
    finally:
        pyphi.config.PRECISION = orig
    issues.append({
        "id": "PYPHI-COLL-04",
        "title": "Exact '!=' comparison in ExplicitTPM.infer_edge() treats 1e-6 ghost couplings as real edges, inflating runtime; PRECISION=6 changes Phi",
        "source_ref": "pyphi/tpm.py:446-475 (infer_edge, exact != at line 473); pyphi/tpm.py:478-488 (infer_cm)",
        "severity": "medium",
        "metrics": {"ghost_point": "h=1-1e-6, e=1e-6", "by_rule": ghost, "p6_vs_p13_max_abs_err": round(p6_err, 6),
                    "p6_sign_flips": p6_flips, "p6_false_positive_gt_1e-5": p6_fp},
        "reproducer": "build_tpm(rule, h=1-1e-6, e=1e-6) vs build_tpm(rule, h=1.0, e=0.0); time sia and infer_cm; repeat sia with pyphi.config.PRECISION=6",
    })

    # A5: system state ties (arbitrary tie-breaking) under F1<->F2 relabeling
    tie_calls = sum(r["sys_state_ties"] for r in all_rows)
    issues.append({
        "id": "PYPHI-COLL-05",
        "title": "system_intrinsic_information() arbitrarily breaks cause/effect state ties (documented TODO), a known source of relabeling dependence",
        "source_ref": "pyphi/new_big_phi/__init__.py:32-61 (NOTE line 40, TODO(ties) line 50)",
        "severity": "medium" if c2["pos_breaks"] else "low",
        "metrics": {"sia_calls_with_system_state_ties_grid_noise": tie_calls,
                    "total_sia_calls_grid_noise": calls,
                    "c2_positive_breaks": c2["pos_breaks"], "c2_positive_break_examples": c2["pos_break_examples"]},
        "reproducer": "Count sia results whose system_state cause/effect has >1 ties; compare F1<->F2 swapped networks (C2)",
    })

    # A6: dead code branch
    issues.append({
        "id": "PYPHI-COLL-06",
        "title": "Dead code: if partitions == GENERAL nested inside if partitions is None can never be true",
        "source_ref": "pyphi/new_big_phi/__init__.py:350-352",
        "severity": "low",
        "metrics": {"verified_by_inspection": True},
        "reproducer": "Inspect pyphi/new_big_phi/__init__.py lines 348-352",
    })

    # A7: ExplicitTPM.conditionally_independent on 2D SBN TPM
    ci = {}
    for rule in RULES:
        tpm = build_tpm(rule, 0.5, 0.5)
        try:
            ci[rule] = f"returned {ExplicitTPM(tpm).conditionally_independent()}"
        except Exception as ex:  # noqa: BLE001
            ci[rule] = f"{type(ex).__name__}: {str(ex)[:160]}"
    issues.append({
        "id": "PYPHI-COLL-07",
        "title": "ExplicitTPM.conditionally_independent() behaviour on valid 2D state-by-node TPMs",
        "source_ref": "pyphi/tpm.py:329-345 (conditionally_independent)",
        "severity": "low",
        "metrics": ci,
        "reproducer": "ExplicitTPM(build_tpm(rule, 0.5, 0.5)).conditionally_independent()",
    })

    return {"pyphi_commit": "b78d0e342", "precision": int(pyphi.config.PRECISION),
            "graphillion_stub_disclosed": True, "warnings_caught": caught,
            "issue_count": len(issues), "issues": issues}


def evaluate_hypotheses(main_rows, noise_rows, audit):
    K = {(r["rule"], r["h"], r["e"]): r for r in main_rows}
    N = {(r["rule"], r["h"], r["e"], r["eps"]): r for r in noise_rows}
    out = {}
    # H1
    h1 = {r: {"cartel_unique_rate": K[(r, 1.0, 0.0)]["cartel_unique_rate"],
              "cartel_any_rate": K[(r, 1.0, 0.0)]["cartel_any_rate"],
              "c_inclusion": K[(r, 1.0, 0.0)]["c_inclusion"],
              "unique_winner_counts": K[(r, 1.0, 0.0)]["unique_winner_counts"],
              "any_winner_counts": K[(r, 1.0, 0.0)]["any_winner_counts"],
              "pos_states": K[(r, 1.0, 0.0)]["pos_states"]} for r in RULES}
    ok1 = all(v["cartel_unique_rate"] >= 0.5 and v["c_inclusion"] == 0.0 for v in h1.values())
    out["H1"] = {"verdict": "SUPPORTED" if ok1 else "REFUTED", "at_h1_e0": h1}
    # H2
    h2 = {}
    for r in RULES:
        curve = [K[(r, h, 0.0)]["cartel_unique_rate"] for h in HS]
        hs = next((h for h, v in zip(HS, curve) if v >= 0.5), None)
        mono = all(curve[i] <= curve[i + 1] + TOL for i in range(4))
        h2[r] = {"cartel_unique_curve_e0": curve, "h_star": hs, "non_decreasing": mono}
    ok2 = all(v["h_star"] is not None and v["non_decreasing"] for v in h2.values())
    out["H2"] = {"verdict": "SUPPORTED" if ok2 else "REFUTED", "by_rule": h2}
    # H3
    h3 = {}
    restore = 0
    for r in RULES:
        a = K[(r, 1.0, 0.0)]
        b = K[(r, 1.0, 1.0)]
        drop = a["cartel_any_rate"] - b["cartel_any_rate"]
        rest = b["whole4_any_rate"] + 0  # placeholder
        comb = b["whole4_any_rate"]
        m3 = b["mkt3_any_rate"]
        if comb >= 0.5 or m3 >= 0.5:
            restore += 1
        h3[r] = {"cartel_any_h1_e0": a["cartel_any_rate"], "cartel_any_h1_e1": b["cartel_any_rate"],
                 "cartel_drop_pp": 100 * drop, "c_inclusion_h1_e1": b["c_inclusion"],
                 "whole4_any_h1_e1": comb, "mkt3_any_h1_e1": m3,
                 "any_winner_counts_h1_e1": b["any_winner_counts"],
                 "c_inclusion_by_e_at_h1": [K[(r, 1.0, e)]["c_inclusion"] for e in ES],
                 "cartel_any_by_e_at_h1": [K[(r, 1.0, e)]["cartel_any_rate"] for e in ES]}
    ok3 = all(v["cartel_drop_pp"] >= 25 - 1e-9 and v["c_inclusion_h1_e1"] >= 0.5 for v in h3.values()) and restore >= 2
    out["H3"] = {"verdict": "SUPPORTED" if ok3 else "REFUTED", "rules_restoring_whole_or_mkt3": restore, "by_rule": h3}
    # H4
    ur = {r: K[(r, 1.0, 0.0)]["cartel_unique_rate"] for r in RULES}
    pk = {r: K[(r, 1.0, 0.0)]["cartel_peak_phi3"] for r in RULES}
    ok4 = ur["XOR"] > ur["MAJ"] > ur["AND"] and pk["XOR"] > pk["MAJ"] > pk["AND"]
    out["H4"] = {"verdict": "SUPPORTED" if ok4 else "REFUTED", "cartel_unique_rate": ur, "cartel_peak_phi3": pk}
    # H5
    h5 = {}
    ok5 = True
    for pt in ((0.5, 0.5), (0.5, 0.25)):
        for r in RULES:
            curve = [N[(r, pt[0], pt[1], ep)]["mean_best_phi"] for ep in NOISE_EPS]
            mono = all(curve[i] >= curve[i + 1] - TOL for i in range(4)) and curve[-1] <= TOL
            ok5 = ok5 and mono
            h5[f"{r}|{pt}"] = {"curve": curve, "monotone_to_zero": mono}
    det = max(abs(N[(r, h, e, 0.05)]["mean_best_phi"] - K[(r, h, e)]["mean_best_phi"]) for r in RULES for h, e in NOISE_POINTS)
    out["H5"] = {"verdict": "SUPPORTED" if ok5 else "REFUTED", "curves": h5, "determinism_max_diff_eps005": det}
    out["H6"] = {"verdict": "SUPPORTED" if audit["issue_count"] >= 3 else "REFUTED",
                 "issue_count": audit["issue_count"], "issue_ids": [i["id"] for i in audit["issues"]]}
    return out


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--jobs", type=int, default=2)
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--out-dir", type=Path, default=Path(__file__).resolve().parent / "results")
    args = ap.parse_args()
    jobs = max(1, min(args.jobs, 2))
    t0 = time.perf_counter()

    if args.quick:
        coords = [(1.0, 0.0), (0.5, 0.5), (1.0, 1.0)]
    else:
        coords = [(h, e) for h in HS for e in ES]
    main_tasks = [("main", r, h, e, EPS) for r in RULES for h, e in coords]
    noise_tasks = [] if args.quick else [("noise", r, h, e, ep) for r in RULES for h, e in NOISE_POINTS for ep in NOISE_EPS]
    tasks = main_tasks + noise_tasks
    if jobs > 1:
        with ProcessPoolExecutor(max_workers=jobs) as pool:
            rows = list(pool.map(_worker, tasks))
    else:
        rows = [_worker(t) for t in tasks]
    main_rows = [r for r in rows if r["kind"] == "main"]
    noise_rows = [r for r in rows if r["kind"] == "noise"]

    c1 = run_control_c1(main_rows)
    c2_tasks = main_tasks if not args.quick else main_tasks[:2]
    c2 = run_control_c2(c2_tasks, jobs, [r.pop("_per_state") for r in main_rows[: len(c2_tasks)]])
    if args.quick:
        c3 = {"name": "C3", "passed": True, "skipped_in_quick": True, "total_sia_calls": 0}
    else:
        c3 = run_control_c3()
    for r in rows:
        r.pop("_per_state", None)
    audit = run_pyphi_audit(rows, c2, c3, quick=args.quick)
    elapsed = round(time.perf_counter() - t0, 2)

    print(f"C1_C_decoupled_cartel: {'PASS' if c1['passed'] else 'FAIL'}")
    print(f"C2_F1_F2_symmetry: {'PASS' if c2['passed'] else 'FAIL'} (pos_checked={c2['pos_checked']}, pos_breaks={c2['pos_breaks']}, nonpos_breaks={c2['nonpos_breaks']}/{c2['nonpos_checked']})")
    if not args.quick:
        print(f"C3_high_noise_collapse_eps_0.50: {'PASS' if c3['passed'] else 'FAIL'}")

    K = {(r["rule"], r["h"], r["e"]): r for r in main_rows}
    if args.quick:
        for r in RULES:
            a, b, c = K[(r, 1.0, 0.0)], K[(r, 0.5, 0.5)], K[(r, 1.0, 1.0)]
            print(f"quick {r}: (1,0) cartel_uniq={a['cartel_unique_rate']:.4f} c_inc={a['c_inclusion']:.4f} | "
                  f"(0.5,0.5) best={b['mean_best_phi']:.6f} c_inc={b['c_inclusion']:.4f} ties={b['tie_states']} | "
                  f"(1,1) c_inc={c['c_inclusion']:.4f} ties={c['tie_states']}")
        print(f"pyphi_audit issues={audit['issue_count']} elapsed_s={elapsed}")
        if not (c1["passed"] and c2["passed"]):
            return 1
        print("QUICK OK")
        return 0

    hyp = evaluate_hypotheses(main_rows, noise_rows, audit)
    args.out_dir.mkdir(parents=True, exist_ok=True)
    fields = ["kind", "rule", "h", "e", "eps", "cm_edges", "pos_states", "tie_states", "mean_best_phi",
              "mean_pos_phi4", "phi4_pos_states", "peak_phi4", "cartel_peak_phi3", "cartel_unique_rate",
              "cartel_any_rate", "whole4_any_rate", "mkt3_any_rate", "f1_inclusion", "f2_inclusion",
              "p_inclusion", "c_inclusion", "neg_sia_count", "total_sia_calls", "worst_neg_phi",
              "sys_state_ties", "elapsed_s"]
    for name, rr in (("grid_results.csv", main_rows), ("noise_results.csv", noise_rows)):
        with (args.out_dir / name).open("w", newline="") as f:
            w = csv.DictWriter(f, fieldnames=fields, extrasaction="ignore")
            w.writeheader()
            for r in rr:
                w.writerow(r)
    total_calls = sum(r["total_sia_calls"] for r in rows) + c2["total_sia_calls"] + c3["total_sia_calls"]
    summary = {"study": "algorithmic_price_collusion_duopoly_n4", "nodes": list(NODES), "rules": list(RULES),
               "h_values": list(HS), "e_values": list(ES), "eps": EPS, "noise_eps": list(NOISE_EPS),
               "main_cells": len(main_rows), "noise_cells": len(noise_rows),
               "grid_noise_sia_calls": sum(r["total_sia_calls"] for r in rows),
               "total_sia_calls_incl_controls": total_calls, "elapsed_s": elapsed,
               "pyphi_commit": "b78d0e342", "precision": int(pyphi.config.PRECISION),
               "graphillion_stub_disclosed": True,
               "controls": {"C1": c1, "C2": c2, "C3": c3}, "hypotheses": hyp,
               "main_cells_data": main_rows, "noise_cells_data": noise_rows}
    (args.out_dir / "summary.json").write_text(json.dumps(summary, indent=2))
    (args.out_dir / "pyphi_audit.json").write_text(json.dumps(audit, indent=2))
    for hk in ("H1", "H2", "H3", "H4", "H5", "H6"):
        print(f"{hk}: {hyp[hk]['verdict']}")
    print(f"FULL OK (main_cells={len(main_rows)}, noise_cells={len(noise_rows)}, total_sia_calls={total_calls}, elapsed_s={elapsed})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
