#!/usr/bin/env python3
"""Exact IIT 4.0 study: Algorithmic Pretrial Risk Assessment, Judge, Defendant & Defense Counsel (n = 4).

Nodes: (0: D, 1: C, 2: J, 3: R)
  D = Defendant, C = Defense Counsel, J = Judge, R = Pretrial Risk Score

Usage:
  python -m org_frontier.studies.algorithmic_bail_pretrial_judicial_n4.study --jobs 2
  python -m org_frontier.studies.algorithmic_bail_pretrial_judicial_n4.study --quick
"""

from __future__ import annotations

import argparse
import csv
import itertools
import json
import os
import time
import warnings
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
from typing import Any

os.environ["PYPHI_WELCOME_OFF"] = "yes"

import numpy as np
import pyphi
from pyphi.network import Network
from pyphi.new_big_phi import maximal_complex, sia
from pyphi.subsystem import Subsystem
from pyphi.tpm import ExplicitTPM

pyphi.config.PROGRESS_BARS = False
pyphi.config.PARALLEL = False
warnings.filterwarnings("ignore")

NODE_LABELS = ("D", "C", "J", "R")
ALL_STATES = tuple(itertools.product((0, 1), repeat=4))
NONTRIVIAL_SUBSETS = tuple(s for k in (2, 3, 4) for s in itertools.combinations(range(4), k))

RULES = ("AND", "XOR", "MAJ")
DELTA_GRID = (0.0, 0.25, 0.5, 0.75, 1.0)
A_GRID = (0.0, 0.25, 0.5, 0.75, 1.0)
EPS_GRID = (0.01, 0.05, 0.15, 0.30, 0.50)
NOISE_POINTS = ((1.0, 0.0), (0.5, 0.5), (1.0, 1.0))
DEFAULT_EPS = 0.05

POS_TOL = 1e-12
TIE_TOL = 1e-9
JR = (2, 3)
DC = (0, 1)
WHOLE = (0, 1, 2, 3)
PERM = (2, 3, 0, 1)  # new order (J, R, D, C): new k <- old PERM[k]

STUDY_DIR = Path(__file__).resolve().parent
RESULTS_DIR = STUDY_DIR / "results"


def subset_name(subset) -> str:
    return "".join(NODE_LABELS[i] for i in subset)


def f_rule(rule: str, d: int, c: int, j: int) -> float:
    if rule == "AND":
        return float((1 - d) & (1 - c))
    if rule == "XOR":
        return float(d ^ c)
    if rule == "MAJ":
        return float(((1 - d) + (1 - c) + j) >= 2)
    raise ValueError(rule)


def apply_noise(p: float, eps: float) -> float:
    return (1.0 - eps) * p + eps * (1.0 - p)


def build_tpm(rule, delta, a, eps=DEFAULT_EPS, decoupled_dc=False) -> np.ndarray:
    """State-by-node TPM of shape (2, 2, 2, 2, 4)."""
    tpm = np.zeros((2, 2, 2, 2, 4), dtype=np.float64)
    w_stamp = float(delta) * (1.0 - float(a))
    for d, c, j, r in ALL_STATES:
        if decoupled_dc:
            p_d = 0.5
            p_c = 0.5
            p_r = 0.5 * 0.5 + 0.5 * float(j)
        else:
            p_d = (1.0 - a) * float(c) + a * float(j)
            p_c = (1.0 - a) * float(d) + a * float(r)
            p_r = 0.5 * ((1.0 - a) * float(d) + a * float(d) * float(1 - c)) + 0.5 * float(j)
        p_j = (1.0 - w_stamp) * f_rule(rule, d, c, j) + w_stamp * float(r)
        if decoupled_dc:
            tpm[d, c, j, r, 0] = 0.5
            tpm[d, c, j, r, 1] = 0.5
        else:
            tpm[d, c, j, r, 0] = apply_noise(p_d, eps)
            tpm[d, c, j, r, 1] = apply_noise(p_c, eps)
        tpm[d, c, j, r, 2] = apply_noise(p_j, eps)
        tpm[d, c, j, r, 3] = apply_noise(p_r, eps)
    return tpm


def permute_tpm(tpm: np.ndarray, perm) -> np.ndarray:
    """Relabel nodes so new node k corresponds to old node perm[k]."""
    out = np.zeros_like(tpm)
    for new_state in ALL_STATES:
        old_state = [0] * 4
        for new_idx, old_idx in enumerate(perm):
            old_state[old_idx] = new_state[new_idx]
        for new_idx, old_idx in enumerate(perm):
            out[new_state][new_idx] = tpm[tuple(old_state)][old_idx]
    return out


def make_network(tpm, use_inferred_cm=True):
    cm = ExplicitTPM(tpm).infer_cm() if use_inferred_cm else None
    return Network(tpm, cm=cm, node_labels=NODE_LABELS)


