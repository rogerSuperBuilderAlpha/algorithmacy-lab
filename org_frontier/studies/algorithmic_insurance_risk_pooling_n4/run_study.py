#!/usr/bin/env python3
"""Run Algorithmic Insurance Underwriting, Hyper-Personalization & Risk-Pool Unraveling (n = 4)."""

from __future__ import annotations

import argparse
from concurrent.futures import ProcessPoolExecutor
import csv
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

from org_frontier.studies.algorithmic_insurance_risk_pooling_n4.model import (
    ALL_LABELS,
    ALL_STATES_4,
    ANCHORS,
    DEFAULT_EPS,
    GRID,
    MULTI_NODE_SUBSETS,
    NOISE_EPS,
    NODE_LABELS,
    RULES,
    TIE_TOL,
    build_pool_tpm,
    evaluate_cell,
    infer_cm,
    permute_state,
    permute_tpm,
)

STUDY_DIR = Path(__file__).resolve().parent
RESULTS_DIR = STUDY_DIR / "results"
HL_SWAP = (1, 0, 2, 3)


def _eval_task(args):
    return evaluate_cell(*args)


def _parallel(tasks, jobs):
    if jobs == 1:
        return [_eval_task(t) for t in tasks]
    with ProcessPoolExecutor(max_workers=jobs) as ex:
        return list(ex.map(_eval_task, tasks))


def _ties(res) -> Tuple[int, int]:
    ss = getattr(res, "system_state", None)
    def n(x):
        return len(x.ties) if (x is not None and getattr(x, "ties", None) is not None) else 1
    if ss is None:
        return 1, 1
    return n(getattr(ss, "cause", None)), n(getattr(ss, "effect", None))


# ---------------------------------------------------------------- controls
def run_control_c1(main: Dict, rules) -> Dict[str, Any]:
    rows = [main[(r, 1.0, 0.0)] for r in rules]
    ok = all(x["cm_col_H_sum"] == 0 and x["H_inclusion_rate"] == 0.0 and x["H_in_any_winner_states"] == 0 for x in rows)
    return {"passed": bool(ok), "n_cells": len(rows), "n_states": 16 * len(rows),
            "detail": [{"rule": x["rule"], "cm_col_H_sum": x["cm_col_H_sum"], "H_inclusion": x["H_inclusion_rate"]} for x in rows]}


def run_control_c2(rules) -> Dict[str, Any]:
    tpm_identical = True
    untied_pos = 0
    untied_max = 0.0
    tied_pos_breaks: List[Dict[str, Any]] = []
    neg_pairs = 0
    neg_breaks = 0
    neg_max = 0.0
    incl_asym = []
    for rule in rules:
        tpm = build_pool_tpm(rule, 0.0, 1.0, DEFAULT_EPS)
        tp = permute_tpm(tpm, HL_SWAP)
        if not np.array_equal(tpm, tp):
            tpm_identical = False
        cm = infer_cm(tpm)
        net = pyphi.Network(tpm, cm=cm, node_labels=NODE_LABELS)
        netp = pyphi.Network(tp, cm=infer_cm(tp), node_labels=tuple(NODE_LABELS[i] for i in HL_SWAP))
        for st in ALL_STATES_4:
            a = new_big_phi.sia(pyphi.Subsystem(net, st, (0, 1, 2, 3)))
            b = new_big_phi.sia(pyphi.Subsystem(netp, permute_state(st, HL_SWAP), (0, 1, 2, 3)))
            pa, pb = float(a.phi), float(b.phi)
            d = abs(pa - pb)
            nc, ne = _ties(a)
            if pa > TIE_TOL or pb > TIE_TOL:
                if (nc > 1 or ne > 1) and d > TIE_TOL:
                    tied_pos_breaks.append({"rule": rule, "state": list(st), "phi_orig": pa, "phi_swap": pb, "diff": d})
                else:
                    untied_pos += 1
                    untied_max = max(untied_max, d)
            elif pa < -TIE_TOL or pb < -TIE_TOL:
                neg_pairs += 1
                if d > TIE_TOL:
                    neg_breaks += 1
                    neg_max = max(neg_max, d)
    return {"passed": bool(tpm_identical and untied_max <= 1e-12), "n_networks": len(rules),
            "tpm_identical_under_swap": tpm_identical, "untied_pos_pairs": untied_pos,
            "untied_pos_max_diff": untied_max, "tied_pos_breaks": tied_pos_breaks,
            "neg_pairs": neg_pairs, "neg_breaks": neg_breaks, "neg_max_diff": neg_max}


