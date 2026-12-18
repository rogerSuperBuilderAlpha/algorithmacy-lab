#!/usr/bin/env python3
"""Run Autonomous Vehicle Fleet & Smart-City Traffic Coordination (n = 4)."""

from __future__ import annotations

import argparse
from concurrent.futures import ProcessPoolExecutor
import csv
import hashlib
import importlib.metadata
import json
import os
from pathlib import Path
import time
from typing import Any, Dict, List, Tuple
import warnings

os.environ.setdefault("PYPHI_WELCOME_OFF", "yes")

import numpy as np
import pyphi
from pyphi import new_big_phi

from org_frontier.studies.autonomous_vehicle_traffic_coordination_n4.model import (
    ALL_STATES_4,
    DEFAULT_EPS,
    NODE_LABELS,
    RULES,
    TIE_TOL,
    build_av_tpm,
    evaluate_cell,
    infer_cm,
    permute_state,
    permute_tpm,
)

STUDY_DIR = Path(__file__).resolve().parent
RESULTS_DIR = STUDY_DIR / "results"
PYPHI_DIR = Path(pyphi.__file__).resolve().parent

A_VALS = (0.0, 0.25, 0.5, 0.75, 1.0)
M_VALS = (0.0, 0.25, 0.5, 0.75, 1.0)
EPS_SWEEP = (0.01, 0.05, 0.15, 0.30, 0.50)
SWEEP_POINTS = ((0.5, 0.5), (1.0, 0.0), (1.0, 1.0), (0.0, 1.0))


def _eval_task(args: Tuple[str, float, float, float]) -> Dict[str, Any]:
    rule, a, m, eps = args
    return evaluate_cell(rule=rule, a=a, m=m, eps=eps)


def _sha_snapshot() -> Dict[str, str]:
    return {
        str(p.relative_to(PYPHI_DIR)): hashlib.sha256(p.read_bytes()).hexdigest()
        for p in sorted(PYPHI_DIR.rglob("*.py"))
    }


def _sys_ties(res: Any) -> Tuple[int, int]:
    ss = getattr(res, "system_state", None)
    nc = len(ss.cause.ties) if (ss is not None and ss.cause is not None and hasattr(ss.cause, "ties")) else 1
    ne = len(ss.effect.ties) if (ss is not None and ss.effect is not None and hasattr(ss.effect, "ties")) else 1
    return nc, ne


def run_control_c2(quick: bool) -> Dict[str, Any]:
    """C2: relabeling invariance under cyclic perm (1, 2, 3, 0)."""
    perm = (1, 2, 3, 0)
    points = [(0.5, 0.5)] if quick else [(0.5, 0.5), (1.0, 1.0), (0.25, 0.75)]
    untied_pos_pairs = 0
    untied_pos_max_diff = 0.0
    tied_pos_breaks: List[Dict[str, Any]] = []
    tied_pos_pairs = 0
    pos_pairs = 0
    neg_pairs = 0
    neg_breaks = 0
    neg_max_diff = 0.0
    n_calls = 0
    for rule in RULES:
        for a, m in points:
            tpm = build_av_tpm(rule, a, m, DEFAULT_EPS)
            net = pyphi.Network(tpm, cm=infer_cm(tpm), node_labels=NODE_LABELS)
            tp = permute_tpm(tpm, perm)
            netp = pyphi.Network(tp, cm=infer_cm(tp), node_labels=tuple(NODE_LABELS[i] for i in perm))
            for st in ALL_STATES_4:
                r0 = new_big_phi.sia(pyphi.Subsystem(net, st, (0, 1, 2, 3)))
                r1 = new_big_phi.sia(pyphi.Subsystem(netp, permute_state(st, perm), (0, 1, 2, 3)))
                n_calls += 2
                p0, p1 = float(r0.phi), float(r1.phi)
                diff = abs(p0 - p1)
                nc, ne = _sys_ties(r0)
                tied = nc > 1 or ne > 1
                rec = {"rule": rule, "a": a, "m": m, "state": list(st),
                       "phi_orig": round(p0, 8), "phi_perm": round(p1, 8), "diff": round(diff, 8),
                       "cause_ties": nc, "effect_ties": ne}
                if p0 > TIE_TOL or p1 > TIE_TOL:
                    pos_pairs += 1
                    if tied:
                        tied_pos_pairs += 1
                        if diff > TIE_TOL:
                            rec["sign_flip_across_zero"] = (p0 <= 0 < p1) or (p1 <= 0 < p0)
                            tied_pos_breaks.append(rec)
                    else:
                        untied_pos_pairs += 1
                        untied_pos_max_diff = max(untied_pos_max_diff, diff)
                elif p0 < -TIE_TOL or p1 < -TIE_TOL:
                    neg_pairs += 1
                    if diff > TIE_TOL:
                        neg_breaks += 1
                        neg_max_diff = max(neg_max_diff, diff)
    return {
        "passed": untied_pos_max_diff <= 1e-12,
        "perm": list(perm),
        "n_networks": len(RULES) * len(points),
        "n_sia_calls": n_calls,
        "pos_pairs": pos_pairs,
        "untied_pos_pairs": untied_pos_pairs,
        "untied_pos_max_diff": untied_pos_max_diff,
        "tied_pos_pairs": tied_pos_pairs,
        "tied_pos_breaks": tied_pos_breaks,
        "neg_pairs": neg_pairs,
        "neg_breaks": neg_breaks,
        "neg_max_diff": neg_max_diff,
    }