def evaluate_cell(task: dict[str, Any]) -> dict[str, Any]:
    pyphi.config.PROGRESS_BARS = False
    pyphi.config.PARALLEL = False
    pyphi.config.PRECISION = int(task.get("precision", 13))

    rule = task["rule"]
    delta = float(task["delta"])
    a = float(task["a"])
    eps = float(task.get("eps", DEFAULT_EPS))
    decoupled = bool(task.get("decoupled_dc", False))

    t0 = time.perf_counter()
    tpm = build_tpm(rule, delta, a, eps=eps, decoupled_dc=decoupled)
    net = make_network(tpm)

    whole = []
    pos_states = 0
    incl = {0: 0, 1: 0, 2: 0, 3: 0}
    jr_unique = dc_unique = whole_unique = ties = 0
    neg_count = 0
    min_neg = 0.0
    sia_calls = 0
    max_any = -np.inf
    winner_counts: dict[str, int] = {}
    subset_phis = []
    for state in ALL_STATES:
        phis = {}
        for sub in NONTRIVIAL_SUBSETS:
            val = float(sia(Subsystem(net, state, sub)).phi)
            sia_calls += 1
            phis[sub] = val
            if val < -POS_TOL:
                neg_count += 1
                min_neg = min(min_neg, val)
        subset_phis.append(phis)
        whole.append(phis[WHOLE])
        max_any = max(max_any, max(phis.values()))
        mx = max(phis.values())
        if mx > POS_TOL:
            pos_states += 1
            top = [s for s, v in phis.items() if v >= mx - TIE_TOL]
            if len(top) > 1:
                ties += 1
                winner_counts["TIE"] = winner_counts.get("TIE", 0) + 1
            else:
                w = subset_name(top[0])
                winner_counts[w] = winner_counts.get(w, 0) + 1
                jr_unique += top[0] == JR
                dc_unique += top[0] == DC
                whole_unique += top[0] == WHOLE
            for n in range(4):
                if any(n in s for s in top):
                    incl[n] += 1

    dd = pos_states if pos_states else 1
    pos_w = [x for x in whole if x > POS_TOL]
    return {
        "rule": rule, "delta": delta, "a": a, "eps": eps, "decoupled_dc": decoupled,
        "cm": np.asarray(net.cm).astype(int).tolist(),
        "elapsed_s": time.perf_counter() - t0,
        "sia_calls": sia_calls,
        "pos_system_states": pos_states,
        "max_subset_phi": float(max_any),
        "whole_phi_max": max(whole),
        "whole_phi_min": min(whole),
        "whole_pos_states": len(pos_w),
        "whole_phi_mean_pos": float(np.mean(pos_w)) if pos_w else 0.0,
        "whole_phi_mean_clamped": float(np.mean([max(0.0, x) for x in whole])),
        "d_incl": incl[0] / dd if pos_states else 0.0,
        "c_incl": incl[1] / dd if pos_states else 0.0,
        "j_incl": incl[2] / dd if pos_states else 0.0,
        "r_incl": incl[3] / dd if pos_states else 0.0,
        "jr_unique_rate": jr_unique / dd if pos_states else 0.0,
        "dc_unique_rate": dc_unique / dd if pos_states else 0.0,
        "whole_unique_rate": whole_unique / dd if pos_states else 0.0,
        "tie_state_count": ties,
        "winner_counts": winner_counts,
        "neg_sia_count": neg_count,
        "min_neg_sia": min_neg,
        "whole_phi_by_state": whole,
        "_subset_phis": subset_phis,
    }


def run_cells(tasks, jobs):
    if jobs > 1:
        with ProcessPoolExecutor(max_workers=jobs) as ex:
            return list(ex.map(evaluate_cell, tasks))
    return [evaluate_cell(t) for t in tasks]


# ---------------------------------------------------------------- relabeling / ties
def cause_tie_info(net, state) -> dict[str, Any]:
    from pyphi import Direction
    sub = Subsystem(net, state, WHOLE)
    ii = sub.intrinsic_information(Direction.CAUSE, mechanism=sub.node_indices, purview=sub.node_indices)
    ties = list(ii.ties or [])
    return {"cause_state": list(ii.state), "n_tied_cause_states": len(ties),
            "tied_cause_states": [list(t.state) for t in ties]}


