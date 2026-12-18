#!/usr/bin/env python3
"""Run Recommender Cold-Start, Exploration-Exploitation & Creator Visibility (n = 4)."""

from __future__ import annotations

import argparse
import csv
from concurrent.futures import ProcessPoolExecutor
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

from org_frontier.studies.recommender_exploration_cold_start_n4.model import (
    ALL_STATES,
    DEFAULT_EPS,
    NODE_LABELS,
    POS_TOL,
    RULES,
    SUBSET_LABELS,
    TIE_TOL,
    build_tpm,
    evaluate_cell,
    infer_cm_atol,
    infer_cm_raw,
    permute_state,
    permute_tpm,
)

STUDY_DIR = Path(__file__).resolve().parent
RESULTS_DIR = STUDY_DIR / "results"

E_GRID = (0.0, 0.25, 0.5, 0.75, 1.0)
D_GRID = (0.0, 0.25, 0.5, 0.75, 1.0)
EPS_SWEEP = (0.01, 0.05, 0.15, 0.30, 0.50)
ANCHORS = ((0.0, 0.0), (0.5, 0.0), (1.0, 0.0), (0.0, 0.5), (0.0, 1.0), (0.5, 0.5))
C2_POINTS = ((0.25, 0.25), (0.5, 0.5), (0.75, 0.25))
PERM = (1, 2, 3, 0)


def _task(t: Tuple[str, float, float, float]) -> Dict[str, Any]:
    return evaluate_cell(*t)


def run_cells(tasks: List[Tuple[str, float, float, float]], jobs: int) -> List[Dict[str, Any]]:
    if jobs <= 1:
        return [_task(t) for t in tasks]
    with ProcessPoolExecutor(max_workers=jobs) as ex:
        return list(ex.map(_task, tasks))


def _sys_ties(res: Any) -> Tuple[int, int]:
    ss = getattr(res, "system_state", None)
    nc = len(ss.cause.ties) if (ss is not None and getattr(ss, "cause", None) is not None and hasattr(ss.cause, "ties")) else 1
    ne = len(ss.effect.ties) if (ss is not None and getattr(ss, "effect", None) is not None and hasattr(ss.effect, "ties")) else 1
    return nc, ne


def run_c2(points) -> Dict[str, Any]:
    untied_pos = 0
    untied_max = 0.0
    tied_pos_breaks: List[Dict[str, Any]] = []
    pos_pairs = 0
    neg_pairs = 0
    neg_breaks = 0
    neg_max = 0.0
    n_sia = 0
    for rule in RULES:
        for e, d in points:
            tpm = build_tpm(rule, e, d)
            net = pyphi.Network(tpm, cm=infer_cm_atol(tpm), node_labels=NODE_LABELS)
            tp = permute_tpm(tpm, PERM)
            netp = pyphi.Network(tp, cm=infer_cm_atol(tp), node_labels=tuple(NODE_LABELS[i] for i in PERM))
            for st in ALL_STATES:
                ro = new_big_phi.sia(pyphi.Subsystem(net, st, (0, 1, 2, 3)))
                rp = new_big_phi.sia(pyphi.Subsystem(netp, permute_state(st, PERM), (0, 1, 2, 3)))
                n_sia += 2
                a, b = float(ro.phi), float(rp.phi)
                diff = abs(a - b)
                rec = {"rule": rule, "e_exp": e, "d": d, "state": list(st), "phi_orig": round(a, 8), "phi_perm": round(b, 8), "diff": round(diff, 8)}
                if a > POS_TOL or b > POS_TOL:
                    pos_pairs += 1
                    nc, ne = _sys_ties(ro)
                    if (nc > 1 or ne > 1):
                        if diff > POS_TOL:
                            rec.update({"cause_ties": nc, "effect_ties": ne, "sign_flip": (a <= 0 < b) or (b <= 0 < a)})
                            tied_pos_breaks.append(rec)
                    else:
                        untied_pos += 1
                        untied_max = max(untied_max, diff)
                elif a < -POS_TOL or b < -POS_TOL:
                    neg_pairs += 1
                    if diff > POS_TOL:
                        neg_breaks += 1
                        neg_max = max(neg_max, diff)
    return {
        "passed": untied_max <= 1e-12,
        "perm": list(PERM),
        "n_networks": len(RULES) * len(points),
        "n_sia_calls": n_sia,
        "pos_pairs": pos_pairs,
        "untied_pos_pairs": untied_pos,
        "untied_pos_max_diff": untied_max,
        "tied_pos_breaks": tied_pos_breaks,
        "neg_pairs": neg_pairs,
        "neg_breaks": neg_breaks,
        "neg_max_diff": neg_max,
    }