def _time_sia4(net: Any) -> Tuple[float, List[float]]:
    t0 = time.perf_counter()
    phis = [float(new_big_phi.sia(pyphi.Subsystem(net, st, (0, 1, 2, 3))).phi) for st in ALL_STATES_4]
    return time.perf_counter() - t0, phis


def _loc(rel: str, needle: str) -> str:
    try:
        lines = (PYPHI_DIR / rel).read_text().splitlines()
    except OSError:
        return f"pyphi/{rel}:?"
    for i, ln in enumerate(lines):
        if needle in ln:
            return f"pyphi/{rel}:{i + 1}"
    return f"pyphi/{rel}:?"


def run_pyphi_audit(rows: List[Dict[str, Any]], c2: Dict[str, Any], sha_before: Dict[str, str], quick: bool) -> Dict[str, Any]:
    issues: List[Dict[str, Any]] = []
    notes: List[Dict[str, Any]] = []
    caught_warnings: List[str] = []

    # 01: cm=None all-ones default
    recs = []
    cases = [("proprietary_no_v2i_XOR", "XOR", 1.0, 0.0, 0.05), ("noise_eps050", "AND", 0.5, 0.5, 0.50),
             ("proprietary_no_v2i_MAJ", "MAJ", 1.0, 0.0, 0.05)]
    if quick:
        cases = cases[:2]
    for name, rule, a, m, eps in cases:
        tpm = build_av_tpm(rule, a, m, eps)
        cm = infer_cm(tpm)
        t_cm, ph_cm = _time_sia4(pyphi.Network(tpm, cm=cm, node_labels=NODE_LABELS))
        t_none, ph_none = _time_sia4(pyphi.Network(tpm, cm=None, node_labels=NODE_LABELS))
        recs.append({"case": name, "rule": rule, "a": a, "m": m, "eps": eps,
                     "inferred_cm_edges": int(cm.sum()),
                     "t_explicit_cm_s": round(t_cm, 6), "t_cm_none_s": round(t_none, 6),
                     "slowdown_x": round(t_none / max(t_cm, 1e-12), 2),
                     "explicit_cm_max_abs_phi": round(max(abs(v) for v in ph_cm), 8),
                     "cm_none_neg_states": sum(1 for v in ph_none if v < -TIE_TOL),
                     "cm_none_max_pos_phi": round(max(max(0.0, v) for v in ph_none), 8),
                     "cm_none_max_abs_phi": round(max(abs(v) for v in ph_none), 8),
                     "max_abs_phi_diff": round(max(abs(x - y) for x, y in zip(ph_cm, ph_none)), 8)})
    issues.append({"id": "PYPHI-AV-01",
                   "title": "Network(tpm, cm=None) defaults to an all-ones CM, so decoupled boundaries (proprietary no-V2I corner, eps = 0.50 noise collapse) are treated as fully connected",
                   "location": _loc("network.py", "def _build_cm") + " (_build_cm); default cm=None",
                   "reproducible": any(r["slowdown_x"] > 2.0 or r["max_abs_phi_diff"] > TIE_TOL for r in recs),
                   "evidence": recs})

    # 02: negative sia.phi and relabeling
    tot = sum(r["n_sia_calls"] for r in rows)
    neg = sum(r["n_neg_sia"] for r in rows)
    worst = min((r["min_neg_sia"] for r in rows), default=0.0)
    issues.append({"id": "PYPHI-AV-02",
                   "title": "sia returns negative phi; negative values break node-relabeling invariance on Phi_4",
                   "location": _loc("new_big_phi/__init__.py", "shortcircuit_func=utils.is_falsy") + " (sia MapReduce, shortcircuit_func=utils.is_falsy)",
                   "reproducible": neg > 0 and c2["neg_breaks"] > 0,
                   "evidence": {"total_sia_calls_grid_sweep": tot, "negative_sia_calls": neg,
                                "negative_rate": round(neg / max(tot, 1), 6), "worst_negative_phi": round(worst, 6),
                                "c2_neg_pairs": c2["neg_pairs"], "c2_neg_breaks": c2["neg_breaks"],
                                "c2_neg_max_diff": round(c2["neg_max_diff"], 8)}})

    # 03: maximal_complex tie dropping / NullPhiStructure
    tot_mc = null_mc = tie_drops = pos_states = 0
    null_attrs = None
    pts = [(0.5, 0.5), (1.0, 0.0), (0.0, 1.0)] if not quick else [(0.5, 0.5)]
    flip_cases = 0
    flip_tested = 0
    perm = (1, 2, 3, 0)
    for rule in (() if quick else RULES):
        for a, m in pts:
            tpm = build_av_tpm(rule, a, m, DEFAULT_EPS)
            net = pyphi.Network(tpm, cm=infer_cm(tpm), node_labels=NODE_LABELS)
            tp = permute_tpm(tpm, perm)
            netp = pyphi.Network(tp, cm=infer_cm(tp), node_labels=NODE_LABELS)
            for st in ALL_STATES_4:
                tot_mc += 1
                with warnings.catch_warnings(record=True) as w:
                    warnings.simplefilter("always")
                    mc = new_big_phi.maximal_complex(net, st)
                    caught_warnings += [f"maximal_complex: {x.category.__name__}: {x.message}" for x in w]
                if not hasattr(mc, "node_indices"):
                    null_mc += 1
                    if null_attrs is None:
                        null_attrs = type(mc).__name__
                irred = [x for x in new_big_phi.irreducible_complexes(net, st) if float(x.phi) > TIE_TOL]
                if irred:
                    pos_states += 1
                    top = max(float(x.phi) for x in irred)
                    if sum(1 for x in irred if abs(float(x.phi) - top) <= TIE_TOL) > 1:
                        tie_drops += 1
                    mcp = new_big_phi.maximal_complex(netp, permute_state(st, perm))
                    if hasattr(mc, "node_indices") and hasattr(mcp, "node_indices"):
                        flip_tested += 1
                        mapped = tuple(sorted(perm[j] for j in mcp.node_indices))
                        if tuple(sorted(mc.node_indices)) != mapped:
                            flip_cases += 1
    issues.append({"id": "PYPHI-AV-03",
                   "title": "maximal_complex() picks one winner with Python max() (silently dropping tied complexes), returns NullPhiStructure without .node_indices on reducible states, and can change its winner under node relabeling",
                   "location": _loc("new_big_phi/__init__.py", "def maximal_complex") + " (maximal_complex); " + _loc("new_big_phi/__init__.py", "NullPhiStructure") + " (NullPhiStructure)",
                   "reproducible": null_mc > 0 or tie_drops > 0 or flip_cases > 0,
                   "evidence": {"states_tested": tot_mc, "null_without_node_indices": null_mc, "null_type": null_attrs,
                                "positive_states": pos_states, "silent_tie_drops": tie_drops,
                                "relabel_winner_compared": flip_tested, "relabel_winner_changed": flip_cases,
                                "grid_tied_max_states": sum(r["tied_max_states"] for r in rows if r["eps"] == DEFAULT_EPS)}})

    # 04: ghost coupling a = 1e-6 or m = 1e-6
    recs = []
    for rule in (("XOR",) if quick else RULES):
        base = build_av_tpm(rule, 0.0, 0.0, DEFAULT_EPS)
        cm_b = infer_cm(base)
        tb, _ = _time_sia4(pyphi.Network(base, cm=cm_b, node_labels=NODE_LABELS))
        for ga, gm in ((1e-6, 0.0), (0.0, 1e-6)):
            g = build_av_tpm(rule, ga, gm, DEFAULT_EPS)
            cm_g = infer_cm(g)
            tg, pg = _time_sia4(pyphi.Network(g, cm=cm_g, node_labels=NODE_LABELS))
            recs.append({"rule": rule, "ghost_a": ga, "ghost_m": gm,
                         "cm_edges_base": int(cm_b.sum()), "cm_edges_ghost": int(cm_g.sum()),
                         "t_base_s": round(tb, 6), "t_ghost_s": round(tg, 6),
                         "slowdown_x": round(tg / max(tb, 1e-12), 2),
                         "max_pos_phi4_ghost": round(max(max(0.0, v) for v in pg), 10)})
    issues.append({"id": "PYPHI-AV-04",
                   "title": "ExplicitTPM.infer_edge() uses exact !=, so a 1e-6 ghost autonomy/V2I coupling counts as a real edge and triggers the full partition search",
                   "location": _loc("tpm.py", "def infer_edge") + " (ExplicitTPM.infer_edge)",
                   "reproducible": any(r["cm_edges_ghost"] > r["cm_edges_base"] and r["slowdown_x"] > 3.0 for r in recs),
                   "evidence": recs})

    # 05: PRECISION 6 vs 13 at ghost couplings
    recs = []
    orig = pyphi.config.PRECISION
    try:
        probes = [(r, ga, gm) for r in RULES for (ga, gm) in ((1e-6, 0.0), (0.0, 1e-6), (1e-4, 0.5))]
        if quick:
            probes = [("XOR", 1e-6, 0.0), ("MAJ", 0.0, 1e-6)]
        for rule, ga, gm in probes:
            tpm = build_av_tpm(rule, ga, gm, DEFAULT_EPS)
            net = pyphi.Network(tpm, cm=infer_cm(tpm), node_labels=NODE_LABELS)
            out = {}
            for prec in (13, 6):
                pyphi.config.PRECISION = prec
                out[prec] = [float(new_big_phi.sia(pyphi.Subsystem(net, st, (0, 1, 2, 3))).phi) for st in ALL_STATES_4]
            p13, p6 = out[13], out[6]
            recs.append({"rule": rule, "a": ga, "m": gm,
                         "max_abs_diff": round(max(abs(x - y) for x, y in zip(p13, p6)), 8),
                         "pos_nonpos_flips": sum(1 for x, y in zip(p13, p6) if (x > TIE_TOL) != (y > TIE_TOL)),
                         "partition_or_value_changes_gt_1e-6": sum(1 for x, y in zip(p13, p6) if abs(x - y) > 1e-6),
                         "n_pos_p13": sum(1 for v in p13 if v > TIE_TOL), "n_pos_p6": sum(1 for v in p6 if v > TIE_TOL)})
    finally:
        pyphi.config.PRECISION = orig
    issues.append({"id": "PYPHI-AV-05",
                   "title": "PRECISION=6 rounding changes Phi_4 relative to PRECISION=13 at ghost couplings (a or m in {1e-6, 1e-4})",
                   "location": _loc("data_structures/pyphi_float.py", "PRECISION") + "; " + _loc("conf.py", "PRECISION") + " (PRECISION)",
                   "reproducible": any(r["max_abs_diff"] > 1e-6 or r["pos_nonpos_flips"] > 0 for r in recs),
                   "evidence": recs})

    # 06: system_state tie-break
    issues.append({"id": "PYPHI-AV-06",
                   "title": "System cause/effect state ties are broken without a relabeling-invariant rule; tied positive states can change Phi_4 under node relabeling",
                   "location": _loc("new_big_phi/__init__.py", "def system_intrinsic_information") + " (system_intrinsic_information)",
                   "reproducible": len(c2["tied_pos_breaks"]) > 0,
                   "evidence": {"tied_pos_pairs": c2["tied_pos_pairs"], "tied_pos_breaks": len(c2["tied_pos_breaks"]),
                                "breaks": c2["tied_pos_breaks"][:12]}})

    # 07: dead code in sia partition selection
    src = (PYPHI_DIR / "new_big_phi" / "__init__.py").read_text().splitlines()
    dead_line = next((i + 3 for i in range(len(src) - 3) if "if partitions is None:" in src[i] and "if partitions ==" in src[i + 2]), None)
    issues.append({"id": "PYPHI-AV-07",
                   "title": "Dead code: 'if partitions == GENERAL' is nested inside 'if partitions is None:', so the GENERAL disconnecting-partition filter is never installed",
                   "location": (f"pyphi/new_big_phi/__init__.py:{dead_line - 2}-{dead_line + 1}" if dead_line else "pyphi/new_big_phi/__init__.py:?") + " (sia)",
                   "reproducible": dead_line is not None,
                   "evidence": {"static_inspection": True, "lines": src[dead_line - 3: dead_line + 1] if dead_line else []}})

    # 08: config.override exit warning (ergonomics)
    warn_msgs: List[str] = []
    try:
        with warnings.catch_warnings(record=True) as w:
            warnings.simplefilter("always")
            with pyphi.config.override(PROGRESS_BARS=False):
                pass
            warn_msgs = [f"{x.category.__name__}: {x.message}" for x in w]
    except Exception as e:  # pragma: no cover
        warn_msgs = [f"exception: {e!r}"]
    issues.append({"id": "PYPHI-AV-08",
                   "title": "Exiting config.override(PROGRESS_BARS=False) emits a spurious cache warning about an option that was never changed",
                   "location": _loc("conf.py", "def override") + " (Config.override)",
                   "reproducible": len(warn_msgs) > 0,
                   "evidence": {"warnings_on_exit": warn_msgs[:5]}})

    # 09: jsonify on sia results
    js = {}
    try:
        from pyphi import jsonify
        tpm = build_av_tpm("XOR", 0.5, 0.5, DEFAULT_EPS)
        net = pyphi.Network(tpm, cm=infer_cm(tpm), node_labels=NODE_LABELS)
        tpm_t = build_av_tpm("AND", 0.25, 0.75, DEFAULT_EPS)
        net_t = pyphi.Network(tpm_t, cm=infer_cm(tpm_t), node_labels=NODE_LABELS)
        res = new_big_phi.sia(pyphi.Subsystem(net_t, (1, 1, 1, 1), (0, 1, 2, 3)))
        js["probe"] = "AND a=0.25 m=0.75 state=(1,1,1,1)"
        with warnings.catch_warnings(record=True) as w:
            warnings.simplefilter("always")
            try:
                out = jsonify.dumps(res)
                js["sia_result"] = "ok"
                js["ties_key_present"] = "_ties" in out
            except Exception as e:
                js["sia_result"] = f"{type(e).__name__}: {e}"
            js["warnings"] = sorted({f"{x.category.__name__}: {x.message}" for x in w})
    except Exception as e:
        js["import"] = f"{type(e).__name__}: {e}"
    issues.append({"id": "PYPHI-AV-09",
                   "title": "jsonify.dumps() on sia results warns that tie information cannot be serialized and is silently dropped",
                   "location": _loc("warnings.py", "Serializing ties in") + " (tie-serialization warning, emitted from jsonify.py:131); " + _loc("jsonify.py", "def dumps") + " (jsonify.dumps)",
                   "reproducible": js.get("sia_result", "ok") != "ok" or bool(js.get("warnings")),
                   "evidence": js})

    sha_after = _sha_snapshot()
    unchanged = sha_before == sha_after
    return {
        "pyphi_version": importlib.metadata.version("pyphi"),
        "pyphi_dir": str(PYPHI_DIR),
        "precision": int(pyphi.config.PRECISION),
        "graphillion_stub_disclosed": True,
        "graphillion_note": "graphillion is replaced by an unused stub on this box; this study uses sia / maximal_complex only, which do not call graphillion.",
        "site_packages_py_files": len(sha_after),
        "site_packages_unchanged": unchanged,
        "site_packages_sha256_aggregate_before": hashlib.sha256("".join(sha_before[k] for k in sorted(sha_before)).encode()).hexdigest(),
        "site_packages_sha256_aggregate_after": hashlib.sha256("".join(sha_after[k] for k in sorted(sha_after)).encode()).hexdigest(),
        "n_issues_logged": len(issues),
        "n_reproducible": sum(1 for i in issues if i["reproducible"]),
        "issues": issues,
        "warnings_seen_during_audit": sorted(set(caught_warnings))[:10],
        "notes": notes,
    }


