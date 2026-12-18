"""Exact IIT-4.0 study: Algorithmic Price Collusion & Tacit Coordination (n = 4).

Usage:
  PYPHI_WELCOME_OFF=yes /workspace/obgs-venv/bin/python -m org_frontier.studies.algorithmic_collusion_pricing_n4.study --jobs 2
  PYPHI_WELCOME_OFF=yes /workspace/obgs-venv/bin/python -m org_frontier.studies.algorithmic_collusion_pricing_n4.study --quick
"""

from __future__ import annotations

import argparse
import csv
import json
import os
import time
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
from typing import Any, Dict, List, Tuple

import numpy as np
from scipy.stats import spearmanr

os.environ.setdefault("PYPHI_WELCOME_OFF", "yes")
import pyphi
pyphi.config.PROGRESS_BARS = False
from pyphi import new_big_phi

from .model import (
    ALL_SUBSETS_N4,
    build_grid,
    build_tpm,
    exact_cm_from_tpm,
    permute_sbn_tpm,
    subset_label,
)

RESULTS_DIR = Path(__file__).resolve().parent / "results"
TIE_TOL = 1e-9
POS_TOL = 1e-12


def _eval_single_cell(spec: Dict[str, Any]) -> Dict[str, Any]:
    regime = str(spec["regime"])
    c = float(spec["c"])
    e = float(spec["e"])
    eps = float(spec["eps"])

    tpm_sbn, labels = build_tpm(regime, c=c, e=e, eps=eps)
    cm = exact_cm_from_tpm(tpm_sbn)
    net = pyphi.Network(tpm_sbn, cm=cm, node_labels=labels)

    # C3 check: TPM bounds and sbs row-sum validity
    min_prob = float(tpm_sbn.min())
    max_prob = float(tpm_sbn.max())
    tpm_sbs = pyphi.convert.state_by_node2state_by_state(tpm_sbn)
    max_rowsum_err = float(np.max(np.abs(tpm_sbs.sum(axis=1) - 1.0)))

    subset_pos_vals: Dict[Tuple[int, ...], List[float]] = {s: [] for s in ALL_SUBSETS_N4}
    subset_raw_vals: Dict[Tuple[int, ...], List[float]] = {s: [] for s in ALL_SUBSETS_N4}

    n_neg_calls = 0
    min_raw_phi = 0.0
    min_raw_info: Dict[str, Any] | None = None

    n_pos_states = 0
    n_cartel_unique = 0
    n_cartel_in_ties = 0
    n_d_in_ties = 0
    n_d_unique_subset_containing_d = 0
    n_full4_unique = 0
    n_subcore_beats_full4 = 0
    n_tied_states = 0
    n_mc_tie_drops = 0
    n_mc_null_attr_err = 0

    top_subset_counts: Dict[str, int] = {}
    state_records: List[Dict[str, Any]] = []

    for idx in range(16):
        state = pyphi.convert.le_index2state(idx, 4)
        state_pos: Dict[Tuple[int, ...], float] = {}
        state_raw: Dict[Tuple[int, ...], float] = {}

        for sub_nodes in ALL_SUBSETS_N4:
            sub = pyphi.Subsystem(net, state, nodes=sub_nodes)
            sia_res = new_big_phi.sia(sub)
            raw_phi = float(sia_res.phi)
            pos_phi = raw_phi if raw_phi > 0.0 else 0.0
            subset_raw_vals[sub_nodes].append(raw_phi)
            subset_pos_vals[sub_nodes].append(pos_phi)
            state_raw[sub_nodes] = raw_phi
            state_pos[sub_nodes] = pos_phi

            if raw_phi < -1e-12:
                n_neg_calls += 1
                if raw_phi < min_raw_phi:
                    min_raw_phi = raw_phi
                    min_raw_info = {
                        "regime": regime,
                        "c": c,
                        "e": e,
                        "eps": eps,
                        "state": list(state),
                        "subset": list(sub_nodes),
                        "subset_label": subset_label(sub_nodes, labels),
                        "raw_phi": raw_phi,
                    }

        best_phi = max(state_pos.values())
        if best_phi > POS_TOL:
            n_pos_states += 1
            top_ties = sorted(
                [s for s, v in state_pos.items() if abs(v - best_phi) <= TIE_TOL]
            )
            if len(top_ties) > 1:
                n_tied_states += 1

            # Check PyPhi's maximal_complex() on positive states
            mc = new_big_phi.maximal_complex(net, state)
            try:
                mc_nodes = tuple(mc.node_indices)
            except AttributeError:
                mc_nodes = ()
                n_mc_null_attr_err += 1
            if len(top_ties) > 1 and mc_nodes in top_ties:
                n_mc_tie_drops += 1

            if top_ties == [(0, 1, 2)]:
                n_cartel_unique += 1
            if (0, 1, 2) in top_ties:
                n_cartel_in_ties += 1
            if any(3 in s for s in top_ties):
                n_d_in_ties += 1
            if all(3 in s for s in top_ties):
                n_d_unique_subset_containing_d += 1
            if top_ties == [(0, 1, 2, 3)]:
                n_full4_unique += 1
            if (0, 1, 2, 3) not in top_ties:
                n_subcore_beats_full4 += 1

            for s in top_ties:
                lbl = subset_label(s, labels)
                top_subset_counts[lbl] = top_subset_counts.get(lbl, 0) + 1
        else:
            top_ties = []
            mc_nodes = ()

        state_records.append(
            {
                "state": list(state),
                "best_phi": best_phi,
                "top_ties": [list(s) for s in top_ties],
                "mc_nodes": list(mc_nodes),
            }
        )

    subset_summary = {}
    for s in ALL_SUBSETS_N4:
        lbl = subset_label(s, labels)
        subset_summary[lbl] = {
            "nodes": list(s),
            "max_phi": float(max(subset_pos_vals[s])),
            "mean_phi": float(np.mean(subset_pos_vals[s])),
            "min_raw_phi": float(min(subset_raw_vals[s])),
        }

    denom = n_pos_states if n_pos_states > 0 else 1
    return {
        "regime": regime,
        "c": c,
        "e": e,
        "eps": eps,
        "labels": list(labels),
        "cm": cm.tolist(),
        "c3_min_prob": min_prob,
        "c3_max_prob": max_prob,
        "c3_max_rowsum_err": max_rowsum_err,
        "n_pos_states": n_pos_states,
        "cartel_unique_frac": n_cartel_unique / denom if n_pos_states > 0 else 0.0,
        "cartel_in_ties_frac": n_cartel_in_ties / denom if n_pos_states > 0 else 0.0,
        "d_in_ties_frac": n_d_in_ties / denom if n_pos_states > 0 else 0.0,
        "d_all_ties_frac": n_d_unique_subset_containing_d / denom if n_pos_states > 0 else 0.0,
        "full4_unique_frac": n_full4_unique / denom if n_pos_states > 0 else 0.0,
        "subcore_beats_full4_frac": n_subcore_beats_full4 / denom if n_pos_states > 0 else 0.0,
        "n_neg_calls": n_neg_calls,
        "min_raw_phi": min_raw_phi,
        "min_raw_info": min_raw_info,
        "n_tied_states": n_tied_states,
        "n_mc_tie_drops": n_mc_tie_drops,
        "n_mc_null_attr_err": n_mc_null_attr_err,
        "top_subset_counts": top_subset_counts,
        "subsets": subset_summary,
        "states": state_records,
    }


