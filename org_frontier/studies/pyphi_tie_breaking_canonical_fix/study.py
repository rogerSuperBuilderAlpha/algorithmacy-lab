"""Main runner for PyPhi 4.0 Tie-Breaking, Permutation Invariance & Negative-Phi
Canonical Fix Benchmark (PR Designs A-D across 324 forms, n = 3, 4, 5).

Usage:
    PYPHI_WELCOME_OFF=yes /workspace/obgs-venv/bin/python -m \
        org_frontier.studies.pyphi_tie_breaking_canonical_fix.study --jobs 2
    PYPHI_WELCOME_OFF=yes /workspace/obgs-venv/bin/python -m \
        org_frontier.studies.pyphi_tie_breaking_canonical_fix.study --quick --jobs 2
"""

from __future__ import annotations

import argparse
import csv
import json
import os
import sys
import time
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

import numpy as np
import pyphi
from pyphi import connectivity, new_big_phi as nbp
from pyphi.exceptions import StateUnreachableError
from pyphi.tpm import ExplicitTPM

from .canonical_fixes import (
    evaluate_system_state_ties,
    infer_cm_tol,
    _canonical_complex_key,
    maximal_complex_canonical,
    maximal_complexes,
    sia_clamped_early_exit,
    sia_full_minimization,
)
from .corpus import (
    CorpusForm,
    build_corpus,
    permute_state,
    permute_tpm_and_cm,
)

# Suppress progress bars and parallel cut overhead inside worker processes
pyphi.config.PROGRESS_BARS = False
pyphi.config.PARALLEL = False
pyphi.config.WELCOME_OFF = True

TOL = 1e-6


def _mc_label_set(mc) -> Optional[frozenset]:
    if not hasattr(mc, "node_indices") or not mc.node_indices:
        return None
    if not mc:
        return None
    return frozenset(mc.node_labels.coerce_to_labels(mc.node_indices))


def _mcs_label_sets(mcs) -> frozenset:
    out = []
    for c in mcs:
        if c and getattr(c, "node_indices", None):
            out.append(frozenset(c.node_labels.coerce_to_labels(c.node_indices)))
    return frozenset(out)