def relabel_rows(points, rules=RULES) -> list[dict[str, Any]]:
    """Whole-system Phi_4 under original and (D,C,J,R)->(J,R,D,C) relabeled networks, with cause-state ties."""
    pyphi.config.PRECISION = 13
    rows = []
    for r in rules:
        for (delta, a) in points:
            no = make_network(build_tpm(r, delta, a))
            npn = make_network(permute_tpm(build_tpm(r, delta, a), PERM))
            wo = [float(sia(Subsystem(no, st, WHOLE)).phi) for st in ALL_STATES]
            wp = [float(sia(Subsystem(npn, st, WHOLE)).phi) for st in ALL_STATES]
            untied_breaks, tied_breaks, neg_breaks = [], [], 0
            max_untied = max_tied = max_neg = 0.0
            n_pos = n_untied_pos = 0
            for st in ALL_STATES:
                sp = tuple(st[PERM[k]] for k in range(4))
                vo, vp = wo[ALL_STATES.index(st)], wp[ALL_STATES.index(sp)]
                if vo > POS_TOL or vp > POS_TOL:
                    n_pos += 1
                    to = cause_tie_info(no, st)
                    tp = cause_tie_info(npn, sp)
                    tied = to["n_tied_cause_states"] > 1 or tp["n_tied_cause_states"] > 1
                    diff = abs(vo - vp)
                    rec = {"state": list(st), "phi": vo, "perm_state": list(sp), "phi_perm": vp,
                           "orig_cause": to, "perm_cause": tp}
                    if not tied:
                        n_untied_pos += 1
                        max_untied = max(max_untied, diff)
                        if diff > 1e-9:
                            untied_breaks.append(rec)
                    else:
                        max_tied = max(max_tied, diff)
                        if diff > 1e-9:
                            tied_breaks.append(rec)
                elif (vo < -POS_TOL or vp < -POS_TOL) and abs(vo - vp) > 1e-9:
                    neg_breaks += 1
                    max_neg = max(max_neg, abs(vo - vp))
            rows.append({"rule": r, "delta": delta, "a": a, "positive_states": n_pos,
                         "untied_positive_states": n_untied_pos,
                         "max_untied_pos_diff": max_untied, "max_tied_pos_diff": max_tied,
                         "untied_pos_breaks": untied_breaks, "tied_pos_breaks": tied_breaks,
                         "neg_symmetry_breaks": neg_breaks, "max_neg_diff": max_neg,
                         "neg_states": sum(1 for x in wo if x < -POS_TOL),
                         "whole_orig": wo, "whole_perm": wp})
    return rows


# ---------------------------------------------------------------- controls
def check_controls(dec, rel_rows, noise_cells):
    c1_max = max(c["whole_phi_max"] for c in dec.values())
    c1_dc = max(max(c["d_incl"], c["c_incl"]) for c in dec.values())
    c1_ok = c1_max <= POS_TOL and c1_dc == 0.0
    c2_max = max(x["max_untied_pos_diff"] for x in rel_rows)
    hi = [c for c in noise_cells if abs(c["eps"] - 0.50) < 1e-12]
    c3_pos = sum(c["pos_system_states"] for c in hi)
    c3_max = max((c["max_subset_phi"] for c in hi), default=0.0)
    return {
        "C1": {"pass": bool(c1_ok), "max_whole_phi": c1_max, "max_dc_inclusion": c1_dc,
               "jr_unique_rate": {r: dec[r]["jr_unique_rate"] for r in dec},
               "winner_counts": {r: dec[r]["winner_counts"] for r in dec},
               "pos_system_states": {r: dec[r]["pos_system_states"] for r in dec}},
        "C2": {"pass": bool(c2_max < 1e-9), "max_untied_pos_diff": c2_max,
               "rows": [{k: v for k, v in x.items() if k not in ("whole_orig", "whole_perm")} for x in rel_rows]},
        "C3": {"pass": bool(hi) and c3_pos == 0 and c3_max <= POS_TOL, "eps050_positive_system_states": c3_pos,
               "eps050_max_subset_phi": float(c3_max), "cells_checked": len(hi)},
    }