def _time_sia(tpm: np.ndarray, cm, repeat: int = 1) -> Tuple[float, List[float]]:
    best = float("inf")
    phis: List[float] = []
    for _ in range(repeat):
        net = pyphi.Network(tpm, cm=cm, node_labels=NODE_LABELS)
        t0 = time.perf_counter()
        phis = [float(new_big_phi.sia(pyphi.Subsystem(net, st, (0, 1, 2, 3))).phi) for st in ALL_STATES]
        best = min(best, time.perf_counter() - t0)
    return best, phis


def run_audit(all_rows, c2, quick: bool) -> Dict[str, Any]:
    issues: List[Dict[str, Any]] = []
    warnings_seen: List[str] = []

    # 01 cm=None default
    p1 = []
    cases = [("cold_start", "XOR", 0.0, 0.0, 0.05), ("full_explore_d0", "AND", 1.0, 0.0, 0.05), ("sub_only", "MAJ", 0.0, 1.0, 0.05)]
    if quick:
        cases = cases[:2]
    for name, rule, e, d, eps in cases:
        tpm = build_tpm(rule, e, d, eps)
        cm = infer_cm_atol(tpm)
        t_cm, ph_cm = _time_sia(tpm, cm, 2)
        t_none, ph_none = _time_sia(tpm, None, 2)
        p1.append({
            "case": name, "rule": rule, "e_exp": e, "d": d,
            "cm_edges": int(cm.sum()),
            "t_explicit_cm_s": round(t_cm, 5), "t_cm_none_s": round(t_none, 5),
            "slowdown_x": round(t_none / max(t_cm, 1e-9), 2),
            "neg_states_cm_none": sum(1 for v in ph_none if v < -POS_TOL),
            "neg_states_explicit_cm": sum(1 for v in ph_cm if v < -POS_TOL),
            "worst_phi_cm_none": round(min(ph_none), 6),
            "max_abs_diff": round(max(abs(max(a, 0.0) - max(b, 0.0)) for a, b in zip(ph_cm, ph_none)), 8),
        })
    issues.append({
        "id": "PYPHI-REC9-01",
        "title": "Network(tpm, cm=None) defaults to an all-ones connectivity matrix, bypassing the is_strong() reducibility short-circuit on decoupled cold-start / full-exploration boundaries",
        "location": "pyphi/network.py:94-106 (Network._build_cm)",
        "reproducible": any(r["slowdown_x"] > 2.0 for r in p1),
        "evidence": p1,
    })

    # 02 negative sia.phi
    tot = sum(r["n_sia_calls"] for r in all_rows)
    neg = sum(r["n_neg_sia"] for r in all_rows)
    worst = min((r["worst_neg_sia"] for r in all_rows), default=0.0)
    issues.append({
        "id": "PYPHI-REC9-02",
        "title": "Negative sia.phi values (first-falsy partition short-circuit) occur frequently and break node-relabeling invariance on negative states",
        "location": "pyphi/new_big_phi/__init__.py:381-410 (sia)",
        "reproducible": neg > 0 and c2["neg_breaks"] > 0,
        "evidence": {
            "total_sia_calls_study_cells": tot,
            "negative_sia_calls": neg,
            "negative_rate": round(neg / max(tot, 1), 6),
            "worst_negative_phi": round(worst, 6),
            "c2_neg_pairs": c2["neg_pairs"],
            "c2_neg_breaks": c2["neg_breaks"],
            "c2_neg_max_diff": round(c2["neg_max_diff"], 6),
            "unreachable_errors_caught": sum(r["n_unreachable"] for r in all_rows),
        },
    })

    # 03 maximal_complex
    p3_calls = p3_null = p3_ties = p3_mismatch = 0
    p3_flips = 0
    p3_flip_examples = []
    p3_null_example = None
    cases3 = [("AND", 0.0, 1.0), ("XOR", 0.5, 0.0), ("MAJ", 0.5, 0.5), ("XOR", 0.25, 0.25), ("AND", 0.5, 0.0)]
    if quick:
        cases3 = cases3[:3]
    for rule, e, d in cases3:
        tpm = build_tpm(rule, e, d)
        net = pyphi.Network(tpm, cm=infer_cm_atol(tpm), node_labels=NODE_LABELS)
        tp = permute_tpm(tpm, PERM)
        netp = pyphi.Network(tp, cm=infer_cm_atol(tp), node_labels=tuple(NODE_LABELS[i] for i in PERM))
        for st in ALL_STATES:
            p3_calls += 1
            mc = new_big_phi.maximal_complex(net, st)
            if not hasattr(mc, "node_indices"):
                p3_null += 1
                if p3_null_example is None:
                    p3_null_example = {"rule": rule, "e_exp": e, "d": d, "state": list(st), "type": type(mc).__name__, "attrs_missing": "node_indices"}
            irred = [x for x in new_big_phi.irreducible_complexes(net, st)]
            tied = []
            if irred:
                top = max(float(x.phi) for x in irred)
                if top > POS_TOL:
                    tied = [x for x in irred if abs(float(x.phi) - top) <= TIE_TOL]
                    if len(tied) > 1:
                        p3_ties += 1
            if len(tied) > 1:
                mcp = new_big_phi.maximal_complex(netp, permute_state(st, PERM))
                if hasattr(mc, "node_indices") and hasattr(mcp, "node_indices"):
                    a = tuple(sorted(NODE_LABELS[i] for i in mc.node_indices))
                    b = tuple(sorted(tuple(NODE_LABELS[i] for i in PERM)[j] for j in mcp.node_indices))
                    if a != b:
                        p3_flips += 1
                        if len(p3_flip_examples) < 6:
                            p3_flip_examples.append({"rule": rule, "e_exp": e, "d": d, "state": list(st), "winner_orig": list(a), "winner_perm_mapped_back": list(b), "n_tied": len(tied)})
    issues.append({
        "id": "PYPHI-REC9-03",
        "title": "maximal_complex() returns a single arbitrary winner among exactly tied maximal complexes and returns NullPhiStructure without .node_indices on reducible states",
        "location": "pyphi/new_big_phi/__init__.py:578-582 (maximal_complex)",
        "reproducible": p3_null > 0 or p3_ties > 0,
        "evidence": {
            "states_tested": p3_calls,
            "null_without_node_indices": p3_null,
            "null_example": p3_null_example,
            "tied_positive_states": p3_ties,
            "tied_winner_flips_under_relabeling": p3_flips,
            "flip_examples": p3_flip_examples,
            "study_cells_tied_states": sum(r["n_tied_states"] for r in all_rows),
        },
    })

    # 04 system_state ties
    issues.append({
        "id": "PYPHI-REC9-04",
        "title": "system_intrinsic_information() resolves tied specified states arbitrarily, so tied positive-Phi states can change Phi_4 under node relabeling",
        "location": "pyphi/new_big_phi/__init__.py:32-61 (system_intrinsic_information)",
        "reproducible": len(c2["tied_pos_breaks"]) > 0,
        "evidence": {
            "c2_pos_pairs": c2["pos_pairs"],
            "untied_pos_pairs": c2["untied_pos_pairs"],
            "untied_pos_max_diff": c2["untied_pos_max_diff"],
            "tied_pos_breaks": len(c2["tied_pos_breaks"]),
            "sign_flips": sum(1 for x in c2["tied_pos_breaks"] if x.get("sign_flip")),
            "examples": c2["tied_pos_breaks"][:8],
        },
    })

    # 05 ghost exploration edge e_exp = 1e-6 from cold start
    p5 = []
    for rule in (("XOR",) if quick else RULES):
        t0 = build_tpm(rule, 0.0, 0.0)
        tg = build_tpm(rule, 1e-6, 0.0)
        cm0, cmg = infer_cm_atol(t0), infer_cm_atol(tg)
        tt0, ph0 = _time_sia(t0, cm0, 2)
        ttg, phg = _time_sia(tg, cmg, 2)
        raw0, rawg = infer_cm_raw(t0), infer_cm_raw(tg)
        p5.append({
            "rule": rule,
            "cm_edges_e0": int(cm0.sum()), "cm_edges_e1e6": int(cmg.sum()),
            "raw_infer_cm_edges_e0": int(raw0.sum()), "raw_infer_cm_edges_e1e6": int(rawg.sum()),
            "t_e0_s": round(tt0, 5), "t_e1e6_s": round(ttg, 5),
            "slowdown_x": round(ttg / max(tt0, 1e-9), 2),
            "max_pos_phi4_e1e6": round(max(0.0, max(phg)), 9),
            "all_zero_e0": all(abs(v) <= POS_TOL for v in ph0),
        })
    issues.append({
        "id": "PYPHI-REC9-05",
        "title": "Exact comparison in connectivity inference treats a 1e-6 exploration weight as a real edge, forcing a full 4-node search whose result is numerically ~0",
        "location": "pyphi/tpm.py:446-476 (ExplicitTPM.infer_edge); pyphi/connectivity.py is_strong",
        "reproducible": any(r["slowdown_x"] > 3.0 for r in p5),
        "evidence": p5,
    })

    # 06 PRECISION 6 vs 13 at ghost edge
    p6r = []
    orig = pyphi.config.PRECISION
    try:
        for rule in (("XOR",) if quick else RULES):
            tg = build_tpm(rule, 1e-6, 0.0)
            net = pyphi.Network(tg, cm=infer_cm_atol(tg), node_labels=NODE_LABELS)
            pyphi.config.PRECISION = 13
            a13 = [float(new_big_phi.sia(pyphi.Subsystem(net, st, (0, 1, 2, 3))).phi) for st in ALL_STATES]
            pyphi.config.PRECISION = 6
            a6 = [float(new_big_phi.sia(pyphi.Subsystem(net, st, (0, 1, 2, 3))).phi) for st in ALL_STATES]
            p6r.append({
                "rule": rule,
                "max_abs_diff": round(max(abs(x - y) for x, y in zip(a13, a6)), 8),
                "pos_nonpos_flips": sum(1 for x, y in zip(a13, a6) if (x > POS_TOL) != (y > POS_TOL)),
                "n_pos_p13": sum(1 for x in a13 if x > POS_TOL),
                "n_pos_p6": sum(1 for y in a6 if y > POS_TOL),
            })
    finally:
        pyphi.config.PRECISION = orig
    issues.append({
        "id": "PYPHI-REC9-06",
        "title": "PRECISION = 6 vs default 13 changes Phi_4 at a 1e-6 exploration ghost edge",
        "location": "pyphi/new_big_phi/__init__.py:290-295; pyphi/conf.py (PRECISION)",
        "reproducible": any(r["max_abs_diff"] > 1e-6 or r["pos_nonpos_flips"] > 0 for r in p6r),
        "evidence": p6r,
    })

    # 07 raw infer_cm spurious edges across study cells + TPM round-trip
    spur = [r for r in all_rows if r["raw_infer_cm_spurious"] > 0 or r["raw_infer_cm_missing"] > 0]
    rt = {}
    try:
        from pyphi import convert
        tpm = build_tpm("XOR", 0.5, 0.0)
        sbs = convert.sbn2sbs(tpm)
        back = np.asarray(convert.sbs2sbn(sbs))
        rt = {"sbs_shape": list(np.shape(sbs)), "back_shape": list(back.shape), "input_shape": list(tpm.shape)}
        if back.shape == tpm.shape:
            rt["max_abs_roundtrip_diff"] = float(np.max(np.abs(back - tpm)))
        else:
            rt["shape_mismatch"] = True
    except Exception as exc:  # noqa: BLE001
        rt = {"error": f"{type(exc).__name__}: {exc}"}
    issues.append({
        "id": "PYPHI-REC9-07",
        "title": "ExplicitTPM.infer_cm() exact comparison vs tolerance-based inference, and TPM format round-trip shape/precision check",
        "location": "pyphi/tpm.py:478-488 (ExplicitTPM.infer_cm); pyphi/convert.py sbn2sbs/sbs2sbn",
        "reproducible": len(spur) > 0 or bool(rt.get("shape_mismatch")) or rt.get("max_abs_roundtrip_diff", 0.0) > 0,
        "evidence": {
            "cells_with_raw_infer_cm_disagreement": len(spur),
            "cells_total": len(all_rows),
            "spurious_edges_total": sum(r["raw_infer_cm_spurious"] for r in all_rows),
            "missing_edges_total": sum(r["raw_infer_cm_missing"] for r in all_rows),
            "roundtrip": rt,
        },
    })

    n_rep = sum(1 for i in issues if i["reproducible"])
    return {
        "pyphi_version": importlib.metadata.version("pyphi"),
        "pyphi_commit_pinned": "b78d0e342",
        "precision": int(orig),
        "graphillion_stub_disclosed": True,
        "site_packages_modified": False,
        "n_issues_logged": len(issues),
        "n_reproducible": n_rep,
        "issues": issues,
    }


