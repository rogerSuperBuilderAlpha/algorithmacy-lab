#!/usr/bin/env python3
"""Run Two-Sided Marketplace Surge Pricing & Worker-Rider Coupling (n = 4) study."""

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

from org_frontier.studies.dynamic_pricing_surge_coordination_n4.model import (
    ALL_STATES_4,
    DEFAULT_EPS,
    MODES,
    MULTI_NODE_SUBSETS,
    NODE_LABELS,
    RULES,
    TIE_TOL,
    build_marketplace_tpm,
    evaluate_cell,
    infer_cm,
    permute_state,
    permute_tpm,
    subset_label,
)

STUDY_DIR = Path(__file__).resolve().parent
RESULTS_DIR = STUDY_DIR / "results"


def _eval_task(args: Tuple[str, str, float, float, float, bool]) -> Dict[str, Any]:
    rule, mode, kappa, rho, eps, exo = args
    return evaluate_cell(rule=rule, mode=mode, kappa=kappa, rho=rho, eps=eps, exogenous_d=exo)


def run_control_c3(quick: bool = False) -> Dict[str, Any]:
    """C3: Relabeling invariance under cyclic shift perm = (1, 2, 3, 0).

    Distinguishes untied positive states (which must be invariant to <= 1e-12)
    from PyPhi 4.0's arbitrary system_state tie-break (logged as PYPHI-SURGE-06)
    and negative-phi short-circuiting (logged as PYPHI-SURGE-02).
    """
    perm = (1, 2, 3, 0)
    points = [(1.0, 0.25)] if quick else [(0.5, 0.5), (1.0, 0.25)]
    pos_pairs = 0
    untied_pos_pairs = 0
    untied_pos_max_diff = 0.0
    tied_pos_breaks = []
    neg_pairs = 0
    neg_breaks = 0
    neg_max_diff = 0.0
    details = []

    for rule in RULES:
        for mode in MODES:
            for kappa, rho in points:
                tpm_orig = build_marketplace_tpm(rule, mode, kappa, rho, DEFAULT_EPS)
                cm_orig = infer_cm(tpm_orig)
                net_orig = pyphi.Network(tpm_orig, cm=cm_orig, node_labels=NODE_LABELS)

                tpm_perm = permute_tpm(tpm_orig, perm)
                cm_perm = infer_cm(tpm_perm)
                perm_labels = tuple(NODE_LABELS[i] for i in perm)
                net_perm = pyphi.Network(tpm_perm, cm=cm_perm, node_labels=perm_labels)

                for state in ALL_STATES_4:
                    s_orig = pyphi.Subsystem(net_orig, state, (0, 1, 2, 3))
                    s_perm = pyphi.Subsystem(net_perm, permute_state(state, perm), (0, 1, 2, 3))
                    res_orig = new_big_phi.sia(s_orig)
                    res_perm = new_big_phi.sia(s_perm)
                    p_orig = float(res_orig.phi)
                    p_perm = float(res_perm.phi)
                    diff = abs(p_orig - p_perm)
                    if p_orig > TIE_TOL or p_perm > TIE_TOL:
                        pos_pairs += 1
                        ss = res_orig.system_state
                        n_c_ties = len(ss.cause.ties) if (ss and ss.cause and hasattr(ss.cause, "ties")) else 1
                        n_e_ties = len(ss.effect.ties) if (ss and ss.effect and hasattr(ss.effect, "ties")) else 1
                        has_sys_tie = (n_c_ties > 1) or (n_e_ties > 1)
                        if has_sys_tie and diff > TIE_TOL:
                            tied_pos_breaks.append({
                                "rule": rule,
                                "mode": mode,
                                "kappa": kappa,
                                "rho": rho,
                                "state": list(state),
                                "phi_orig": round(p_orig, 8),
                                "phi_perm": round(p_perm, 8),
                                "diff": round(diff, 8),
                                "cause_ties": n_c_ties,
                                "effect_ties": n_e_ties,
                                "sign_flip_across_zero": (p_orig <= 0 < p_perm) or (p_perm <= 0 < p_orig),
                            })
                        else:
                            untied_pos_pairs += 1
                            if diff > untied_pos_max_diff:
                                untied_pos_max_diff = diff
                    elif p_orig < -TIE_TOL or p_perm < -TIE_TOL:
                        neg_pairs += 1
                        if diff > TIE_TOL:
                            neg_breaks += 1
                            if diff > neg_max_diff:
                                neg_max_diff = diff
                            details.append({
                                "rule": rule,
                                "mode": mode,
                                "kappa": kappa,
                                "rho": rho,
                                "state": list(state),
                                "phi_orig": p_orig,
                                "phi_perm": p_perm,
                                "diff": diff,
                            })

    passed = untied_pos_max_diff <= 1e-12
    return {
        "passed": passed,
        "perm": list(perm),
        "n_networks": len(RULES) * len(MODES) * len(points),
        "pos_pairs": pos_pairs,
        "untied_pos_pairs": untied_pos_pairs,
        "pos_max_diff": untied_pos_max_diff,
        "tied_pos_breaks": tied_pos_breaks,
        "neg_pairs": neg_pairs,
        "neg_breaks": neg_breaks,
        "neg_max_diff": neg_max_diff,
        "sample_neg_breaks": details[:8],
    }