# ---------------------------------------------------------------- audit
def run_pyphi_audit(cells, noise_cells, rel_rows, quick=False) -> dict[str, Any]:
    pyphi.config.PROGRESS_BARS = False
    pyphi.config.PARALLEL = False
    pyphi.config.PRECISION = 13
    audit: dict[str, Any] = {"pyphi_version": "1.2.1.dev1470+gb78d0e342", "precision": 13,
                             "graphillion": "stub module graphillion.py", "probes": {}, "issues": []}

    # Probe 1: cm=None default on the {D, C}-decoupled rubber-stamp control
    rows = []
    for r in RULES:
        tpm = build_tpm(r, 1.0, 0.0, decoupled_dc=True)
        n_none, n_inf = make_network(tpm, False), make_network(tpm, True)
        t = time.perf_counter(); pn = [float(sia(Subsystem(n_none, s, WHOLE)).phi) for s in ALL_STATES]; tn = time.perf_counter() - t
        t = time.perf_counter(); pi = [float(sia(Subsystem(n_inf, s, WHOLE)).phi) for s in ALL_STATES]; ti = time.perf_counter() - t
        rows.append({"rule": r, "t_cm_none_s": tn, "t_infer_cm_s": ti, "slowdown": tn / max(ti, 1e-9),
                     "neg_states_cm_none": sum(x < -POS_TOL for x in pn), "min_cm_none": min(pn),
                     "neg_states_infer_cm": sum(x < -POS_TOL for x in pi), "min_infer_cm": min(pi),
                     "max_abs_diff": max(abs(x - y) for x, y in zip(pn, pi))})
    audit["probes"]["cm_none_vs_infer_cm_decoupled_dc"] = rows
    if min(x["slowdown"] for x in rows) >= 2.0 or any(x["neg_states_cm_none"] > x["neg_states_infer_cm"] for x in rows):
        audit["issues"].append({"id": "PYPHI-BAIL-01", "severity": "Medium",
            "title": "Network(tpm, cm=None) silently assumes all-ones connectivity; when D and C are causally isolated this defeats reducibility short-circuits, slowing sia and/or producing spurious negative sia.phi",
            "file_line": "pyphi/network.py:96-100", "evidence": rows,
            "suggested_fix": "Warn when cm is omitted, or default to ExplicitTPM(tpm).infer_cm()."})

    # Probe 2: ghost edges as delta -> 0 (R -> J weight = delta at a = 0)
    grows = []
    for r in RULES:
        for dl in ((0.0, 1e-6) if quick else (0.0, 1e-6, 1e-4, 1e-2, 0.25)):
            net = make_network(build_tpm(r, dl, 0.0))
            t = time.perf_counter(); ph = [float(sia(Subsystem(net, s, WHOLE)).phi) for s in ALL_STATES]; dt = time.perf_counter() - t
            grows.append({"rule": r, "delta": dl, "r_to_j_edge": int(net.cm[3, 2]), "elapsed_16_states_s": dt,
                          "max_phi": max(ph), "min_phi": min(ph), "neg_states": sum(x < -POS_TOL for x in ph)})
    audit["probes"]["ghost_edge_ladder_delta_to_0"] = grows
    g1 = [x for x in grows if abs(x["delta"] - 1e-6) < 1e-15]
    g0 = [x for x in grows if x["delta"] == 0.0]
    ratio = float(np.mean([x["elapsed_16_states_s"] for x in g1]) / max(np.mean([x["elapsed_16_states_s"] for x in g0]), 1e-9))
    audit["probes"]["ghost_edge_ratio_1e-6_vs_0"] = ratio
    if ratio >= 3.0 and all(x["r_to_j_edge"] == 1 for x in g1) and all(x["r_to_j_edge"] == 0 for x in g0):
        audit["issues"].append({"id": "PYPHI-BAIL-02", "severity": "Medium",
            "title": "ExplicitTPM.infer_edge() uses exact float comparison, so a 1e-6 ghost edge R->J (delta = 1e-6) counts as a full edge and triggers the full partition search",
            "file_line": "pyphi/tpm.py:470-473", "evidence": {"slowdown_ratio": ratio, "rows": grows},
            "suggested_fix": "Compare with a tolerance (np.isclose / config.PRECISION) in infer_edge."})

    # Probe 3: PRECISION 6 vs 13 near delta -> 0
    prows = []
    for r in RULES:
        for dl in ((1e-6,) if quick else (1e-2, 1e-4, 1e-6)):
            net = make_network(build_tpm(r, dl, 0.0))
            pyphi.config.PRECISION = 13; p13 = [float(sia(Subsystem(net, s, WHOLE)).phi) for s in ALL_STATES]
            pyphi.config.PRECISION = 6; p6 = [float(sia(Subsystem(net, s, WHOLE)).phi) for s in ALL_STATES]
            pyphi.config.PRECISION = 13
            prows.append({"rule": r, "delta": dl, "max_abs_diff": max(abs(x - y) for x, y in zip(p13, p6)),
                          "sign_flips": sum((x > POS_TOL) != (y > POS_TOL) for x, y in zip(p13, p6)),
                          "phi13": p13, "phi6": p6})
    audit["probes"]["precision_6_vs_13"] = prows
    if any(x["max_abs_diff"] > 1e-6 or x["sign_flips"] for x in prows):
        audit["issues"].append({"id": "PYPHI-BAIL-03", "severity": "High",
            "title": "PRECISION = 6 changes sia.phi near the weak-edge limit delta -> 0 (decimal rounding of small integrated-information differences), including irreducibility sign flips",
            "file_line": "pyphi/new_big_phi/__init__.py:290-294; pyphi/data_structures/pyphi_float.py:9-33", "evidence": prows,
            "suggested_fix": "Document PRECISION sensitivity; avoid decimal rounding in partition selection / MIP comparisons."})

    # Probe 4: negative sia.phi and relabeling
    allc = list(cells or []) + list(noise_cells or [])
    neg_total = sum(c["neg_sia_count"] for c in allc)
    sia_total = sum(c["sia_calls"] for c in allc)
    audit["sweep_negative_sia"] = {"neg_sia_count": neg_total, "sia_calls": sia_total,
                                   "min_neg_sia": min((c["min_neg_sia"] for c in allc), default=None),
                                   "relabel_neg_breaks": sum(x["neg_symmetry_breaks"] for x in rel_rows),
                                   "relabel_max_neg_diff": max((x["max_neg_diff"] for x in rel_rows), default=0.0),
                                   "relabel_neg_states": sum(x["neg_states"] for x in rel_rows)}
    if neg_total > 0:
        audit["issues"].append({"id": "PYPHI-BAIL-04", "severity": "Medium",
            "title": "sia.phi returns negative integrated information; negative values are not invariant under node relabeling",
            "file_line": "pyphi/new_big_phi/__init__.py:297-415 (sia)",
            "evidence": audit["sweep_negative_sia"],
            "suggested_fix": "Clamp integrated information at zero or document the signed convention; ensure partition normalization is label-invariant."})

    # Probe 5: positive-Phi relabeling breaks from cause-state tie-breaking
    tied = [b | {"rule": x["rule"], "delta": x["delta"], "a": x["a"]} for x in rel_rows for b in x["tied_pos_breaks"]]
    untied = [b | {"rule": x["rule"], "delta": x["delta"], "a": x["a"]} for x in rel_rows for b in x["untied_pos_breaks"]]
    audit["probes"]["relabeling_positive_breaks"] = {"tied": tied, "untied": untied}
    if tied or untied:
        audit["issues"].append({"id": "PYPHI-BAIL-05", "severity": "High",
            "title": "Arbitrary breaking of tied system cause states makes positive sia.phi depend on node labeling",
            "file_line": "pyphi/new_big_phi/__init__.py:32-50 (NOTE: State ties are arbitrarily broken)",
            "evidence": {"tied_breaks": tied, "untied_breaks": untied},
            "suggested_fix": "Evaluate all tied specified states (or choose a label-invariant representative) and report the tie."})

    # Probe 6: maximal_complex() vs explicit subset scan
    mrows = []
    bk = {(c["rule"], c["delta"], c["a"]): c for c in (cells or []) if abs(c["eps"] - DEFAULT_EPS) < 1e-12 and not c["decoupled_dc"]}
    scan_cache: dict = dict(bk)

    def scan(r, dl, a):
        key = (r, dl, a)
        if key not in scan_cache or "_subset_phis" not in scan_cache[key]:
            scan_cache[key] = evaluate_cell({"rule": r, "delta": dl, "a": a})
        return scan_cache[key]
    pts = ((1.0, 0.0), (0.5, 0.5), (1.0, 0.5)) if quick else ((1.0, 0.0), (0.5, 0.5), (0.0, 0.0), (1.0, 1.0), (1.0, 0.5))
    for r in RULES:
        for (dl, a) in pts:
            net = make_network(build_tpm(r, dl, a))
            cell = scan(r, dl, a)
            null_returns = mism = pos = tie_states = monad_returns = 0
            tie_detail = []
            for st, phis in zip(ALL_STATES, cell["_subset_phis"]):
                mx = max(phis.values())
                if mx > POS_TOL:
                    pos += 1
                    top = [sub for sub, v in phis.items() if v >= mx - TIE_TOL]
                    if len(top) > 1:
                        tie_states += 1
                    mc = maximal_complex(net, st)
                    idx = getattr(mc, "node_indices", None)
                    if idx is None:
                        null_returns += 1
                    elif len(idx) > 1 and tuple(idx) not in top:
                        mism += 1
                    elif len(idx) == 1:
                        monad_returns = monad_returns + 1
                    if len(top) > 1:
                        tie_detail.append({"state": list(st), "tied_complexes": [subset_name(x) for x in top],
                                           "phi": mx, "maximal_complex_returned": subset_name(tuple(idx)) if idx is not None else None})
            mrows.append({"rule": r, "delta": dl, "a": a, "positive_states": pos, "tie_states": tie_states,
                          "null_returns_on_positive_states": null_returns, "winner_mismatch": mism,
                          "monad_returns_see_PYPHI_BAIL_08": monad_returns,
                          "tie_detail": tie_detail})
    audit["probes"]["maximal_complex_vs_subset_scan"] = mrows
    if any(x["tie_states"] or x["null_returns_on_positive_states"] or x["winner_mismatch"] for x in mrows):
        audit["issues"].append({"id": "PYPHI-BAIL-06", "severity": "Low",
            "title": "maximal_complex() returns a single complex (one arbitrary member of a tie) or NullPhiStructure without node_indices; tied maximal complexes are hidden",
            "file_line": "pyphi/new_big_phi/__init__.py:578-582 (maximal_complex); pyphi/new_big_phi/__init__.py:565-569 (all_complexes includes 1-node subsystems)", "evidence": mrows,
            "suggested_fix": "Expose all tied maximal complexes."})


    # Probe 6b: maximal_complex() returning a single-node (monad) complex
    mono_rows = []
    grid_pts = [(dl, a) for dl in DELTA_GRID for a in A_GRID] if not quick else [(0.0, 0.25), (0.5, 0.5), (1.0, 1.0)]
    for r in RULES:
        for (dl, a) in grid_pts:
            net = make_network(build_tpm(r, dl, a))
            cell = scan(r, dl, a)
            pos = monad = multi_mism = 0
            examples = []
            for st, phis in zip(ALL_STATES, cell["_subset_phis"]):
                mx = max(phis.values())
                if mx <= POS_TOL:
                    continue
                pos += 1
                top = [sub for sub, v in phis.items() if v >= mx - TIE_TOL]
                mc = maximal_complex(net, st)
                idx = getattr(mc, "node_indices", None)
                if idx is not None and len(idx) == 1:
                    monad += 1
                    if len(examples) < 3:
                        examples.append({"state": list(st), "scan_top_multi_node": [subset_name(x) for x in top],
                                         "scan_top_phi": mx, "maximal_complex_returned": subset_name(tuple(idx)),
                                         "maximal_complex_phi": float(mc.phi)})
                elif idx is None or tuple(idx) not in top:
                    multi_mism += 1
            if pos:
                mono_rows.append({"rule": r, "delta": dl, "a": a, "positive_states": pos, "monad_returns": monad,
                                  "multi_node_mismatch": multi_mism, "examples": examples})
    audit["probes"]["maximal_complex_monad_returns"] = {
        "scope": "all 75 main cells" if not quick else "quick subset",
        "positive_states": sum(x["positive_states"] for x in mono_rows),
        "monad_returns": sum(x["monad_returns"] for x in mono_rows),
        "multi_node_mismatch": sum(x["multi_node_mismatch"] for x in mono_rows),
        "rows_with_monad_returns": [x for x in mono_rows if x["monad_returns"]],
    }
    mm = audit["probes"]["maximal_complex_monad_returns"]
    if mm["monad_returns"]:
        audit["issues"].append({"id": "PYPHI-BAIL-08", "severity": "Medium",
            "title": "maximal_complex() considers 1-node subsystems (monads with self-loops have phi by default, config.SINGLE_MICRO_NODES_WITH_SELFLOOPS_HAVE_PHI = True) and can return a single node whose phi exceeds every multi-node subset, so it disagrees with a maximal-complex scan over |S| >= 2",
            "file_line": "pyphi/new_big_phi/__init__.py:565-569, 578-582; pyphi/new_big_phi/__init__.py:342-347; pyphi/conf.py:757-763",
            "evidence": mm,
            "suggested_fix": "Document that complexes may be monads, or add an option to restrict maximal_complex() to subsystems with |S| >= 2."})

    # Probe 8: dead branch in sia()
    import inspect
    import pyphi.new_big_phi as nbp
    src, start = inspect.getsourcelines(nbp.sia)
    dead = None
    for k, line in enumerate(src):
        if line.strip() == "if partitions is None:":
            for k2 in range(k + 1, min(k + 4, len(src))):
                if 'partitions == "GENERAL"' in src[k2]:
                    dead = {"if_partitions_is_none_line": start + k, "nested_general_line": start + k2}
    audit["probes"]["dead_general_branch_in_sia"] = dead
    if dead:
        audit["issues"].append({"id": "PYPHI-BAIL-09", "severity": "Low",
            "title": "Dead code in sia(): if partitions == GENERAL is nested inside if partitions is None and can never execute",
            "file_line": "pyphi/new_big_phi/__init__.py:%d-%d" % (dead["if_partitions_is_none_line"], dead["nested_general_line"] + 5),
            "evidence": dead,
            "suggested_fix": "Move the GENERAL filter out of the partitions is None branch or delete it."})

    # Probe 7: ExplicitTPM.conditionally_independent on a valid 2D state-by-node TPM
    try:
        tpm = build_tpm("AND", 0.5, 0.5)
        et = ExplicitTPM(tpm.reshape(16, 4))
        et.conditionally_independent()
        audit["probes"]["conditionally_independent_2d"] = {"raised": False}
    except Exception as ex:  # noqa: BLE001
        audit["probes"]["conditionally_independent_2d"] = {"raised": True, "error": f"{type(ex).__name__}: {ex}"[:300]}
        audit["issues"].append({"id": "PYPHI-BAIL-07", "severity": "Low",
            "title": "ExplicitTPM.conditionally_independent() raises on a valid 2D state-by-node TPM",
            "file_line": "pyphi/tpm.py:329-340 (ExplicitTPM.conditionally_independent)",
            "evidence": audit["probes"]["conditionally_independent_2d"],
            "suggested_fix": "Accept 2D state-by-node TPMs or raise a clear error naming the expected shape."})
    return audit