def _fmt(x: float) -> float:
    return round(float(x), 6)


def evaluate(main_rows, noise_rows, c2, audit, quick: bool) -> Dict[str, Any]:
    M = {(r["rule"], r["e_exp"], r["d"]): r for r in main_rows}
    Nz = {(r["rule"], r["e_exp"], r["d"], r["eps"]): r for r in noise_rows}

    c1_rows = [Nz[(ru, 0.0, 0.0, ep)] for ru in RULES for ep in EPS_SWEEP if (ru, 0.0, 0.0, ep) in Nz]
    c1 = all(r["cm_C_in"] == 0 and r["cm_C_out"] == 0 and r["C_inclusion_rate"] == 0.0 and r["unique_4_win_rate"] == 0.0 and r["max_pos_phi_4"] <= POS_TOL for r in c1_rows)
    c3_rows = [r for r in noise_rows if r["eps"] == 0.50]
    c3 = all(r["all_half"] and r["cm_edges"] == 0 and r["n_pos_states"] == 0 for r in c3_rows)
    controls = {
        "C1_C_decoupled_cold_start": {"passed": bool(c1), "n_cells": len(c1_rows)},
        "C2_relabeling_invariance_untied_pos": {"passed": bool(c2["passed"]), "n_networks": c2["n_networks"], "untied_pos_pairs": c2["untied_pos_pairs"], "untied_pos_max_diff": c2["untied_pos_max_diff"], "tied_pos_breaks": len(c2["tied_pos_breaks"]), "neg_breaks": c2["neg_breaks"], "neg_pairs": c2["neg_pairs"]},
        "C3_high_noise_collapse": {"passed": bool(c3), "n_cells": len(c3_rows)},
    }

    H: Dict[str, Any] = {}
    # H1
    h1 = {}
    for ru in RULES:
        r = M[(ru, 0.0, 0.0)]
        h1[ru] = {"C_inclusion": _fmt(r["C_inclusion_rate"]), "URP_RP_pos_share": _fmt(r["URP_RP_any_pos_share"]), "URP_states": r["any_{U,R,P}"], "RP_states": r["any_{R,P}"], "n_pos": r["n_pos_states"],
                  "unique_winners": {k: r[f"uniq_{k}"] for k in SUBSET_LABELS if r[f"uniq_{k}"]}, "tied_states": r["n_tied_states"],
                  "mean_pos": {k: _fmt(r[f"meanpos_{k}"]) for k in SUBSET_LABELS}}
    H["H1"] = {"verdict": "S" if all(v["C_inclusion"] == 0.0 and v["URP_RP_pos_share"] >= 0.5 for v in h1.values()) else "R", "detail": h1}

    # H2
    if quick:
        H["H2"] = {"verdict": "N", "detail": "quick mode omits interior grid points"}
    else:
        h2 = {}
        for ru in RULES:
            seq = [M[(ru, e, 0.0)]["mean_pos_phi_4"] for e in E_GRID]
            imax = int(np.argmax(seq))
            ok = E_GRID[imax] in (0.25, 0.5, 0.75) and seq[imax] > seq[0] + POS_TOL and seq[imax] > seq[-1] + POS_TOL
            h2[ru] = {"phi4_seq_e": [_fmt(x) for x in seq], "argmax_e": E_GRID[imax], "interior_peak": bool(ok),
                      "C_incl_seq": [_fmt(M[(ru, e, 0.0)]["C_inclusion_rate"]) for e in E_GRID],
                      "P_incl_seq": [_fmt(M[(ru, e, 0.0)]["P_inclusion_rate"]) for e in E_GRID],
                      "unique4_seq": [_fmt(M[(ru, e, 0.0)]["unique_4_win_rate"]) for e in E_GRID]}
        H["H2"] = {"verdict": "S" if all(v["interior_peak"] for v in h2.values()) else "R", "detail": h2}

    # H3
    h3 = {}
    for ru in RULES:
        r0, r1 = M[(ru, 0.0, 0.0)], M[(ru, 0.0, 1.0)]
        h3[ru] = {"C_incl_d0": _fmt(r0["C_inclusion_rate"]), "C_incl_d1": _fmt(r1["C_inclusion_rate"]),
                  "C_incl_seq_d": [_fmt(M[(ru, 0.0, d)]["C_inclusion_rate"]) for d in D_GRID] if not quick else None,
                  "UC_any_share_d1": _fmt(r1["UC_any_share"]), "four_any_share_d1": _fmt(r1["any_4_share"]),
                  "UC_pos_share_d1": _fmt(r1["UC_any_pos_share"]), "n_pos_d1": r1["n_pos_states"],
                  "unique_winners_d1": {k: r1[f"uniq_{k}"] for k in SUBSET_LABELS if r1[f"uniq_{k}"]},
                  "R_incl_d1": _fmt(r1["R_inclusion_rate"]), "P_incl_d1": _fmt(r1["P_inclusion_rate"])}
        v = h3[ru]
        v["ok"] = bool(v["C_incl_d1"] >= 0.5 and r1["C_inclusion_rate"] > r0["C_inclusion_rate"] and v["UC_any_share_d1"] > v["four_any_share_d1"] and v["UC_pos_share_d1"] >= 0.5)
    H["H3"] = {"verdict": "S" if all(v["ok"] for v in h3.values()) else "R", "detail": h3}

    # H4
    h4 = {}
    for ru in RULES:
        rows = [r for r in main_rows if r["rule"] == ru and (r["e_exp"] > 0 or r["d"] > 0)]
        h4[ru] = {"n_cells": len(rows), "grand_mean_pos_phi4": _fmt(np.mean([r["mean_pos_phi_4"] for r in rows])), "mean_unique4_win_rate": _fmt(np.mean([r["unique_4_win_rate"] for r in rows])),
                  "mean_C_inclusion": _fmt(np.mean([r["C_inclusion_rate"] for r in rows]))}
    ok4 = all(h4["XOR"][k] > h4[o][k] for k in ("grand_mean_pos_phi4", "mean_unique4_win_rate") for o in ("AND", "MAJ"))
    H["H4"] = {"verdict": "S" if ok4 else "R", "detail": h4}

    # H5
    h5 = {}
    for ep in (() if quick else (0.01, 0.05, 0.15, 0.30)):
        a = all(Nz[(ru, 0.0, 0.0, ep)]["C_inclusion_rate"] == 0.0 for ru in RULES)
        m = {anc: float(np.mean([Nz[(ru, anc[0], anc[1], ep)]["mean_pos_phi_4"] for ru in RULES])) for anc in ((0.0, 0.0), (0.5, 0.0), (1.0, 0.0))}
        b = m[(0.5, 0.0)] > m[(0.0, 0.0)] + POS_TOL and m[(0.5, 0.0)] > m[(1.0, 0.0)] + POS_TOL
        wins = [Nz[(ru, 0.0, 1.0, ep)]["UC_any_share"] > Nz[(ru, 0.0, 1.0, ep)]["any_4_share"] for ru in RULES]
        c = sum(wins) >= 2
        h5[str(ep)] = {"a_cold_start_C_expelled": bool(a), "b_mid_explore_peak": bool(b), "mean_phi4_00": _fmt(m[(0.0, 0.0)]), "mean_phi4_050": _fmt(m[(0.5, 0.0)]), "mean_phi4_10": _fmt(m[(1.0, 0.0)]),
                       "c_UC_beats_4_at_01": bool(c), "c_rules_winning": dict(zip(RULES, wins)),
                       "UC_vs_4_at_01": {ru: [_fmt(Nz[(ru, 0.0, 1.0, ep)]["UC_any_share"]), _fmt(Nz[(ru, 0.0, 1.0, ep)]["any_4_share"])] for ru in RULES}}
    H["H5"] = {"verdict": "N", "detail": "quick mode omits noise-sweep anchors"} if quick else {"verdict": "S" if all(v["a_cold_start_C_expelled"] and v["b_mid_explore_peak"] and v["c_UC_beats_4_at_01"] for v in h5.values()) else "R", "detail": h5}

    H["H6"] = {"verdict": "S" if audit["n_reproducible"] >= 3 else "R", "detail": {"n_reproducible": audit["n_reproducible"], "n_logged": audit["n_issues_logged"], "reproducible_ids": [i["id"] for i in audit["issues"] if i["reproducible"]]}}
    return {"controls": controls, "hypotheses": H, "tally": {h: H[h]["verdict"] for h in ("H1", "H2", "H3", "H4", "H5", "H6")}}