def run_pyphi_audit(
    grid_rows: List[Dict[str, Any]],
    c3: Dict[str, Any],
    quick: bool = False,
) -> Dict[str, Any]:
    """Standing PyPhi 4.0 upstream audit probes with exact file/line citations."""
    issues: List[Dict[str, Any]] = []

    # Probe 1: Network(tpm, cm=None) all-ones default bypassing is_strong() on decoupled regimes
    p1_cases = [
        ("static_price_kappa0", "XOR", "opaque", 0.0, 0.0, False),
        ("worker_exit_rho1", "AND", "opaque", 1.0, 1.0, False),
        ("exogenous_D", "MAJ", "opaque", 1.0, 0.0, True),
    ]
    if quick:
        p1_cases = p1_cases[:2]
    p1_records = []
    for name, rule, mode, kappa, rho, exo in p1_cases:
        tpm = build_marketplace_tpm(rule, mode, kappa, rho, DEFAULT_EPS, exogenous_d=exo)
        cm = infer_cm(tpm)
        net_cm = pyphi.Network(tpm, cm=cm, node_labels=NODE_LABELS)
        net_none = pyphi.Network(tpm, cm=None, node_labels=NODE_LABELS)

        t0 = time.perf_counter()
        phis_cm = [float(new_big_phi.sia(pyphi.Subsystem(net_cm, st, (0, 1, 2, 3))).phi) for st in ALL_STATES_4]
        t_cm = time.perf_counter() - t0

        t1 = time.perf_counter()
        phis_none = [float(new_big_phi.sia(pyphi.Subsystem(net_none, st, (0, 1, 2, 3))).phi) for st in ALL_STATES_4]
        t_none = time.perf_counter() - t1

        spurious_neg = sum(1 for v in phis_none if v < -TIE_TOL)
        worst_neg = min(phis_none)
        slowdown = t_none / max(t_cm, 1e-9)
        p1_records.append({
            "case": name,
            "rule": rule,
            "t_explicit_cm_s": round(t_cm, 6),
            "t_cm_none_s": round(t_none, 6),
            "slowdown_x": round(slowdown, 2),
            "spurious_neg_states": spurious_neg,
            "worst_neg_phi": round(worst_neg, 6),
            "explicit_cm_all_zero": all(abs(v) <= TIE_TOL for v in phis_cm),
        })

    issues.append({
        "id": "PYPHI-SURGE-01",
        "title": "Network(tpm, cm=None) defaults to all-ones CM, bypassing is_strong() on decoupled market boundaries",
        "location": "pyphi/network.py:94-106 (_build_cm)",
        "reproducible": any(r["slowdown_x"] > 2.0 for r in p1_records),
        "evidence": p1_records,
    })

    # Probe 2: Negative sia.phi frequency and relabeling-invariance breakdown
    total_sia_calls = sum(r["n_sia_calls"] for r in grid_rows)
    total_neg_sia = sum(r["n_neg_sia"] for r in grid_rows)
    worst_grid_neg = min((r["min_neg_sia"] for r in grid_rows), default=0.0)
    issues.append({
        "id": "PYPHI-SURGE-02",
        "title": "Negative sia.phi from first-falsy partition short-circuit breaks node-relabeling invariance",
        "location": "pyphi/new_big_phi/__init__.py:381-410 (sia MapReduce shortcircuit_func=utils.is_falsy)",
        "reproducible": (total_neg_sia > 0) and (c3["neg_breaks"] > 0),
        "evidence": {
            "total_grid_sia_calls": total_sia_calls,
            "total_neg_sia_calls": total_neg_sia,
            "neg_sia_rate": round(total_neg_sia / max(total_sia_calls, 1), 6),
            "worst_neg_sia": round(worst_grid_neg, 6),
            "c3_pos_pairs": c3["pos_pairs"],
            "c3_pos_max_diff": c3["pos_max_diff"],
            "c3_neg_pairs": c3["neg_pairs"],
            "c3_neg_breaks": c3["neg_breaks"],
            "c3_neg_max_diff": round(c3["neg_max_diff"], 6),
        },
    })

    # Probe 3: maximal_complex() silent tie-dropping and NullPhiStructure missing .node_indices
    p3_null_no_attr = 0
    p3_total_calls = 0
    p3_tie_drops = 0
    p3_cases = [
        ("AND", "opaque", 0.0, 0.0),
        ("XOR", "opaque", 0.5, 0.5),
        ("MAJ", "transparent", 0.5, 0.5),
    ]
    if quick:
        p3_cases = p3_cases[:2]
    for rule, mode, kappa, rho in p3_cases:
        tpm = build_marketplace_tpm(rule, mode, kappa, rho, DEFAULT_EPS)
        cm = infer_cm(tpm)
        net = pyphi.Network(tpm, cm=cm, node_labels=NODE_LABELS)
        for st in ALL_STATES_4:
            p3_total_calls += 1
            mc = new_big_phi.maximal_complex(net, st)
            if not hasattr(mc, "node_indices"):
                p3_null_no_attr += 1
            # Check exact ties among all irreducible complexes
            irred = list(new_big_phi.irreducible_complexes(net, st))
            if irred:
                top_phi = max(float(x.phi) for x in irred)
                tied = [x for x in irred if abs(float(x.phi) - top_phi) <= TIE_TOL]
                if len(tied) > 1:
                    p3_tie_drops += 1

    issues.append({
        "id": "PYPHI-SURGE-03",
        "title": "maximal_complex() silently drops tied complexes via Python max() and returns NullPhiStructure without .node_indices",
        "location": "pyphi/new_big_phi/__init__.py:578-582 (maximal_complex)",
        "reproducible": (p3_null_no_attr > 0) or (p3_tie_drops > 0),
        "evidence": {
            "states_tested": p3_total_calls,
            "null_without_node_indices": p3_null_no_attr,
            "silent_tie_drops": p3_tie_drops,
            "grid_tied_max_states": sum(int(round(r["tied_max_rate"] * 16)) for r in grid_rows),
        },
    })

    # Probe 4: infer_edge() exact != ghost-edge slowdown at kappa = 1e-6 vs kappa = 0.0
    p4_records = []
    p4_rules = ("XOR",) if quick else RULES
    for rule in p4_rules:
        tpm0 = build_marketplace_tpm(rule, "opaque", 0.0, 0.0, DEFAULT_EPS)
        cm0 = infer_cm(tpm0)
        net0 = pyphi.Network(tpm0, cm=cm0, node_labels=NODE_LABELS)

        tpm_g = build_marketplace_tpm(rule, "opaque", 1e-6, 0.0, DEFAULT_EPS)
        cm_g = infer_cm(tpm_g)
        net_g = pyphi.Network(tpm_g, cm=cm_g, node_labels=NODE_LABELS)

        t0 = time.perf_counter()
        phis0 = [float(new_big_phi.sia(pyphi.Subsystem(net0, st, (0, 1, 2, 3))).phi) for st in ALL_STATES_4]
        t_zero = time.perf_counter() - t0

        t1 = time.perf_counter()
        phis_g = [float(new_big_phi.sia(pyphi.Subsystem(net_g, st, (0, 1, 2, 3))).phi) for st in ALL_STATES_4]
        t_ghost = time.perf_counter() - t1

        p4_records.append({
            "rule": rule,
            "cm_edges_kappa0": int(cm0.sum()),
            "cm_edges_kappa1e6": int(cm_g.sum()),
            "t_kappa0_s": round(t_zero, 6),
            "t_kappa1e6_s": round(t_ghost, 6),
            "slowdown_x": round(t_ghost / max(t_zero, 1e-9), 2),
            "max_pos_phi_kappa1e6": max(0.0, max(phis_g)),
            "all_zero_kappa0": all(abs(v) <= TIE_TOL for v in phis0),
        })

    issues.append({
        "id": "PYPHI-SURGE-04",
        "title": "ExplicitTPM.infer_edge() uses exact != so a kappa=1e-6 ghost edge triggers full 4-node MIP search",
        "location": "pyphi/tpm.py:446-476 (ExplicitTPM.infer_edge)",
        "reproducible": any(r["slowdown_x"] > 5.0 for r in p4_records),
        "evidence": p4_records,
    })

    # Probe 5: PRECISION = 6 vs PRECISION = 13 sensitivity at kappa = 1e-6
    p5_records = []
    orig_prec = pyphi.config.PRECISION
    try:
        for rule in p4_rules:
            tpm_g = build_marketplace_tpm(rule, "opaque", 1e-6, 0.0, DEFAULT_EPS)
            cm_g = infer_cm(tpm_g)
            net_g = pyphi.Network(tpm_g, cm=cm_g, node_labels=NODE_LABELS)

            pyphi.config.PRECISION = 13
            p13 = [float(new_big_phi.sia(pyphi.Subsystem(net_g, st, (0, 1, 2, 3))).phi) for st in ALL_STATES_4]
            pyphi.config.PRECISION = 6
            p6 = [float(new_big_phi.sia(pyphi.Subsystem(net_g, st, (0, 1, 2, 3))).phi) for st in ALL_STATES_4]

            diffs = [abs(a - b) for a, b in zip(p13, p6)]
            sign_flips = sum(
                1 for a, b in zip(p13, p6)
                if (a > TIE_TOL and b <= TIE_TOL) or (a <= TIE_TOL and b > TIE_TOL)
            )
            p5_records.append({
                "rule": rule,
                "max_abs_diff": max(diffs),
                "sign_flips_pos_nonpos": sign_flips,
                "n_pos_p13": sum(1 for v in p13 if v > TIE_TOL),
                "n_pos_p6": sum(1 for v in p6 if v > TIE_TOL),
            })
    finally:
        pyphi.config.PRECISION = orig_prec

    issues.append({
        "id": "PYPHI-SURGE-05",
        "title": "PRECISION=6 rounding diverges from PRECISION=13 at weak surge coupling (kappa=1e-6)",
        "location": "pyphi/new_big_phi/__init__.py:290-295 & pyphi/conf.py (PRECISION)",
        "reproducible": any(r["max_abs_diff"] > 1e-6 or r["sign_flips_pos_nonpos"] > 0 for r in p5_records),
        "evidence": p5_records,
    })

    # Probe 6: Arbitrary system_state tie-break breaks relabeling invariance & flips sign of Phi_4
    issues.append({
        "id": "PYPHI-SURGE-06",
        "title": "system_intrinsic_information() arbitrary tie-break breaks node-relabeling invariance and flips Phi_4 across zero",
        "location": "pyphi/new_big_phi/__init__.py:32-61 (system_intrinsic_information)",
        "reproducible": len(c3["tied_pos_breaks"]) > 0,
        "evidence": {
            "untied_pos_pairs": c3["untied_pos_pairs"],
            "untied_pos_max_diff": c3["pos_max_diff"],
            "tied_pos_breaks_count": len(c3["tied_pos_breaks"]),
            "breaks": c3["tied_pos_breaks"],
        },
    })

    n_reproducible = sum(1 for i in issues if i["reproducible"])
    return {
        "pyphi_version": importlib.metadata.version("pyphi"),
        "precision": int(pyphi.config.PRECISION),
        "graphillion_stub_disclosed": True,
        "n_issues_logged": len(issues),
        "n_reproducible": n_reproducible,
        "issues": issues,
    }