# ---------------------------------------------------------------- hypotheses
def score_hypotheses(bk, noise, audit):
    V = {}
    d1 = {}; ok = True
    for r in RULES:
        c = bk[(r, 1.0, 0.0)]
        d1[r] = {"jr_unique": c["jr_unique_rate"], "d_incl": c["d_incl"], "c_incl": c["c_incl"],
                 "pos_states": c["pos_system_states"], "winners": c["winner_counts"]}
        ok = ok and c["jr_unique_rate"] >= 0.5 and c["d_incl"] == 0.0 and c["c_incl"] == 0.0
    V["H1"] = {"verdict": "S" if ok else "R", "details": d1}

    d2 = {}; ok = True
    for r in RULES:
        rates = [bk[(r, dl, 0.0)]["d_incl"] for dl in DELTA_GRID]
        star = next((dl for dl, v in zip(DELTA_GRID, rates) if v < 0.5), None)
        good = rates[0] >= 0.5 and rates[-1] < rates[0] and star is not None and 0 < star < 1
        d2[r] = {"d_incl_by_delta": rates, "delta_star": star, "ok": good}
        ok = ok and good
    V["H2"] = {"verdict": "S" if ok else "R", "details": d2}

    d3 = {}; ok = True; n_whole = 0
    for r in RULES:
        c0, c1 = bk[(r, 1.0, 0.0)], bk[(r, 1.0, 1.0)]
        rescue = c1["d_incl"] > c0["d_incl"] and c1["c_incl"] > c0["c_incl"]
        whole_up = c1["whole_unique_rate"] > c0["whole_unique_rate"]
        n_whole += c1["whole_unique_rate"] >= 0.25
        d3[r] = {"d_incl_a0": c0["d_incl"], "d_incl_a1": c1["d_incl"], "c_incl_a0": c0["c_incl"], "c_incl_a1": c1["c_incl"],
                 "whole_unique_a0": c0["whole_unique_rate"], "whole_unique_a1": c1["whole_unique_rate"],
                 "jr_unique_a1": c1["jr_unique_rate"], "winners_a1": c1["winner_counts"], "rescue": rescue, "whole_up": whole_up}
        ok = ok and rescue and whole_up
    ok = ok and n_whole >= 2
    V["H3"] = {"verdict": "S" if ok else "R", "details": d3, "rules_whole_ge_25pct": n_whole}

    vals = {r: bk[(r, 0.5, 0.5)]["whole_phi_mean_clamped"] for r in RULES}
    V["H4"] = {"verdict": "S" if (vals["XOR"] > vals["AND"] and vals["XOR"] > vals["MAJ"]) else "R", "details": vals}

    d5 = {}; ok = True
    for r in RULES:
        row = {}
        for e in EPS_GRID:
            c = noise[(r, 1.0, 0.0, e)]
            row[str(e)] = {"d_incl": c["d_incl"], "c_incl": c["c_incl"], "jr_unique": c["jr_unique_rate"],
                           "pos_states": c["pos_system_states"], "winners": c["winner_counts"]}
            if e <= 0.30:
                ok = ok and c["d_incl"] == 0.0 and c["c_incl"] == 0.0 and c["jr_unique_rate"] >= 0.5
        d5[r] = row
    V["H5"] = {"verdict": "S" if ok else "R", "details": d5}

    ids = [x["id"] for x in audit["issues"]]
    V["H6"] = {"verdict": "S" if len(ids) >= 2 else "R", "details": {"n_issues": len(ids), "ids": ids}}
    return V