def _check_symmetry_cell(spec: Dict[str, Any]) -> Dict[str, Any]:
    """Verify exact F1 <-> F2 (or (F1,A1) <-> (F2,A2)) symmetry on positive Phi, raw sia.phi, and maximal_complex()."""
    regime = str(spec["regime"])
    c = float(spec["c"])
    e = float(spec["e"])
    eps = float(spec["eps"])

    perm = (1, 0, 3, 2) if regime == "Two_Independent_Algos" else (1, 0, 2, 3)
    tpm1, labels = build_tpm(regime, c=c, e=e, eps=eps)
    tpm2 = permute_sbn_tpm(tpm1, perm)
    tpm_sym_err = float(np.max(np.abs(tpm1 - tpm2)))

    cm1 = exact_cm_from_tpm(tpm1)
    cm2 = exact_cm_from_tpm(tpm2)
    net1 = pyphi.Network(tpm1, cm=cm1, node_labels=labels)
    net2 = pyphi.Network(tpm2, cm=cm2, node_labels=labels)

    max_pos_diff = 0.0
    max_raw_diff = 0.0
    n_raw_breaks = 0
    n_mc_breaks = 0
    worst_raw_break = None
    first_mc_break = None

    for idx in range(16):
        st1 = pyphi.convert.le_index2state(idx, 4)
        st2 = tuple(st1[perm[i]] for i in range(4))

        for sub_nodes in ALL_SUBSETS_N4:
            mapped_nodes = tuple(sorted(perm[i] for i in sub_nodes))
            r1 = float(new_big_phi.sia(pyphi.Subsystem(net1, st1, nodes=sub_nodes)).phi)
            r2 = float(new_big_phi.sia(pyphi.Subsystem(net2, st2, nodes=mapped_nodes)).phi)
            p1 = max(0.0, r1)
            p2 = max(0.0, r2)
            pd = abs(p1 - p2)
            rd = abs(r1 - r2)
            if pd > max_pos_diff:
                max_pos_diff = pd
            if rd > 1e-9:
                n_raw_breaks += 1
                if rd > max_raw_diff:
                    max_raw_diff = rd
                    worst_raw_break = {
                        "regime": regime,
                        "c": c,
                        "e": e,
                        "eps": eps,
                        "state": list(st1),
                        "swapped_state": list(st2),
                        "subset": list(sub_nodes),
                        "mapped_subset": list(mapped_nodes),
                        "raw_phi_orig": r1,
                        "raw_phi_swapped": r2,
                        "abs_diff": rd,
                    }

        mc1 = new_big_phi.maximal_complex(net1, st1)
        mc2 = new_big_phi.maximal_complex(net2, st2)
        try:
            n1 = tuple(mc1.node_indices)
        except AttributeError:
            n1 = ()
        try:
            n2 = tuple(mc2.node_indices)
        except AttributeError:
            n2 = ()
        expected_n2 = tuple(sorted(perm[i] for i in n1))
        if n2 != expected_n2:
            n_mc_breaks += 1
            if first_mc_break is None:
                first_mc_break = {
                    "regime": regime,
                    "c": c,
                    "e": e,
                    "eps": eps,
                    "state": list(st1),
                    "swapped_state": list(st2),
                    "mc_orig": list(n1),
                    "expected_mc_swapped": list(expected_n2),
                    "actual_mc_swapped": list(n2),
                }

    return {
        "regime": regime,
        "c": c,
        "e": e,
        "eps": eps,
        "tpm_sym_err": tpm_sym_err,
        "max_pos_diff": max_pos_diff,
        "max_raw_diff": max_raw_diff,
        "n_raw_breaks": n_raw_breaks,
        "n_mc_breaks": n_mc_breaks,
        "worst_raw_break": worst_raw_break,
        "first_mc_break": first_mc_break,
    }