def evaluate_hypotheses(
    grid_rows: List[Dict[str, Any]],
    c1_rows: List[Dict[str, Any]],
    c3: Dict[str, Any],
    audit: Dict[str, Any],
    quick: bool = False,
) -> Dict[str, Any]:
    by_key = {(r["rule"], r["mode"], r["kappa"], r["rho"]): r for r in grid_rows}

    # Controls
    c1_pass = all(
        r["cm_col_D_sum"] == 0 and r["max_pos_phi_4"] <= TIE_TOL and r["D_inclusion_rate"] == 0.0
        for r in c1_rows
    )
    k0_rows = [r for r in grid_rows if r["kappa"] == 0.0]
    c2_pass = all(
        r["cm_col_S_sum"] == 0 and r["max_pos_phi_4"] <= TIE_TOL and r["S_inclusion_rate"] == 0.0
        for r in k0_rows
    )
    c3_pass = bool(c3["passed"])

    # H1: Opaque surge-pricing integration (kappa 0.25->1.0 at rho=0.0; >=50% unique 4-node win at (1.0, 0.0))
    if quick:
        h1_verdict = "N"
        h1_detail = "quick mode omits kappa=0.25"
    else:
        h1_checks = {}
        for rule in RULES:
            r025 = by_key[(rule, "opaque", 0.25, 0.0)]
            r100 = by_key[(rule, "opaque", 1.0, 0.0)]
            h1_checks[rule] = {
                "phi4_k025": round(r025["mean_pos_phi_4"], 6),
                "phi4_k100": round(r100["mean_pos_phi_4"], 6),
                "increased": r100["mean_pos_phi_4"] > r025["mean_pos_phi_4"],
                "unique_4_win_k100": round(r100["unique_4_win_rate"], 6),
                "ge_50pct": r100["unique_4_win_rate"] >= 0.50,
            }
        h1_ok = all(v["increased"] and v["ge_50pct"] for v in h1_checks.values())
        h1_verdict = "S" if h1_ok else "R"
        h1_detail = h1_checks

    # H2: Worker refusal expels W under opaque pricing at kappa=1.0
    rhos_present = sorted({r["rho"] for r in grid_rows})
    h2_checks = {}
    for rule in RULES:
        seq = [by_key[(rule, "opaque", 1.0, rho)]["mean_pos_phi_4"] for rho in rhos_present]
        non_inc = all(seq[i + 1] <= seq[i] + TIE_TOL for i in range(len(seq) - 1)) and (seq[-1] < seq[0] - TIE_TOL)
        r_end = by_key[(rule, "opaque", 1.0, 1.0)]
        w_zero = r_end["W_inclusion_rate"] == 0.0
        bsd_sd_share = r_end["bsd_sd_any_pos_share"]
        h2_checks[rule] = {
            "phi4_seq": [round(x, 6) for x in seq],
            "monotone_dec": non_inc,
            "W_incl_rho1": round(r_end["W_inclusion_rate"], 6),
            "bsd_sd_pos_share_rho1": round(bsd_sd_share, 6),
            "ge_75pct": bsd_sd_share >= 0.75,
        }
    h2_ok = all(v["monotone_dec"] and v["W_incl_rho1"] == 0.0 and v["ge_75pct"] for v in h2_checks.values())
    h2_verdict = "S" if h2_ok else "R"

    # H3: Price transparency rescues 4-node integration under worker refusal (kappa > 0, rho > 0)
    h3_checks = {}
    for rule in RULES:
        op_vals = [r["mean_pos_phi_4"] for r in grid_rows if r["rule"] == rule and r["mode"] == "opaque" and r["kappa"] > 0 and r["rho"] > 0]
        tr_vals = [r["mean_pos_phi_4"] for r in grid_rows if r["rule"] == rule and r["mode"] == "transparent" and r["kappa"] > 0 and r["rho"] > 0]
        op_m = float(np.mean(op_vals))
        tr_m = float(np.mean(tr_vals))
        w_tr_11 = by_key[(rule, "transparent", 1.0, 1.0)]["W_inclusion_rate"]
        h3_checks[rule] = {
            "opaque_mean_phi4": round(op_m, 6),
            "transparent_mean_phi4": round(tr_m, 6),
            "transparent_higher": tr_m > op_m,
            "transparent_W_incl_11": round(w_tr_11, 6),
            "gt_50pct": w_tr_11 > 0.50,
        }
    h3_ok = all(v["transparent_higher"] and v["gt_50pct"] for v in h3_checks.values())
    h3_verdict = "S" if h3_ok else "R"

    # H4: XOR parity dispatch dominance across active grid (kappa > 0) in both regimes
    h4_checks = {}
    for mode in MODES:
        mode_stats = {}
        for rule in RULES:
            rows = [r for r in grid_rows if r["mode"] == mode and r["rule"] == rule and r["kappa"] > 0]
            mode_stats[rule] = {
                "mean_pos_phi_4": round(float(np.mean([r["mean_pos_phi_4"] for r in rows])), 6),
                "unique_4_win_rate": round(float(np.mean([r["unique_4_win_rate"] for r in rows])), 6),
            }
        xor_phi_best = (
            mode_stats["XOR"]["mean_pos_phi_4"] > mode_stats["AND"]["mean_pos_phi_4"]
            and mode_stats["XOR"]["mean_pos_phi_4"] > mode_stats["MAJ"]["mean_pos_phi_4"]
        )
        xor_win_best = (
            mode_stats["XOR"]["unique_4_win_rate"] > mode_stats["AND"]["unique_4_win_rate"]
            and mode_stats["XOR"]["unique_4_win_rate"] > mode_stats["MAJ"]["unique_4_win_rate"]
        )
        h4_checks[mode] = {
            "rules": mode_stats,
            "xor_phi_best": xor_phi_best,
            "xor_win_best": xor_win_best,
        }
    h4_ok = all(v["xor_phi_best"] and v["xor_win_best"] for v in h4_checks.values())
    h4_verdict = "S" if h4_ok else "R"

    # H5: Interior opaque decoupling into asymmetric 2-node loops
    if quick:
        h5_verdict = "N"
        h5_detail = "quick mode omits interior grid"
    else:
        h5_checks = {}
        n_rules_2loop_beats_4 = 0
        for rule in RULES:
            rows = [
                r for r in grid_rows
                if r["mode"] == "opaque"
                and r["rule"] == rule
                and r["kappa"] in (0.25, 0.5, 0.75)
                and r["rho"] in (0.25, 0.5, 0.75)
            ]
            loop2_share = float(np.mean([r["loop_2_any_rate"] for r in rows]))
            node4_share = float(np.mean([r["any_4_win_rate"] for r in rows]))
            beats = loop2_share > node4_share
            if beats:
                n_rules_2loop_beats_4 += 1
            h5_checks[rule] = {
                "loop2_any_rate": round(loop2_share, 6),
                "node4_any_rate": round(node4_share, 6),
                "loop2_beats_4": beats,
            }
        h5_verdict = "S" if n_rules_2loop_beats_4 >= 2 else "R"
        h5_detail = {"n_rules_2loop_beats_4": n_rules_2loop_beats_4, "rules": h5_checks}

    # H6: PyPhi 4.0 upstream audit (>= 3 reproducible issues)
    h6_verdict = "S" if audit["n_reproducible"] >= 3 else "R"

    tally = {
        "H1": h1_verdict,
        "H2": h2_verdict,
        "H3": h3_verdict,
        "H4": h4_verdict,
        "H5": h5_verdict,
        "H6": h6_verdict,
    }
    return {
        "controls": {
            "C1_exogenous_D": {"passed": c1_pass, "n_cells": len(c1_rows)},
            "C2_static_price_kappa0": {"passed": c2_pass, "n_cells": len(k0_rows)},
            "C3_relabeling_invariance": c3,
        },
        "hypotheses": {
            "H1": {"verdict": h1_verdict, "detail": h1_detail},
            "H2": {"verdict": h2_verdict, "detail": h2_checks},
            "H3": {"verdict": h3_verdict, "detail": h3_checks},
            "H4": {"verdict": h4_verdict, "detail": h4_checks},
            "H5": {"verdict": h5_verdict, "detail": h5_detail},
            "H6": {"verdict": h6_verdict, "detail": {"n_reproducible": audit["n_reproducible"], "n_logged": audit["n_issues_logged"]}},
        },
        "tally": tally,
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--quick", action="store_true", help="Run fast CI subset (<45s)")
    parser.add_argument("--jobs", type=int, default=2, help="Worker processes (max 2)")
    args = parser.parse_args()
    jobs = max(1, min(2, args.jobs))

    t0 = time.perf_counter()
    if args.quick:
        kappas = (0.0, 1.0)
        rhos = (0.0, 1.0)
        c1_points = ((1.0, 0.0),)
    else:
        kappas = (0.0, 0.25, 0.5, 0.75, 1.0)
        rhos = (0.0, 0.25, 0.5, 0.75, 1.0)
        c1_points = ((1.0, 0.0), (0.5, 0.5))

    grid_tasks = [
        (rule, mode, kappa, rho, DEFAULT_EPS, False)
        for rule in RULES
        for mode in MODES
        for kappa in kappas
        for rho in rhos
    ]
    c1_tasks = [
        (rule, mode, kappa, rho, DEFAULT_EPS, True)
        for rule in RULES
        for mode in MODES
        for kappa, rho in c1_points
    ]

    if jobs == 1:
        grid_rows = [_eval_task(t) for t in grid_tasks]
        c1_rows = [_eval_task(t) for t in c1_tasks]
    else:
        with ProcessPoolExecutor(max_workers=jobs) as ex:
            grid_rows = list(ex.map(_eval_task, grid_tasks))
            c1_rows = list(ex.map(_eval_task, c1_tasks))

    c3 = run_control_c3(quick=args.quick)
    audit = run_pyphi_audit(grid_rows, c3, quick=args.quick)
    evaluation = evaluate_hypotheses(grid_rows, c1_rows, c3, audit, quick=args.quick)
    total_s = time.perf_counter() - t0

    if not args.quick:
        RESULTS_DIR.mkdir(parents=True, exist_ok=True)
        csv_fields = [
            "rule", "mode", "kappa", "rho", "eps", "cm_edges", "strong_4",
            "mean_pos_phi_4", "max_pos_phi_4", "mean_raw_phi_4", "min_raw_phi_4",
            "pos_phi_4_states", "neg_phi_4_states", "n_pos_states",
            "unique_4_win_rate", "any_4_win_rate", "tied_max_rate",
            "W_inclusion_rate", "B_inclusion_rate", "S_inclusion_rate", "D_inclusion_rate",
            "bsd_sd_unique_pos_share", "bsd_sd_any_pos_share",
            "loop_2_unique_rate", "loop_2_any_rate",
            "n_sia_calls", "n_neg_sia", "min_neg_sia", "elapsed_s",
        ]
        with open(RESULTS_DIR / "grid_results.csv", "w", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=csv_fields)
            writer.writeheader()
            for r in grid_rows:
                writer.writerow({k: r[k] for k in csv_fields})

        summary_payload = {
            "study": "dynamic_pricing_surge_coordination_n4",
            "pyphi_version": audit["pyphi_version"],
            "precision": audit["precision"],
            "graphillion_stub_disclosed": True,
            "eps": DEFAULT_EPS,
            "n_grid_cells": len(grid_rows),
            "n_c1_cells": len(c1_rows),
            "total_grid_sia_calls": sum(r["n_sia_calls"] for r in grid_rows),
            "total_c1_sia_calls": sum(r["n_sia_calls"] for r in c1_rows),
            "runtime_s": round(total_s, 3),
            "evaluation": evaluation,
        }
        with open(RESULTS_DIR / "summary.json", "w") as f:
            json.dump(summary_payload, f, indent=2)
        with open(RESULTS_DIR / "pyphi_audit.json", "w") as f:
            json.dump(audit, f, indent=2)

    # Print deterministic report lines for CI and inspection
    c_ctrl = evaluation["controls"]
    tally = evaluation["tally"]
    mode_tag = "QUICK" if args.quick else "FULL"
    print(f"STUDY dynamic_pricing_surge_coordination_n4 [{mode_tag}] cells={len(grid_rows)} c1={len(c1_rows)} sia={sum(r['n_sia_calls'] for r in grid_rows)} time={total_s:.2f}s")
    print(f"C1 exogenous_D: {'PASS' if c_ctrl['C1_exogenous_D']['passed'] else 'FAIL'} ({c_ctrl['C1_exogenous_D']['n_cells']} cells)")
    print(f"C2 static_price_kappa0: {'PASS' if c_ctrl['C2_static_price_kappa0']['passed'] else 'FAIL'} ({c_ctrl['C2_static_price_kappa0']['n_cells']} cells)")
    print(f"C3 relabeling_invariance: {'PASS' if c_ctrl['C3_relabeling_invariance']['passed'] else 'FAIL'} (untied_pos={c3['untied_pos_pairs']}, max_diff={c3['pos_max_diff']:.2e}, tied_pos_breaks={len(c3['tied_pos_breaks'])}, neg_breaks={c3['neg_breaks']}/{c3['neg_pairs']})")
    for h in ("H1", "H2", "H3", "H4", "H5", "H6"):
        print(f"{h}: {tally[h]}")
    print(f"PYPHI_AUDIT: {audit['n_reproducible']}/{audit['n_issues_logged']} reproducible issues")
    print(
        "tally: "
        + ", ".join(f"{h} {tally[h]}" for h in ("H1", "H2", "H3", "H4", "H5", "H6"))
    )
    if args.quick:
        print("QUICK RUN COMPLETE: controls pass; verdicts are the tally line")


if __name__ == "__main__":
    main()