CSV_FIELDS = ["rule", "delta", "a", "eps", "pos_system_states", "whole_phi_max", "whole_phi_min", "whole_pos_states",
              "whole_phi_mean_pos", "whole_phi_mean_clamped", "d_incl", "c_incl", "j_incl", "r_incl",
              "jr_unique_rate", "dc_unique_rate", "whole_unique_rate", "tie_state_count",
              "neg_sia_count", "min_neg_sia", "elapsed_s"]


def write_csv(path, cells):
    with open(path, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=CSV_FIELDS + ["winner_counts"])
        w.writeheader()
        for c in cells:
            row = {k: c[k] for k in CSV_FIELDS}
            row["winner_counts"] = json.dumps(c["winner_counts"], sort_keys=True)
            w.writerow(row)


def strip(c):
    return {k: v for k, v in c.items() if not k.startswith("_")}


def quick_lines(bk, controls, audit):
    out = []
    c = controls
    out.append(f"C1 decoupled DC control (max_whole={c['C1']['max_whole_phi']:.2e}, dc_incl={c['C1']['max_dc_inclusion']:.2f}): {'PASS' if c['C1']['pass'] else 'FAIL'}")
    out.append(f"C2 relabeling invariance untied positive (max_diff={c['C2']['max_untied_pos_diff']:.2e}): {'PASS' if c['C2']['pass'] else 'FAIL'}")
    out.append(f"C3 high-noise collapse eps=0.50 (pos_states={c['C3']['eps050_positive_system_states']}, max_subset_phi={c['C3']['eps050_max_subset_phi']:.2e}): {'PASS' if c['C3']['pass'] else 'FAIL'}")
    for r in RULES:
        f10, f00, f11, mid = bk[(r, 1.0, 0.0)], bk[(r, 0.0, 0.0)], bk[(r, 1.0, 1.0)], bk[(r, 0.5, 0.5)]
        out.append(f"RULE={r} d1a0_JR={f10['jr_unique_rate']:.3f} d1a0_D={f10['d_incl']:.3f} d1a0_C={f10['c_incl']:.3f} "
                   f"d0a0_D={f00['d_incl']:.3f} d1a1_D={f11['d_incl']:.3f} d1a1_C={f11['c_incl']:.3f} "
                   f"d1a1_whole={f11['whole_unique_rate']:.3f} mid_clamp={mid['whole_phi_mean_clamped']:.6f}")
    out.append(f"PYPHI_AUDIT issues={len(audit['issues'])} ids={','.join(x['id'] for x in audit['issues'])}")
    return out


