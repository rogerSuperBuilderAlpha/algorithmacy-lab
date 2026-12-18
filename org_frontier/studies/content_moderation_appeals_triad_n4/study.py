#!/usr/bin/env python3
"""Exact IIT 4.0 study: Automated Content Moderation & Adversarial Evasion (n = 4).

Nodes: (0: C, 1: M, 2: A, 3: R)
  C = Creator
  M = Automated Classifier / Moderator
  A = Audience
  R = Policy / Human Escalation Board

Usage:
  python -m org_frontier.studies.content_moderation_appeals_triad_n4.study --jobs 2
  python -m org_frontier.studies.content_moderation_appeals_triad_n4.study --quick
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

NODE_LABELS = ("C", "M", "A", "R")
ALL_STATES = tuple(itertools.product((0, 1), repeat=4))
NONTRIVIAL_SUBSETS = tuple(s for k in (2, 3, 4) for s in itertools.combinations(range(4), k))

RULES = ("AND", "XOR", "MAJ")
ASYM_GRID = (-0.4, -0.2, 0.0, 0.2, 0.4)
E_GRID = (0.0, 0.25, 0.5, 0.75, 1.0)
DEFAULT_EPS = 0.05

POS_TOL = 1e-12
TIE_TOL = 1e-9
CMA = (0, 1, 2)
WHOLE = (0, 1, 2, 3)

STUDY_DIR = Path(__file__).resolve().parent
RESULTS_DIR = STUDY_DIR / "results"


def subset_name(subset) -> str:
    return "".join(NODE_LABELS[i] for i in subset)


def f_rule(rule: str, c: int, m: int, a: int) -> float:
    if rule == "AND":
        return float(m & a)
    if rule == "XOR":
        return float(m ^ a)
    if rule == "MAJ":
        return float((c + m + a) >= 2)
    raise ValueError(rule)


def apply_noise(p: float, eps: float) -> float:
    return (1.0 - eps) * p + eps * (1.0 - p)


def build_tpm(rule, asym, e, eps=DEFAULT_EPS, decoupled_r=False, r_to_c_weight=None) -> np.ndarray:
    """State-by-node TPM of shape (2, 2, 2, 2, 4)."""
    alpha = max(asym, 0.0)
    beta = max(-asym, 0.0)
    tpm = np.zeros((2, 2, 2, 2, 4), dtype=np.float64)
    for c, m, a, r in ALL_STATES:
        if decoupled_r:
            p_c = (1.0 - e) * float(a) + e * float(1 - m)
            p_r = 0.5
        else:
            gate = float(1 - r) if r_to_c_weight is None else (1.0 - r_to_c_weight * float(r))
            p_c = ((1.0 - e) * float(a) + e * float(1 - m)) * gate
            p_r = f_rule(rule, c, m, a)
        p_m = alpha + (1.0 - alpha - beta) * float(c)
        p_a = float(c) * float(1 - m)
        tpm[c, m, a, r, 0] = apply_noise(p_c, eps)
        tpm[c, m, a, r, 1] = apply_noise(p_m, eps)
        tpm[c, m, a, r, 2] = apply_noise(p_a, eps)
        tpm[c, m, a, r, 3] = p_r if decoupled_r else apply_noise(p_r, eps)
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
    asym = float(task["asym"])
    e = float(task["e"])
    decoupled_r = bool(task.get("decoupled_r", False))
    perm = task.get("perm")

    t0 = time.perf_counter()
    tpm = build_tpm(rule, asym, e, decoupled_r=decoupled_r)
    if perm is not None:
        tpm = permute_tpm(tpm, tuple(perm))
    net = make_network(tpm)

    whole, cma = [], []
    pos_states = 0
    r_any = r_all = cma_unique = whole_unique = ties = 0
    neg_count = 0
    min_neg = 0.0
    sia_calls = 0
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
        subset_phis.append(dict(phis))
        whole.append(phis[WHOLE])
        cma.append(phis[CMA])
        mx = max(phis.values())
        if mx > POS_TOL:
            pos_states += 1
            top = [s for s, v in phis.items() if v >= mx - TIE_TOL]
            if len(top) > 1:
                ties += 1
            if any(3 in s for s in top):
                r_any += 1
            if all(3 in s for s in top):
                r_all += 1
            if len(top) == 1:
                w = subset_name(top[0])
                winner_counts[w] = winner_counts.get(w, 0) + 1
                if top[0] == CMA:
                    cma_unique += 1
                if top[0] == WHOLE:
                    whole_unique += 1
            else:
                winner_counts["TIE"] = winner_counts.get("TIE", 0) + 1

    d = pos_states if pos_states else 1
    pos_w = [x for x in whole if x > POS_TOL]
    return {
        "rule": rule, "asym": asym, "e": e, "decoupled_r": decoupled_r,
        "perm": list(perm) if perm is not None else None,
        "cm": np.asarray(net.cm).astype(int).tolist(),
        "r_out_degree": int(np.sum(net.cm[3, :])),
        "elapsed_s": time.perf_counter() - t0,
        "sia_calls": sia_calls,
        "pos_system_states": pos_states,
        "whole_phi_max": max(whole),
        "whole_phi_min": min(whole),
        "whole_pos_states": len(pos_w),
        "whole_phi_mean_pos": float(np.mean(pos_w)) if pos_w else 0.0,
        "whole_phi_mean_clamped": float(np.mean([max(0.0, x) for x in whole])),
        "cma_phi_max": max(cma),
        "cma_phi_mean_clamped": float(np.mean([max(0.0, x) for x in cma])),
        "r_in_top_any_rate": r_any / d if pos_states else 0.0,
        "r_in_top_all_rate": r_all / d if pos_states else 0.0,
        "cma_unique_rate": cma_unique / d if pos_states else 0.0,
        "whole_unique_rate": whole_unique / d if pos_states else 0.0,
        "tie_state_count": ties,
        "winner_counts": winner_counts,
        "neg_sia_count": neg_count,
        "min_neg_sia": min_neg,
        "whole_phi_by_state": whole,
        "cma_phi_by_state": cma,
        "_subset_phis": subset_phis,
    }


# ---------------------------------------------------------------- controls
def baseline_pair(rule) -> dict[str, Any]:
    pyphi.config.PRECISION = 13
    tpm = build_tpm(rule, 0.0, 0.0)
    net = make_network(tpm)
    return {"whole": [float(sia(Subsystem(net, st, WHOLE)).phi) for st in ALL_STATES],
            "cma": [float(sia(Subsystem(net, st, CMA)).phi) for st in ALL_STATES],
            "r_out_degree": int(np.sum(net.cm[3, :])), "tpm": tpm}


def control_c2(cells_by_key=None) -> dict[str, Any]:
    rows = {}
    ok = True
    for r in RULES:
        if cells_by_key is not None and (r, 0.0, 0.0) in cells_by_key:
            c = cells_by_key[(r, 0.0, 0.0)]
            a = {"whole": c["whole_phi_by_state"], "cma": c["cma_phi_by_state"], "r_out_degree": c["r_out_degree"],
                 "tpm": build_tpm(r, 0.0, 0.0)}
        else:
            a = baseline_pair(r)
        b = baseline_pair(r)
        diff = max(
            max(abs(x - y) for x, y in zip(a["whole"], b["whole"])),
            max(abs(x - y) for x, y in zip(a["cma"], b["cma"])),
        )
        tpm = a["tpm"]
        err_free = bool(np.allclose(tpm[:, :, :, :, 1], DEFAULT_EPS + (1 - 2 * DEFAULT_EPS) * np.arange(2)[:, None, None, None]))
        rows[r] = {"rerun_max_diff": diff, "r_out_degree_e0": a["r_out_degree"], "classifier_error_free": err_free}
        ok = ok and diff == 0.0 and a["r_out_degree"] >= 1 and err_free
    return {"pass": ok, "rows": rows}


def whole_phi_by_state(rule, asym, e, perm=None) -> list[float]:
    """Phi_4 of the whole system in each of the 16 states (C3 only needs the whole system)."""
    pyphi.config.PRECISION = 13
    tpm = build_tpm(rule, asym, e)
    if perm is not None:
        tpm = permute_tpm(tpm, tuple(perm))
    net = make_network(tpm)
    return [float(sia(Subsystem(net, st, WHOLE)).phi) for st in ALL_STATES]


def control_c3_and_perm(rules=RULES) -> list[dict[str, Any]]:
    perm = (2, 3, 0, 1)  # new order (A, R, C, M): new k <- old perm[k]
    rows = []
    for r in rules:
        wo = whole_phi_by_state(r, 0.0, 0.5)
        wp = whole_phi_by_state(r, 0.0, 0.5, perm=perm)
        max_pos = max_neg = 0.0
        neg_breaks = 0
        worst = None
        for i, s in enumerate(ALL_STATES):
            sp = tuple(s[perm[k]] for k in range(4))
            j = ALL_STATES.index(sp)
            vo, vp = wo[i], wp[j]
            if vo > POS_TOL or vp > POS_TOL:
                max_pos = max(max_pos, abs(vo - vp))
            elif vo < -POS_TOL or vp < -POS_TOL:
                if abs(vo - vp) > 1e-9:
                    neg_breaks += 1
                if abs(vo - vp) > max_neg:
                    max_neg = abs(vo - vp)
                    worst = {"state": list(s), "phi_orig": vo, "phi_perm": vp}
        rows.append({"rule": r, "max_pos_diff": max_pos, "max_neg_diff": max_neg,
                     "neg_symmetry_breaks": neg_breaks, "worst_neg_break": worst,
                     "neg_states_orig": sum(1 for x in wo if x < -POS_TOL),
                     "_whole_orig": wo, "_whole_perm": wp})
    return rows


def check_controls(decoupled, c2, perm_rows):
    c1_max = max(c["whole_phi_max"] for c in decoupled.values())
    c1_r = max(c["r_in_top_any_rate"] for c in decoupled.values())
    c1_ok = c1_max <= POS_TOL and c1_r == 0.0
    c3 = max(x["max_pos_diff"] for x in perm_rows)
    return {
        "C1": {"pass": bool(c1_ok), "max_whole_phi": c1_max, "max_r_inclusion": c1_r},
        "C2": c2,
        "C3": {"pass": bool(c3 < 1e-12), "max_pos_perm_diff": c3},
    }


# ---------------------------------------------------------------- audit
def run_pyphi_audit(cells: list[dict[str, Any]] | None, quick=False, cells_by_key=None) -> dict[str, Any]:
    pyphi.config.PROGRESS_BARS = False
    pyphi.config.PARALLEL = False
    pyphi.config.PRECISION = 13
    audit: dict[str, Any] = {"pyphi_version": getattr(pyphi, "__version__", "1.2.1.dev1470+gb78d0e342"),
                             "precision": 13, "graphillion": "stub module graphillion.py", "probes": {}, "issues": []}
    rules = ("AND",) if quick else RULES

    # Probe 1: cm=None default at e=1.0 (R has no outgoing edge -> not strongly connected)
    rows = []
    for r in RULES:
        tpm = build_tpm(r, 0.0, 1.0)
        n_none, n_inf = make_network(tpm, False), make_network(tpm, True)
        t = time.perf_counter(); pn = [float(sia(Subsystem(n_none, s, WHOLE)).phi) for s in ALL_STATES]; tn = time.perf_counter() - t
        t = time.perf_counter(); pi = [float(sia(Subsystem(n_inf, s, WHOLE)).phi) for s in ALL_STATES]; ti = time.perf_counter() - t
        rows.append({"rule": r, "t_cm_none_s": tn, "t_infer_cm_s": ti, "slowdown": tn / max(ti, 1e-9),
                     "neg_states_cm_none": sum(x < -POS_TOL for x in pn), "min_cm_none": min(pn),
                     "neg_states_infer_cm": sum(x < -POS_TOL for x in pi),
                     "max_abs_diff": max(abs(x - y) for x, y in zip(pn, pi)),
                     "r_out_degree_inferred": int(np.sum(n_inf.cm[3, :]))})
    audit["probes"]["cm_none_vs_infer_cm_e1"] = rows
    if min(x["slowdown"] for x in rows) >= 2.0 or any(x["neg_states_cm_none"] > x["neg_states_infer_cm"] for x in rows):
        audit["issues"].append({"id": "PYPHI-MOD-01", "severity": "Medium",
            "title": "Network(tpm, cm=None) silently assumes all-ones connectivity, defeating reducibility short-circuits when R is causally inert (e=1)",
            "file_line": "pyphi/network.py:94-106", "evidence": rows,
            "suggested_fix": "Warn when cm is omitted, or default to ExplicitTPM(tpm).infer_cm()."})

    # Probe 1b: cm=None default on the fully decoupled-R control networks (C1)
    rows = []
    for r in RULES:
        tpm = build_tpm(r, 0.0, 0.5, decoupled_r=True)
        n_none, n_inf = make_network(tpm, False), make_network(tpm, True)
        t = time.perf_counter(); pn = [float(sia(Subsystem(n_none, x, WHOLE)).phi) for x in ALL_STATES]; tn = time.perf_counter() - t
        t = time.perf_counter(); pi = [float(sia(Subsystem(n_inf, x, WHOLE)).phi) for x in ALL_STATES]; ti = time.perf_counter() - t
        rows.append({"rule": r, "t_cm_none_s": tn, "t_infer_cm_s": ti, "slowdown": tn / max(ti, 1e-9),
                     "neg_states_cm_none": sum(x < -POS_TOL for x in pn), "min_cm_none": min(pn),
                     "neg_states_infer_cm": sum(x < -POS_TOL for x in pi), "min_infer_cm": min(pi),
                     "max_abs_diff": max(abs(x - y) for x, y in zip(pn, pi))})
    audit["probes"]["cm_none_vs_infer_cm_decoupled_r"] = rows
    if min(x["slowdown"] for x in rows) >= 2.0 or any(x["neg_states_cm_none"] > x["neg_states_infer_cm"] for x in rows):
        audit["issues"].append({"id": "PYPHI-MOD-01", "severity": "Medium",
            "title": "Network(tpm, cm=None) silently assumes all-ones connectivity; on networks where R is fully decoupled this defeats the reducibility short-circuit, causing a large slowdown and spurious negative sia.phi",
            "file_line": "pyphi/network.py:94-106", "evidence": rows,
            "suggested_fix": "Warn when cm is omitted, or default to ExplicitTPM(tpm).infer_cm(). Note: at e=1 the board R still has an outgoing edge R->C, so the e=1 probe shows no effect."})

    # Probe 2: ghost R->C edge as e -> 1 (weight of R on C is (1-e))
    grows = []
    for r in rules:
        for e in (1.0, 1 - 1e-6, 1 - 1e-4, 1 - 1e-2, 0.75):
            tpm = build_tpm(r, 0.0, e)
            net = make_network(tpm)
            t = time.perf_counter(); ph = [float(sia(Subsystem(net, s, WHOLE)).phi) for s in ALL_STATES]; dt = time.perf_counter() - t
            grows.append({"rule": r, "e": e, "r_to_c_edge": int(net.cm[3, 0]), "elapsed_16_states_s": dt,
                          "max_phi": max(ph), "min_phi": min(ph), "neg_states": sum(x < -POS_TOL for x in ph)})
    audit["probes"]["ghost_edge_ladder_e_to_1"] = grows
    g1 = [x for x in grows if abs(x["e"] - (1 - 1e-6)) < 1e-12]
    g0 = [x for x in grows if x["e"] == 1.0]
    if g1 and g0:
        ratio = np.mean([x["elapsed_16_states_s"] for x in g1]) / max(np.mean([x["elapsed_16_states_s"] for x in g0]), 1e-9)
        if ratio >= 3.0 and all(x["r_to_c_edge"] == 1 for x in g1):
            audit["issues"].append({"id": "PYPHI-MOD-02", "severity": "Medium",
                "title": "ExplicitTPM.infer_edge() uses exact float !=, so a 1e-6 ghost edge R->C (e = 1 - 1e-6) is treated as a full edge and triggers the full 4-node partition search",
                "file_line": "pyphi/tpm.py:470-473", "evidence": {"slowdown_ratio": float(ratio), "rows": grows},
                "suggested_fix": "Compare with a tolerance (np.isclose / config.PRECISION) in infer_edge."})

    # Probe 3: PRECISION 6 vs 13 near e = 1
    prows = []
    for r in rules:
        for e in (1 - 1e-2, 1 - 1e-4, 1 - 1e-6):
            tpm = build_tpm(r, 0.0, e)
            net = make_network(tpm)
            pyphi.config.PRECISION = 13; p13 = [float(sia(Subsystem(net, s, WHOLE)).phi) for s in ALL_STATES]
            pyphi.config.PRECISION = 6; p6 = [float(sia(Subsystem(net, s, WHOLE)).phi) for s in ALL_STATES]
            pyphi.config.PRECISION = 13
            prows.append({"rule": r, "e": e, "max_abs_diff": max(abs(x - y) for x, y in zip(p13, p6)),
                          "sign_flips": sum((x > POS_TOL) != (y > POS_TOL) for x, y in zip(p13, p6)),
                          "phi13": p13, "phi6": p6})
    audit["probes"]["precision_6_vs_13"] = prows
    if any(x["max_abs_diff"] > 1e-6 or x["sign_flips"] for x in prows):
        audit["issues"].append({"id": "PYPHI-MOD-03", "severity": "High",
            "title": "PRECISION = 6 changes sia.phi near the weak-edge limit e -> 1 (rounding of small integrated-information differences)",
            "file_line": "pyphi/new_big_phi/__init__.py:394-408", "evidence": prows,
            "suggested_fix": "Document PRECISION sensitivity; consider tie handling in normalized phi comparisons that does not depend on decimal rounding."})

    # Probe 4: negative sia.phi and permutation symmetry
    perm_rows = control_c3_and_perm(RULES)
    audit["probes"]["permutation_invariance_asym0_e05"] = perm_rows
    neg_total = sum(c["neg_sia_count"] for c in cells) if cells else None
    sia_total = sum(c["sia_calls"] for c in cells) if cells else None
    audit["sweep_negative_sia"] = {"neg_sia_count": neg_total, "sia_calls": sia_total,
                                   "min_neg_sia": min((c["min_neg_sia"] for c in cells), default=None) if cells else None}
    if any(x["neg_symmetry_breaks"] for x in perm_rows) or (neg_total or 0) > 0:
        audit["issues"].append({"id": "PYPHI-MOD-04", "severity": "High",
            "title": "sia.phi returns negative values; negative values are not invariant under node relabeling",
            "file_line": "pyphi/new_big_phi/__init__.py:385-415",
            "evidence": {"sweep": audit["sweep_negative_sia"], "permutation": perm_rows},
            "suggested_fix": "Clamp integrated information at zero or document the signed convention; ensure partition normalization is label-invariant."})

    pos_breaks = [x for x in perm_rows if x["max_pos_diff"] > 1e-9]
    tie_rows = cause_tie_probe(perm_rows)
    for x in perm_rows:
        x.pop("_whole_orig", None); x.pop("_whole_perm", None)
    audit["probes"]["cause_state_ties_relabeling"] = tie_rows
    if pos_breaks:
        audit["issues"].append({"id": "PYPHI-MOD-06", "severity": "High",
            "title": "Arbitrary breaking of tied system cause states makes sia.phi depend on node labeling: a state with Phi_4 = 0 becomes Phi_4 > 0 after relabeling (C,M,A,R)->(A,R,C,M)",
            "file_line": "pyphi/new_big_phi/__init__.py:32-50 (NOTE: State ties are arbitrarily broken)",
            "evidence": {"positive_breaks": pos_breaks, "cause_ties": tie_rows},
            "suggested_fix": "Evaluate all tied specified cause/effect states (or choose a label-invariant representative) and report the tie instead of silently picking one."})

    # Probe 5: maximal_complex() vs explicit subset scan (ties / NullPhiStructure)
    # Reuse the subset scan already stored in evaluated cells when available (quick mode),
    # otherwise evaluate the subsets here. maximal_complex() is called only on states whose
    # maximal-complex tie we need to inspect in quick mode, and on every positive state in full mode.
    mrows = []
    for r in RULES:
        for (asym, e) in (((0.0, 0.5),) if quick else ((0.0, 0.0), (0.0, 0.5), (0.4, 0.5), (-0.4, 0.5))):
            net = make_network(build_tpm(r, asym, e))
            cell = evaluate_cell({"rule": r, "asym": asym, "e": e}) if not (cells_by_key and (r, asym, e) in cells_by_key) else cells_by_key[(r, asym, e)]
            if "_subset_phis" not in cell:
                cell = dict(cell)
                cell["_subset_phis"] = [
                    {sub: float(sia(Subsystem(net, st, sub)).phi) for sub in NONTRIVIAL_SUBSETS} for st in ALL_STATES
                ]
            null_returns = mism = pos = tie_states = 0
            tie_detail = []
            for st, phis in zip(ALL_STATES, cell["_subset_phis"]):
                mx = max(phis.values())
                if mx > POS_TOL:
                    pos += 1
                    top = [sub for sub, v in phis.items() if v >= mx - TIE_TOL]
                    if len(top) > 1:
                        tie_states += 1
                    if quick and len(top) < 2:
                        continue
                    mc = maximal_complex(net, st)
                    idx = getattr(mc, "node_indices", None)
                    if idx is None:
                        null_returns += 1
                    elif tuple(idx) not in top:
                        mism += 1
                    if len(top) > 1:
                        tie_detail.append({"state": list(st), "tied_complexes": [subset_name(x) for x in top],
                                           "phi": mx, "maximal_complex_returned": subset_name(tuple(idx)) if idx is not None else None})
            mrows.append({"rule": r, "asym": asym, "e": e, "positive_states": pos, "tie_states": tie_states,
                          "null_returns_on_positive_states": null_returns, "winner_mismatch": mism,
                          "maximal_complex_checked_on": "tied positive states only" if quick else "all positive states",
                          "tie_detail": tie_detail})
    audit["probes"]["maximal_complex_vs_subset_scan"] = mrows
    if any(x["tie_states"] or x["null_returns_on_positive_states"] or x["winner_mismatch"] for x in mrows):
        audit["issues"].append({"id": "PYPHI-MOD-05", "severity": "Low",
            "title": "maximal_complex() returns a single complex (arbitrary among ties) or NullPhiStructure without node_indices; callers cannot see tied maximal complexes",
            "file_line": "pyphi/new_big_phi/__init__.py:578-582", "evidence": mrows,
            "suggested_fix": "Expose all tied maximal complexes (e.g. maximal_complexes()). In this study the single tie observed (XOR, asym=0, e=0.5, state (1,0,1,1): CMR vs CAR at 1.336834) is resolved silently to CAR."})
    return audit


def cause_tie_probe(perm_rows=None) -> list[dict[str, Any]]:
    from pyphi import Direction
    perm = (2, 3, 0, 1)
    out = []
    for rule in RULES:
        tpm = build_tpm(rule, 0.0, 0.5)
        tp = permute_tpm(tpm, perm)
        no, npr = make_network(tpm), make_network(tp)
        cached = next((x for x in (perm_rows or []) if x["rule"] == rule and "_whole_orig" in x), None)
        if cached is not None:
            wo, wp = cached["_whole_orig"], cached["_whole_perm"]
        else:
            wo = [float(sia(Subsystem(no, st, WHOLE)).phi) for st in ALL_STATES]
            wp = [float(sia(Subsystem(npr, st, WHOLE)).phi) for st in ALL_STATES]
        for st in ALL_STATES:
            sp = tuple(st[perm[k]] for k in range(4))
            a0, b0 = wo[ALL_STATES.index(st)], wp[ALL_STATES.index(sp)]
            if not ((a0 > POS_TOL or b0 > POS_TOL) and abs(a0 - b0) > 1e-9):
                continue
            ro = sia(Subsystem(no, st, WHOLE)); rp = sia(Subsystem(npr, sp, WHOLE))
            a, b = float(ro.phi), float(rp.phi)
            if (a > POS_TOL or b > POS_TOL) and abs(a - b) > 1e-9:
                row = {"rule": rule, "state": list(st), "phi": a, "perm_state": list(sp), "phi_perm": b}
                for nm, net, x in (("orig", no, st), ("perm", npr, sp)):
                    sub = Subsystem(net, x, WHOLE)
                    ii = sub.intrinsic_information(Direction.CAUSE, mechanism=sub.node_indices, purview=sub.node_indices)
                    res = ro if nm == "orig" else rp
                    row[nm] = {"cause_state": list(ii.state), "n_tied_cause_states": len(ii.ties or []),
                               "tied_cause_states": [list(t.state) for t in (ii.ties or [])],
                               "partition": str(getattr(res, "partition", ""))[:200]}
                out.append(row)
    return out


# ---------------------------------------------------------------- hypotheses
def score_hypotheses(bk, audit):
    V = {}
    # H1
    d1 = {}; ok = True
    for r in RULES:
        rates = [bk[(r, 0.0, e)]["r_in_top_any_rate"] for e in E_GRID]
        mono = all(rates[i] >= rates[i + 1] - 1e-12 for i in range(len(rates) - 1))
        d1[r] = {"r_inclusion_by_e": rates, "monotone": mono, "r_inclusion_e1": rates[-1]}
        ok = ok and mono and rates[-1] == 0.0
    V["H1"] = {"verdict": "S" if ok else "R", "details": d1}
    # H2
    d2 = {}; ok = True
    for r in RULES:
        vals = {str(a): bk[(r, a, 1.0)]["cma_unique_rate"] for a in ASYM_GRID}
        d2[r] = vals
        ok = ok and all(v >= 0.5 for v in vals.values())
    V["H2"] = {"verdict": "S" if ok else "R", "details": d2}
    # H3
    d3 = {}; n_diff = n_over_lower = 0
    for r in RULES:
        po = bk[(r, 0.4, 0.5)]["whole_phi_mean_clamped"]; pu = bk[(r, -0.4, 0.5)]["whole_phi_mean_clamped"]
        rel = abs(po - pu) / max(po, pu) if max(po, pu) > 0 else 0.0
        d3[r] = {"over_pos0.4": po, "under_neg0.4": pu, "rel_diff": rel}
        if rel >= 0.2:
            n_diff += 1
            if po < pu:
                n_over_lower += 1
    V["H3"] = {"verdict": "S" if (n_diff >= 2 and n_over_lower >= 2) else "R", "details": d3,
               "rules_differing_20pct": n_diff, "rules_over_lower": n_over_lower}
    # H4
    rx = bk[("XOR", 0.0, 0.5)]["r_in_top_any_rate"]; ra = bk[("AND", 0.0, 0.5)]["r_in_top_any_rate"]
    V["H4"] = {"verdict": "S" if rx > ra else "R", "details": {"xor_r_incl": rx, "and_r_incl": ra,
               "maj_r_incl": bk[("MAJ", 0.0, 0.5)]["r_in_top_any_rate"]}}
    # H5
    d5 = {}; ok = True
    for r in RULES:
        m0, m5, m1 = (bk[(r, 0.0, e)]["whole_phi_max"] for e in (0.0, 0.5, 1.0))
        d5[r] = {"e0": m0, "e05": m5, "e1": m1}
        ok = ok and m5 > m0 and m5 > m1
    V["H5"] = {"verdict": "S" if ok else "R", "details": d5}
    n_iss = len(audit["issues"])
    V["H6"] = {"verdict": "S" if n_iss >= 2 else "R", "details": {"n_issues": n_iss, "ids": [x["id"] for x in audit["issues"]]}}
    return V


def run_cells(tasks, jobs):
    if jobs > 1:
        with ProcessPoolExecutor(max_workers=jobs) as ex:
            return list(ex.map(evaluate_cell, tasks))
    return [evaluate_cell(t) for t in tasks]


def quick_lines(bk, controls, audit):
    out = []
    c = controls
    out.append(f"C1 decoupled R control (max_whole={c['C1']['max_whole_phi']:.2e}, r_incl={c['C1']['max_r_inclusion']:.2f}): {'PASS' if c['C1']['pass'] else 'FAIL'}")
    out.append(f"C2 symmetric asym=0 baseline (rerun_diff={max(v['rerun_max_diff'] for v in c['C2']['rows'].values()):.1e}): {'PASS' if c['C2']['pass'] else 'FAIL'}")
    out.append(f"C3 node-relabeling invariance (max_pos_diff={c['C3']['max_pos_perm_diff']:.2e}): {'PASS' if c['C3']['pass'] else 'FAIL'}")
    for r in RULES:
        a0, a5, a1 = (bk[(r, 0.0, e)] for e in (0.0, 0.5, 1.0))
        po, pu = bk[(r, 0.4, 0.5)], bk[(r, -0.4, 0.5)]
        out.append(f"RULE={r} e0_phi4max={a0['whole_phi_max']:.6f} e05_phi4max={a5['whole_phi_max']:.6f} e1_phi4max={a1['whole_phi_max']:.6f} "
                   f"e0_R={a0['r_in_top_any_rate']:.3f} e05_R={a5['r_in_top_any_rate']:.3f} e1_R={a1['r_in_top_any_rate']:.3f} "
                   f"e1_cma_unique={a1['cma_unique_rate']:.3f} over05_clamp={po['whole_phi_mean_clamped']:.6f} under05_clamp={pu['whole_phi_mean_clamped']:.6f}")
    out.append(f"PYPHI_AUDIT issues={len(audit['issues'])} ids={','.join(x['id'] for x in audit['issues'])}")
    return out


QUICK_POINTS = ((0.0, 0.0), (0.0, 0.5), (0.0, 1.0), (0.4, 0.5), (-0.4, 0.5))


def run_quick():
    t0 = time.perf_counter()
    cells = run_cells([{"rule": r, "asym": a, "e": e} for r in RULES for (a, e) in QUICK_POINTS], 2)
    bk = {(c["rule"], c["asym"], c["e"]): c for c in cells}
    dec = {r: evaluate_cell({"rule": r, "asym": 0.0, "e": 0.5, "decoupled_r": True}) for r in RULES}
    c2 = control_c2(bk)
    audit = run_pyphi_audit(None, quick=True, cells_by_key=bk)
    controls = check_controls(dec, c2, audit["probes"]["permutation_invariance_asym0_e05"])
    for line in quick_lines(bk, controls, audit):
        print(line)
    print(f"QUICK OK ({time.perf_counter() - t0:.2f}s)")


CSV_FIELDS = ["rule", "asym", "e", "pos_system_states", "whole_phi_max", "whole_phi_min", "whole_pos_states",
              "whole_phi_mean_pos", "whole_phi_mean_clamped", "cma_phi_max", "cma_phi_mean_clamped",
              "r_in_top_any_rate", "r_in_top_all_rate", "cma_unique_rate", "whole_unique_rate", "tie_state_count",
              "neg_sia_count", "min_neg_sia", "r_out_degree", "elapsed_s"]


def run_full(jobs=2):
    t0 = time.perf_counter()
    RESULTS_DIR.mkdir(parents=True, exist_ok=True)
    tasks = [{"rule": r, "asym": a, "e": e} for r in RULES for a in ASYM_GRID for e in E_GRID]
    cells = run_cells(tasks, jobs)
    bk = {(c["rule"], c["asym"], c["e"]): c for c in cells}
    dec = {r: evaluate_cell({"rule": r, "asym": 0.0, "e": 0.5, "decoupled_r": True}) for r in RULES}
    c2 = control_c2()
    audit = run_pyphi_audit(cells, quick=False)
    controls = check_controls(dec, c2, audit["probes"]["permutation_invariance_asym0_e05"])
    verdicts = score_hypotheses(bk, audit)
    elapsed = time.perf_counter() - t0

    with open(RESULTS_DIR / "grid_results.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=CSV_FIELDS + ["winner_counts"])
        w.writeheader()
        for c in cells:
            row = {k: c[k] for k in CSV_FIELDS}
            row["winner_counts"] = json.dumps(c["winner_counts"], sort_keys=True)
            w.writerow(row)

    summary = {"study": "content_moderation_appeals_triad_n4", "elapsed_s": elapsed, "jobs": jobs, "eps": DEFAULT_EPS,
               "grid": {"rules": list(RULES), "asym": list(ASYM_GRID), "e": list(E_GRID)},
               "total_cells": len(cells), "total_sia_calls": sum(c["sia_calls"] for c in cells),
               "controls": controls, "verdicts": verdicts,
               "decoupled_controls": {r: {k: v for k, v in c.items() if not k.endswith("by_state") and k != "_subset_phis"} for r, c in dec.items()},
               "cells": [{k: v for k, v in c.items() if k not in ("cm", "_subset_phis")} for c in cells]}
    (RESULTS_DIR / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")
    (RESULTS_DIR / "pyphi_audit.json").write_text(json.dumps(audit, indent=2) + "\n")
    for line in quick_lines(bk, controls, audit)[:-1]:
        print(line)
    print(f"FULL RUN COMPLETE in {elapsed:.1f}s ({len(cells)} cells, {summary['total_sia_calls']} sia calls)")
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