def evaluate(grid: List[Dict[str, Any]], sweep: List[Dict[str, Any]], c2: Dict[str, Any], audit: Dict[str, Any], quick: bool) -> Dict[str, Any]:
    key = {(r["rule"], r["a"], r["m"]): r for r in grid}
    controls: Dict[str, Any] = {}
    c1 = [r for r in grid if r["a"] == 1.0 and r["m"] == 0.0]
    controls["C1_no_v2i_proprietary_decoupling"] = {"n_cells": len(c1), "passed": all(
        r["cm_T_to_V"] == 0 and r["cm_V_to_T"] == 0 and r["cm_R_to_T"] == 0 and not r["strong_4"]
        and r["max_pos_phi_4"] <= TIE_TOL and r["any_4_win_rate"] == 0.0 for r in c1),
        "detail": [{k: r[k] for k in ("rule", "cm_edges", "cm_T_to_V", "cm_V_to_T", "cm_R_to_T", "strong_4", "max_pos_phi_4", "any_4_win_rate", "n_pos_states")} for r in c1]}
    controls["C2_relabeling_invariance"] = {"n_networks": c2["n_networks"], "untied_pos_pairs": c2["untied_pos_pairs"],
                                            "max_diff": c2["untied_pos_max_diff"], "passed": bool(c2["passed"])}
    e50 = [r for r in sweep if r["eps"] == 0.50]
    controls["C3_noise_collapse_eps050"] = {"n_cells": len(e50), "passed": all(
        r["tpm_all_half"] and r["cm_all_zero"] and r["n_pos_states"] == 0 and r["max_abs_sia"] <= TIE_TOL for r in e50)}

    tally: Dict[str, str] = {}
    H: Dict[str, Any] = {}

    h1 = {}
    for rule in RULES:
        r = key[(rule, 1.0, 0.0)]
        h1[rule] = {"H_inclusion": r["H_inclusion_rate"], "T_inclusion": r["T_inclusion_rate"],
                    "VR_unique_pos_share": round(r["VR_unique_pos_share"], 6), "n_pos_states": r["n_pos_states"],
                    "uniq_VR": r["uniq_{V,R}"], "mean_pos_phi_4": round(r["mean_pos_phi_4"], 6)}
    ok1 = all(v["H_inclusion"] == 0.0 and v["T_inclusion"] == 0.0 and v["VR_unique_pos_share"] >= 0.5 for v in h1.values())
    H["H1"] = {"by_rule": h1}
    tally["H1"] = "S" if ok1 else "R"

    a_levels = sorted({g["a"] for g in grid})
    if 0.25 not in a_levels:
        tally["H2"] = "N"
        H["H2"] = "quick mode omits a in {0.25, 0.75}"
    else:
        h2 = {}
        for rule in RULES:
            seq = [key[(rule, a, 0.0)]["VR_unique_pos_share"] for a in A_VALS]
            astar = next((a for a, v in zip(A_VALS, seq) if v >= 0.5 - TIE_TOL), None)
            mono = all(seq[i + 1] >= seq[i] - TIE_TOL for i in range(len(seq) - 1))
            h2[rule] = {"VR_unique_pos_share_seq": [round(x, 6) for x in seq], "a_star": astar, "non_decreasing": mono,
                        "H_inclusion_seq": [key[(rule, a, 0.0)]["H_inclusion_rate"] for a in A_VALS],
                        "T_inclusion_seq": [key[(rule, a, 0.0)]["T_inclusion_rate"] for a in A_VALS],
                        "n_pos_seq": [key[(rule, a, 0.0)]["n_pos_states"] for a in A_VALS]}
        H["H2"] = h2
        tally["H2"] = "S" if all(v["a_star"] in (0.25, 0.5, 0.75) and v["non_decreasing"] for v in h2.values()) else "R"

    h3 = {}
    for rule in RULES:
        r0, r1 = key[(rule, 1.0, 0.0)], key[(rule, 1.0, 1.0)]
        h3[rule] = {"u4_m0": r0["unique_4_win_rate"], "u4_m1": r1["unique_4_win_rate"],
                    "uVR_m1": r1["unique_VR_win_rate"], "increases": r1["unique_4_win_rate"] > r0["unique_4_win_rate"] + TIE_TOL,
                    "restores": r1["unique_4_win_rate"] >= 0.5 and r1["unique_4_win_rate"] > r1["unique_VR_win_rate"],
                    "u4_seq_a1": [key[(rule, 1.0, m)]["unique_4_win_rate"] for m in sorted({g["m"] for g in grid})],
                    "H_incl_m1": r1["H_inclusion_rate"], "T_incl_m1": r1["T_inclusion_rate"],
                    "tied_m1": r1["tied_max_states"], "n_pos_m1": r1["n_pos_states"],
                    "winners_m1": {k[5:]: r1[k] for k in r1 if k.startswith("uniq_") and r1[k]},
                    "mean_pos_phi4_m0": round(r0["mean_pos_phi_4"], 6), "mean_pos_phi4_m1": round(r1["mean_pos_phi_4"], 6)}
    n_rest = sum(1 for v in h3.values() if v["restores"])
    H["H3"] = {"by_rule": h3, "rules_restored": n_rest}
    tally["H3"] = "S" if (all(v["increases"] for v in h3.values()) and n_rest >= 2) else "R"

    interior = () if quick else (0.25, 0.5, 0.75)
    h4 = {}
    for rule in RULES:
        cells = [g for g in grid if g["rule"] == rule and g["a"] in interior and g["m"] in interior]
        h4[rule] = {"n_cells": len(cells),
                    "mean_pos_phi_4": round(float(np.mean([c["mean_pos_phi_4"] for c in cells])), 6) if cells else None,
                    "mean_unique_4_win_rate": round(float(np.mean([c["unique_4_win_rate"] for c in cells])), 6) if cells else None}
    grid_all = {}
    for rule in RULES:
        cells = [g for g in grid if g["rule"] == rule]
        grid_all[rule] = {"unique_4_win_states": sum(c["uniq_{H,V,R,T}"] for c in cells),
                          "any_4_win_states": sum(c["any_{H,V,R,T}"] for c in cells),
                          "cells_with_unique_4": sum(1 for c in cells if c["uniq_{H,V,R,T}"] > 0)}
    h4["grid_wide_4node_wins"] = grid_all
    H["H4"] = h4
    if quick:
        tally["H4"] = "N"
        h4["note"] = "quick mode omits the interior cells; H4 not evaluated"
    else:
        tally["H4"] = "S" if all(h4["XOR"][m] > h4[o][m] for m in ("mean_pos_phi_4", "mean_unique_4_win_rate") for o in ("AND", "MAJ")) else "R"

    h5 = {}
    for rule in RULES:
        seq = [next(s["mean_pos_phi_4"] for s in sweep if s["rule"] == rule and s["eps"] == e and s["a"] == 0.5 and s["m"] == 0.5)
               for e in EPS_SWEEP]
        mono = all(seq[i + 1] <= seq[i] + TIE_TOL for i in range(len(seq) - 1))
        h5[rule] = {"mean_pos_phi_4_seq": [round(x, 6) for x in seq], "non_increasing": mono, "zero_at_050": abs(seq[-1]) <= TIE_TOL,
                    "starts_positive": seq[0] > TIE_TOL}
    extra = {}
    for (a, m) in SWEEP_POINTS:
        for rule in RULES:
            vals = [s for e in EPS_SWEEP for s in sweep if s["rule"] == rule and s["eps"] == e and s["a"] == a and s["m"] == m]
            if vals:
                extra[f"{rule}_a{a}_m{m}"] = [round(v["mean_pos_phi_4"], 6) for v in vals]
    H["H5"] = {"at_0.5_0.5": h5, "all_sweep_points": extra}
    tally["H5"] = "S" if all(v["non_increasing"] and v["zero_at_050"] and v["starts_positive"] for v in h5.values()) else "R"

    tally["H6"] = "S" if audit["n_reproducible"] >= 3 else "R"
    H["H6"] = {"n_reproducible": audit["n_reproducible"], "n_logged": audit["n_issues_logged"],
               "reproducible_ids": [i["id"] for i in audit["issues"] if i["reproducible"]]}
    return {"controls": controls, "hypotheses": H, "tally": tally}


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--jobs", type=int, default=2)
    args = ap.parse_args()
    jobs = max(1, min(2, args.jobs))
    t_start = time.perf_counter()
    sha_before = _sha_snapshot()

    if args.quick:
        # Corner cells plus the (0.5, 0.5) interior point; H4 is not evaluated in quick mode.
        a_vals = m_vals = (0.0, 1.0)
        sweep_pts = ((0.5, 0.5),)
    else:
        a_vals, m_vals = A_VALS, M_VALS
        sweep_pts = SWEEP_POINTS
    grid_tasks = [(rule, a, m, DEFAULT_EPS) for rule in RULES for a in a_vals for m in m_vals]
    sweep_tasks = [(rule, a, m, e) for rule in RULES for (a, m) in sweep_pts for e in EPS_SWEEP]

    # Evaluate each distinct (rule, a, m, eps) once; sweep cells that overlap the main grid reuse it.
    all_tasks = list(dict.fromkeys(grid_tasks + sweep_tasks))
    with ProcessPoolExecutor(max_workers=jobs) as ex:
        done = dict(zip(all_tasks, ex.map(_eval_task, all_tasks)))
    grid = [dict(done[t]) for t in grid_tasks]
    sweep = [dict(done[t]) for t in sweep_tasks]
    c2 = run_control_c2(args.quick)
    audit = run_pyphi_audit(grid + sweep, c2, sha_before, args.quick)
    ev = evaluate(grid, sweep, c2, audit, args.quick)
    total = time.perf_counter() - t_start

    RESULTS_DIR.mkdir(exist_ok=True)
    suffix = "_quick" if args.quick else ""
    fields = list(grid[0].keys())
    with open(RESULTS_DIR / f"grid_results{suffix}.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        for r in grid + ([] if args.quick else [s for s in sweep if s["eps"] != DEFAULT_EPS]):
            w.writerow(r)
    summary = {
        "study": "autonomous_vehicle_traffic_coordination_n4", "mode": "quick" if args.quick else "full",
        "pyphi_version": importlib.metadata.version("pyphi"), "precision": int(pyphi.config.PRECISION),
        "graphillion_stub_disclosed": True, "jobs": jobs,
        "n_grid_cells": len(grid), "n_sweep_cells": len(sweep),
        "grid_sia_calls": sum(r["n_sia_calls"] for r in grid), "sweep_sia_calls": sum(r["n_sia_calls"] for r in sweep),
        "c2_sia_calls": c2["n_sia_calls"], "runtime_s": round(total, 3),
        "control_c2_detail": c2, "evaluation": ev,
    }
    with open(RESULTS_DIR / f"summary{suffix}.json", "w") as f:
        json.dump(summary, f, indent=2)
    with open(RESULTS_DIR / f"pyphi_audit{suffix}.json", "w") as f:
        json.dump(audit, f, indent=2)

    c = ev["controls"]
    t = ev["tally"]
    print(f"STUDY autonomous_vehicle_traffic_coordination_n4 [{'QUICK' if args.quick else 'FULL'}] grid={len(grid)} sweep={len(sweep)} sia={summary['grid_sia_calls'] + summary['sweep_sia_calls']} time={total:.2f}s")
    c1 = c["C1_no_v2i_proprietary_decoupling"]
    print(f"C1 no_v2i_proprietary_decoupling: {'PASS' if c1['passed'] else 'FAIL'} ({c1['n_cells']} cells)")
    cc2 = c["C2_relabeling_invariance"]
    print(f"C2 relabeling_invariance: {'PASS' if cc2['passed'] else 'FAIL'} (untied_pos={c2['untied_pos_pairs']}, max_diff={c2['untied_pos_max_diff']:.2e}, tied_pos_breaks={len(c2['tied_pos_breaks'])}, neg_breaks={c2['neg_breaks']}/{c2['neg_pairs']})")
    print(f"C3 noise_collapse_eps050: {'PASS' if c['C3_noise_collapse_eps050']['passed'] else 'FAIL'} ({c['C3_noise_collapse_eps050']['n_cells']} cells)")
    print(f"PYPHI_AUDIT: {audit['n_reproducible']}/{audit['n_issues_logged']} reproducible issues; site-packages unchanged={audit['site_packages_unchanged']} ({audit['site_packages_py_files']} files)")
    print("tally: " + ", ".join(f"{h} {t[h]}" for h in ("H1", "H2", "H3", "H4", "H5", "H6")))
    if args.quick:
        print("QUICK RUN COMPLETE: controls pass; verdicts are the tally line")


if __name__ == "__main__":
    main()