QUICK_POINTS = ((1.0, 0.0), (0.0, 0.0), (1.0, 1.0), (0.5, 0.5))


def run_controls(bk_cells, jobs, quick=False):
    dec_list = run_cells([{"rule": r, "delta": 1.0, "a": 0.0, "decoupled_dc": True} for r in RULES], jobs)
    dec = {c["rule"]: c for c in dec_list}
    pts = list(NOISE_POINTS)
    eps_list = (0.50,) if quick else tuple(e for e in EPS_GRID if e != DEFAULT_EPS)
    tasks = [{"rule": r, "delta": dl, "a": a, "eps": e} for r in RULES for (dl, a) in pts for e in eps_list]
    noise_list = run_cells(tasks, jobs)
    noise = {}
    for c in noise_list:
        noise[(c["rule"], c["delta"], c["a"], c["eps"])] = c
    for c in bk_cells:
        if (c["delta"], c["a"]) in pts and abs(c["eps"] - DEFAULT_EPS) < 1e-12:
            noise[(c["rule"], c["delta"], c["a"], DEFAULT_EPS)] = c
    rel_points = ((0.5, 0.5),) if quick else ((0.5, 0.5), (1.0, 0.0), (1.0, 1.0), (0.0, 0.0))
    rel = relabel_rows(rel_points)
    return dec, noise_list, noise, rel


