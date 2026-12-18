#!/usr/bin/env python3
"""Exact IIT 4.0 study: Smart Grid VPP, Prosumer & Automated Dispatch Coordination (n = 4).

Nodes: (0: H, 1: B, 2: G, 3: A)
  H = Prosumer Household
  B = Distributed Battery / Aggregator
  G = Grid Utility
  A = Automated Dispatch Algorithm

Usage:
  python -m org_frontier.studies.smart_grid_prosumer_vpp_triad_n4.study --jobs 2
  python -m org_frontier.studies.smart_grid_prosumer_vpp_triad_n4.study --quick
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

NODE_LABELS = ("H", "B", "G", "A")
ALL_STATES = tuple(itertools.product((0, 1), repeat=4))
NONTRIVIAL_SUBSETS = tuple(s for k in (2, 3, 4) for s in itertools.combinations(range(4), k))

RULES = ("AND", "XOR", "MAJ")
D_GRID = (0.0, 0.25, 0.5, 0.75, 1.0)
O_GRID = (0.0, 0.25, 0.5, 0.75, 1.0)
EPS_SWEEP = (0.01, 0.05, 0.15, 0.30, 0.50)
NOISE_POINTS = ((0.0, 0.0), (1.0, 0.0), (1.0, 1.0), (0.5, 0.5))
DEFAULT_EPS = 0.05

POS_TOL = 1e-12
TIE_TOL = 1e-9
WHOLE = (0, 1, 2, 3)
BGA = (1, 2, 3)
GA = (2, 3)
HB = (0, 1)
PERM = (2, 3, 0, 1)  # relabeling (H,B,G,A) -> (G,A,H,B): new k <- old PERM[k]

STUDY_DIR = Path(__file__).resolve().parent
RESULTS_DIR = STUDY_DIR / "results"


def subset_name(subset) -> str:
    return "".join(NODE_LABELS[i] for i in subset)


def pair_rule(rule, x, y):
    # AND via product, XOR via x + y - 2xy: identical on bits, and defined when x is the marginal 0.5
    return float(x * y) if rule == "AND" else float(x + y - 2 * x * y)


def maj3(x, y, z):
    return float((x + y + z) >= 2)


def apply_noise(p: float, eps: float) -> float:
    return (1.0 - eps) * p + eps * (1.0 - p)


def build_tpm(rule, d, o, eps=DEFAULT_EPS, decoupled_h=False) -> np.ndarray:
    """State-by-node TPM of shape (2, 2, 2, 2, 4), node order (H, B, G, A)."""
    d = float(d); o = float(o)
    c = 1.0 - d * (1.0 - o)
    w_auto = d * (1.0 - o)
    w_peer = o
    w_base = (1.0 - d) * (1.0 - o)
    tpm = np.zeros((2, 2, 2, 2, 4), dtype=np.float64)
    for h, b, g, a in ALL_STATES:
        # H is replaced by its marginal 0.5 in the decoupled control
        hv = [0.5] if decoupled_h else [float(h)]
        acc = np.zeros(4)
        for hh in hv:
            if rule == "MAJ":
                p_g = w_auto * maj3(b, a, g) + (1.0 - w_auto) * maj3(hh, b, g)
                p_a = c * maj3(hh, b, g) + (1.0 - c) * maj3(b, g, a)
            else:
                p_g = w_auto * pair_rule(rule, b, a) + (1.0 - w_auto) * pair_rule(rule, hh, b)
                p_a = c * pair_rule(rule, hh, b) + (1.0 - c) * pair_rule(rule, b, g)
            p_b = w_auto * float(a) + w_peer * hh + w_base * 0.5 * (hh + float(g))
            p_h = 0.5 if decoupled_h else c * float(1 - b) * float(g) + (1.0 - c) * float(a)
            acc += np.array([p_h, p_b, p_g, p_a])
        acc /= len(hv)
        for i in range(4):
            tpm[h, b, g, a, i] = apply_noise(float(acc[i]), eps)
    return tpm


def permute_tpm(tpm: np.ndarray, perm) -> np.ndarray:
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
    rule = task["rule"]; d = float(task["d"]); o = float(task["o"])
    eps = float(task.get("eps", DEFAULT_EPS))
    decoupled_h = bool(task.get("decoupled_h", False))
    t0 = time.perf_counter()
    tpm = build_tpm(rule, d, o, eps, decoupled_h=decoupled_h)
    net = make_network(tpm)

    whole = []
    pos_states = 0
    h_any = whole_unique = hb_unique = bga_or_ga_unique = ties = 0
    neg_count = 0; sia_calls = 0; min_neg = 0.0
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
        subset_phis.append({subset_name(k): v for k, v in phis.items()})
        whole.append(phis[WHOLE])
        mx = max(phis.values())
        if mx > POS_TOL:
            pos_states += 1
            top = [s for s, v in phis.items() if v >= mx - TIE_TOL]
            if any(0 in s for s in top):
                h_any += 1
            if len(top) > 1:
                ties += 1
                winner_counts["TIE"] = winner_counts.get("TIE", 0) + 1
            else:
                w = subset_name(top[0])
                winner_counts[w] = winner_counts.get(w, 0) + 1
                if top[0] == WHOLE:
                    whole_unique += 1
                if top[0] == HB:
                    hb_unique += 1
                if top[0] in (BGA, GA):
                    bga_or_ga_unique += 1
    dd = pos_states if pos_states else 1
    pos_w = [x for x in whole if x > POS_TOL]
    return {
        "rule": rule, "d": d, "o": o, "eps": eps, "decoupled_h": decoupled_h,
        "cm": np.asarray(net.cm).astype(int).tolist(),
        "elapsed_s": time.perf_counter() - t0,
        "sia_calls": sia_calls,
        "pos_system_states": pos_states,
        "whole_phi_max": max(whole),
        "whole_phi_min": min(whole),
        "whole_pos_states": len(pos_w),
        "whole_phi_mean_pos": float(np.mean(pos_w)) if pos_w else 0.0,
        "whole_phi_mean_clamped": float(np.mean([max(0.0, x) for x in whole])),
        "h_in_top_rate": h_any / dd if pos_states else 0.0,
        "whole_unique_rate": whole_unique / dd if pos_states else 0.0,
        "hb_unique_rate": hb_unique / dd if pos_states else 0.0,
        "bga_or_ga_unique_rate": bga_or_ga_unique / dd if pos_states else 0.0,
        "tie_state_count": ties,
        "winner_counts": winner_counts,
        "neg_sia_count": neg_count,
        "min_neg_sia": min_neg,
        "whole_phi_by_state": whole,
        "_subset_phis": subset_phis,
    }


def whole_phi(rule, d, o, eps=DEFAULT_EPS, perm=None, precision=13, inferred=True):
    pyphi.config.PRECISION = precision
    tpm = build_tpm(rule, d, o, eps)
    if perm is not None:
        tpm = permute_tpm(tpm, tuple(perm))
    net = make_network(tpm, inferred)
    t = time.perf_counter()
    ph = [float(sia(Subsystem(net, st, WHOLE)).phi) for st in ALL_STATES]
    return ph, time.perf_counter() - t, net


# ---------------------------------------------------------------- controls
def control_c2(rules=RULES):
    rows = []
    for r in rules:
        wo, _, _ = whole_phi(r, 0.5, 0.5)
        wp, _, _ = whole_phi(r, 0.5, 0.5, perm=PERM)
        max_pos = 0.0; neg_breaks = 0; max_neg = 0.0; worst_pos = None; worst_neg = None
        pos_pairs = 0
        for s in ALL_STATES:
            sp = tuple(s[PERM[k]] for k in range(4))
            vo, vp = wo[ALL_STATES.index(s)], wp[ALL_STATES.index(sp)]
            if vo > POS_TOL or vp > POS_TOL:
                pos_pairs += 1
                if abs(vo - vp) > max_pos:
                    max_pos = abs(vo - vp)
                    worst_pos = {"state": list(s), "phi_orig": vo, "perm_state": list(sp), "phi_perm": vp}
            elif vo < -POS_TOL or vp < -POS_TOL:
                if abs(vo - vp) > 1e-9:
                    neg_breaks += 1
                if abs(vo - vp) > max_neg:
                    max_neg = abs(vo - vp)
                    worst_neg = {"state": list(s), "phi_orig": vo, "perm_state": list(sp), "phi_perm": vp}
        rows.append({"rule": r, "positive_state_pairs": pos_pairs, "max_pos_diff": max_pos, "worst_pos_break": worst_pos,
                     "neg_symmetry_breaks": neg_breaks, "max_neg_diff": max_neg, "worst_neg_break": worst_neg,
                     "neg_states_orig": sum(1 for x in wo if x < -POS_TOL),
                     "_wo": wo, "_wp": wp})
    return rows


def control_c3(noise_cells):
    rows = {}
    ok = True
    for c in noise_cells:
        if abs(c["eps"] - 0.5) < 1e-12:
            k = f"{c['rule']}|d={c['d']}|o={c['o']}"
            tpm = build_tpm(c["rule"], c["d"], c["o"], 0.5)
            flat = bool(np.allclose(tpm, 0.5))
            rows[k] = {"pos_system_states": c["pos_system_states"], "tpm_all_half": flat}
            ok = ok and c["pos_system_states"] == 0 and flat
    return {"pass": bool(ok and rows), "rows": rows}


def check_controls(dec, perm_rows, c3):
    c1_max = max(c["whole_phi_max"] for c in dec.values())
    c1_h = max(c["h_in_top_rate"] for c in dec.values())
    c1_pos = max(c["pos_system_states"] for c in dec.values())
    c2 = max(x["max_pos_diff"] for x in perm_rows)
    return {
        "C1": {"pass": bool(c1_max <= POS_TOL and c1_h == 0.0), "max_whole_phi": c1_max,
               "max_h_inclusion": c1_h, "max_pos_system_states": c1_pos},
        "C2": {"pass": bool(c2 < 1e-9), "max_pos_perm_diff": c2,
               "by_rule": {x["rule"]: x["max_pos_diff"] for x in perm_rows}},
        "C3": c3,
    }


# ---------------------------------------------------------------- audit
def _c2_parallel_helper():
    return control_c2(RULES)


def _loc(module_suffix, needle):
    import pyphi as _p
    base = Path(_p.__file__).resolve().parent
    path = base / module_suffix
    try:
        for i, line in enumerate(path.read_text().splitlines(), 1):
            if needle in line:
                return f"pyphi/{module_suffix}:{i}"
    except OSError:
        pass
    return f"pyphi/{module_suffix}:?"


def cause_tie_probe(perm_rows):
    from pyphi import Direction
    out = []
    for row in perm_rows:
        r = row["rule"]
        no = make_network(build_tpm(r, 0.5, 0.5))
        npr = make_network(permute_tpm(build_tpm(r, 0.5, 0.5), PERM))
        for s in ALL_STATES:
            sp = tuple(s[PERM[k]] for k in range(4))
            a0, b0 = row["_wo"][ALL_STATES.index(s)], row["_wp"][ALL_STATES.index(sp)]
            if not ((a0 > POS_TOL or b0 > POS_TOL) and abs(a0 - b0) > 1e-9):
                continue
            item = {"rule": r, "state": list(s), "phi": a0, "perm_state": list(sp), "phi_perm": b0}
            for nm, net, x in (("orig", no, s), ("perm", npr, sp)):
                sub = Subsystem(net, x, WHOLE)
                info = {}
                for dname in ("CAUSE", "EFFECT"):
                    try:
                        ii = sub.intrinsic_information(getattr(Direction, dname), mechanism=sub.node_indices, purview=sub.node_indices)
                        info[dname] = {"state": list(ii.state), "n_ties": len(ii.ties or []),
                                       "tied_states": [list(t.state) for t in (ii.ties or [])]}
                    except Exception as ex:  # record, do not hide
                        info[dname] = {"error": repr(ex)}
                item[nm] = info
            out.append(item)
    return out


def run_pyphi_audit(cells, quick=False, bk=None):
    pyphi.config.PRECISION = 13
    audit: dict[str, Any] = {"pyphi_version": "PyPhi 4.0 pinned b78d0e342 (package reports " + str(getattr(pyphi, "__version__", "n/a")) + ")",
                             "precision": 13, "graphillion": "stub module graphillion.py", "probes": {}, "issues": []}
    rules = ("AND",) if quick else RULES
    qex = ProcessPoolExecutor(max_workers=2) if quick else None
    if quick:
        fut_c2 = qex.submit(_c2_parallel_helper)
        fut_dec = {r: qex.submit(evaluate_cell, {"rule": r, "d": 0.5, "o": 0.5, "decoupled_h": True}) for r in RULES}

    # Probe 1: cm=None default on the H-decoupled control and on full bypass (d=1,o=0)
    for label, kw in (("h_decoupled", {"decoupled_h": True, "d": 0.5, "o": 0.5}), ("full_bypass_d1_o0", {"d": 1.0, "o": 0.0})):
        rows = []
        for r in RULES:
            tpm = build_tpm(r, kw["d"], kw["o"], decoupled_h=kw.get("decoupled_h", False))
            n_none, n_inf = make_network(tpm, False), make_network(tpm, True)
            t = time.perf_counter(); pn = [float(sia(Subsystem(n_none, s, WHOLE)).phi) for s in ALL_STATES]; tn = time.perf_counter() - t
            t = time.perf_counter(); pi = [float(sia(Subsystem(n_inf, s, WHOLE)).phi) for s in ALL_STATES]; ti = time.perf_counter() - t
            rows.append({"rule": r, "t_cm_none_s": tn, "t_infer_cm_s": ti, "slowdown": tn / max(ti, 1e-9),
                         "neg_states_cm_none": sum(x < -POS_TOL for x in pn), "neg_states_infer_cm": sum(x < -POS_TOL for x in pi),
                         "max_abs_diff": max(abs(x - y) for x, y in zip(pn, pi)),
                         "inferred_cm": np.asarray(n_inf.cm).astype(int).tolist()})
        audit["probes"][f"cm_none_vs_infer_cm_{label}"] = rows
    allrows = audit["probes"]["cm_none_vs_infer_cm_h_decoupled"] + audit["probes"]["cm_none_vs_infer_cm_full_bypass_d1_o0"]
    if max(x["slowdown"] for x in allrows) >= 2.0 or any(x["neg_states_cm_none"] > x["neg_states_infer_cm"] for x in allrows):
        audit["issues"].append({"id": "PYPHI-VPP-01", "severity": "Medium",
            "title": "Network(tpm, cm=None) silently assumes all-to-all connectivity, defeating reducibility short-circuits when a node is causally decoupled",
            "file_line": _loc("network.py", "cm is None") ,
            "evidence": {"h_decoupled": audit["probes"]["cm_none_vs_infer_cm_h_decoupled"], "full_bypass": audit["probes"]["cm_none_vs_infer_cm_full_bypass_d1_o0"]},
            "suggested_fix": "Warn when cm is omitted, or default to ExplicitTPM(tpm).infer_cm()."})

    # Probe 2: ghost prosumer edge as d -> 1 at o = 0 (coupling c = 1 - d)
    grows = []
    for r in rules:
        for d in (1.0, 1 - 1e-6, 1 - 1e-4, 1 - 1e-2, 0.75):
            ph, dt, net = whole_phi(r, d, 0.0)
            cm = np.asarray(net.cm).astype(int)
            grows.append({"rule": r, "d": d, "h_out_edges": int(cm[0, :].sum()), "h_in_edges": int(cm[:, 0].sum()),
                          "elapsed_16_states_s": dt, "max_phi": max(ph), "min_phi": min(ph)})
    audit["probes"]["ghost_edge_ladder_d_to_1"] = grows
    g1 = [x["elapsed_16_states_s"] for x in grows if abs(x["d"] - (1 - 1e-6)) < 1e-12]
    g0 = [x["elapsed_16_states_s"] for x in grows if x["d"] == 1.0]
    if g1 and g0:
        ratio = float(np.mean(g1) / max(np.mean(g0), 1e-9))
        audit["probes"]["ghost_edge_slowdown_ratio"] = ratio
        if ratio >= 3.0:
            audit["issues"].append({"id": "PYPHI-VPP-02", "severity": "Medium",
                "title": "ExplicitTPM.infer_edge() uses exact float inequality, so 1e-6 ghost edges from the bypassed prosumer (d = 1 - 1e-6) count as full edges and trigger the full partition search",
                "file_line": _loc("tpm.py", "tpm[a_off][b] != tpm[a_on][b]"), "evidence": {"slowdown_ratio": ratio, "rows": grows},
                "suggested_fix": "Compare with a tolerance (np.isclose / config.PRECISION) in infer_edge."})

    # Probe 3: PRECISION 6 vs 13 near d = 1
    prows = []
    for r in rules:
        for d in (1 - 1e-2, 1 - 1e-4, 1 - 1e-6):
            p13, _, _ = whole_phi(r, d, 0.0, precision=13)
            p6, _, _ = whole_phi(r, d, 0.0, precision=6)
            pyphi.config.PRECISION = 13
            prows.append({"rule": r, "d": d, "o": 0.0, "max_abs_diff": max(abs(x - y) for x, y in zip(p13, p6)),
                          "sign_flips": sum((x > POS_TOL) != (y > POS_TOL) for x, y in zip(p13, p6)), "phi13": p13, "phi6": p6})
    audit["probes"]["precision_6_vs_13"] = prows
    if any(x["max_abs_diff"] > 1e-6 or x["sign_flips"] for x in prows):
        audit["issues"].append({"id": "PYPHI-VPP-03", "severity": "High",
            "title": "PRECISION = 6 changes sia.phi near the weak-edge limit d -> 1 (rounding of small integrated-information differences)",
            "file_line": _loc("conf.py", "PRECISION = Option"), "evidence": prows,
            "suggested_fix": "Document PRECISION sensitivity; make MIP comparisons use a tolerance independent of decimal rounding, or warn."})

    # Probe 4: negative sia.phi and relabeling
    perm_rows = fut_c2.result() if quick else control_c2(RULES)
    ties = cause_tie_probe(perm_rows) if not quick else []
    for x in perm_rows:
        x.pop("_wo", None); x.pop("_wp", None)
    audit["probes"]["relabeling_d05_o05"] = perm_rows
    audit["probes"]["cause_effect_state_ties_relabeling"] = ties
    neg_total = sum(c["neg_sia_count"] for c in cells) if cells else None
    sia_total = sum(c["sia_calls"] for c in cells) if cells else None
    audit["sweep_negative_sia"] = {"neg_sia_count": neg_total, "sia_calls": sia_total,
                                   "fraction": (neg_total / sia_total) if sia_total else None,
                                   "min_neg_sia": min((c["min_neg_sia"] for c in cells), default=None) if cells else None}
    if any(x["neg_symmetry_breaks"] for x in perm_rows) or (neg_total or 0) > 0:
        audit["issues"].append({"id": "PYPHI-VPP-04", "severity": "High",
            "title": "sia.phi returns negative values; negative values are not invariant under node relabeling",
            "file_line": _loc("new_big_phi/__init__.py", "def sia"), "evidence": {"sweep": audit["sweep_negative_sia"], "relabeling": perm_rows},
            "suggested_fix": "Clamp integrated information at zero or document the signed convention; ensure the value is label-invariant."})
    pos_breaks = [x for x in perm_rows if x["max_pos_diff"] > 1e-9]
    if pos_breaks:
        audit["issues"].append({"id": "PYPHI-VPP-05", "severity": "High",
            "title": "Positive sia.phi depends on node labeling (arbitrary tie-breaking among equally specified system states)",
            "file_line": _loc("new_big_phi/__init__.py", "State ties are arbitrarily broken"),
            "evidence": {"positive_breaks": pos_breaks, "state_ties": ties},
            "suggested_fix": "Evaluate all tied specified states or choose a label-invariant representative and report the tie."})

    # Probe 5: maximal_complex() vs explicit subset scan
    mrows = []
    pts = ((0.5, 0.5),) if quick else ((0.0, 0.0), (0.5, 0.5), (1.0, 0.0), (1.0, 1.0), (0.5, 1.0))
    for r in RULES:
        for (d, o) in pts:
            if quick and (r, d, o, DEFAULT_EPS) not in bk:
                continue
            net = make_network(build_tpm(r, d, o))
            cell = bk.get((r, d, o, DEFAULT_EPS)) if bk else None
            if cell is None:
                cell = evaluate_cell({"rule": r, "d": d, "o": o})
            null_returns = mism = pos = tie_states = 0
            tie_detail = []
            for st, ph in zip(ALL_STATES, cell["_subset_phis"]):
                mx = max(ph.values())
                if mx > POS_TOL:
                    pos += 1
                    top = [k for k, v in ph.items() if v >= mx - TIE_TOL]
                    if len(top) > 1:
                        tie_states += 1
                    if quick and len(top) < 2 and r != "MAJ":
                        continue
                    mc = maximal_complex(net, st)
                    idx = getattr(mc, "node_indices", None)
                    name = subset_name(tuple(idx)) if idx is not None else None
                    if idx is None:
                        null_returns += 1
                    elif name not in top:
                        mism += 1
                    if len(top) > 1:
                        tie_detail.append({"state": list(st), "tied_complexes": top, "phi": mx, "maximal_complex_returned": name})
            mrows.append({"rule": r, "d": d, "o": o, "positive_states": pos, "tie_states": tie_states,
                          "null_returns_on_positive_states": null_returns, "winner_mismatch": mism, "tie_detail": tie_detail})
    audit["probes"]["maximal_complex_vs_subset_scan"] = mrows
    if any(x["tie_states"] or x["null_returns_on_positive_states"] or x["winner_mismatch"] for x in mrows):
        audit["issues"].append({"id": "PYPHI-VPP-06", "severity": "Low",
            "title": "maximal_complex() returns a single complex (arbitrary among ties) or a null structure without node_indices; tied maximal complexes are not exposed",
            "file_line": _loc("new_big_phi/__init__.py", "def maximal_complex"), "evidence": mrows,
            "suggested_fix": "Expose all tied maximal complexes (e.g. maximal_complexes())."})

    # Probe 7: maximal_complex() returning single-node complexes (monads) while every |S| >= 2 subset has lower or zero phi
    monad_rows = []
    for x in mrows:
        r, d, o = x["rule"], x["d"], x["o"]
        if quick and r != "MAJ":
            continue
        net = make_network(build_tpm(r, d, o))
        cell = bk.get((r, d, o, DEFAULT_EPS)) if bk else None
        if cell is None:
            cell = evaluate_cell({"rule": r, "d": d, "o": o})
        monads = []
        for st, ph in zip(ALL_STATES, cell["_subset_phis"]):
            mx = max(ph.values())
            if mx <= POS_TOL:
                continue
            top = [k for k, v in ph.items() if v >= mx - TIE_TOL]
            if quick and r != "MAJ":
                continue
            mc = maximal_complex(net, st)
            idx = getattr(mc, "node_indices", None)
            if idx is not None and len(idx) == 1:
                monads.append({"state": list(st), "monad": subset_name(tuple(idx)), "monad_phi": float(mc.phi),
                               "best_multi_node_subsets": top, "best_multi_node_phi": mx})
        x["monad_returns_on_positive_states"] = len(monads)
        if monads:
            monad_rows.append({"rule": r, "d": d, "o": o, "positive_states": x["positive_states"], "monad_returns": len(monads), "examples": monads[:4]})
    audit["probes"]["maximal_complex_monad_returns"] = monad_rows
    if monad_rows:
        audit["issues"].append({"id": "PYPHI-VPP-08", "severity": "Medium",
            "title": "maximal_complex() searches single-node subsystems (reachable_subsystems uses nonempty powerset) and, with default SINGLE_MICRO_NODES_WITH_SELFLOOPS_HAVE_PHI=True, returns a self-looped monad as the maximal complex even on states where a multi-node subset is irreducible; callers comparing against |S| >= 2 scans get a different complex",
            "file_line": _loc("compute/network.py", "utils.powerset(indices, nonempty=True") + "; " + _loc("new_big_phi/__init__.py", "def maximal_complex") + "; " + _loc("conf.py", "SINGLE_MICRO_NODES_WITH_SELFLOOPS_HAVE_PHI = Option"),
            "evidence": monad_rows,
            "suggested_fix": "Document that maximal_complex() may return monads, or add an option to restrict the search to |S| >= 2 subsystems."})

    if quick:
        audit["_quick_decoupled"] = {r: f.result() for r, f in fut_dec.items()}
        qex.shutdown()

    # Probe 6: conditionally_independent on a valid 2D state-by-node TPM
    try:
        tpm2d = build_tpm("AND", 0.5, 0.5).reshape(16, 4)
        ExplicitTPM(tpm2d).conditionally_independent()
        audit["probes"]["conditionally_independent_2d"] = {"ok": True}
    except Exception as ex:
        audit["probes"]["conditionally_independent_2d"] = {"ok": False, "error": f"{type(ex).__name__}: {ex}"}
        audit["issues"].append({"id": "PYPHI-VPP-07", "severity": "Low",
            "title": "ExplicitTPM.conditionally_independent() raises on a valid 2D state-by-node TPM",
            "file_line": _loc("tpm.py", "def conditionally_independent"), "evidence": audit["probes"]["conditionally_independent_2d"],
            "suggested_fix": "Accept 2D state-by-node TPMs or raise a clear error naming the expected shape."})
    return audit


# ---------------------------------------------------------------- hypotheses
def score_hypotheses(main, noise, audit):
    V = {}
    # H1
    d1 = {}; ok = True
    for r in RULES:
        c = main[(r, 1.0, 0.0)]
        d1[r] = {"h_inclusion": c["h_in_top_rate"], "bga_or_ga_unique": c["bga_or_ga_unique_rate"],
                 "pos_states": c["pos_system_states"], "winners": c["winner_counts"]}
        ok = ok and c["pos_system_states"] > 0 and c["h_in_top_rate"] == 0.0 and c["bga_or_ga_unique_rate"] >= 0.5
    V["H1"] = {"verdict": "S" if ok else "R", "details": d1}
    # H2
    d2 = {}; n_ok = 0
    for r in RULES:
        rates = [main[(r, d, 0.0)]["h_in_top_rate"] for d in D_GRID]
        mono = all(rates[i] >= rates[i + 1] - 1e-12 for i in range(len(rates) - 1))
        dstar = next((d for d, x in zip(D_GRID, rates) if x < 0.5), None)
        interior = dstar is not None and 0.0 < dstar < 1.0
        d2[r] = {"h_inclusion_by_d": rates, "monotone": mono, "d_star": dstar, "interior": interior}
        n_ok += int(mono and interior)
    V["H2"] = {"verdict": "S" if n_ok >= 2 else "R", "details": d2, "rules_meeting": n_ok}
    # H3
    d3 = {}; ok = True
    for r in RULES:
        c = main[(r, 1.0, 1.0)]
        d3[r] = {"whole_unique": c["whole_unique_rate"], "hb_unique": c["hb_unique_rate"], "h_inclusion": c["h_in_top_rate"],
                 "pos_states": c["pos_system_states"], "winners": c["winner_counts"]}
        ok = ok and c["whole_unique_rate"] > c["hb_unique_rate"]
    V["H3"] = {"verdict": "S" if ok else "R", "details": d3}
    # H4
    means = {r: float(np.mean([main[(r, d, o)]["whole_phi_mean_clamped"] for d in D_GRID for o in O_GRID])) for r in RULES}
    V["H4"] = {"verdict": "S" if means["XOR"] > means["MAJ"] > means["AND"] else "R", "details": means}
    # H5
    d5 = {}; ok = True
    for r in RULES:
        a = noise[(r, 0.5, 0.5, 0.01)]["whole_phi_mean_clamped"]; b = noise[(r, 0.5, 0.5, 0.15)]["whole_phi_mean_clamped"]
        ratio = b / a if a > 0 else None
        d5[r] = {"eps001": a, "eps015": b, "ratio": ratio,
                 "curve": {str(e): noise[(r, 0.5, 0.5, e)]["whole_phi_mean_clamped"] for e in EPS_SWEEP}}
        ok = ok and ratio is not None and ratio >= 0.5
    V["H5"] = {"verdict": "S" if ok else "R", "details": d5}
    ids = [x["id"] for x in audit["issues"]]
    V["H6"] = {"verdict": "S" if len(ids) >= 2 else "R", "details": {"n_issues": len(ids), "ids": ids}}
    return V


def run_cells(tasks, jobs):
    if jobs > 1:
        with ProcessPoolExecutor(max_workers=jobs) as ex:
            return list(ex.map(evaluate_cell, tasks))
    return [evaluate_cell(t) for t in tasks]


def key(c):
    return (c["rule"], c["d"], c["o"], c["eps"])


def quick_lines(main, noise, controls, audit):
    out = []
    c = controls
    out.append(f"C1 H-decoupled control (max_whole={c['C1']['max_whole_phi']:.2e}, h_incl={c['C1']['max_h_inclusion']:.2f}): {'PASS' if c['C1']['pass'] else 'FAIL'}")
    out.append(f"C2 node-relabeling invariance on positive states (max_pos_diff={c['C2']['max_pos_perm_diff']:.2e}): {'PASS' if c['C2']['pass'] else 'FAIL'}")
    out.append(f"C3 high-noise collapse at eps=0.50 (cells={len(c['C3']['rows'])}, max_pos_states={max((v['pos_system_states'] for v in c['C3']['rows'].values()), default=-1)}): {'PASS' if c['C3']['pass'] else 'FAIL'}")
    for r in RULES:
        a, b, e, f = main[(r, 0.0, 0.0)], main[(r, 1.0, 0.0)], main[(r, 1.0, 1.0)], main[(r, 0.5, 0.5)]
        out.append(f"RULE={r} d0o0_phi4max={a['whole_phi_max']:.6f} d1o0_phi4max={b['whole_phi_max']:.6f} d1o1_phi4max={e['whole_phi_max']:.6f} "
                   f"d1o0_H={b['h_in_top_rate']:.3f} d1o0_bga_ga={b['bga_or_ga_unique_rate']:.3f} d1o1_whole={e['whole_unique_rate']:.3f} d1o1_hb={e['hb_unique_rate']:.3f} "
                   f"d05o05_clamp={f['whole_phi_mean_clamped']:.6f} eps015_clamp={noise[(r, 0.5, 0.5, 0.15)]['whole_phi_mean_clamped']:.6f}")
    out.append(f"PYPHI_AUDIT issues={len(audit['issues'])} ids={','.join(x['id'] for x in audit['issues'])}")
    return out


QUICK_POINTS = ((0.0, 0.0), (1.0, 0.0), (1.0, 1.0), (0.5, 0.5))


def compute(points, noise_eps, jobs, noise_points=NOISE_POINTS):
    tasks = [{"rule": r, "d": d, "o": o} for r in RULES for (d, o) in points]
    main_cells = run_cells(tasks, jobs)
    main = {(c["rule"], c["d"], c["o"]): c for c in main_cells}
    ntasks = [{"rule": r, "d": d, "o": o, "eps": e} for r in RULES for (d, o) in noise_points for e in noise_eps
              if not (abs(e - DEFAULT_EPS) < 1e-12 and (r, d, o) in main)]
    ncells = run_cells(ntasks, jobs)
    noise = {key(c): c for c in ncells}
    for c in main_cells:
        noise[key(c)] = c
    dec = {r: evaluate_cell({"rule": r, "d": 0.5, "o": 0.5, "decoupled_h": True}) for r in RULES}
    return main_cells, main, ncells, noise, dec


def run_quick():
    t0 = time.perf_counter()
    # Quick mode: eps = 0.15 only at (0.5, 0.5) (needed for the printed eps015 value);
    # eps = 0.50 at all 4 noise points x 3 rules (cheap, and needed for control C3).
    tasks = [{"rule": r, "d": d, "o": o} for r in RULES for (d, o) in QUICK_POINTS]
    tasks += [{"rule": r, "d": d, "o": o, "eps": 0.50} for r in RULES for (d, o) in NOISE_POINTS]
    tasks += [{"rule": r, "d": 0.5, "o": 0.5, "eps": 0.15} for r in RULES]
    res = run_cells(tasks, 2)  # one pool for all quick systems
    main_cells = [c for c in res if not c["decoupled_h"] and abs(c["eps"] - DEFAULT_EPS) < 1e-12]
    main = {(c["rule"], c["d"], c["o"]): c for c in main_cells}
    noise = {key(c): c for c in res if not c["decoupled_h"]}
    # The decoupled control depends on the rule only through nodes that no longer depend on H;
    # it is evaluated once per rule inside the audit pool below.
    dec = {}
    bk = {key(c): c for c in main_cells}
    audit = run_pyphi_audit(None, quick=True, bk=bk)
    dec = audit.pop("_quick_decoupled")
    controls = check_controls(dec, audit["probes"]["relabeling_d05_o05"], control_c3(list(noise.values())))
    for line in quick_lines(main, noise, controls, audit):
        print(line)
    print(f"QUICK OK ({time.perf_counter() - t0:.2f}s)")


CSV_FIELDS = ["rule", "d", "o", "eps", "pos_system_states", "whole_phi_max", "whole_phi_min", "whole_pos_states",
              "whole_phi_mean_pos", "whole_phi_mean_clamped", "h_in_top_rate", "whole_unique_rate", "hb_unique_rate",
              "bga_or_ga_unique_rate", "tie_state_count", "neg_sia_count", "min_neg_sia", "elapsed_s"]


def strip(c):
    return {k: v for k, v in c.items() if k not in ("cm",)}


def run_full(jobs=2):
    t0 = time.perf_counter()
    RESULTS_DIR.mkdir(parents=True, exist_ok=True)
    pts = [(d, o) for d in D_GRID for o in O_GRID]
    main_cells, main, ncells, noise, dec = compute(pts, EPS_SWEEP, jobs)
    t_grid = time.perf_counter() - t0
    bk = {key(c): c for c in main_cells}
    audit = run_pyphi_audit(main_cells + ncells, quick=False, bk=bk)
    controls = check_controls(dec, audit["probes"]["relabeling_d05_o05"], control_c3(list(noise.values())))
    verdicts = score_hypotheses(main, noise, audit)
    elapsed = time.perf_counter() - t0

    allcells = main_cells + ncells + [dict(v, grid="C1_decoupled") for v in dec.values()]
    with open(RESULTS_DIR / "grid_results.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["grid"] + CSV_FIELDS + ["winner_counts"])
        w.writeheader()
        for c in allcells:
            row = {k: c.get(k) for k in CSV_FIELDS}
            row["grid"] = c.get("grid", "main" if abs(c["eps"] - DEFAULT_EPS) < 1e-12 and not c["decoupled_h"] else "noise")
            if c["decoupled_h"]:
                row["grid"] = "C1_decoupled"
            row["winner_counts"] = json.dumps(c["winner_counts"], sort_keys=True)
            w.writerow(row)
    total_sia = sum(c["sia_calls"] for c in allcells)
    summary = {"study": "smart_grid_prosumer_vpp_triad_n4", "elapsed_s": elapsed, "grid_elapsed_s": t_grid, "jobs": jobs,
               "main_cells": len(main_cells), "noise_cells_extra": len(ncells), "decoupled_cells": len(dec),
               "total_systems": len(allcells), "total_sia_calls": total_sia,
               "controls": controls, "verdicts": verdicts,
               "decoupled_controls": {r: strip(c) for r, c in dec.items()},
               "cells": [strip(c) for c in main_cells], "noise_cells": [strip(c) for c in ncells]}
    (RESULTS_DIR / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")
    (RESULTS_DIR / "pyphi_audit.json").write_text(json.dumps(audit, indent=2) + "\n")
    for line in quick_lines(main, noise, controls, audit):
        print(line)
    print(f"FULL RUN COMPLETE in {elapsed:.1f}s (grid {t_grid:.1f}s; {len(allcells)} systems, {total_sia} sia calls)")
    print("Tally: " + ", ".join(f"{k} {v['verdict']}" for k, v in verdicts.items()))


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