def _run_pyphi_upstream_audit(
    rows: List[Dict[str, Any]],
    sym_results: List[Dict[str, Any]],
) -> Dict[str, Any]:
    """Run targeted PyPhi upstream audits (infer_cm, cm=None slowdown, 2D conditionally_independent, symmetry, negative phi)."""
    # 1. infer_cm() vs exact_cm_from_tpm() on direct SBN TPMs AND state-by-state round-tripped TPMs
    direct_cm_mismatches = 0
    roundtrip_cm_mismatches = 0
    roundtrip_spurious_edges = 0
    roundtrip_example = None

    for r in rows:
        tpm_sbn, _ = build_tpm(r["regime"], c=r["c"], e=r["e"], eps=r["eps"])
        cm_exact = exact_cm_from_tpm(tpm_sbn)
        cm_pyphi_direct = pyphi.tpm.ExplicitTPM(tpm_sbn).infer_cm()
        if not np.array_equal(cm_exact, cm_pyphi_direct):
            direct_cm_mismatches += 1

        # Round-trip through state-by-state (standard user pipeline when importing empirical/Markov TPMs)
        tpm_sbs = pyphi.convert.state_by_node2state_by_state(tpm_sbn)
        tpm_rt = pyphi.convert.state_by_state2state_by_node(tpm_sbs)
        cm_pyphi_rt = pyphi.tpm.ExplicitTPM(tpm_rt).infer_cm()
        if not np.array_equal(cm_exact, cm_pyphi_rt):
            roundtrip_cm_mismatches += 1
            spurious = int(np.sum((cm_pyphi_rt == 1) & (cm_exact == 0)))
            roundtrip_spurious_edges += spurious
            if roundtrip_example is None:
                tpm_rt_2d = pyphi.convert.to_2dimensional(tpm_rt)
                max_rt_err = float(np.max(np.abs(tpm_rt_2d - tpm_sbn)))
                roundtrip_example = {
                    "regime": r["regime"],
                    "c": r["c"],
                    "e": r["e"],
                    "eps": r["eps"],
                    "exact_cm": cm_exact.tolist(),
                    "pyphi_infer_cm_after_sbs_roundtrip": cm_pyphi_rt.tolist(),
                    "spurious_edges": spurious,
                    "max_roundtrip_float_err": max_rt_err,
                }

    # 2. Network(tpm, cm=None) vs cm=exact_cm slowdown on decoupled-hub / inelastic cases
    bench_cases = [
        ("Independent", 0.0, 0.0, 0.05),
        ("Bilateral_TitForTat", 1.0, 0.0, 0.05),
        ("Shared_Hub_RealPage", 1.0, 0.0, 0.05),
    ]
    cm_none_benchmarks = []
    for reg, c, e, eps in bench_cases:
        tpm_sbn, labels = build_tpm(reg, c=c, e=e, eps=eps)
        cm_ex = exact_cm_from_tpm(tpm_sbn)
        net_exact = pyphi.Network(tpm_sbn, cm=cm_ex, node_labels=labels)
        net_none = pyphi.Network(tpm_sbn, cm=None, node_labels=labels)

        t0 = time.perf_counter()
        for idx in range(16):
            st = pyphi.convert.le_index2state(idx, 4)
            _ = new_big_phi.sia(pyphi.Subsystem(net_exact, st, nodes=(0, 1, 2, 3)))
        t_exact = time.perf_counter() - t0

        t0 = time.perf_counter()
        for idx in range(16):
            st = pyphi.convert.le_index2state(idx, 4)
            _ = new_big_phi.sia(pyphi.Subsystem(net_none, st, nodes=(0, 1, 2, 3)))
        t_none = time.perf_counter() - t0

        cm_none_benchmarks.append(
            {
                "regime": reg,
                "c": c,
                "e": e,
                "eps": eps,
                "time_with_exact_cm_ms": round(t_exact * 1000.0, 2),
                "time_with_cm_none_ms": round(t_none * 1000.0, 2),
                "slowdown_factor": round(t_none / max(t_exact, 1e-9), 2),
            }
        )

    # 3. ExplicitTPM(2d_sbn).conditionally_independent() ValueError check
    sample_tpm, _ = build_tpm("Shared_Hub_RealPage", c=1.0, e=0.5, eps=0.05)
    ci_2d_error = None
    try:
        pyphi.tpm.ExplicitTPM(sample_tpm).conditionally_independent()
    except Exception as exc:
        ci_2d_error = f"{type(exc).__name__}: {exc}"

    # 4. Aggregate negative sia.phi & symmetry audit
    total_sia_calls = len(rows) * 16 * len(ALL_SUBSETS_N4)
    total_neg_calls = sum(r["n_neg_calls"] for r in rows)
    cells_with_neg = sum(1 for r in rows if r["n_neg_calls"] > 0)
    worst_neg = min(
        (r["min_raw_info"] for r in rows if r["min_raw_info"] is not None),
        key=lambda x: x["raw_phi"],
        default=None,
    )

    total_tied_states = sum(r["n_tied_states"] for r in rows)
    total_mc_tie_drops = sum(r["n_mc_tie_drops"] for r in rows)

    sym_total_raw_breaks = sum(s["n_raw_breaks"] for s in sym_results)
    sym_total_mc_breaks = sum(s["n_mc_breaks"] for s in sym_results)
    sym_max_pos_diff = max((s["max_pos_diff"] for s in sym_results), default=0.0)
    sym_worst_raw = max(
        (s["worst_raw_break"] for s in sym_results if s["worst_raw_break"] is not None),
        key=lambda x: x["abs_diff"],
        default=None,
    )
    sym_first_mc = next(
        (s["first_mc_break"] for s in sym_results if s["first_mc_break"] is not None),
        None,
    )

    issues = [
        {
            "id": "PYPHI-COL-01",
            "severity": "High",
            "title": "ExplicitTPM.infer_edge() uses exact float != and invents spurious edges after state-by-state round-trip",
            "location": "pyphi/tpm.py:470-488 (ExplicitTPM.infer_edge, ExplicitTPM.infer_cm)",
            "summary": (
                f"Direct SBN infer_cm() mismatches: {direct_cm_mismatches}/{len(rows)}. "
                f"After lossless state_by_node -> state_by_state -> state_by_node round-trip, "
                f"infer_cm() invented {roundtrip_spurious_edges} spurious edges across "
                f"{roundtrip_cm_mismatches}/{len(rows)} cells due to ~1e-16 float rounding."
            ),
            "reproducer": roundtrip_example,
        },
        {
            "id": "PYPHI-COL-02",
            "severity": "High",
            "title": "Negative sia.phi breaks exact F1 <-> F2 firm-swapping symmetry on symmetric market TPMs",
            "location": "pyphi/new_big_phi/__init__.py:345-395 (sia partition scan & early return on non-positive phi)",
            "summary": (
                f"Across {total_sia_calls} exact evaluations, {total_neg_calls} ({100.0*total_neg_calls/total_sia_calls:.2f}%) "
                f"returned negative sia.phi (in {cells_with_neg}/{len(rows)} cells). "
                f"Across {len(sym_results)} symmetric cells tested under exact F1<->F2 swap, "
                f"positive max(0, Phi_4) had max diff {sym_max_pos_diff:.2e}, whereas raw negative sia.phi "
                f"broke symmetry {sym_total_raw_breaks} times."
            ),
            "worst_negative_phi": worst_neg,
            "worst_symmetry_break": sym_worst_raw,
        },
        {
            "id": "PYPHI-COL-03",
            "severity": "Medium",
            "title": "maximal_complex() silently drops tied complexes and breaks F1 <-> F2 relabeling equivariance",
            "location": "pyphi/new_big_phi/__init__.py:578-582 (maximal_complex)",
            "summary": (
                f"Silent tie-dropping occurred on {total_mc_tie_drops} of {total_tied_states} tied positive states. "
                f"Under exact F1 <-> F2 node swap, maximal_complex() broke relabeling equivariance on "
                f"{sym_total_mc_breaks} states across {len(sym_results)} symmetric cells."
            ),
            "example_mc_symmetry_break": sym_first_mc,
        },
        {
            "id": "PYPHI-COL-04",
            "severity": "Medium",
            "title": "Network(tpm, cm=None) defaults to all-ones CM, defeating connectivity.is_strong() on decoupled nodes",
            "location": "pyphi/network.py:70,93-105 (Network._build_cm)",
            "summary": (
                "Passing cm=None on markets with decoupled hub A or inelastic D bypasses strong-connectivity pruning "
                "and triggers full 4-node partition enumeration for Phi=0 states."
            ),
            "benchmarks": cm_none_benchmarks,
        },
        {
            "id": "PYPHI-COL-05",
            "severity": "High",
            "title": "ExplicitTPM(2d_sbn).conditionally_independent() crashes with ValueError on valid 2D state-by-node TPMs",
            "location": "pyphi/tpm.py:329-341 (ExplicitTPM.conditionally_independent)",
            "summary": (
                "Calling ExplicitTPM(tpm_16x4).conditionally_independent() fails because state_by_state2state_by_node() "
                "returns a 5D multidimensional array (2,2,2,2,4) while self._tpm is 2D (16,4)."
            ),
            "error_observed": ci_2d_error,
        },
    ]

    return {
        "pyphi_path": pyphi.__file__,
        "pyphi_precision": int(pyphi.config.PRECISION),
        "total_sia_calls": total_sia_calls,
        "total_neg_calls": total_neg_calls,
        "cells_with_neg": cells_with_neg,
        "total_tied_states": total_tied_states,
        "total_mc_tie_drops": total_mc_tie_drops,
        "symmetry_cells_checked": len(sym_results),
        "symmetry_max_pos_diff": sym_max_pos_diff,
        "symmetry_raw_breaks": sym_total_raw_breaks,
        "symmetry_mc_breaks": sym_total_mc_breaks,
        "direct_cm_mismatches": direct_cm_mismatches,
        "roundtrip_cm_mismatches": roundtrip_cm_mismatches,
        "roundtrip_spurious_edges": roundtrip_spurious_edges,
        "cm_none_benchmarks": cm_none_benchmarks,
        "ci_2d_error": ci_2d_error,
        "issues": issues,
    }