def _evaluate_form(form: CorpusForm) -> Dict[str, Any]:
    """Evaluate all controls and PR Designs A-D on a single CorpusForm."""
    pyphi.config.PROGRESS_BARS = False
    pyphi.config.PARALLEL = False

    n = form.n
    labels = tuple(f"N{i}" for i in range(n))
    perm = form.perm
    labels_p = tuple(labels[old_i] for old_i in perm)

    cm = form.true_cm
    tpm_p, cm_p = permute_tpm_and_cm(form.tpm, perm, cm)

    # C3: TPM permutation isomorphism check
    max_iso_err = 0.0
    for idx in range(1 << n):
        s_old = tuple((idx >> i) & 1 for i in range(n))
        s_new = permute_state(s_old, perm)
        idx_new = sum((b << j) for j, b in enumerate(s_new))
        expected = np.array([form.tpm[idx, old_i] for old_i in perm])
        err = float(np.max(np.abs(tpm_p[idx_new] - expected)))
        if err > max_iso_err:
            max_iso_err = err

    net = pyphi.Network(form.tpm, cm=cm, node_labels=labels)
    net_p = pyphi.Network(tpm_p, cm=cm_p, node_labels=labels_p)

    # Accumulators
    c1_pos_checked = 0
    c1_pos_mismatch = 0
    c3_det_checked = 0
    c3_det_mismatch = 0

    # Design A accumulators
    a_pos_states = 0
    a_base_fail_states = 0
    a_fix_set_fail_states = 0
    a_fix_canon_fail_states = 0
    a_null_phi_struct_hits = 0
    a_base_time = 0.0
    a_fix_time = 0.0
    a_tie_states = 0
    a_max_tie_count = 0

    # Design B accumulators
    b_states_eval = 0
    b_neg_states = 0
    b_base_neg_fail = 0
    b_b1_neg_fail = 0
    b_b2_neg_fail = 0
    b_max_base_neg_diff = 0.0
    b_base_time_all = 0.0
    b_b1_time_all = 0.0
    b_sc_nonpos_count = 0
    b_sc_nonpos_base_time = 0.0
    b_sc_nonpos_b2_time = 0.0

    # Design C accumulators
    c_states_eval = 0
    c_tied_states = 0
    c_nonzero_spread_states = 0
    c_flips_irred_states = 0
    c_max_spread = 0.0
    c_default_perm_fail_on_spread = 0
    c_min_perm_fail_on_spread = 0
    c_max_perm_fail_on_spread = 0
    c_default_time = 0.0
    c_all_ties_time = 0.0

    # Evaluate each candidate state
    is_strong_true = bool(
        cm is not None and connectivity.is_strong(cm, tuple(range(n)))
    )

    for s in form.states:
        s_p = permute_state(s, perm)
        try:
            sub = pyphi.Subsystem(net, s)
            sub_p = pyphi.Subsystem(net_p, s_p)
        except StateUnreachableError:
            continue

        # --- Design B: sia() vs B1 (clamped) vs B2 (full minimization) ---
        # Use fresh Subsystem instances for fair cold-cache timing
        sub_b1 = pyphi.Subsystem(net, s)
        t0 = time.perf_counter()
        res_base = nbp.sia(sub)
        t_base = time.perf_counter() - t0
        res_base_p = nbp.sia(sub_p)

        # C3 determinism check on first reachable state
        if c3_det_checked == 0:
            res_det = nbp.sia(pyphi.Subsystem(net, s))
            c3_det_checked += 1
            if abs(float(res_det.phi) - float(res_base.phi)) > 0.0:
                c3_det_mismatch += 1

        t0 = time.perf_counter()
        res_b1 = sia_clamped_early_exit(sub_b1)
        t_b1 = time.perf_counter() - t0
        res_b1_p = sia_clamped_early_exit(pyphi.Subsystem(net_p, s_p))

        b_states_eval += 1
        b_base_time_all += t_base
        b_b1_time_all += t_b1

        phi_base = float(res_base.phi)
        phi_base_p = float(res_base_p.phi)
        phi_b1 = float(res_b1.phi)
        phi_b1_p = float(res_b1_p.phi)

        # C1: positive phi exact identity
        if phi_base > 0.0:
            c1_pos_checked += 1
            if abs(phi_b1 - phi_base) > 0.0 or res_b1.partition != res_base.partition:
                c1_pos_mismatch += 1

        if phi_base < 0.0 or phi_base_p < 0.0:
            b_neg_states += 1
            diff_neg = abs(phi_base - phi_base_p)
            if diff_neg > b_max_base_neg_diff:
                b_max_base_neg_diff = diff_neg
            if diff_neg > TOL:
                b_base_neg_fail += 1
            if abs(phi_b1 - phi_b1_p) > TOL:
                b_b1_neg_fail += 1

        # B2 full minimization benchmark on strongly connected phi <= 0 states
        if is_strong_true and (phi_base <= 0.0 or phi_base_p <= 0.0):
            sub_b2 = pyphi.Subsystem(net, s)
            t0 = time.perf_counter()
            res_b2 = sia_full_minimization(sub_b2)
            t_b2 = time.perf_counter() - t0
            res_b2_p = sia_full_minimization(pyphi.Subsystem(net_p, s_p))
            b_sc_nonpos_count += 1
            b_sc_nonpos_base_time += t_base
            b_sc_nonpos_b2_time += t_b2
            if phi_base < 0.0 or phi_base_p < 0.0:
                if abs(float(res_b2.phi) - float(res_b2_p.phi)) > TOL:
                    b_b2_neg_fail += 1

        # --- Design C: system_state ties ---
        c_states_eval += 1
        t0 = time.perf_counter()
        tie_res = evaluate_system_state_ties(sub, clamp_nonpositive=True, first_phi=phi_b1)
        t_cties = t_b1 + (time.perf_counter() - t0)
        c_default_time += t_b1
        c_all_ties_time += t_cties

        if tie_res.n_ties >= 2:
            c_tied_states += 1
            if tie_res.spread > c_max_spread:
                c_max_spread = tie_res.spread
            if tie_res.flips_irreducibility:
                c_flips_irred_states += 1
            if tie_res.spread > TOL:
                c_nonzero_spread_states += 1
                tie_res_p = evaluate_system_state_ties(sub_p, clamp_nonpositive=True, first_phi=phi_b1_p)
                if abs(tie_res.default_phi - tie_res_p.default_phi) > TOL:
                    c_default_perm_fail_on_spread += 1
                if abs(tie_res.min_phi - tie_res_p.min_phi) > TOL:
                    c_min_perm_fail_on_spread += 1
                if abs(tie_res.max_phi - tie_res_p.max_phi) > TOL:
                    c_max_perm_fail_on_spread += 1

        # --- Design A: maximal_complex() vs maximal_complexes() ---
        net_a1 = pyphi.Network(form.tpm, cm=cm, node_labels=labels)
        net_a2 = pyphi.Network(form.tpm, cm=cm, node_labels=labels)
        t0 = time.perf_counter()
        mc_base = nbp.maximal_complex(net_a1, s)
        t_mc_base = time.perf_counter() - t0
        mc_base_p = nbp.maximal_complex(net_p, s_p)

        t0 = time.perf_counter()
        mcs_fix = maximal_complexes(net_a2, s)
        t_mc_fix = time.perf_counter() - t0
        mcs_fix_p = maximal_complexes(net_p, s_p)

        a_base_time += t_mc_base
        a_fix_time += t_mc_fix

        if not hasattr(mc_base, "node_indices"):
            a_null_phi_struct_hits += 1

        base_set = _mc_label_set(mc_base)
        base_set_p = _mc_label_set(mc_base_p)
        fix_sets = _mcs_label_sets(mcs_fix)
        fix_sets_p = _mcs_label_sets(mcs_fix_p)

        if len(fix_sets) > 0:
            a_pos_states += 1
            if len(fix_sets) >= 2:
                a_tie_states += 1
                if len(fix_sets) > a_max_tie_count:
                    a_max_tie_count = len(fix_sets)
            if base_set != base_set_p:
                a_base_fail_states += 1
            if fix_sets != fix_sets_p:
                a_fix_set_fail_states += 1

            # Check canonical single-pick invariance directly from mcs_fix / mcs_fix_p
            canon = min(mcs_fix, key=_canonical_complex_key)
            canon_p = min(mcs_fix_p, key=_canonical_complex_key)
            if _mc_label_set(canon) != _mc_label_set(canon_p):
                a_fix_canon_fail_states += 1

    # --- Design D: infer_cm(atol=1e-12) vs infer_cm(atol=0.0) & speedup ---
    d_applicable = form.family in ("macro_timescale_pk", "readonly_observer")
    d_has_absent = bool(d_applicable and form.has_absent_edges and form.true_cm is not None)
    d_spurious_exact = 0
    d_spurious_tol = 0
    d_fn_exact = 0
    d_fn_tol = 0
    d_weak_checked = 0
    d_weak_fn = 0

    d_speedup_applicable = False
    d_spurious_feedback_form = False
    d_time_all_ones = 0.0
    d_time_cm_exact = 0.0
    d_time_cm_tol = 0.0
    d_pos_phi_mismatch = 0

    if d_applicable and form.true_cm is not None:
        etpm = ExplicitTPM(form.tpm)
        cm_exact = infer_cm_tol(etpm, atol=0.0)
        cm_tol = infer_cm_tol(etpm, atol=1e-12)
        true_cm = form.true_cm

        d_spurious_exact = int(np.sum((true_cm == 0) & (cm_exact == 1)))
        d_spurious_tol = int(np.sum((true_cm == 0) & (cm_tol == 1)))
        d_fn_exact = int(np.sum((true_cm == 1) & (cm_exact == 0)))
        d_fn_tol = int(np.sum((true_cm == 1) & (cm_tol == 0)))

        if form.weak_edge_strength is not None:
            d_weak_checked = int(np.sum(true_cm == 1))
            d_weak_fn = d_fn_tol

        # Downstream sia() speedup on decoupled / readonly observer forms
        is_decoupled_true = not connectivity.is_strong(true_cm, tuple(range(n)))
        if is_decoupled_true and form.weak_edge_strength is None:
            d_speedup_applicable = True
            d_spurious_feedback_form = bool(
                connectivity.is_strong(cm_exact, tuple(range(n)))
            )
            net_all1 = pyphi.Network(form.tpm)  # default all-ones CM
            net_exact = pyphi.Network(form.tpm, cm=cm_exact)
            net_tol = pyphi.Network(form.tpm, cm=cm_tol)

            for s in form.states:
                try:
                    sub_all1 = pyphi.Subsystem(net_all1, s)
                    sub_exact = pyphi.Subsystem(net_exact, s)
                    sub_tol = pyphi.Subsystem(net_tol, s)
                except StateUnreachableError:
                    continue

                t0 = time.perf_counter()
                r_all1 = nbp.sia(sub_all1)
                d_time_all_ones += time.perf_counter() - t0

                t0 = time.perf_counter()
                r_exact = nbp.sia(sub_exact)
                d_time_cm_exact += time.perf_counter() - t0

                t0 = time.perf_counter()
                r_tol = nbp.sia(sub_tol)
                d_time_cm_tol += time.perf_counter() - t0

                # Check Phi > 0 consistency
                p_all1 = max(0.0, float(r_all1.phi))
                p_tol = max(0.0, float(r_tol.phi))
                if abs(p_all1 - p_tol) > TOL:
                    d_pos_phi_mismatch += 1

    return {
        "form_id": form.form_id,
        "family": form.family,
        "n": n,
        "max_iso_err": max_iso_err,
        "c1_pos_checked": c1_pos_checked,
        "c1_pos_mismatch": c1_pos_mismatch,
        "c3_det_checked": c3_det_checked,
        "c3_det_mismatch": c3_det_mismatch,
        # Design A
        "a_pos_states": a_pos_states,
        "a_base_fail_states": a_base_fail_states,
        "a_fix_set_fail_states": a_fix_set_fail_states,
        "a_fix_canon_fail_states": a_fix_canon_fail_states,
        "a_null_phi_struct_hits": a_null_phi_struct_hits,
        "a_base_time": a_base_time,
        "a_fix_time": a_fix_time,
        "a_tie_states": a_tie_states,
        "a_max_tie_count": a_max_tie_count,
        # Design B
        "b_states_eval": b_states_eval,
        "b_neg_states": b_neg_states,
        "b_base_neg_fail": b_base_neg_fail,
        "b_b1_neg_fail": b_b1_neg_fail,
        "b_b2_neg_fail": b_b2_neg_fail,
        "b_max_base_neg_diff": b_max_base_neg_diff,
        "b_base_time_all": b_base_time_all,
        "b_b1_time_all": b_b1_time_all,
        "b_sc_nonpos_count": b_sc_nonpos_count,
        "b_sc_nonpos_base_time": b_sc_nonpos_base_time,
        "b_sc_nonpos_b2_time": b_sc_nonpos_b2_time,
        # Design C
        "c_states_eval": c_states_eval,
        "c_tied_states": c_tied_states,
        "c_nonzero_spread_states": c_nonzero_spread_states,
        "c_flips_irred_states": c_flips_irred_states,
        "c_max_spread": c_max_spread,
        "c_default_perm_fail_on_spread": c_default_perm_fail_on_spread,
        "c_min_perm_fail_on_spread": c_min_perm_fail_on_spread,
        "c_max_perm_fail_on_spread": c_max_perm_fail_on_spread,
        "c_default_time": c_default_time,
        "c_all_ties_time": c_all_ties_time,
        # Design D
        "d_applicable": d_applicable,
        "d_has_absent": d_has_absent,
        "d_spurious_exact": d_spurious_exact,
        "d_spurious_tol": d_spurious_tol,
        "d_fn_exact": d_fn_exact,
        "d_fn_tol": d_fn_tol,
        "d_weak_checked": d_weak_checked,
        "d_weak_fn": d_weak_fn,
        "d_speedup_applicable": d_speedup_applicable,
        "d_spurious_feedback_form": d_spurious_feedback_form,
        "d_time_all_ones": d_time_all_ones,
        "d_time_cm_exact": d_time_cm_exact,
        "d_time_cm_tol": d_time_cm_tol,
        "d_pos_phi_mismatch": d_pos_phi_mismatch,
    }