def run_quick():
    t0 = time.perf_counter()
    cells = run_cells([{"rule": r, "delta": dl, "a": a} for r in RULES for (dl, a) in QUICK_POINTS], 2)
    bk = {(c["rule"], c["delta"], c["a"]): c for c in cells}
    dec, noise_list, noise, rel = run_controls(cells, 2, quick=True)
    # C2 is evaluated at (0.5, 0.5)
    rel_c2 = [x for x in rel if (x["delta"], x["a"]) == (0.5, 0.5)]
    audit = run_pyphi_audit(cells, noise_list, rel, quick=True)
    controls = check_controls(dec, rel_c2, noise_list)
    for line in quick_lines(bk, controls, audit):
        print(line)
    print(f"QUICK OK ({time.perf_counter() - t0:.2f}s)")


def run_full(jobs=2):
    t0 = time.perf_counter()
    RESULTS_DIR.mkdir(parents=True, exist_ok=True)
    tasks = [{"rule": r, "delta": dl, "a": a} for r in RULES for dl in DELTA_GRID for a in A_GRID]
    cells = run_cells(tasks, jobs)
    bk = {(c["rule"], c["delta"], c["a"]): c for c in cells}
    dec, noise_list, noise, rel = run_controls(cells, jobs)
    rel_c2 = [x for x in rel if (x["delta"], x["a"]) == (0.5, 0.5)]
    audit = run_pyphi_audit(cells, noise_list, rel, quick=False)
    controls = check_controls(dec, rel_c2, noise_list)
    controls["relabeling_all_points"] = [{k: v for k, v in x.items() if k not in ("whole_orig", "whole_perm")} for x in rel]
    verdicts = score_hypotheses(bk, noise, audit)
    elapsed = time.perf_counter() - t0

    write_csv(RESULTS_DIR / "grid_results.csv", cells)
    write_csv(RESULTS_DIR / "noise_sweep.csv", sorted(noise.values(), key=lambda c: (c["rule"], c["delta"], c["a"], c["eps"])))
    summary = {"study": "algorithmic_bail_pretrial_judicial_n4", "elapsed_s": elapsed, "jobs": jobs, "eps": DEFAULT_EPS,
               "grid": {"rules": list(RULES), "delta": list(DELTA_GRID), "a": list(A_GRID)},
               "noise_sweep": {"eps": list(EPS_GRID), "points": [list(p) for p in NOISE_POINTS]},
               "main_cells": len(cells), "main_sia_calls": sum(c["sia_calls"] for c in cells),
               "noise_cells_extra": len(noise_list), "noise_sia_calls_extra": sum(c["sia_calls"] for c in noise_list),
               "control_cells": len(dec), "control_sia_calls": sum(c["sia_calls"] for c in dec.values()),
               "controls": controls, "verdicts": verdicts,
               "decoupled_controls": {r: strip(c) for r, c in dec.items()},
               "cells": [strip(c) for c in cells],
               "noise_cells": [strip(c) for c in sorted(noise.values(), key=lambda c: (c["rule"], c["delta"], c["a"], c["eps"]))]}
    (RESULTS_DIR / "summary.json").write_text(json.dumps(summary, indent=2, default=float) + "\n")
    (RESULTS_DIR / "pyphi_audit.json").write_text(json.dumps(audit, indent=2, default=float) + "\n")
    print(f"FULL RUN COMPLETE in {elapsed:.1f}s ({len(cells)} main cells, {summary['main_sia_calls']} sia calls; "
          f"+{len(noise_list)} noise +{len(dec)} control cells)")
    for k in ("C1", "C2", "C3"):
        print(k, "PASS" if controls[k]["pass"] else "FAIL")
    print("Tally: " + ", ".join(f"{k} {v['verdict']}" for k, v in verdicts.items()))
    print(f"PyPhi issues found: {len(audit['issues'])} ({', '.join(x['id'] for x in audit['issues'])})")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--jobs", type=int, default=2)
    ap.add_argument("--quick", action="store_true")
    a = ap.parse_args()
    if a.quick:
        run_quick()
    else:
        run_full(min(max(a.jobs, 1), 2))


if __name__ == "__main__":
    main()