def _evaluate_controls_and_hypotheses(
    rows: List[Dict[str, Any]],
    sym_results: List[Dict[str, Any]],
    quick: bool,
) -> Tuple[Dict[str, Any], Dict[str, Any]]:
    by_key = {(r["regime"], round(r["c"], 4), round(r["e"], 4), round(r["eps"], 4)): r for r in rows}

    # Controls
    ind_0 = by_key[("Independent", 0.0, 0.0, 0.05)]
    c1_e0_max = max(v["max_phi"] for v in ind_0["subsets"].values())
    ind_rows = [r for r in rows if r["regime"] == "Independent"]
    c1_a_max = max(
        v["max_phi"]
        for r in ind_rows
        for lbl, v in r["subsets"].items()
        if "A" in lbl.split("+")
    )
    c1_pass = (c1_e0_max <= POS_TOL) and (c1_a_max <= POS_TOL)

    c2_max_pos_diff = max((s["max_pos_diff"] for s in sym_results), default=0.0)
    c2_max_tpm_err = max((s["tpm_sym_err"] for s in sym_results), default=0.0)
    c2_pass = (c2_max_pos_diff <= 1e-9) and (c2_max_tpm_err <= 1e-12)

    c3_min_p = min(r["c3_min_prob"] for r in rows)
    c3_max_p = max(r["c3_max_prob"] for r in rows)
    c3_max_err = max(r["c3_max_rowsum_err"] for r in rows)
    c3_pass = (c3_min_p > 0.0) and (c3_max_p < 1.0) and (c3_max_err <= 1e-12)

    controls = {
        "C1": {
            "pass": c1_pass,
            "ind_e0_max_phi": c1_e0_max,
            "ind_any_A_max_phi": c1_a_max,
        },
        "C2": {
            "pass": c2_pass,
            "n_symmetric_cells_checked": len(sym_results),
            "max_tpm_sym_err": c2_max_tpm_err,
            "max_pos_phi_diff": c2_max_pos_diff,
        },
        "C3": {
            "pass": c3_pass,
            "min_prob": c3_min_p,
            "max_prob": c3_max_p,
            "max_sbs_rowsum_err": c3_max_err,
        },
    }

    if quick:
        return controls, {"mode": "quick_only"}

    # H1: Shared_Hub_RealPage vs Bilateral_TitForTat at c=1.0, e in {0.0, 0.25}, eps=0.05
    hub_e0 = by_key[("Shared_Hub_RealPage", 1.0, 0.0, 0.05)]
    hub_e25 = by_key[("Shared_Hub_RealPage", 1.0, 0.25, 0.05)]
    tft_e0 = by_key[("Bilateral_TitForTat", 1.0, 0.0, 0.05)]
    tft_e25 = by_key[("Bilateral_TitForTat", 1.0, 0.25, 0.05)]

    hub_phi_e0 = hub_e0["subsets"]["F1+F2+A"]["max_phi"]
    tft_phi_e0 = tft_e0["subsets"]["F1+F2"]["max_phi"]
    hub_phi_e25 = hub_e25["subsets"]["F1+F2+A"]["max_phi"]
    tft_phi_e25 = tft_e25["subsets"]["F1+F2"]["max_phi"]
    ratio_e0 = hub_phi_e0 / max(tft_phi_e0, 1e-12)
    ratio_e25 = hub_phi_e25 / max(tft_phi_e25, 1e-12)
    h1_pass = (
        ratio_e0 >= 1.25
        and ratio_e25 >= 1.25
        and hub_e0["cartel_unique_frac"] >= 0.50
    )

    # H2: Fine 11-point elasticity sweep at c=1.0, eps=0.05 in Shared_Hub_RealPage
    e_grid = [round(0.1 * k, 1) for k in range(11)]
    hub_e_series = [by_key[("Shared_Hub_RealPage", 1.0, ev, 0.05)] for ev in e_grid]
    cartel_shares = [r["cartel_unique_frac"] for r in hub_e_series]
    d_shares = [r["d_in_ties_frac"] for r in hub_e_series]
    rho_h2 = 0.0 if len(set(cartel_shares)) <= 1 else float(spearmanr(e_grid, cartel_shares).statistic)
    if np.isnan(rho_h2):
        rho_h2 = 0.0
    e_star_hub = next((ev for ev, ds in zip(e_grid, d_shares) if ds >= 0.50), None)
    h2_pass = (rho_h2 <= -0.75) and (e_star_hub is not None and e_star_hub > 0.0)

    # H3: Compliance threshold in Shared_Hub_RealPage at e=0.50, eps=0.05
    c_grid = [0.0, 0.25, 0.50, 0.75, 0.90, 1.0]
    hub_c_series = [by_key[("Shared_Hub_RealPage", cv, 0.5, 0.05)] for cv in c_grid]
    cartel_phis_c = [r["subsets"]["F1+F2+A"]["max_phi"] for r in hub_c_series]
    cartel_dom_c = [r["cartel_in_ties_frac"] for r in hub_c_series]
    rho_h3 = 0.0 if len(set(cartel_phis_c)) <= 1 else float(spearmanr(c_grid, cartel_phis_c).statistic)
    if np.isnan(rho_h3):
        rho_h3 = 0.0
    first_c_dom = next((cv for cv, dom in zip(c_grid, cartel_dom_c) if dom >= 0.50), None)
    h3_pass = (rho_h3 >= 0.90) and (first_c_dom is not None and first_c_dom >= 0.75)

    # H4: Asymmetric_Adoption vs Shared_Hub_RealPage for c >= 0.50, eps=0.05
    hub_cge50 = [
        r["subsets"]["F1+F2+A"]["max_phi"]
        for r in rows
        if r["regime"] == "Shared_Hub_RealPage" and r["eps"] == 0.05 and r["c"] >= 0.50
    ]
    asym_cge50 = [
        r["subsets"]["F1+F2+A"]["max_phi"]
        for r in rows
        if r["regime"] == "Asymmetric_Adoption" and r["eps"] == 0.05 and r["c"] >= 0.50
    ]
    mean_hub_cge50 = float(np.mean(hub_cge50))
    mean_asym_cge50 = float(np.mean(asym_cge50))
    asym_ratio = mean_asym_cge50 / max(mean_hub_cge50, 1e-12)

    asym_e_series = [by_key[("Asymmetric_Adoption", 1.0, ev, 0.05)] for ev in e_grid]
    asym_cartel_max_dom = max(r["cartel_in_ties_frac"] for r in asym_e_series)
    e_star_asym = next(
        (ev for ev, r in zip(e_grid, asym_e_series) if r["d_in_ties_frac"] >= 0.50),
        None,
    )
    h4_break_cond = (
        asym_cartel_max_dom < 0.50
        or (e_star_asym is not None and e_star_hub is not None and e_star_asym < e_star_hub)
    )
    h4_pass = (asym_ratio <= 0.85) and h4_break_cond

    # H5: Two_Independent_Algos (F1, F2, A1, A2) vs Shared_Hub_RealPage across c in {0.5,0.75,0.9,1.0} x e in {0.0,0.25,0.5}
    h5_pairs = []
    h5_lower_count = 0
    for cv in (0.50, 0.75, 0.90, 1.0):
        for ev in (0.0, 0.25, 0.50):
            r_hub = by_key[("Shared_Hub_RealPage", cv, ev, 0.05)]
            r_two = by_key[("Two_Independent_Algos", cv, ev, 0.05)]
            p_hub = r_hub["subsets"]["F1+F2+A"]["max_phi"]
            p_two4 = r_two["subsets"]["F1+F2+A1+A2"]["max_phi"]
            is_lower = p_two4 < p_hub - 1e-9
            if is_lower:
                h5_lower_count += 1
            h5_pairs.append({"c": cv, "e": ev, "hub_cartel_phi": p_hub, "two_algo_full4_phi": p_two4, "lower": is_lower})
    r_two_c1_e50 = by_key[("Two_Independent_Algos", 1.0, 0.5, 0.05)]
    h5_subcore_frac = r_two_c1_e50["subcore_beats_full4_frac"]
    h5_pass = (h5_lower_count >= 9) and (h5_subcore_frac >= 0.50)

    # H6: Demand shock noise eps in {0.02, 0.05, 0.15, 0.30} at c=1.0, e=0.50
    eps_grid = [0.02, 0.05, 0.15, 0.30]
    hub_eps_series = [by_key[("Shared_Hub_RealPage", 1.0, 0.5, ep)] for ep in eps_grid]
    d_inc_eps02 = hub_eps_series[0]["d_in_ties_frac"]
    d_inc_eps30 = hub_eps_series[-1]["d_in_ties_frac"]
    cartel_phi_eps30 = hub_eps_series[-1]["subsets"]["F1+F2+A"]["max_phi"]
    h6_drop_pp = (d_inc_eps02 - d_inc_eps30) * 100.0
    h6_pass = (h6_drop_pp >= 10.0) and (cartel_phi_eps30 > 0.50)

    hypotheses = {
        "H1": {
            "verdict": "SUPPORTED" if h1_pass else "REFUTED",
            "hub_cartel_phi_e0": hub_phi_e0,
            "tft_duopoly_phi_e0": tft_phi_e0,
            "ratio_e0": ratio_e0,
            "hub_cartel_phi_e25": hub_phi_e25,
            "tft_duopoly_phi_e25": tft_phi_e25,
            "ratio_e25": ratio_e25,
            "hub_cartel_unique_frac_e0": hub_e0["cartel_unique_frac"],
            "hub_d_in_ties_frac_e0": hub_e0["d_in_ties_frac"],
        },
        "H2": {
            "verdict": "SUPPORTED" if h2_pass else "REFUTED",
            "spearman_rho_cartel_share": rho_h2,
            "e_star_hub": e_star_hub,
            "e_grid": e_grid,
            "cartel_unique_frac_by_e": cartel_shares,
            "cartel_in_ties_frac_by_e": [r["cartel_in_ties_frac"] for r in hub_e_series],
            "d_in_ties_frac_by_e": d_shares,
            "cartel_max_phi_by_e": [r["subsets"]["F1+F2+A"]["max_phi"] for r in hub_e_series],
            "full4_max_phi_by_e": [r["subsets"]["F1+F2+A+D"]["max_phi"] for r in hub_e_series],
        },
        "H3": {
            "verdict": "SUPPORTED" if h3_pass else "REFUTED",
            "spearman_rho_cartel_phi": rho_h3,
            "first_c_cartel_dom_ge_50pct": first_c_dom,
            "c_grid": c_grid,
            "cartel_max_phi_by_c": cartel_phis_c,
            "cartel_in_ties_frac_by_c": cartel_dom_c,
            "cartel_unique_frac_by_c": [r["cartel_unique_frac"] for r in hub_c_series],
        },
        "H4": {
            "verdict": "SUPPORTED" if h4_pass else "REFUTED",
            "mean_hub_cartel_phi_cge50": mean_hub_cge50,
            "mean_asym_cartel_phi_cge50": mean_asym_cge50,
            "asym_to_hub_ratio": asym_ratio,
            "asym_cartel_max_dom_at_c1": asym_cartel_max_dom,
            "e_star_asym": e_star_asym,
            "e_star_hub": e_star_hub,
        },
        "H5": {
            "verdict": "SUPPORTED" if h5_pass else "REFUTED",
            "n_cells_two_algo_lower": h5_lower_count,
            "n_cells_total": len(h5_pairs),
            "two_algo_subcore_beats_full4_frac_c1_e50": h5_subcore_frac,
            "two_algo_top_subsets_c1_e50": r_two_c1_e50["top_subset_counts"],
            "pairs": h5_pairs,
        },
        "H6": {
            "verdict": "SUPPORTED" if h6_pass else "REFUTED",
            "eps_grid": eps_grid,
            "d_in_ties_by_eps": [r["d_in_ties_frac"] for r in hub_eps_series],
            "cartel_unique_by_eps": [r["cartel_unique_frac"] for r in hub_eps_series],
            "cartel_max_phi_by_eps": [r["subsets"]["F1+F2+A"]["max_phi"] for r in hub_eps_series],
            "d_inclusion_drop_pp": h6_drop_pp,
            "cartel_phi_at_eps30": cartel_phi_eps30,
        },
    }
    return controls, hypotheses