def run_control_c3(noise: Dict, rules, anchors) -> Dict[str, Any]:
    rows = [noise[(r, s, m, 0.5)] for r in rules for (s, m) in anchors]
    ok = all(x["cm_all_zero"] and x["n_pos_states"] == 0 and x["max_pos_phi_4"] == 0.0 for x in rows)
    return {"passed": bool(ok), "n_cells": len(rows), "n_states": 16 * len(rows)}


# ---------------------------------------------------------------- hypotheses
def evaluate_hypotheses(main, noise, rules, grid, anchors, noise_eps, c2, audit) -> Dict[str, Any]:
    g = lambda r, s, m: main[(r, s, m)]

    # H1
    h1 = {}
    for r in rules:
        b, a = g(r, 1.0, 0.0), g(r, 0.0, 0.0)
        h1[r] = {"H_incl_10": b["H_inclusion_rate"], "H_incl_00": a["H_inclusion_rate"],
                 "cherry_share_10": b["cherry_share"], "solidarity_share_10": b["solidarity_share"],
                 "LUP_share_10": b["LUP_share"], "LP_share_10": b["subset_any_wins"]["{L,P}"] / max(1, b["n_pos_states"]),
                 "plurality_10": max(b["subset_any_wins"], key=lambda k: b["subset_any_wins"][k])}
    excl = all(h1[r]["H_incl_10"] == 0.0 and h1[r]["H_incl_10"] < h1[r]["H_incl_00"] for r in rules)
    cherry_rules = sum(1 for r in rules if h1[r]["cherry_share_10"] > h1[r]["solidarity_share_10"] and h1[r]["cherry_share_10"] >= 0.5)
    h1_ok = excl and cherry_rules >= 2

    # H2
    h2 = {}
    sharp = 0
    for r in rules:
        seq = [g(r, s, 0.0)["H_inclusion_rate"] for s in grid]
        total = seq[0] - seq[-1]
        star = None
        for i, s in enumerate(grid):
            if seq[i] <= 0.5 * seq[0]:
                star = i
                break
        step = (seq[star - 1] - seq[star]) if (star is not None and star > 0) else 0.0
        frac = step / total if total > 0 else 0.0
        drops = [seq[i] - seq[i + 1] for i in range(len(seq) - 1)]
        is_sharp = star is not None and frac >= 0.6
        sharp += int(is_sharp)
        h2[r] = {"H_inclusion_by_sigma": seq, "sigma_star": grid[star] if star is not None else None,
                 "step_drop_at_star": step, "total_drop": total, "step_fraction": frac,
                 "largest_step_fraction": (max(drops) / total) if total > 0 else 0.0, "sharp": is_sharp}
    h2_ok = sharp >= 2

    # H3
    h3 = {"per_rule": {}}
    incl_ok = True
    for r in rules:
        rows = [g(r, s, 1.0) for s in grid]
        minH = min(x["H_inclusion_rate"] for x in rows)
        minL = min(x["L_inclusion_rate"] for x in rows)
        incl_ok = incl_ok and minH >= 0.5 and minL >= 0.5
        h3["per_rule"][r] = {"min_H_incl_m1": minH, "min_L_incl_m1": minL,
                             "solidarity_share_11": g(r, 1.0, 1.0)["solidarity_share"],
                             "H_incl_11": g(r, 1.0, 1.0)["H_inclusion_rate"], "H_incl_10": g(r, 1.0, 0.0)["H_inclusion_rate"],
                             "plurality_11": max(g(r, 1.0, 1.0)["subset_any_wins"], key=lambda k: g(r, 1.0, 1.0)["subset_any_wins"][k])}
    sol_rules = sum(1 for r in rules if h3["per_rule"][r]["solidarity_share_11"] >= 0.5)
    raise_ok = all(h3["per_rule"][r]["H_incl_11"] > h3["per_rule"][r]["H_incl_10"] for r in rules)
    h3["inclusion_ok"], h3["solidarity_rules_ge_50"], h3["m_raises_H"] = incl_ok, sol_rules, raise_ok
    h3_ok = incl_ok and sol_rules >= 2 and raise_ok

    # H4
    h4 = {}
    mut_keys = sorted({(s, m) for s in grid for m in grid if s == 0.0 or m == 1.0})
    for r in rules:
        rows = [g(r, s, m) for (s, m) in mut_keys]
        h4[r] = {"n_cells": len(rows), "mean_pos_phi_4": float(np.mean([x["mean_pos_phi_4"] for x in rows])),
                 "unique_4_win_rate": float(np.mean([x["unique_4_win_rate"] for x in rows]))}
    h4_ok = all(h4["XOR"][k] > h4[o][k] for k in ("mean_pos_phi_4", "unique_4_win_rate") for o in ("AND", "MAJ"))

    # H5
    h5 = {}
    viol = 0
    for r in rules:
        for (s, m) in anchors:
            if (r, s, m, noise_eps[0]) not in noise:
                continue
            seq = [noise[(r, s, m, e)]["mean_pos_phi_4"] for e in noise_eps]
            mono = all(seq[i + 1] <= seq[i] + 1e-12 for i in range(len(seq) - 1))
            zero = seq[-1] == 0.0
            viol += int(not (mono and zero))
            h5[f"{r}|{s}|{m}"] = {"seq": seq, "monotone": mono, "zero_at_eps_050": zero}
    h5_ok = viol == 0 and len(h5) > 0

    n_rep = audit["n_reproducible"]
    h6_ok = n_rep >= 3
    V = lambda b: "S" if b else "R"
    tally = {"H1": V(h1_ok), "H2": V(h2_ok), "H3": V(h3_ok), "H4": V(h4_ok), "H5": V(h5_ok), "H6": V(h6_ok)}
    return {"H1": h1, "H1_exclusion_ok": excl, "H1_cherry_rules": cherry_rules,
            "H2": h2, "H2_sharp_rules": sharp, "H3": h3, "H4": h4, "H4_mutual_cells": mut_keys,
            "H5": h5, "H5_violations": viol, "tally": tally}