def _aggregate(rows: List[Dict[str, Any]], elapsed_s: float, quick: bool) -> Dict[str, Any]:
    # Controls
    c1_checked = sum(r["c1_pos_checked"] for r in rows)
    c1_mismatch = sum(r["c1_pos_mismatch"] for r in rows)
    c1_pass = c1_checked > 0 and c1_mismatch == 0

    c2_checked = sum(r["d_weak_checked"] for r in rows)
    c2_fn = sum(r["d_weak_fn"] for r in rows)
    c2_pass = c2_checked > 0 and c2_fn == 0

    c3_iso_max = max(r["max_iso_err"] for r in rows)
    c3_det_checked = sum(r["c3_det_checked"] for r in rows)
    c3_det_mismatch = sum(r["c3_det_mismatch"] for r in rows)
    c3_pass = c3_iso_max == 0.0 and c3_det_checked > 0 and c3_det_mismatch == 0

    # Design A
    a_pos_forms = [r for r in rows if r["a_pos_states"] > 0]
    a_base_fail_forms = [r for r in a_pos_forms if r["a_base_fail_states"] > 0]
    a_fix_set_fail_forms = [r for r in a_pos_forms if r["a_fix_set_fail_states"] > 0]
    a_fix_canon_fail_forms = [r for r in a_pos_forms if r["a_fix_canon_fail_states"] > 0]
    a_base_fail_rate = len(a_base_fail_forms) / max(1, len(a_pos_forms))
    a_fix_set_fail_rate = len(a_fix_set_fail_forms) / max(1, len(a_pos_forms))
    a_fix_canon_fail_rate = len(a_fix_canon_fail_forms) / max(1, len(a_pos_forms))
    a_base_t = sum(r["a_base_time"] for r in rows)
    a_fix_t = sum(r["a_fix_time"] for r in rows)
    a_overhead_pct = ((a_fix_t - a_base_t) / max(1e-12, a_base_t)) * 100.0
    a_null_hits = sum(r["a_null_phi_struct_hits"] for r in rows)
    a_pos_states_tot = sum(r["a_pos_states"] for r in rows)
    a_tie_states_tot = sum(r["a_tie_states"] for r in rows)
    a_base_fail_states_tot = sum(r["a_base_fail_states"] for r in rows)
    a_max_ties = max(r["a_max_tie_count"] for r in rows)

    # Design B
    b_states_tot = sum(r["b_states_eval"] for r in rows)
    b_neg_tot = sum(r["b_neg_states"] for r in rows)
    b_base_neg_fail = sum(r["b_base_neg_fail"] for r in rows)
    b_b1_neg_fail = sum(r["b_b1_neg_fail"] for r in rows)
    b_b2_neg_fail = sum(r["b_b2_neg_fail"] for r in rows)
    b_base_neg_fail_rate = b_base_neg_fail / max(1, b_neg_tot)
    b_b1_neg_fail_rate = b_b1_neg_fail / max(1, b_neg_tot)
    b_b2_neg_fail_rate = b_b2_neg_fail / max(1, b_neg_tot)
    b_max_neg_diff = max(r["b_max_base_neg_diff"] for r in rows)
    b_base_t = sum(r["b_base_time_all"] for r in rows)
    b_b1_t = sum(r["b_b1_time_all"] for r in rows)
    b_b1_overhead_pct = ((b_b1_t - b_base_t) / max(1e-12, b_base_t)) * 100.0

    # B2 slowdown by n
    b2_by_n: Dict[str, Dict[str, Any]] = {}
    for n_val in (3, 4, 5):
        sub_r = [r for r in rows if r["n"] == n_val and r["b_sc_nonpos_count"] > 0]
        cnt = sum(r["b_sc_nonpos_count"] for r in sub_r)
        t0 = sum(r["b_sc_nonpos_base_time"] for r in sub_r)
        t2 = sum(r["b_sc_nonpos_b2_time"] for r in sub_r)
        b2_by_n[str(n_val)] = {
            "states": cnt,
            "base_time_s": round(t0, 6),
            "b2_time_s": round(t2, 6),
            "slowdown_x": round(t2 / max(1e-12, t0), 3) if cnt > 0 else None,
        }

    # Design C
    c_eval_tot = sum(r["c_states_eval"] for r in rows)
    c_tied_tot = sum(r["c_tied_states"] for r in rows)
    c_tied_rate = c_tied_tot / max(1, c_eval_tot)
    c_spread_tot = sum(r["c_nonzero_spread_states"] for r in rows)
    c_spread_rate_of_tied = c_spread_tot / max(1, c_tied_tot)
    c_flips_tot = sum(r["c_flips_irred_states"] for r in rows)
    c_max_spread = max(r["c_max_spread"] for r in rows)
    c_def_fail = sum(r["c_default_perm_fail_on_spread"] for r in rows)
    c_min_fail = sum(r["c_min_perm_fail_on_spread"] for r in rows)
    c_max_fail = sum(r["c_max_perm_fail_on_spread"] for r in rows)
    c_def_fail_rate = c_def_fail / max(1, c_spread_tot)
    c_min_fail_rate = c_min_fail / max(1, c_spread_tot)
    c_max_fail_rate = c_max_fail / max(1, c_spread_tot)
    c_def_t = sum(r["c_default_time"] for r in rows)
    c_all_t = sum(r["c_all_ties_time"] for r in rows)
    c_overhead_x = c_all_t / max(1e-12, c_def_t)

    # Design D
    d_absent_forms = [
        r for r in rows if r["d_has_absent"] and r["d_weak_checked"] == 0
    ]
    d_forms_with_spurious_exact = [
        r for r in d_absent_forms if r["d_spurious_exact"] > 0
    ]
    d_spurious_exact_tot = sum(r["d_spurious_exact"] for r in d_absent_forms)
    d_spurious_tol_tot = sum(r["d_spurious_tol"] for r in d_absent_forms)
    d_spurious_form_rate = len(d_forms_with_spurious_exact) / max(1, len(d_absent_forms))
    d_spurious_elim_rate = (
        (d_spurious_exact_tot - d_spurious_tol_tot) / d_spurious_exact_tot
        if d_spurious_exact_tot > 0
        else 1.0
    )
    d_fn_tol_tot = sum(r["d_fn_tol"] for r in rows if r["d_applicable"])

    d_sp_forms = [r for r in rows if r["d_speedup_applicable"] and r["d_time_cm_tol"] > 0]
    ratios_vs_all1 = [
        r["d_time_all_ones"] / max(1e-12, r["d_time_cm_tol"]) for r in d_sp_forms
    ]
    d_spurious_fb_forms = [
        r for r in d_sp_forms if r["d_spurious_feedback_form"]
    ]
    ratios_vs_exact_fb = [
        r["d_time_cm_exact"] / max(1e-12, r["d_time_cm_tol"])
        for r in d_spurious_fb_forms
    ]
    d_median_speedup_all1 = float(np.median(ratios_vs_all1)) if ratios_vs_all1 else 0.0
    d_median_speedup_exact_fb = (
        float(np.median(ratios_vs_exact_fb)) if ratios_vs_exact_fb else 0.0
    )
    d_pos_mismatch_tot = sum(r["d_pos_phi_mismatch"] for r in d_sp_forms)

    # Hypothesis verdicts (strictly matching pre-registered hypotheses.md)
    h1_pass = (
        a_base_fail_rate >= 0.15
        and a_fix_set_fail_rate == 0.0
        and a_overhead_pct <= 5.0
    )
    h2_pass = (
        b_base_neg_fail_rate >= 0.20
        and b_b1_neg_fail_rate == 0.0
        and abs(b_b1_overhead_pct) <= 10.0
    )
    n4_slow = b2_by_n["4"]["slowdown_x"] or 0.0
    n5_slow = b2_by_n["5"]["slowdown_x"] or 0.0
    h3_pass = b_b2_neg_fail_rate == 0.0 and n4_slow >= 2.0 and n5_slow >= 5.0
    h4_pass = (
        c_tied_rate >= 0.25
        and c_spread_rate_of_tied >= 0.02
        and c_spread_tot > 0
        and c_def_fail_rate >= 0.50
        and c_min_fail_rate == 0.0
        and c_max_fail_rate == 0.0
    )
    h5_pass = (
        d_spurious_form_rate >= 0.30
        and d_spurious_elim_rate >= 0.99
        and d_fn_tol_tot == 0
    )
    h6_pass = (
        d_median_speedup_all1 >= 5.0
        and d_median_speedup_exact_fb >= 2.0
        and d_pos_mismatch_tot == 0
    )

    verdicts = {
        "H1": "S" if h1_pass else "R",
        "H2": "S" if h2_pass else "R",
        "H3": "S" if h3_pass else "R",
        "H4": "S" if h4_pass else "R",
        "H5": "S" if h5_pass else "R",
        "H6": "S" if h6_pass else "R",
    }

    return {
        "study": "pyphi_tie_breaking_canonical_fix",
        "quick": quick,
        "n_forms": len(rows),
        "elapsed_s": round(elapsed_s, 2),
        "controls": {
            "C1": {
                "pass": c1_pass,
                "pos_checked": c1_checked,
                "pos_mismatch": c1_mismatch,
            },
            "C2": {
                "pass": c2_pass,
                "weak_edges_checked": c2_checked,
                "weak_edges_fn": c2_fn,
            },
            "C3": {
                "pass": c3_pass,
                "max_tpm_iso_err": c3_iso_max,
                "det_checked": c3_det_checked,
                "det_mismatch": c3_det_mismatch,
            },
        },
        "design_A": {
            "pos_forms": len(a_pos_forms),
            "base_fail_forms": len(a_base_fail_forms),
            "base_fail_rate": round(a_base_fail_rate, 6),
            "fix_set_fail_forms": len(a_fix_set_fail_forms),
            "fix_set_fail_rate": round(a_fix_set_fail_rate, 6),
            "fix_canon_fail_forms": len(a_fix_canon_fail_forms),
            "fix_canon_fail_rate": round(a_fix_canon_fail_rate, 6),
            "pos_states_total": a_pos_states_tot,
            "tie_states_total": a_tie_states_tot,
            "base_fail_states_total": a_base_fail_states_tot,
            "max_tie_count": a_max_ties,
            "null_phi_structure_hits": a_null_hits,
            "base_time_s": round(a_base_t, 4),
            "fix_time_s": round(a_fix_t, 4),
            "overhead_pct": round(a_overhead_pct, 2),
        },
        "design_B": {
            "states_eval": b_states_tot,
            "neg_states": b_neg_tot,
            "base_neg_fail": b_base_neg_fail,
            "base_neg_fail_rate": round(b_base_neg_fail_rate, 6),
            "b1_neg_fail": b_b1_neg_fail,
            "b1_neg_fail_rate": round(b_b1_neg_fail_rate, 6),
            "b2_neg_fail": b_b2_neg_fail,
            "b2_neg_fail_rate": round(b_b2_neg_fail_rate, 6),
            "max_base_neg_diff": round(b_max_neg_diff, 6),
            "base_time_all_s": round(b_base_t, 4),
            "b1_time_all_s": round(b_b1_t, 4),
            "b1_overhead_pct": round(b_b1_overhead_pct, 2),
            "b2_slowdown_by_n": b2_by_n,
        },
        "design_C": {
            "states_eval": c_eval_tot,
            "tied_states": c_tied_tot,
            "tied_rate": round(c_tied_rate, 6),
            "nonzero_spread_states": c_spread_tot,
            "nonzero_spread_rate_of_tied": round(c_spread_rate_of_tied, 6),
            "flips_irred_states": c_flips_tot,
            "max_spread": round(c_max_spread, 6),
            "default_perm_fail_on_spread": c_def_fail,
            "default_perm_fail_rate": round(c_def_fail_rate, 6),
            "min_perm_fail_on_spread": c_min_fail,
            "max_perm_fail_on_spread": c_max_fail,
            "default_time_s": round(c_def_t, 4),
            "all_ties_time_s": round(c_all_t, 4),
            "all_ties_overhead_x": round(c_overhead_x, 3),
        },
        "design_D": {
            "absent_edge_forms": len(d_absent_forms),
            "forms_with_spurious_exact": len(d_forms_with_spurious_exact),
            "spurious_form_rate_exact": round(d_spurious_form_rate, 6),
            "spurious_edges_exact": d_spurious_exact_tot,
            "spurious_edges_tol": d_spurious_tol_tot,
            "spurious_elim_rate": round(d_spurious_elim_rate, 6),
            "false_negatives_tol": d_fn_tol_tot,
            "speedup_forms": len(d_sp_forms),
            "spurious_feedback_forms": len(d_spurious_fb_forms),
            "median_speedup_vs_all_ones": round(d_median_speedup_all1, 2),
            "median_speedup_vs_exact_fb": round(d_median_speedup_exact_fb, 2),
            "pos_phi_mismatch": d_pos_mismatch_tot,
        },
        "verdicts": verdicts,
    }