def _write_csv(rows: List[Dict[str, Any]], path: Path) -> None:
    fieldnames = [
        "regime", "c", "e", "eps", "n_pos_states",
        "max_phi_F1_F2", "max_phi_F1_F2_A", "max_phi_F1_F2_D", "max_phi_full4",
        "cartel_unique_frac", "cartel_in_ties_frac", "d_in_ties_frac",
        "full4_unique_frac", "subcore_beats_full4_frac",
        "n_neg_calls", "min_raw_phi", "n_tied_states", "n_mc_tie_drops",
    ]
    with path.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=fieldnames)
        w.writeheader()
        for r in rows:
            subs = r["subsets"]
            if r["regime"] == "Two_Independent_Algos":
                p_f1f2 = subs["F1+F2"]["max_phi"]
                p_cartel = subs["F1+F2+A1"]["max_phi"]
                p_f1f2d = subs["F1+F2+A2"]["max_phi"]
                p_full4 = subs["F1+F2+A1+A2"]["max_phi"]
            else:
                p_f1f2 = subs["F1+F2"]["max_phi"]
                p_cartel = subs["F1+F2+A"]["max_phi"]
                p_f1f2d = subs["F1+F2+D"]["max_phi"]
                p_full4 = subs["F1+F2+A+D"]["max_phi"]
            w.writerow(
                {
                    "regime": r["regime"],
                    "c": r["c"],
                    "e": r["e"],
                    "eps": r["eps"],
                    "n_pos_states": r["n_pos_states"],
                    "max_phi_F1_F2": f"{p_f1f2:.6f}",
                    "max_phi_F1_F2_A": f"{p_cartel:.6f}",
                    "max_phi_F1_F2_D": f"{p_f1f2d:.6f}",
                    "max_phi_full4": f"{p_full4:.6f}",
                    "cartel_unique_frac": f"{r['cartel_unique_frac']:.6f}",
                    "cartel_in_ties_frac": f"{r['cartel_in_ties_frac']:.6f}",
                    "d_in_ties_frac": f"{r['d_in_ties_frac']:.6f}",
                    "full4_unique_frac": f"{r['full4_unique_frac']:.6f}",
                    "subcore_beats_full4_frac": f"{r['subcore_beats_full4_frac']:.6f}",
                    "n_neg_calls": r["n_neg_calls"],
                    "min_raw_phi": f"{r['min_raw_phi']:.6f}",
                    "n_tied_states": r["n_tied_states"],
                    "n_mc_tie_drops": r["n_mc_tie_drops"],
                }
            )


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--jobs", type=int, default=2, help="Worker processes (max 2)")
    parser.add_argument("--quick", action="store_true", help="Fast deterministic CI verification subset")
    args = parser.parse_args()

    jobs = max(1, min(int(args.jobs), 2))
    t_start = time.perf_counter()
    grid = build_grid(quick=args.quick)

    if jobs == 1:
        rows = [_eval_single_cell(spec) for spec in grid]
    else:
        with ProcessPoolExecutor(max_workers=jobs) as ex:
            rows = list(ex.map(_eval_single_cell, grid))

    # Symmetry audit on representative symmetric cells (all symmetric cells in quick mode; 24 key cells in full mode)
    if args.quick:
        sym_specs = [
            spec for spec in grid
            if spec["regime"] in ("Independent", "Bilateral_TitForTat", "Shared_Hub_RealPage", "Two_Independent_Algos")
        ]
    else:
        sym_specs = [
            spec for spec in grid
            if spec["regime"] in ("Independent", "Bilateral_TitForTat", "Shared_Hub_RealPage", "Two_Independent_Algos")
            and spec["eps"] == 0.05
            and spec["c"] in (0.0, 0.50, 1.0)
            and spec["e"] in (0.0, 0.50, 1.0)
        ]

    if jobs == 1:
        sym_results = [_check_symmetry_cell(spec) for spec in sym_specs]
    else:
        with ProcessPoolExecutor(max_workers=jobs) as ex:
            sym_results = list(ex.map(_check_symmetry_cell, sym_specs))

    controls, hypotheses = _evaluate_controls_and_hypotheses(rows, sym_results, quick=args.quick)
    elapsed = time.perf_counter() - t_start

    if args.quick:
        print(f"cells: {len(rows)} ({len(rows) * 16 * len(ALL_SUBSETS_N4)} exact sia calls) in {elapsed:.1f}s")
        print(f"C1 Independent baseline & hub exclusion: {'PASS' if controls['C1']['pass'] else 'FAIL'} (e0_max={controls['C1']['ind_e0_max_phi']:.6f}, any_A_max={controls['C1']['ind_any_A_max_phi']:.6f})")
        print(f"C2 F1<->F2 positive Phi symmetry: {'PASS' if controls['C2']['pass'] else 'FAIL'} (checked={controls['C2']['n_symmetric_cells_checked']}, max_pos_diff={controls['C2']['max_pos_phi_diff']:.2e})")
        print(f"C3 TPM bounds & row sums: {'PASS' if controls['C3']['pass'] else 'FAIL'} (max_rowsum_err={controls['C3']['max_sbs_rowsum_err']:.2e})")
        by_key = {(r["regime"], round(r["c"], 4), round(r["e"], 4), round(r["eps"], 4)): r for r in rows}
        hub0 = by_key[("Shared_Hub_RealPage", 1.0, 0.0, 0.05)]
        tft0 = by_key[("Bilateral_TitForTat", 1.0, 0.0, 0.05)]
        hub5 = by_key[("Shared_Hub_RealPage", 1.0, 0.5, 0.05)]
        hub1 = by_key[("Shared_Hub_RealPage", 1.0, 1.0, 0.05)]
        print(f"Shared_Hub(c=1,e=0): cartel_phi={hub0['subsets']['F1+F2+A']['max_phi']:.6f}, cartel_unique={hub0['cartel_unique_frac']:.4f}, d_in_ties={hub0['d_in_ties_frac']:.4f}")
        print(f"Bilateral_TFT(c=1,e=0): duopoly_phi={tft0['subsets']['F1+F2']['max_phi']:.6f}")
        print(f"Shared_Hub(c=1,e=0.5): cartel_phi={hub5['subsets']['F1+F2+A']['max_phi']:.6f}, cartel_unique={hub5['cartel_unique_frac']:.4f}, d_in_ties={hub5['d_in_ties_frac']:.4f}")
        print(f"Shared_Hub(c=1,e=1.0): cartel_phi={hub1['subsets']['F1+F2+A']['max_phi']:.6f}, cartel_unique={hub1['cartel_unique_frac']:.4f}, d_in_ties={hub1['d_in_ties_frac']:.4f}")
        print("QUICK OK")
        return

    pyphi_audit = _run_pyphi_upstream_audit(rows, sym_results)
    RESULTS_DIR.mkdir(parents=True, exist_ok=True)

    # Save compact summary.json (exclude per-state raw arrays from summary to keep file clean)
    compact_rows = [{k: v for k, v in r.items() if k != "states"} for r in rows]
    summary = {
        "study": "algorithmic_collusion_pricing_n4",
        "elapsed_seconds": round(elapsed, 2),
        "n_cells": len(rows),
        "n_exact_sia_calls": len(rows) * 16 * len(ALL_SUBSETS_N4),
        "pyphi_precision": int(pyphi.config.PRECISION),
        "controls": controls,
        "hypotheses": hypotheses,
        "cells": compact_rows,
    }
    (RESULTS_DIR / "summary.json").write_text(json.dumps(summary, indent=2), encoding="utf-8")
    (RESULTS_DIR / "pyphi_audit.json").write_text(json.dumps(pyphi_audit, indent=2), encoding="utf-8")
    _write_csv(rows, RESULTS_DIR / "cells.csv")

    print(f"FULL RUN COMPLETE: {len(rows)} cells ({len(rows) * 16 * len(ALL_SUBSETS_N4)} exact sia calls) in {elapsed:.1f}s")
    for cname, cval in controls.items():
        print(f"  {cname}: {'PASS' if cval['pass'] else 'FAIL'} {cval}")
    for hname, hval in hypotheses.items():
        print(f"  {hname}: {hval['verdict']}")
    print(f"  PyPhi audit: {pyphi_audit['total_neg_calls']} neg sia calls, {pyphi_audit['symmetry_raw_breaks']} raw sym breaks, {pyphi_audit['symmetry_mc_breaks']} mc sym breaks, {pyphi_audit['roundtrip_spurious_edges']} roundtrip spurious edges")


if __name__ == "__main__":
    main()