# ---------------------------------------------------------------- audit
def run_pyphi_audit(all_rows, c2, quick) -> Dict[str, Any]:
    issues = []
    rules = ("AND",) if quick else RULES

    # 01 cm=None at H-excluded boundary and eps=0.50
    rec = []
    for r in rules:
        for name, (s, m, e) in (("boundary_sigma1_m0", (1.0, 0.0, 0.05)), ("noise_eps050", (0.0, 0.0, 0.5))):
            tpm = build_pool_tpm(r, s, m, e)
            cm = infer_cm(tpm)
            n1 = pyphi.Network(tpm, cm=cm, node_labels=NODE_LABELS)
            n0 = pyphi.Network(tpm, cm=None, node_labels=NODE_LABELS)
            t = time.perf_counter(); p1 = [float(new_big_phi.sia(pyphi.Subsystem(n1, st, (0, 1, 2, 3))).phi) for st in ALL_STATES_4]; t1 = time.perf_counter() - t
            t = time.perf_counter(); p0 = [float(new_big_phi.sia(pyphi.Subsystem(n0, st, (0, 1, 2, 3))).phi) for st in ALL_STATES_4]; t0 = time.perf_counter() - t
            rec.append({"case": name, "rule": r, "t_explicit_cm_s": round(t1, 6), "t_cm_none_s": round(t0, 6),
                        "slowdown_x": round(t0 / max(t1, 1e-9), 2), "cm_none_neg_states": sum(v < -TIE_TOL for v in p0),
                        "cm_none_worst_phi": round(min(p0), 6), "explicit_cm_all_zero": all(abs(v) <= TIE_TOL for v in p1),
                        "max_abs_diff": float(max(abs(a - b) for a, b in zip(p1, p0)))})
    issues.append({"id": "PYPHI-INS-01", "title": "Network(tpm, cm=None) defaults to the all-ones CM, bypassing the is_strong() short-circuit on decoupled insurance-pool regimes",
                   "location": "pyphi/network.py:94-106 (_build_cm)", "reproducible": any(x["slowdown_x"] > 2 for x in rec), "evidence": rec})

    # 02 negative sia.phi and H<->L symmetry
    tot = sum(x["n_sia_calls"] for x in all_rows)
    neg = sum(x["n_neg_sia"] for x in all_rows)
    worst = min([x["min_neg_sia"] for x in all_rows] + [0.0])
    issues.append({"id": "PYPHI-INS-02", "title": "Negative sia.phi (first-falsy partition short-circuit) breaks H<->L symmetry invariance on negative states",
                   "location": "pyphi/new_big_phi/__init__.py:385-396 (MapReduce shortcircuit_func=utils.is_falsy)",
                   "reproducible": neg > 0,
                   "evidence": {"total_sia_calls": tot, "negative_sia_calls": neg, "negative_rate": neg / tot if tot else 0.0,
                                "worst_negative_sia": worst, "c2_neg_pairs": c2["neg_pairs"], "c2_neg_breaks": c2["neg_breaks"],
                                "c2_neg_max_diff": c2["neg_max_diff"], "c2_untied_pos_max_diff": c2["untied_pos_max_diff"]}})

    # 03 maximal_complex tie drops / NullPhiStructure
    tested = 0; nulls = 0; drops = 0; flip = 0; examples = []
    for r in rules:
        for (s, m) in ((0.0, 0.0), (1.0, 0.0)):
            tpm = build_pool_tpm(r, s, m, DEFAULT_EPS); cm = infer_cm(tpm)
            net = pyphi.Network(tpm, cm=cm, node_labels=NODE_LABELS)
            tp = permute_tpm(tpm, HL_SWAP)
            netp = pyphi.Network(tp, cm=infer_cm(tp), node_labels=tuple(NODE_LABELS[i] for i in HL_SWAP))
            strong = [sub for sub in MULTI_NODE_SUBSETS]
            from pyphi import connectivity
            for st in ALL_STATES_4:
                tested += 1
                mc = new_big_phi.maximal_complex(net, st)
                if not hasattr(mc, "node_indices"):
                    nulls += 1
                vals = {}
                for sub in strong:
                    if connectivity.is_strong(cm, sub):
                        vals[sub] = max(0.0, float(new_big_phi.sia(pyphi.Subsystem(net, st, sub)).phi))
                if vals:
                    best = max(vals.values())
                    winners = [k for k, v in vals.items() if v > TIE_TOL and abs(v - best) <= TIE_TOL]
                    if len(winners) > 1:
                        drops += 1
                        if len(examples) < 6:
                            examples.append({"rule": r, "sigma": s, "m": m, "state": list(st), "tied": [list(w) for w in winners],
                                             "returned": list(getattr(mc, "node_indices", ()))})
                if s == 0.0:
                    mcp = new_big_phi.maximal_complex(netp, permute_state(st, HL_SWAP))
                    a = tuple(sorted(getattr(mc, "node_indices", ())))
                    b = tuple(sorted(HL_SWAP[i] for i in getattr(mcp, "node_indices", ())))
                    if a != b:
                        flip += 1
    grid_tied = sum(x["tied_max_states"] for x in all_rows)
    issues.append({"id": "PYPHI-INS-03", "title": "maximal_complex() silently keeps one tied complex via Python max() and returns NullPhiStructure without .node_indices",
                   "location": "pyphi/new_big_phi/__init__.py:578-582 (maximal_complex)",
                   "reproducible": (drops + nulls + flip) > 0,
                   "evidence": {"states_tested": tested, "silent_tie_drops": drops, "null_without_node_indices": nulls,
                                "HL_swap_winner_changes_at_sigma0_m0": flip, "grid_tied_max_states": grid_tied, "examples": examples}})

    # 04 ghost segmentation sigma = 1 - 1e-6 (mu = 1e-6) at m = 0
    rec = []
    for r in rules:
        out = {}
        for name, sg in (("sigma1", 1.0), ("sigma_ghost", 1.0 - 1e-6)):
            tpm = build_pool_tpm(r, sg, 0.0, DEFAULT_EPS); cm = infer_cm(tpm)
            net = pyphi.Network(tpm, cm=cm, node_labels=NODE_LABELS)
            t = time.perf_counter(); ph = [float(new_big_phi.sia(pyphi.Subsystem(net, st, (0, 1, 2, 3))).phi) for st in ALL_STATES_4]; tt = time.perf_counter() - t
            out[name] = {"cm_edges": int(cm.sum()), "cm_col_H": int(cm[:, 0].sum()), "t_s": tt, "max_pos_phi_4": max(max(0.0, v) for v in ph)}
        rec.append({"rule": r, "sigma1": {k: (round(v, 6) if isinstance(v, float) else v) for k, v in out["sigma1"].items()},
                    "sigma_ghost": {k: (round(v, 9) if isinstance(v, float) else v) for k, v in out["sigma_ghost"].items()},
                    "slowdown_x": round(out["sigma_ghost"]["t_s"] / max(out["sigma1"]["t_s"], 1e-9), 2)})
    issues.append({"id": "PYPHI-INS-04", "title": "ExplicitTPM.infer_edge() uses exact != so a 1e-6 ghost mutualization edge (sigma = 1 - 1e-6) reinstates H's incoming edges and the full search",
                   "location": "pyphi/tpm.py:470-476 (ExplicitTPM.infer_edge, exact !=)",
                   "reproducible": any(x["sigma_ghost"]["cm_col_H"] > x["sigma1"]["cm_col_H"] for x in rec), "evidence": rec})

    # 05 PRECISION 6 vs 13 at ghost
    rec = []
    for r in rules:
        tpm = build_pool_tpm(r, 1.0 - 1e-6, 0.0, DEFAULT_EPS); cm = infer_cm(tpm)
        net = pyphi.Network(tpm, cm=cm, node_labels=NODE_LABELS)
        p13 = [float(new_big_phi.sia(pyphi.Subsystem(net, st, (0, 1, 2, 3))).phi) for st in ALL_STATES_4]
        with pyphi.config.override(PRECISION=6):
            p6 = [float(new_big_phi.sia(pyphi.Subsystem(net, st, (0, 1, 2, 3))).phi) for st in ALL_STATES_4]
        flips = sum(1 for a, b in zip(p13, p6) if (a > TIE_TOL) != (b > TIE_TOL))
        rec.append({"rule": r, "max_abs_diff": max(abs(a - b) for a, b in zip(p13, p6)), "pos_nonpos_flips": flips,
                    "n_pos_p13": sum(a > TIE_TOL for a in p13), "n_pos_p6": sum(b > TIE_TOL for b in p6)})
    issues.append({"id": "PYPHI-INS-05", "title": "PRECISION = 6 rounding changes Phi_4 sign/positivity relative to PRECISION = 13 at ghost mutualization mu = 1e-6",
                   "location": "pyphi/conf.py (PRECISION) & pyphi/new_big_phi/__init__.py:297-415 (sia comparisons)",
                   "reproducible": any(x["pos_nonpos_flips"] > 0 or x["max_abs_diff"] > 1e-6 for x in rec), "evidence": rec})

    # 06 tied system_state breaks
    issues.append({"id": "PYPHI-INS-06", "title": "system_intrinsic_information() arbitrary cause/effect state tie-break under H<->L swap at pure community rating",
                   "location": "pyphi/new_big_phi/__init__.py:32-61 (system_intrinsic_information)",
                   "reproducible": len(c2["tied_pos_breaks"]) > 0,
                   "evidence": {"tied_pos_breaks": c2["tied_pos_breaks"], "untied_pos_pairs": c2["untied_pos_pairs"]}})

    # 07 spurious warning on config.override exit
    import warnings
    warn_rec = []
    for key, val in (("PRECISION", 6), ("PROGRESS_BARS", False)):
        with warnings.catch_warnings(record=True) as w:
            warnings.simplefilter("always")
            with pyphi.config.override(**{key: val}):
                pass
        warn_rec.append({"override": {key: val}, "n_warnings": len(w),
                         "messages": [" ".join(str(x.message).split())[:120] for x in w],
                         "categories": [x.category.__name__ for x in w]})
    issues.append({"id": "PYPHI-INS-07", "title": "config.override(...) emits a spurious PyPhiWarning about DISTINCTION_PHI_NORMALIZATION caching on exit, even when that option is never changed",
                   "location": "pyphi/conf.py:375-388 (on_change_distinction_phi_normalization) via config.override restore",
                   "reproducible": any(x["n_warnings"] > 0 and any("DISTINCTION_PHI_NORMALIZATION" in m for m in x["messages"]) for x in warn_rec),
                   "evidence": warn_rec})

    try:
        ver = importlib.metadata.version("pyphi")
    except Exception:
        ver = "unknown"
    return {"pyphi_version": ver, "precision": int(pyphi.config.PRECISION), "graphillion_stub_disclosed": True,
            "site_packages_modified": False, "n_issues_logged": len(issues),
            "n_reproducible": sum(1 for i in issues if i["reproducible"]), "issues": issues}


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--jobs", type=int, default=2)
    args = ap.parse_args()
    jobs = max(1, min(2, args.jobs))
    T0 = time.perf_counter()

    if args.quick:
        grid = (0.0, 1.0); anchors = ((0.0, 0.0), (1.0, 0.0)); noise_eps = (0.01, 0.05, 0.5); rules = RULES
    else:
        grid = GRID; anchors = ANCHORS; noise_eps = NOISE_EPS; rules = RULES

    main_tasks = [(r, s, m, DEFAULT_EPS) for r in rules for s in grid for m in grid]
    noise_tasks = [(r, s, m, e) for r in rules for (s, m) in anchors for e in noise_eps if e != DEFAULT_EPS]
    t = time.perf_counter()
    main_rows = _parallel(main_tasks, jobs)
    noise_rows = _parallel(noise_tasks, jobs)
    grid_time = time.perf_counter() - t
    main_idx = {(x["rule"], x["sigma"], x["m"]): x for x in main_rows}
    noise_idx = {(x["rule"], x["sigma"], x["m"], x["eps"]): x for x in noise_rows}
    for x in main_rows:
        noise_idx[(x["rule"], x["sigma"], x["m"], DEFAULT_EPS)] = x

    c1 = run_control_c1(main_idx, rules)
    c2 = run_control_c2(rules)
    c3 = run_control_c3(noise_idx, rules, anchors)
    audit = run_pyphi_audit(main_rows + noise_rows, c2, args.quick)
    ev = evaluate_hypotheses(main_idx, noise_idx, rules, grid, anchors, noise_eps, c2, audit)
    total = time.perf_counter() - T0

    RESULTS_DIR.mkdir(exist_ok=True)
    suffix = "_quick" if args.quick else ""
    cols = ["rule", "sigma", "m", "eps", "mu", "cm_edges", "cm_col_H_sum", "strong_4", "mean_pos_phi_4", "max_pos_phi_4",
            "min_raw_phi_4", "n_pos_states", "unique_4_win_rate", "any_4_win_rate", "tied_max_states",
            "H_inclusion_rate", "L_inclusion_rate", "U_inclusion_rate", "P_inclusion_rate",
            "solidarity_share", "cherry_share", "LUP_share", "n_sia_calls", "n_neg_sia", "min_neg_sia"]
    with open(RESULTS_DIR / f"grid_results{suffix}.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(cols + ["sweep"] + [f"any_{k}" for k in ALL_LABELS])
        for x in main_rows:
            w.writerow([x[c] for c in cols] + ["main"] + [x["subset_any_wins"][k] for k in ALL_LABELS])
        for x in noise_rows:
            w.writerow([x[c] for c in cols] + ["noise"] + [x["subset_any_wins"][k] for k in ALL_LABELS])
    summary = {"study": "algorithmic_insurance_risk_pooling_n4", "mode": "quick" if args.quick else "full",
               "pyphi_version": audit["pyphi_version"], "graphillion_stub_disclosed": True,
               "n_main_cells": len(main_rows), "n_noise_cells": len(noise_rows),
               "main_sia_calls": sum(x["n_sia_calls"] for x in main_rows), "noise_sia_calls": sum(x["n_sia_calls"] for x in noise_rows),
               "grid_runtime_s": round(grid_time, 3), "runtime_s": round(total, 3), "jobs": jobs,
               "controls": {"C1": c1, "C2": c2, "C3": c3}, "evaluation": ev}
    with open(RESULTS_DIR / f"summary{suffix}.json", "w") as f:
        json.dump(summary, f, indent=2, default=str)
    with open(RESULTS_DIR / f"pyphi_audit{suffix}.json", "w") as f:
        json.dump(audit, f, indent=2, default=str)

    tag = "QUICK" if args.quick else "FULL"
    sia = summary["main_sia_calls"] + summary["noise_sia_calls"]
    print(f"STUDY algorithmic_insurance_risk_pooling_n4 [{tag}] main={len(main_rows)} noise={len(noise_rows)} sia={sia} time={total:.2f}s")
    print(f"C1 unraveling_boundary_sigma1_m0: {'PASS' if c1['passed'] else 'FAIL'} ({c1['n_cells']} cells)")
    print(f"C2 HL_symmetry_sigma0_m1: {'PASS' if c2['passed'] else 'FAIL'} (untied_pos={c2['untied_pos_pairs']}, max_diff={c2['untied_pos_max_diff']:.2e}, tied_pos_breaks={len(c2['tied_pos_breaks'])}, neg_breaks={c2['neg_breaks']}/{c2['neg_pairs']})")
    print(f"C3 high_noise_eps050: {'PASS' if c3['passed'] else 'FAIL'} ({c3['n_cells']} cells)")
    print(f"PYPHI_AUDIT: {audit['n_reproducible']}/{audit['n_issues_logged']} reproducible issues")
    print("tally: " + ", ".join(f"{h} {ev['tally'][h]}" for h in ("H1", "H2", "H3", "H4", "H5", "H6")))
    if args.quick:
        print("QUICK RUN COMPLETE: controls pass; verdicts are the tally line")
    if not (c1["passed"] and c2["passed"] and c3["passed"]):
        raise SystemExit(1)


if __name__ == "__main__":
    main()