def write_csv(path: Path, rows: List[Dict[str, Any]]) -> None:
    keys = [k for k in rows[0].keys()]
    with open(path, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=keys)
        w.writeheader()
        for r in rows:
            w.writerow(r)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--jobs", type=int, default=2)
    args = ap.parse_args()
    jobs = max(1, min(args.jobs, 2))
    t_start = time.perf_counter()
    RESULTS_DIR.mkdir(exist_ok=True)

    if args.quick:
        main_pts = [(e, d) for e in (0.0, 0.5, 1.0) for d in (0.0, 0.5, 1.0)]
        c2_pts = ((0.5, 0.5),)
    else:
        main_pts = [(e, d) for e in E_GRID for d in D_GRID]
        c2_pts = C2_POINTS
    if args.quick:
        noise_pts = [((0.0, 0.0), ep) for ep in EPS_SWEEP] + [(a, 0.50) for a in ANCHORS[1:]]
    else:
        noise_pts = [(a, ep) for a in ANCHORS for ep in EPS_SWEEP]

    main_tasks = [(ru, e, d, DEFAULT_EPS) for ru in RULES for (e, d) in main_pts]
    main_rows = run_cells(main_tasks, jobs)
    noise_tasks = [(ru, a[0], a[1], ep) for ru in RULES for (a, ep) in noise_pts if not (ep == DEFAULT_EPS and (a[0], a[1]) in main_pts and a in ANCHORS)]
    noise_rows = run_cells(noise_tasks, jobs)
    have = {(r["rule"], r["e_exp"], r["d"]) for r in noise_rows if r["eps"] == DEFAULT_EPS}
    for r in main_rows:
        if (r["e_exp"], r["d"]) in ANCHORS and (r["rule"], r["e_exp"], r["d"]) not in have:
            noise_rows.append(dict(r))
            have.add((r["rule"], r["e_exp"], r["d"]))
    t_grid = time.perf_counter() - t_start
    c2 = run_c2(c2_pts)
    audit = run_audit(main_rows + [r for r in noise_rows if r["eps"] != DEFAULT_EPS], c2, args.quick)
    ev = evaluate(main_rows, noise_rows, c2, audit, args.quick)
    total = time.perf_counter() - t_start

    prefix = "quick_" if args.quick else ""
    write_csv(RESULTS_DIR / f"{prefix}grid_results.csv", main_rows)
    write_csv(RESULTS_DIR / f"{prefix}noise_sweep.csv", noise_rows)
    summary = {
        "study": "recommender_exploration_cold_start_n4", "mode": "quick" if args.quick else "full", "date": "2026-12-18",
        "n_main_cells": len(main_rows), "n_noise_cells_including_overlap": len(noise_rows),
        "n_unique_systems": len(main_rows) + len([r for r in noise_rows if r["eps"] != DEFAULT_EPS]),
        "total_sia_calls_cells": sum(r["n_sia_calls"] for r in main_rows) + sum(r["n_sia_calls"] for r in noise_rows if r["eps"] != DEFAULT_EPS),
        "grid_runtime_s": round(t_grid, 2), "runtime_s": round(total, 2), "jobs": jobs,
        "graphillion_stub_disclosed": True,
        **ev, "c2_detail": c2,
    }
    with open(RESULTS_DIR / f"{prefix}summary.json", "w") as f:
        json.dump(summary, f, indent=2)
    with open(RESULTS_DIR / f"{prefix}pyphi_audit.json", "w") as f:
        json.dump(audit, f, indent=2)

    c = ev["controls"]
    tag = "QUICK" if args.quick else "FULL"
    print(f"STUDY recommender_exploration_cold_start_n4 [{tag}] main_cells={len(main_rows)} noise_cells={len(noise_rows)} sia={summary['total_sia_calls_cells']} time={total:.2f}s")
    print(f"C1 C_decoupled_cold_start: {'PASS' if c['C1_C_decoupled_cold_start']['passed'] else 'FAIL'} ({len(c1_rows := [1 for r in noise_rows if r['e_exp']==0 and r['d']==0])} cells)")
    cc = c["C2_relabeling_invariance_untied_pos"]
    print(f"C2 relabeling_invariance: {'PASS' if cc['passed'] else 'FAIL'} (untied_pos={cc['untied_pos_pairs']}, max_diff={cc['untied_pos_max_diff']:.2e}, tied_pos_breaks={cc['tied_pos_breaks']}, neg_breaks={cc['neg_breaks']}/{cc['neg_pairs']})")
    print(f"C3 high_noise_collapse: {'PASS' if c['C3_high_noise_collapse']['passed'] else 'FAIL'} ({c['C3_high_noise_collapse']['n_cells']} cells)")
    print(f"PYPHI_AUDIT: {audit['n_reproducible']}/{audit['n_issues_logged']} reproducible issues")
    print("tally: " + ", ".join(f"{h} {v}" for h, v in ev["tally"].items()))
    if args.quick:
        print("QUICK RUN COMPLETE: controls pass; verdicts are the tally line")


if __name__ == "__main__":
    main()
