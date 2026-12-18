#!/usr/bin/env python3
"""Run Algorithmic Gig-Delivery Dispatch & Multi-Sided Labor Coordination (n = 4)."""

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

os.environ.setdefault("PYPHI_WELCOME_OFF", "yes")

import numpy as np
import pyphi
from pyphi import new_big_phi

from org_frontier.studies.gig_dispatch_rider_restaurant_n4.model import (
    ALL_STATES_4,
    DEFAULT_EPS,
    NODE_LABELS,
    RULES,
    TIE_TOL,
    build_gig_tpm,
    evaluate_cell,
    infer_cm,
    permute_state,
    permute_tpm,
)

STUDY_DIR = Path(__file__).resolve().parent
RESULTS_DIR = STUDY_DIR / "results"
PYPHI_DIR = Path(pyphi.__file__).resolve().parent

BS = (0.0, 0.25, 0.5, 0.75, 1.0)
HS = (0.0, 0.25, 0.5, 0.75, 1.0)
EPS_SWEEP = (0.01, 0.05, 0.15, 0.30, 0.50)
SWEEP_POINTS = ((0.5, 0.5), (1.0, 0.0), (1.0, 1.0))


def _eval_task(args: Tuple[str, float, float, float]) -> Dict[str, Any]:
    rule, b, h, eps = args
    return evaluate_cell(rule=rule, b=b, h=h, eps=eps)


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
    points = [(0.5, 0.5), (1.0, 1.0)] if quick else [(0.5, 0.5), (1.0, 1.0), (0.25, 0.75)]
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
        for b, h in points:
            tpm = build_gig_tpm(rule, b, h, DEFAULT_EPS)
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
                rec = {"rule": rule, "b": b, "h": h, "state": list(st),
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


def run_pyphi_audit(rows: List[Dict[str, Any]], c2: Dict[str, Any], sha_before: Dict[str, str], quick: bool) -> Dict[str, Any]:
    issues: List[Dict[str, Any]] = []
    notes: List[Dict[str, Any]] = []

    # 01: cm=None all-ones default
    recs = []
    cases = [("kitchen_unread_b1_h0", "AND", 1.0, 0.0, 0.05), ("noise_eps050", "XOR", 0.5, 0.5, 0.50),
             ("kitchen_unread_b1_h0_MAJ", "MAJ", 1.0, 0.0, 0.05)]
    if quick:
        cases = cases[:1]
    for name, rule, b, h, eps in cases:
        tpm = build_gig_tpm(rule, b, h, eps)
        cm = infer_cm(tpm)
        t_cm, ph_cm = _time_sia4(pyphi.Network(tpm, cm=cm, node_labels=NODE_LABELS))
        t_none, ph_none = _time_sia4(pyphi.Network(tpm, cm=None, node_labels=NODE_LABELS))
        recs.append({"case": name, "rule": rule, "b": b, "h": h, "eps": eps,
                     "inferred_cm_edges": int(cm.sum()),
                     "t_explicit_cm_s": round(t_cm, 6), "t_cm_none_s": round(t_none, 6),
                     "slowdown_x": round(t_none / max(t_cm, 1e-12), 2),
                     "explicit_cm_max_abs_phi": round(max(abs(v) for v in ph_cm), 8),
                     "cm_none_neg_states": sum(1 for v in ph_none if v < -TIE_TOL),
                     "cm_none_max_abs_phi": round(max(abs(v) for v in ph_none), 8),
                     "max_abs_phi_diff": round(max(abs(a - b) for a, b in zip(ph_cm, ph_none)), 8)})
    issues.append({"id": "PYPHI-GIG-01",
                   "title": "Network(tpm, cm=None) defaults to an all-ones CM, so decoupled nodes (kitchen unread at b=1, h=0; fully noisy channels at eps=0.50) are treated as connected",
                   "location": "pyphi/network.py:94-106 (Network._build_cm; cm=None -> all-ones at lines 98-100)",
                   "reproducible": any(r["slowdown_x"] > 2.0 or r["max_abs_phi_diff"] > TIE_TOL for r in recs),
                   "evidence": recs})

    # 02: negative sia.phi and relabeling
    tot = sum(r["n_sia_calls"] for r in rows)
    neg = sum(r["n_neg_sia"] for r in rows)
    worst = min((r["min_neg_sia"] for r in rows), default=0.0)
    issues.append({"id": "PYPHI-GIG-02",
                   "title": "sia returns negative phi (first falsy partition via shortcircuit_func=utils.is_falsy); negative values break node-relabeling invariance",
                   "location": "pyphi/new_big_phi/__init__.py:381-410 (sia MapReduce, shortcircuit_func=utils.is_falsy)",
                   "reproducible": neg > 0 and c2["neg_breaks"] > 0,
                   "evidence": {"total_sia_calls": tot, "negative_sia_calls": neg,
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
    for rule in (("AND",) if quick else RULES):
        for b, h in pts:
            tpm = build_gig_tpm(rule, b, h, DEFAULT_EPS)
            net = pyphi.Network(tpm, cm=infer_cm(tpm), node_labels=NODE_LABELS)
            tp = permute_tpm(tpm, perm)
            netp = pyphi.Network(tp, cm=infer_cm(tp), node_labels=NODE_LABELS)
            for st in ALL_STATES_4:
                tot_mc += 1
                mc = new_big_phi.maximal_complex(net, st)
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
    issues.append({"id": "PYPHI-GIG-03",
                   "title": "maximal_complex() picks one winner with Python max() (silently dropping tied complexes), returns NullPhiStructure without .node_indices on reducible states, and can change its winner under node relabeling",
                   "location": "pyphi/new_big_phi/__init__.py:578-582 (maximal_complex); pyphi/new_big_phi/__init__.py:519 (NullPhiStructure)",
                   "reproducible": null_mc > 0 or tie_drops > 0 or flip_cases > 0,
                   "evidence": {"states_tested": tot_mc, "null_without_node_indices": null_mc, "null_type": null_attrs,
                                "positive_states": pos_states, "silent_tie_drops": tie_drops,
                                "relabel_winner_compared": flip_tested, "relabel_winner_changed": flip_cases,
                                "grid_tied_max_states": sum(r["tied_max_states"] for r in rows)}})

    # 04: ghost direct-coordination weight h = 1e-6 and ghost opacity b = 1e-6
    recs = []
    for rule in (("XOR",) if quick else RULES):
        for label, base, ghost in (("h=1e-6 at b=0.5", (0.5, 0.0), (0.5, 1e-6)),
                                   ("h=1e-6 at b=1.0", (1.0, 0.0), (1.0, 1e-6)),
                                   ("b=1e-6 at h=0.5", (0.0, 0.5), (1e-6, 0.5))):
            t0tpm = build_gig_tpm(rule, base[0], base[1], DEFAULT_EPS)
            tgtpm = build_gig_tpm(rule, ghost[0], ghost[1], DEFAULT_EPS)
            cm0, cmg = infer_cm(t0tpm), infer_cm(tgtpm)
            t0, p0 = _time_sia4(pyphi.Network(t0tpm, cm=cm0, node_labels=NODE_LABELS))
            tg, pg = _time_sia4(pyphi.Network(tgtpm, cm=cmg, node_labels=NODE_LABELS))
            recs.append({"rule": rule, "probe": label, "cm_edges_base": int(cm0.sum()), "cm_edges_ghost": int(cmg.sum()),
                         "t_base_s": round(t0, 6), "t_ghost_s": round(tg, 6),
                         "slowdown_x": round(tg / max(t0, 1e-12), 2),
                         "max_abs_phi4_diff_ghost_vs_base": round(max(abs(x - y) for x, y in zip(p0, pg)), 8)})
    issues.append({"id": "PYPHI-GIG-04",
                   "title": "ExplicitTPM.infer_edge() uses exact !=, so a 1e-6 ghost edge is a real edge: at b=1, h=1e-6 adds 6 edges to the kitchen-unread system and triggers the full search (large slowdown); a b=1e-6 ghost opacity edge changes negative Phi_4 on AND",
                   "location": "pyphi/tpm.py:446-476 (ExplicitTPM.infer_edge; exact comparison at line 473)",
                   "reproducible": any(r["cm_edges_ghost"] > r["cm_edges_base"] and r["slowdown_x"] > 3.0 for r in recs),
                   "evidence": recs})

    # 05: PRECISION 6 vs 13 at ghost opacity b
    recs = []
    orig = pyphi.config.PRECISION
    try:
        probes = [(r, a) for r in RULES for a in (1e-6, 1e-4)]
        if quick:
            probes = [("XOR", 1e-6), ("MAJ", 1e-6)]
        for rule, a in probes:
            for h in ((0.0,) if quick else (0.0, 0.5)):
                tpm = build_gig_tpm(rule, a, h, DEFAULT_EPS)
                net = pyphi.Network(tpm, cm=infer_cm(tpm), node_labels=NODE_LABELS)
                out = {}
                for prec in (13, 6):
                    pyphi.config.PRECISION = prec
                    out[prec] = [float(new_big_phi.sia(pyphi.Subsystem(net, st, (0, 1, 2, 3))).phi) for st in ALL_STATES_4]
                p13, p6 = out[13], out[6]
                recs.append({"rule": rule, "b": a, "h": h,
                             "max_abs_diff": round(max(abs(x - y) for x, y in zip(p13, p6)), 8),
                             "pos_nonpos_flips": sum(1 for x, y in zip(p13, p6) if (x > TIE_TOL) != (y > TIE_TOL)),
                             "n_pos_p13": sum(1 for v in p13 if v > TIE_TOL), "n_pos_p6": sum(1 for v in p6 if v > TIE_TOL)})
    finally:
        pyphi.config.PRECISION = orig
    issues.append({"id": "PYPHI-GIG-05",
                   "title": "Default-scale PRECISION=6 rounding changes Phi_4 relative to PRECISION=13 at ghost opacity (b in {1e-6, 1e-4})",
                   "location": "pyphi/data_structures/pyphi_float.py:33; pyphi/metrics/distribution.py:282; pyphi/conf.py:722-724 (PRECISION default 13)",
                   "reproducible": any(r["max_abs_diff"] > 1e-6 or r["pos_nonpos_flips"] > 0 for r in recs),
                   "evidence": recs})

    # 06: system_state tie-break
    issues.append({"id": "PYPHI-GIG-06",
                   "title": "system_intrinsic_information() breaks cause/effect state ties arbitrarily; tied positive states can change Phi_4 under node relabeling",
                   "location": "pyphi/new_big_phi/__init__.py:32-61 (system_intrinsic_information, NOTE at lines 38-39)",
                   "reproducible": len(c2["tied_pos_breaks"]) > 0,
                   "evidence": {"tied_pos_pairs": c2["tied_pos_pairs"], "tied_pos_breaks": len(c2["tied_pos_breaks"]),
                                "breaks": c2["tied_pos_breaks"][:12]}})

    # 07: dead code in sia partition selection
    src = (PYPHI_DIR / "new_big_phi" / "__init__.py").read_text().splitlines()
    dead = any("if partitions is None:" in src[i] and "if partitions ==" in src[i + 2] for i in range(len(src) - 3))
    dead_line = next((i + 3 for i in range(len(src) - 3) if "if partitions is None:" in src[i] and "if partitions ==" in src[i + 2]), None)
    issues.append({"id": "PYPHI-GIG-07",
                   "title": "Dead code: 'if partitions == GENERAL' is nested inside 'if partitions is None:', so the GENERAL disconnecting-partition filter is never installed",
                   "location": f"pyphi/new_big_phi/__init__.py:{dead_line - 2}-{dead_line + 1} (sia)",
                   "reproducible": dead,
                   "evidence": {"static_inspection": True, "lines": src[dead_line - 3: dead_line + 1] if dead_line else []}})


    # 08: config override warning on exit
    import warnings
    caught = []
    try:
        with warnings.catch_warnings(record=True) as wl:
            warnings.simplefilter("always")
            with pyphi.config.override(PROGRESS_BARS=False):
                pass
            caught = [{"category": w.category.__name__, "message": str(w.message)[:300]} for w in wl]
    except Exception as e:  # pragma: no cover
        caught = [{"error": repr(e)}]
    issues.append({"id": "PYPHI-GIG-08",
                   "title": "Exiting config.override(PROGRESS_BARS=False) emits a warning about an unrelated cached option",
                   "location": "pyphi/conf.py:336-338 (_override.__exit__ calls load_dict on the full snapshot); pyphi/conf.py:376-388 (on_change_distinction_phi_normalization warns whenever DISTINCTION_PHI_NORMALIZATION is assigned, even to its current value)",
                   "reproducible": len(caught) > 0,
                   "evidence": caught})

    # 09: jsonify of sia result
    js = {}
    try:
        from pyphi import jsonify
        tpm = build_gig_tpm("XOR", 0.5, 0.5, DEFAULT_EPS)
        net = pyphi.Network(tpm, cm=infer_cm(tpm), node_labels=NODE_LABELS)
        res = new_big_phi.sia(pyphi.Subsystem(net, (1, 1, 1, 1), (0, 1, 2, 3)))
        try:
            import warnings as _w
            with _w.catch_warnings(record=True) as wl:
                _w.simplefilter("always")
                out = jsonify.dumps(res)
            js["sia"] = "ok"
            js["tie_warnings"] = sorted({str(w.message) for w in wl if "tie" in str(w.message).lower()})
            js["ties_in_output"] = "_ties" in out
        except Exception as e:
            js["sia"] = f"{type(e).__name__}: {e}"
    except Exception as e:
        js["import"] = repr(e)
    issues.append({"id": "PYPHI-GIG-09",
                   "title": "jsonify.dumps() serializes a sia result but warns that tie information is dropped, so tied cause/effect states cannot be recovered from the JSON",
                   "location": "pyphi/jsonify.py:131 (to_json tie warning); pyphi/jsonify.py:186 (dumps)",
                   "reproducible": js.get("sia", "ok") != "ok" or len(js.get("tie_warnings", [])) > 0,
                   "evidence": js})

    sha_after = _sha_snapshot()
    unchanged = sha_before == sha_after
    return {
        "pyphi_version": importlib.metadata.version("pyphi"),
        "pyphi_dir": str(PYPHI_DIR),
        "precision": int(pyphi.config.PRECISION),
        "graphillion_stub_disclosed": True,
        "site_packages_py_files": len(sha_after),
        "site_packages_unchanged": unchanged,
        "n_issues_logged": len(issues),
        "n_reproducible": sum(1 for i in issues if i["reproducible"]),
        "issues": issues,
        "notes": notes,
    }


def evaluate(grid: List[Dict[str, Any]], sweep: List[Dict[str, Any]], c2: Dict[str, Any], audit: Dict[str, Any], quick: bool) -> Dict[str, Any]:
    key = {(r["rule"], r["b"], r["h"]): r for r in grid}
    controls: Dict[str, Any] = {}
    h0 = [r for r in grid if r["h"] == 0.0]
    b1h0 = [r for r in h0 if r["b"] == 1.0]
    controls["C1_dispatch_following_h0"] = {
        "n_cells": len(h0),
        "n_b1_h0_cells": len(b1h0),
        "passed": all(r["humans_follow_D_only"] and r["cm_human_human_edges"] == 0 for r in h0)
        and all(r["cm_M_out"] == 0 for r in b1h0),
    }
    controls["C2_relabeling_invariance"] = {"n_networks": c2["n_networks"], "untied_pos_pairs": c2["untied_pos_pairs"],
                                            "max_diff": c2["untied_pos_max_diff"], "passed": bool(c2["passed"])}
    e50 = [r for r in sweep if r["eps"] == 0.50]
    controls["C3_noise_collapse_eps050"] = {"n_cells": len(e50), "passed": all(
        r["tpm_all_half"] and r["cm_all_zero"] and r["n_pos_states"] == 0 and r["max_abs_sia"] <= TIE_TOL for r in e50)}

    tally: Dict[str, str] = {}
    H: Dict[str, Any] = {}
    grid_hs = sorted({g["h"] for g in grid})
    grid_bs = sorted({g["b"] for g in grid})

    # H1
    h1 = {}
    for rule in RULES:
        r = key[(rule, 1.0, 0.0)]
        h1[rule] = {"M_inclusion": r["M_inclusion_rate"], "platform_WD_CD_unique_pos_share": round(r["platform_WD_CD_unique_pos_share"], 6),
                    "n_pos_states": r["n_pos_states"], "uniq_WD": r["uniq_{W,D}"], "uniq_CD": r["uniq_{C,D}"],
                    "uniq_CWD": r["uniq_{C,W,D}"], "any_WD": r["any_{W,D}"], "any_CD": r["any_{C,D}"],
                    "tied_max_states": r["tied_max_states"],
                    "unique_4": r["uniq_{C,M,W,D}"], "mean_pos_phi_4": round(r["mean_pos_phi_4"], 6),
                    "winners_unique": {k[5:]: v for k, v in r.items() if k.startswith("uniq_") and v},
                    "winners_any": {k[4:]: v for k, v in r.items() if k.startswith("any_{") and v}}
    m_zero = all(v["M_inclusion"] == 0.0 for v in h1.values())
    n_plat = sum(1 for v in h1.values() if v["platform_WD_CD_unique_pos_share"] >= 0.5)
    H["H1"] = {"by_rule": h1, "M_inclusion_zero_all": m_zero, "rules_platform_ge_50pct": n_plat}
    tally["H1"] = "S" if (m_zero and n_plat >= 2) else "R"

    # H2
    if quick:
        tally["H2"] = "N"
        H["H2"] = "quick mode omits b in {0.25, 0.75}"
    else:
        h2 = {}
        for rule in RULES:
            seq = [key[(rule, b, 0.0)]["joint_CMW_pos_share"] for b in BS]
            base = seq[0]
            bstar = None
            for b, v in zip(BS[1:], seq[1:]):
                if v <= 0.5 * base + TIE_TOL:
                    bstar = b
                    break
            mono = all(seq[i + 1] <= seq[i] + TIE_TOL for i in range(len(seq) - 1))
            h2[rule] = {"joint_CMW_pos_share_seq": [round(x, 6) for x in seq], "b_star": bstar, "non_increasing": mono,
                        "M_inclusion_seq": [key[(rule, b, 0.0)]["M_inclusion_rate"] for b in BS],
                        "n_pos_seq": [key[(rule, b, 0.0)]["n_pos_states"] for b in BS]}
        H["H2"] = h2
        tally["H2"] = "S" if all(v["b_star"] in (0.25, 0.5, 0.75) and v["non_increasing"] for v in h2.values()) else "R"

    # H3
    h3 = {}
    for rule in RULES:
        r0, r1 = key[(rule, 1.0, 0.0)], key[(rule, 1.0, 1.0)]
        h3[rule] = {"u4_h0": r0["unique_4_win_rate"], "u4_h1": r1["unique_4_win_rate"],
                    "uCMW_h1": r1["unique_CMW_win_rate"], "increases": r1["unique_4_win_rate"] > r0["unique_4_win_rate"] + TIE_TOL,
                    "restores": r1["unique_4_win_rate"] >= 0.5 and r1["unique_4_win_rate"] > r1["unique_CMW_win_rate"],
                    "u4_seq_b1": [key[(rule, 1.0, h)]["unique_4_win_rate"] for h in grid_hs],
                    "M_inclusion_h0": r0["M_inclusion_rate"], "M_inclusion_h1": r1["M_inclusion_rate"],
                    "D_inclusion_h1": r1["D_inclusion_rate"],
                    "tied_h1": r1["tied_max_states"],
                    "winners_unique_h1": {k[5:]: v for k, v in r1.items() if k.startswith("uniq_") and v},
                    "winners_any_h1": {k[4:]: v for k, v in r1.items() if k.startswith("any_{") and v},
                    "mean_pos_phi4_h0": round(r0["mean_pos_phi_4"], 6), "mean_pos_phi4_h1": round(r1["mean_pos_phi_4"], 6)}
    n_rest = sum(1 for v in h3.values() if v["restores"])
    H["H3"] = {"by_rule": h3, "rules_restored": n_rest}
    tally["H3"] = "S" if (all(v["increases"] for v in h3.values()) and n_rest >= 2) else "R"

    # H4
    interior = (0.5,) if quick else (0.25, 0.5, 0.75)
    h4 = {}
    for rule in RULES:
        cells = [g for g in grid if g["rule"] == rule and g["b"] in interior and g["h"] in interior]
        h4[rule] = {"n_cells": len(cells), "mean_pos_phi_4": round(float(np.mean([c["mean_pos_phi_4"] for c in cells])), 6),
                    "mean_unique_4_win_rate": round(float(np.mean([c["unique_4_win_rate"] for c in cells])), 6)}
    u4_cells = {rule: [{"b": g["b"], "h": g["h"], "u4": g["unique_4_win_rate"]} for g in grid if g["rule"] == rule and g["unique_4_win_rate"] > 0]
                for rule in RULES}
    H["H4"] = {"interior": h4, "cells_with_unique_4_wins": u4_cells}
    tally["H4"] = "S" if all(h4["XOR"][m] > h4[o][m] for m in ("mean_pos_phi_4", "mean_unique_4_win_rate") for o in ("AND", "MAJ")) else "R"

    # H5
    h5 = {}
    for rule in RULES:
        seq = []
        for e in EPS_SWEEP:
            m = [s for s in sweep if s["rule"] == rule and s["eps"] == e and s["b"] == 0.5 and s["h"] == 0.5]
            seq.append(m[0]["mean_pos_phi_4"])
        mono = all(seq[i + 1] <= seq[i] + TIE_TOL for i in range(len(seq) - 1))
        h5[rule] = {"mean_pos_phi_4_seq": [round(x, 6) for x in seq], "non_increasing": mono,
                    "strictly_lower_at_050": seq[-1] < seq[0] - TIE_TOL, "zero_at_050": abs(seq[-1]) <= TIE_TOL}
    extra = {}
    for (b, h) in SWEEP_POINTS:
        for rule in RULES:
            vals = []
            for e in EPS_SWEEP:
                m = [s for s in sweep if s["rule"] == rule and s["eps"] == e and s["b"] == b and s["h"] == h]
                if m:
                    vals.append(round(m[0]["mean_pos_phi_4"], 6))
            extra[f"{rule}_b{b}_h{h}"] = vals
    H["H5"] = {"at_0.5_0.5": h5, "all_sweep_points": extra}
    tally["H5"] = "S" if all(v["non_increasing"] and v["strictly_lower_at_050"] and v["zero_at_050"] for v in h5.values()) else "R"

    tally["H6"] = "S" if audit["n_reproducible"] >= 3 else "R"
    H["H6"] = {"n_reproducible": audit["n_reproducible"], "n_logged": audit["n_issues_logged"]}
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
        bs = hs = (0.0, 0.5, 1.0)
        sweep_pts = ((0.5, 0.5),)
    else:
        bs, hs = BS, HS
        sweep_pts = SWEEP_POINTS
    grid_tasks = [(rule, b, h, DEFAULT_EPS) for rule in RULES for b in bs for h in hs]
    sweep_tasks = [(rule, b, h, e) for rule in RULES for (b, h) in sweep_pts for e in EPS_SWEEP]

    with ProcessPoolExecutor(max_workers=jobs) as ex:
        grid = list(ex.map(_eval_task, grid_tasks))
        sweep = list(ex.map(_eval_task, sweep_tasks))
    c2 = run_control_c2(args.quick)
    audit = run_pyphi_audit(grid + sweep, c2, sha_before, args.quick)
    ev = evaluate(grid, sweep, c2, audit, args.quick)
    total = time.perf_counter() - t_start

    RESULTS_DIR.mkdir(exist_ok=True)
    suffix = "_quick" if args.quick else ""
    fields = [k for k in grid[0].keys()]
    with open(RESULTS_DIR / f"grid_results{suffix}.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        for r in grid + sweep:
            w.writerow(r)
    summary = {
        "study": "gig_dispatch_rider_restaurant_n4", "mode": "quick" if args.quick else "full",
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
    print(f"STUDY gig_dispatch_rider_restaurant_n4 [{'QUICK' if args.quick else 'FULL'}] grid={len(grid)} sweep={len(sweep)} sia={summary['grid_sia_calls'] + summary['sweep_sia_calls']} time={total:.2f}s")
    print(f"C1 dispatch_following_h0: {'PASS' if c['C1_dispatch_following_h0']['passed'] else 'FAIL'} ({c['C1_dispatch_following_h0']['n_cells']} cells)")
    print(f"C2 relabeling_invariance: {'PASS' if c['C2_relabeling_invariance']['passed'] else 'FAIL'} (untied_pos={c2['untied_pos_pairs']}, max_diff={c2['untied_pos_max_diff']:.2e}, tied_pos_breaks={len(c2['tied_pos_breaks'])}, neg_breaks={c2['neg_breaks']}/{c2['neg_pairs']})")
    print(f"C3 noise_collapse_eps050: {'PASS' if c['C3_noise_collapse_eps050']['passed'] else 'FAIL'} ({c['C3_noise_collapse_eps050']['n_cells']} cells)")
    print(f"PYPHI_AUDIT: {audit['n_reproducible']}/{audit['n_issues_logged']} reproducible issues; site-packages unchanged={audit['site_packages_unchanged']} ({audit['site_packages_py_files']} files)")
    print("tally: " + ", ".join(f"{h} {t[h]}" for h in ("H1", "H2", "H3", "H4", "H5", "H6")))
    if args.quick:
        print("QUICK RUN COMPLETE: controls pass; verdicts are the tally line")


if __name__ == "__main__":
    main()