def _build_pyphi_audit(summary: Dict[str, Any]) -> Dict[str, Any]:
    """Produce ready-to-submit upstream PyPhi 4.0 PR specs (Designs A-D)."""
    da = summary["design_A"]
    db = summary["design_B"]
    dc = summary["design_C"]
    dd = summary["design_D"]

    return {
        "pyphi_pin": "b78d0e342",
        "graphillion_stub_disclosed": True,
        "corpus_size": summary["n_forms"],
        "pr_specs": [
            {
                "id": "PYPHI-PR-A",
                "title": "Add tie-preserving maximal_complexes() and canonical tie-break option to maximal_complex()",
                "target_file": "pyphi/new_big_phi/__init__.py",
                "target_lines": "578-583",
                "severity": "High",
                "backward_compatible": True,
                "root_cause": "maximal_complex() calls Python max() over irreducible_complexes(), silently dropping tied maximal complexes in node-index iteration order and returning NullPhiStructure() (causing AttributeError on .phi/.node_indices) when empty.",
                "diff_outline": [
                    "Add maximal_complexes(network, state, **kwargs) -> list[SystemIrreducibilityAnalysis] returning all tied maximal irreducible complexes ([] if none).",
                    "Update maximal_complex(network, state, tie_break='first'|'canonical', **kwargs) to call maximal_complexes(), attach .set_ties(ties), and return NullSystemIrreducibilityAnalysis(...) instead of NullPhiStructure() when empty.",
                ],
                "before_after": {
                    "relabeling_failure_rate_before": da["base_fail_rate"],
                    "relabeling_failure_rate_after_set": da["fix_set_fail_rate"],
                    "relabeling_failure_rate_after_canonical": da["fix_canon_fail_rate"],
                    "null_phi_structure_hits_before": da["null_phi_structure_hits"],
                    "wall_clock_overhead_pct": da["overhead_pct"],
                },
                "unit_test_outline": "test_maximal_complexes_node_relabeling_invariance: assert set of node-label frozensets from maximal_complexes(net, s) equals maximal_complexes(permute(net, pi), pi(s)) on symmetric 3-node XOR/AND and 4-node ring/quorum networks.",
            },
            {
                "id": "PYPHI-PR-B",
                "title": "Clamp non-positive early-exit sia() phi to 0.0 (default) and add shortcircuit=False full-minimization option",
                "target_file": "pyphi/new_big_phi/__init__.py",
                "target_lines": "345-405",
                "severity": "High",
                "backward_compatible": True,
                "root_cause": "MapReduce(..., shortcircuit_func=utils.is_falsy) exits on the first partition with phi_s <= 0, returning a raw negative sia.phi that depends on partition enumeration order (and hence node numbering).",
                "diff_outline": [
                    "B1 (recommended default): After MapReduce.run() in sia(), if not mip_sia and mip_sia.phi < 0, clamp mip_sia.phi = PyPhiFloat(0.0) and mip_sia.normalized_phi = PyPhiFloat(0.0). Preserves 100% of phi > 0 results and exact early-exit speed.",
                    "B2 (opt-in diagnostic): Expose shortcircuit: bool = True parameter in sia() so callers needing exact global minimum negative phi_s can pass shortcircuit=False.",
                ],
                "before_after": {
                    "neg_phi_perm_fail_rate_before": db["base_neg_fail_rate"],
                    "neg_phi_perm_fail_rate_after_B1": db["b1_neg_fail_rate"],
                    "neg_phi_perm_fail_rate_after_B2": db["b2_neg_fail_rate"],
                    "max_base_neg_diff_bits": db["max_base_neg_diff"],
                    "B1_overhead_pct": db["b1_overhead_pct"],
                    "B2_slowdown_by_n": db["b2_slowdown_by_n"],
                },
                "unit_test_outline": "test_sia_negative_phi_permutation_invariance: verify sia(sub).phi == sia(permuted_sub).phi == 0.0 under B1 and identical negative global min under B2 across relabeled stochastic logistic and quorum networks.",
            },
            {
                "id": "PYPHI-PR-C",
                "title": "Expose system_intrinsic_information_ties() and tie_resolution='first'|'min'|'max'|'all' in sia()",
                "target_file": "pyphi/new_big_phi/__init__.py",
                "target_lines": "35-65, 369-370",
                "severity": "Medium",
                "backward_compatible": True,
                "root_cause": "system_intrinsic_information() drops cause.ties and effect.ties (returning ties[0]), even though tied (cause, effect) system states can produce different sia.phi values and flip irreducibility under node relabeling.",
                "diff_outline": [
                    "Add system_intrinsic_information_ties(subsystem, ...) -> list[SystemStateSpecification] returning the Cartesian product of cause.ties x effect.ties.",
                    "Add optional system_state_ties='first'|'min'|'max'|'all' argument to sia() with default 'first' for backward compatibility and zero overhead when len(ties) == 1.",
                ],
                "before_after": {
                    "tied_state_prevalence": dc["tied_rate"],
                    "nonzero_spread_rate_of_tied": dc["nonzero_spread_rate_of_tied"],
                    "flips_irreducibility_states": dc["flips_irred_states"],
                    "max_spread_bits": dc["max_spread"],
                    "default_perm_fail_rate_on_spread": dc["default_perm_fail_rate"],
                    "min_max_perm_fail_count": dc["min_perm_fail_on_spread"] + dc["max_perm_fail_on_spread"],
                    "all_ties_overhead_x": dc["all_ties_overhead_x"],
                },
                "unit_test_outline": "test_system_state_ties_invariance: verify min/max/all tie resolution is invariant under node relabeling on tied-state networks where default ties[0] diverges.",
            },
            {
                "id": "PYPHI-PR-D",
                "title": "Add atol=1e-12 tolerance parameter to ExplicitTPM.infer_edge() and infer_cm()",
                "target_file": "pyphi/tpm.py",
                "target_lines": "470-489",
                "severity": "High",
                "backward_compatible": True,
                "root_cause": "ExplicitTPM.infer_edge() uses exact float != (tpm[a_off][b] != tpm[a_on][b]), inventing spurious edges from 1e-17..1e-15 rounding residuals in matrix powers (P^k) and marginalized observer TPMs, defeating connectivity.is_strong().",
                "diff_outline": [
                    "Change infer_edge(self, a, b, contexts, atol=1e-12) to test abs(tpm[a_off][b] - tpm[a_on][b]) > atol.",
                    "Change infer_cm(self, atol=1e-12) to forward atol to infer_edge(); atol=0.0 preserves exact legacy != behavior.",
                ],
                "before_after": {
                    "spurious_form_rate_before": dd["spurious_form_rate_exact"],
                    "spurious_edges_before": dd["spurious_edges_exact"],
                    "spurious_edges_after": dd["spurious_edges_tol"],
                    "spurious_elim_rate": dd["spurious_elim_rate"],
                    "false_negatives_after": dd["false_negatives_tol"],
                    "median_sia_speedup_vs_all_ones": dd["median_speedup_vs_all_ones"],
                    "median_sia_speedup_vs_exact_spurious_fb": dd["median_speedup_vs_exact_fb"],
                    "pos_phi_mismatch": dd["pos_phi_mismatch"],
                },
                "unit_test_outline": "test_infer_cm_atol_matrix_power_and_weak_edge: verify infer_cm(atol=1e-12) removes 1e-16 spurious edges on noisy P^2/P^3 and read-only observer TPMs while retaining genuine 1e-6 weak edges.",
            },
        ],
        "additional_pyphi_issues_observed": [
            {
                "id": "PYPHI-ERG-01",
                "title": "MapReduce(..., shortcircuit_func=None) crashes with TypeError in sequential execution",
                "target_file": "pyphi/parallel/__init__.py",
                "target_lines": "77",
                "severity": "Low",
                "description": "Passing shortcircuit_func=None explicitly to MapReduce() raises TypeError: 'NoneType' object is not callable in shortcircuit() during _run_sequential(). Callers must omit the kwarg or pass lambda _: False.",
            }
        ],
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="PyPhi 4.0 Canonical Fix Benchmark (PR Designs A-D)")
    parser.add_argument("--quick", action="store_true", help="Run 36-form stratified quick benchmark")
    parser.add_argument("--jobs", type=int, default=2, help="Worker processes (max 2)")
    parser.add_argument("--no-save", action="store_true", help="Do not overwrite results/ files")
    args = parser.parse_args()

    jobs = max(1, min(2, args.jobs))
    forms = build_corpus(seed=20261218, quick=args.quick)

    t_start = time.perf_counter()
    if jobs == 1:
        rows = [_evaluate_form(f) for f in forms]
    else:
        with ProcessPoolExecutor(max_workers=jobs) as ex:
            rows = list(ex.map(_evaluate_form, forms))
    elapsed = time.perf_counter() - t_start

    summary = _aggregate(rows, elapsed, quick=args.quick)
    audit = _build_pyphi_audit(summary)

    # Save results only on full runs (unless --no-save is passed)
    if not args.quick and not args.no_save:
        res_dir = Path(__file__).resolve().parent / "results"
        res_dir.mkdir(parents=True, exist_ok=True)
        (res_dir / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")
        (res_dir / "pyphi_audit.json").write_text(json.dumps(audit, indent=2) + "\n")
        if rows:
            with (res_dir / "corpus_metrics.csv").open("w", newline="") as fh:
                writer = csv.DictWriter(fh, fieldnames=list(rows[0].keys()))
                writer.writeheader()
                writer.writerows(rows)

    c = summary["controls"]
    da = summary["design_A"]
    db = summary["design_B"]
    dc = summary["design_C"]
    dd = summary["design_D"]
    v = summary["verdicts"]

    print(f"CORPUS: {summary['n_forms']} forms (quick={summary['quick']}) in {summary['elapsed_s']:.2f}s")
    print(f"C1 positive-Phi exact identity (B1): {'PASS' if c['C1']['pass'] else 'FAIL'} ({c['C1']['pos_checked']} checked, {c['C1']['pos_mismatch']} mismatches)")
    print(f"C2 weak-edge zero FN (D, atol=1e-12): {'PASS' if c['C2']['pass'] else 'FAIL'} ({c['C2']['weak_edges_checked']} checked, {c['C2']['weak_edges_fn']} FN)")
    print(f"C3 permutation isomorphism & determinism: {'PASS' if c['C3']['pass'] else 'FAIL'} (max_iso_err={c['C3']['max_tpm_iso_err']:.1e}, det_mismatch={c['C3']['det_mismatch']}/{c['C3']['det_checked']})")
    print(f"Design A (maximal_complexes): base_fail={da['base_fail_forms']}/{da['pos_forms']} ({da['base_fail_rate']*100:.2f}%), fix_set_fail={da['fix_set_fail_forms']}/{da['pos_forms']} ({da['fix_set_fail_rate']*100:.2f}%), fix_canon_fail={da['fix_canon_fail_forms']}/{da['pos_forms']}, overhead={da['overhead_pct']:+.2f}%, NullPhiStruct_hits={da['null_phi_structure_hits']} -> H1 {v['H1']}")
    print(f"Design B1 (clamped early-exit): neg_states={db['neg_states']}, base_fail={db['base_neg_fail']}/{db['neg_states']} ({db['base_neg_fail_rate']*100:.2f}%), b1_fail={db['b1_neg_fail']}/{db['neg_states']} ({db['b1_neg_fail_rate']*100:.2f}%), max_diff={db['max_base_neg_diff']:.6f}, overhead={db['b1_overhead_pct']:+.2f}% -> H2 {v['H2']}")
    print(f"Design B2 (full minimization): b2_fail={db['b2_neg_fail']}/{db['neg_states']}, slowdown n=3:{db['b2_slowdown_by_n']['3']['slowdown_x']}x n=4:{db['b2_slowdown_by_n']['4']['slowdown_x']}x n=5:{db['b2_slowdown_by_n']['5']['slowdown_x']}x -> H3 {v['H3']}")
    print(f"Design C (system_state ties): tied={dc['tied_states']}/{dc['states_eval']} ({dc['tied_rate']*100:.2f}%), nonzero_spread={dc['nonzero_spread_states']}/{dc['tied_states']} ({dc['nonzero_spread_rate_of_tied']*100:.2f}%), flips={dc['flips_irred_states']}, max_spread={dc['max_spread']:.6f}, def_perm_fail={dc['default_perm_fail_on_spread']}/{dc['nonzero_spread_states']} ({dc['default_perm_fail_rate']*100:.2f}%), min/max_fail={dc['min_perm_fail_on_spread']}/{dc['max_perm_fail_on_spread']}, overhead={dc['all_ties_overhead_x']:.2f}x -> H4 {v['H4']}")
    print(f"Design D (infer_cm atol=1e-12): spurious_forms={dd['forms_with_spurious_exact']}/{dd['absent_edge_forms']} ({dd['spurious_form_rate_exact']*100:.2f}%), spurious_edges={dd['spurious_edges_exact']}->{dd['spurious_edges_tol']} (elim={dd['spurious_elim_rate']*100:.2f}%), FN={dd['false_negatives_tol']} -> H5 {v['H5']}")
    print(f"Design D speedup: vs_all_ones={dd['median_speedup_vs_all_ones']:.2f}x (n={dd['speedup_forms']}), vs_exact_spurious_fb={dd['median_speedup_vs_exact_fb']:.2f}x (n={dd['spurious_feedback_forms']}), pos_mismatch={dd['pos_phi_mismatch']} -> H6 {v['H6']}")
    print("TALLY: " + ", ".join(f"{k} {v[k]}" for k in ("H1", "H2", "H3", "H4", "H5", "H6")))


if __name__ == "__main__":
    main()
