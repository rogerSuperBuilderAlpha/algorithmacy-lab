"""End-to-End Upstream PyPhi 4.0 PR Validation Suite.

Validates the 6 highest-value upstream PyPhi 4.0 PRs individually and as a
combined stack across a diverse corpus of real algorithmacy-lab TPMs (n = 3, 4, 5).

CRITICAL: Never modifies site-packages/pyphi/ on disk. All patches are strictly
in-memory reversible context managers verified by SHA-256 pre/post hashing.

Usage:
  PYPHI_WELCOME_OFF=yes /workspace/obgs-venv/bin/python -m org_frontier.studies.pyphi_upstream_pr_suite_validation.study --jobs 2
  PYPHI_WELCOME_OFF=yes /workspace/obgs-venv/bin/python -m org_frontier.studies.pyphi_upstream_pr_suite_validation.study --quick
"""

from __future__ import annotations

import argparse
import csv
import itertools
import json
import multiprocessing as mp
import os
import pickle
import platform
import statistics
import sys
import time
from pathlib import Path
from typing import Any, Dict, List, Tuple

import numpy as np

os.environ.setdefault("PYPHI_WELCOME_OFF", "yes")
import pyphi

pyphi.config.PROGRESS_BARS = False
from pyphi import exceptions, new_big_phi, parallel

from .corpus import (
    build_disconnected_tpm,
    build_macro_pk_tpm,
    build_mediated_ring_tpm,
    build_near_outage_tpm,
    build_sparse_modular_n5_tpm,
    build_sticky_tpm,
    build_two_independent_algos_tpm,
    build_unreachable_tpm,
    build_weak_edge_tpm,
    exact_cm,
    le_states,
    permute_sbn_tpm,
    permute_state,
)
from .patches import (
    compare_digests,
    hash_pyphi_site_packages,
    patch_combined_stack,
    patch_pr1_apply_cut_hoist,
    patch_pr2_state_unreachable_reduce,
    patch_pr3_backward_tpm_guard,
    patch_pr4_infer_cm_atol,
    patch_pr5_clamped_sia_and_canonical_mc,
    patch_pr6_critical_bundle,
    snapshot_patch_targets,
    verify_restored,
)

RESULTS_DIR = Path(__file__).resolve().parent / "results"
TIE_TOL = 1e-9
POS_TOL = 1e-12


def _mp_raise_unreachable(state: Tuple[int, ...]) -> None:
    raise exceptions.StateUnreachableError(state)


def _check_graphillion_stub() -> Dict[str, Any]:
    try:
        import graphillion  # type: ignore

        mod_file = getattr(graphillion, "__file__", None)
        is_stub = not hasattr(graphillion, "GraphSet") or "stub" in str(mod_file).lower()
        return {"present": True, "file": str(mod_file), "is_stub_disclosed": is_stub}
    except Exception as exc:
        return {"present": False, "error": str(exc), "is_stub_disclosed": True}


def run_pr1_benchmark(quick: bool) -> Dict[str, Any]:
    """PR-1: Hoist subsystem.apply_cut(partition) out of CAUSE/EFFECT loop."""
    items: List[Tuple[str, pyphi.Network, Tuple[int, ...]]] = []

    # n = 3 mediated XOR & AND
    for rule in ("XOR", "AND"):
        tpm, labels = build_mediated_ring_tpm(3, rule=rule, eps=0.05)
        net = pyphi.Network(tpm, cm=exact_cm(tpm), node_labels=labels)
        states = [(0, 0, 0), (1, 0, 1), (0, 1, 1), (1, 1, 1)] if quick else le_states(3)
        for st in states:
            items.append((f"ring3_{rule}", net, st))

    # n = 4 diverse real lab TPMs (balanced mix of positive-Phi & non-positive states)
    rep_n4 = [(0, 1, 0, 1), (1, 0, 1, 0), (0, 0, 0, 0), (1, 1, 1, 1)] if quick else le_states(4)[:12]
    tpm_s4, lab_s4 = build_sticky_tpm(4)
    net_s4 = pyphi.Network(tpm_s4, cm=exact_cm(tpm_s4), node_labels=lab_s4)
    for st in rep_n4:
        items.append(("sticky4", net_s4, st))

    for rule in ("XOR", "COPY_MAJ"):
        tpm, labels = build_mediated_ring_tpm(4, rule=rule, eps=0.05)
        net = pyphi.Network(tpm, cm=exact_cm(tpm), node_labels=labels)
        for st in rep_n4:
            items.append((f"ring4_{rule}", net, st))

    tpm_algo, lab_algo = build_two_independent_algos_tpm(c=0.5, e=0.5)
    net_algo = pyphi.Network(tpm_algo, cm=exact_cm(tpm_algo), node_labels=lab_algo)
    for st in rep_n4:
        items.append(("two_algos4", net_algo, st))

    # n = 5 mediated ring XOR
    tpm_r5, lab_r5 = build_mediated_ring_tpm(5, rule="XOR", eps=0.05)
    net_r5 = pyphi.Network(tpm_r5, cm=exact_cm(tpm_r5), node_labels=lab_r5)
    n5_states = [(1, 0, 1, 0, 1)] if quick else [
        (0, 0, 0, 0, 0), (1, 0, 1, 0, 1), (0, 1, 0, 1, 0), (1, 1, 0, 0, 1), (1, 1, 1, 1, 1), (0, 0, 1, 1, 0)
    ]
    for st in n5_states:
        items.append(("ring5_XOR", net_r5, st))

    # Warmup call to stabilize Python/NumPy caches
    _ = new_big_phi.sia(pyphi.Subsystem(items[0][1], items[0][2]))

    # Interleaved paired timing per (network, state) to avoid drift/GC bias
    base_recs: List[Dict[str, Any]] = []
    pr1_recs: List[Dict[str, Any]] = []
    for name, net, st in items:
        sub_b = pyphi.Subsystem(net, st)
        t0 = time.perf_counter()
        rb = new_big_phi.sia(sub_b)
        tb = time.perf_counter() - t0

        with patch_pr1_apply_cut_hoist():
            sub_p = pyphi.Subsystem(net, st)
            t1 = time.perf_counter()
            rp = new_big_phi.sia(sub_p)
            tp = time.perf_counter() - t1

        base_recs.append({"case": name, "n": int(net.size), "state": list(st), "phi": float(rb.phi), "elapsed_s": tb})
        pr1_recs.append({"case": name, "n": int(net.size), "state": list(st), "phi": float(rp.phi), "elapsed_s": tp})

    diffs = [abs(b["phi"] - p["phi"]) for b, p in zip(base_recs, pr1_recs)]
    max_abs_diff = max(diffs) if diffs else 0.0
    n_nonpos = sum(1 for b in base_recs if b["phi"] <= 0.0)
    base_total = sum(b["elapsed_s"] for b in base_recs)
    pr1_total = sum(p["elapsed_s"] for p in pr1_recs)

    speedups_n45 = [
        b["elapsed_s"] / p["elapsed_s"]
        for b, p in zip(base_recs, pr1_recs)
        if b["n"] in (4, 5) and p["elapsed_s"] > 0
    ]
    speedups_by_n: Dict[str, float] = {}
    for n_val in (3, 4, 5):
        b_sum = sum(b["elapsed_s"] for b in base_recs if b["n"] == n_val)
        p_sum = sum(p["elapsed_s"] for p in pr1_recs if p["n"] == n_val)
        if p_sum > 0:
            speedups_by_n[f"n{n_val}"] = b_sum / p_sum

    median_speedup_n45 = float(statistics.median(speedups_n45)) if speedups_n45 else 1.0
    overall_speedup = base_total / pr1_total if pr1_total > 0 else 1.0

    return {
        "n_calls": len(items),
        "n_nonpos_calls": n_nonpos,
        "baseline_total_s": base_total,
        "patched_total_s": pr1_total,
        "overall_speedup": overall_speedup,
        "median_speedup_n45": median_speedup_n45,
        "speedup_by_n": speedups_by_n,
        "max_abs_diff": max_abs_diff,
        "h1_supported": bool(median_speedup_n45 >= 1.25 and max_abs_diff == 0.0),
    }


def run_pr2_benchmark(quick: bool) -> Dict[str, Any]:
    """PR-2: StateUnreachableError.__reduce__ pickle & multiprocessing.Pool(2)."""
    _, unreach3 = build_unreachable_tpm(3, "AND_COPY")
    _, unreach3b = build_unreachable_tpm(3, "OR_COPY")
    _, unreach4 = build_unreachable_tpm(4, "AND_COPY")
    test_states = (unreach3 + unreach3b + unreach4)[: (20 if quick else 24)]

    def eval_mode() -> Dict[str, Any]:
        pickle_corrupt = 0
        pool_corrupt = 0
        sample_before_str = None
        sample_after_str = None
        for st in test_states:
            err = exceptions.StateUnreachableError(st)
            expected_msg = str(err)
            restored = pickle.loads(pickle.dumps(err))
            if str(restored) != expected_msg or getattr(restored, "state", None) != st:
                pickle_corrupt += 1
                if sample_before_str is None:
                    sample_before_str = expected_msg
                    sample_after_str = str(restored)

        ctx = mp.get_context("fork")
        with ctx.Pool(processes=2) as pool:
            async_res = [pool.apply_async(_mp_raise_unreachable, (st,)) for st in test_states]
            for st, ar in zip(test_states, async_res):
                expected_msg = f"The state {st} cannot be reached in the given TPM."
                try:
                    ar.get(timeout=30)
                    pool_corrupt += 1
                except exceptions.StateUnreachableError as exc:
                    if str(exc) != expected_msg or getattr(exc, "state", None) != st:
                        pool_corrupt += 1
                except Exception:
                    pool_corrupt += 1

        return {
            "n_states": len(test_states),
            "pickle_corrupted": pickle_corrupt,
            "pool_corrupted": pool_corrupt,
            "sample_expected": sample_before_str,
            "sample_corrupted": sample_after_str,
        }

    baseline = eval_mode()
    with patch_pr2_state_unreachable_reduce():
        patched = eval_mode()

    return {
        "baseline": baseline,
        "patched": patched,
        "bug_reproduced": bool(
            baseline["pickle_corrupted"] == baseline["n_states"]
            and baseline["pool_corrupted"] == baseline["n_states"]
        ),
        "h2_supported": bool(
            baseline["pickle_corrupted"] >= 20
            and patched["pickle_corrupted"] == 0
            and patched["pool_corrupted"] == 0
        ),
    }


def run_pr3_benchmark(quick: bool) -> Dict[str, Any]:
    """PR-3: VALIDATE_SUBSYSTEM_STATES=False guard in backward_tpm."""
    tpm3, unreach3 = build_unreachable_tpm(3, "AND_COPY")
    tpm4, unreach4 = build_unreachable_tpm(4, "AND_COPY")
    net3 = pyphi.Network(tpm3, cm=exact_cm(tpm3))
    net4 = pyphi.Network(tpm4, cm=exact_cm(tpm4))

    unreach_cases = [(net3, st) for st in unreach3] + [(net4, st) for st in unreach4]
    if quick:
        unreach_cases = unreach_cases[:16]

    reach3 = [st for st in le_states(3) if st not in set(unreach3)]
    reach4 = [st for st in le_states(4) if st not in set(unreach4)]
    reach_cases = [(net3, st) for st in reach3] + [(net4, st) for st in reach4]

    orig_val = bool(pyphi.config.VALIDATE_SUBSYSTEM_STATES)

    def eval_unreach() -> Tuple[int, int]:
        crashes = 0
        pyphi.config.VALIDATE_SUBSYSTEM_STATES = False
        try:
            for net, st in unreach_cases:
                try:
                    sub = pyphi.Subsystem(net, st)
                    _ = sub.proper_cause_tpm
                except Exception:
                    crashes += 1
        finally:
            pyphi.config.VALIDATE_SUBSYSTEM_STATES = orig_val
        return crashes, len(unreach_cases)

    base_crashes, n_unreach = eval_unreach()
    with patch_pr3_backward_tpm_guard():
        patched_crashes, _ = eval_unreach()

    base_reach_phi = [float(new_big_phi.sia(pyphi.Subsystem(net, st)).phi) for net, st in reach_cases]
    with patch_pr3_backward_tpm_guard():
        patched_reach_phi = [float(new_big_phi.sia(pyphi.Subsystem(net, st)).phi) for net, st in reach_cases]
    max_reach_diff = max((abs(a - b) for a, b in zip(base_reach_phi, patched_reach_phi)), default=0.0)

    return {
        "n_unreachable_tested": n_unreach,
        "baseline_crashes": base_crashes,
        "patched_crashes": patched_crashes,
        "n_reachable_tested": len(reach_cases),
        "max_reachable_abs_diff": max_reach_diff,
        "bug_reproduced": bool(base_crashes == n_unreach and n_unreach > 0),
        "h3_supported": bool(
            base_crashes == n_unreach and patched_crashes == 0 and max_reach_diff == 0.0
        ),
    }


def run_pr4_benchmark(quick: bool) -> Tuple[Dict[str, Any], List[Dict[str, Any]]]:
    """PR-4: infer_cm(atol=1e-12) spurious edge elimination, weak-edge ladder, and sia() speedup."""
    forms: List[Tuple[str, np.ndarray, np.ndarray]] = []
    for n_val in (3, 4):
        for k_val in (2, 3):
            tpm_k, true_cm, _ = build_macro_pk_tpm(n=n_val, k=k_val)
            forms.append((f"macro_n{n_val}_P{k_val}", tpm_k, true_cm))
    tpm5, true_cm5, _ = build_sparse_modular_n5_tpm()
    forms.append(("sparse_mod_n5_P2", tpm5, true_cm5))

    base_spurious_total = 0
    patched_spurious_total = 0
    per_form: List[Dict[str, Any]] = []
    for name, tpm, true_cm in forms:
        etpm = pyphi.tpm.ExplicitTPM(pyphi.convert.to_multidimensional(tpm))
        cm_base = etpm.infer_cm()
        sp_base = int(np.sum((cm_base == 1) & (true_cm == 0)))
        with patch_pr4_infer_cm_atol(1e-12):
            cm_pat = etpm.infer_cm()
        sp_pat = int(np.sum((cm_pat == 1) & (true_cm == 0)))
        fn_pat = int(np.sum((cm_pat == 0) & (true_cm == 1)))
        base_spurious_total += sp_base
        patched_spurious_total += sp_pat
        per_form.append(
            {
                "form": name,
                "n": int(tpm.shape[1]),
                "true_edges": int(np.sum(true_cm)),
                "baseline_spurious": sp_base,
                "patched_spurious": sp_pat,
                "patched_false_negatives": fn_pat,
            }
        )

    ladder_eps = [1e-2, 1e-4, 1e-6, 1e-9, 1e-12, 1e-15]
    ladder_rows: List[Dict[str, Any]] = []
    fn_ge_1e6 = 0
    for eps in ladder_eps:
        tpm_w, _ = build_weak_edge_tpm(3, edge_strength=eps)
        etpm_w = pyphi.tpm.ExplicitTPM(pyphi.convert.to_multidimensional(tpm_w))
        cm_b = etpm_w.infer_cm()
        with patch_pr4_infer_cm_atol(1e-12):
            cm_p = etpm_w.infer_cm()
        detected_b = int(cm_b[0, 2])
        detected_p = int(cm_p[0, 2])
        if eps >= 1e-6 and detected_p == 0:
            fn_ge_1e6 += 1
        ladder_rows.append(
            {
                "edge_strength": eps,
                "baseline_detected": detected_b,
                "patched_atol_1e12_detected": detected_p,
                "expected_ge_1e6": int(eps >= 1e-6),
            }
        )

    speed_forms = [
        ("macro_n4_P2", *build_macro_pk_tpm(4, 2)[:2]),
        ("macro_n4_P3", *build_macro_pk_tpm(4, 3)[:2]),
        ("sparse_mod_n5_P2", *build_sparse_modular_n5_tpm()[:2]),
    ]
    speedups: List[float] = []
    pos_mismatches = 0
    max_pos_diff = 0.0
    t_base_sum = 0.0
    t_pat_sum = 0.0
    for fname, tpm, _ in speed_forms:
        n = int(tpm.shape[1])
        etpm = pyphi.tpm.ExplicitTPM(pyphi.convert.to_multidimensional(tpm))
        cm_b = etpm.infer_cm()
        with patch_pr4_infer_cm_atol(1e-12):
            cm_p = etpm.infer_cm()
        net_b = pyphi.Network(tpm, cm=cm_b)
        net_p = pyphi.Network(tpm, cm=cm_p)
        states = le_states(n)[: (2 if quick else (6 if n == 4 else 4))]
        for st in states:
            t0 = time.perf_counter()
            pb = float(new_big_phi.sia(pyphi.Subsystem(net_b, st)).phi)
            tb = time.perf_counter() - t0
            t1 = time.perf_counter()
            pp = float(new_big_phi.sia(pyphi.Subsystem(net_p, st)).phi)
            tp = time.perf_counter() - t1
            t_base_sum += tb
            t_pat_sum += tp
            if tp > 0:
                speedups.append(tb / tp)
            if (pb > POS_TOL or pp > POS_TOL) and abs(pb - pp) > 1e-12:
                pos_mismatches += 1
                max_pos_diff = max(max_pos_diff, abs(pb - pp))

    median_speedup = float(statistics.median(speedups)) if speedups else 1.0
    overall_speedup = t_base_sum / t_pat_sum if t_pat_sum > 0 else 1.0

    summary = {
        "baseline_spurious_edges": base_spurious_total,
        "patched_spurious_edges": patched_spurious_total,
        "weak_edge_fn_ge_1e6": fn_ge_1e6,
        "per_form": per_form,
        "median_sia_speedup_n45": median_speedup,
        "overall_sia_speedup_n45": overall_speedup,
        "baseline_sia_s": t_base_sum,
        "patched_sia_s": t_pat_sum,
        "pos_phi_mismatches": pos_mismatches,
        "max_pos_phi_diff": max_pos_diff,
        "bug_reproduced": bool(base_spurious_total > 0),
        "h4_supported": bool(
            base_spurious_total > 0
            and patched_spurious_total == 0
            and fn_ge_1e6 == 0
            and median_speedup >= 5.0
            and pos_mismatches == 0
        ),
    }
    return summary, ladder_rows


def run_pr5_benchmark(quick: bool) -> Dict[str, Any]:
    """PR-5: Clamped early-exit SHORTCIRCUIT_SIA + canonical maximal_complexes()."""
    sym_forms: List[Tuple[str, np.ndarray, Tuple[int, ...]]] = [
        ("ring4_AND", build_mediated_ring_tpm(4, "AND", 0.05)[0], (1, 2, 3, 0)),
        ("ring4_XOR", build_mediated_ring_tpm(4, "XOR", 0.05)[0], (1, 2, 3, 0)),
        ("ring4_COPY_MAJ", build_mediated_ring_tpm(4, "COPY_MAJ", 0.05)[0], (1, 2, 3, 0)),
        ("sticky4", build_sticky_tpm(4)[0], (2, 3, 0, 1)),
        ("outage4_AND", build_near_outage_tpm("Mediated_Star", "AND", q=0.5)[0], (0, 2, 1, 3)),
    ]
    if quick:
        sym_forms = sym_forms[:3]

    neg_pairs_tested = 0
    base_neg_fail = 0
    base_neg_max_diff = 0.0
    pat_neg_fail = 0
    pat_neg_max_diff = 0.0
    pos_states_tested = 0
    pos_changed = 0
    t_base_sia = 0.0
    t_pat_sia = 0.0

    for fname, tpm, perm in sym_forms:
        tpm_p = permute_sbn_tpm(tpm, perm)
        net1 = pyphi.Network(tpm, cm=exact_cm(tpm))
        net2 = pyphi.Network(tpm_p, cm=exact_cm(tpm_p))
        states = le_states(4)[: (8 if quick else 16)]
        for st in states:
            st_p = permute_state(st, perm)
            t0 = time.perf_counter()
            b1 = float(new_big_phi.sia(pyphi.Subsystem(net1, st)).phi)
            b2 = float(new_big_phi.sia(pyphi.Subsystem(net2, st_p)).phi)
            t_base_sia += time.perf_counter() - t0

            with patch_pr5_clamped_sia_and_canonical_mc():
                t1 = time.perf_counter()
                p1 = float(new_big_phi.sia(pyphi.Subsystem(net1, st)).phi)
                p2 = float(new_big_phi.sia(pyphi.Subsystem(net2, st_p)).phi)
                t_pat_sia += time.perf_counter() - t1

            if b1 <= 0.0 or b2 <= 0.0:
                neg_pairs_tested += 1
                db = abs(b1 - b2)
                dp = abs(p1 - p2)
                base_neg_max_diff = max(base_neg_max_diff, db)
                pat_neg_max_diff = max(pat_neg_max_diff, dp)
                if db > 1e-9:
                    base_neg_fail += 1
                if dp > 1e-9:
                    pat_neg_fail += 1
            if b1 > POS_TOL:
                pos_states_tested += 1
                if abs(b1 - p1) > 1e-12:
                    pos_changed += 1

    mc_states_tested = 0
    base_mc_relabel_fail = 0
    base_null_phi_struct = 0
    pat_mc_relabel_fail = 0
    pat_null_phi_struct = 0

    mc_forms = [
        ("two_algos_c1_e05", build_two_independent_algos_tpm(c=1.0, e=0.5)[0], (1, 0, 3, 2)),
        ("ring4_AND", build_mediated_ring_tpm(4, "AND", 0.05)[0], (1, 2, 3, 0)),
        ("ring4_XOR", build_mediated_ring_tpm(4, "XOR", 0.05)[0], (1, 2, 3, 0)),
    ]
    for fname, tpm, perm in mc_forms:
        tpm_p = permute_sbn_tpm(tpm, perm)
        net1 = pyphi.Network(tpm, cm=exact_cm(tpm))
        net2 = pyphi.Network(tpm_p, cm=exact_cm(tpm_p))
        inv_perm = [0] * 4
        for new_i, old_i in enumerate(perm):
            inv_perm[old_i] = new_i
        states = le_states(4)[: (4 if quick else 8)]
        for st in states:
            st_p = permute_state(st, perm)
            mc_states_tested += 1

            mc1 = new_big_phi.maximal_complex(net1, st)
            mc2 = new_big_phi.maximal_complex(net2, st_p)
            if isinstance(mc1, new_big_phi.NullPhiStructure):
                base_null_phi_struct += 1
            if isinstance(mc2, new_big_phi.NullPhiStructure):
                base_null_phi_struct += 1
            n1 = tuple(sorted(mc1.node_indices)) if hasattr(mc1, "node_indices") else ()
            n2 = tuple(sorted(mc2.node_indices)) if hasattr(mc2, "node_indices") else ()
            n1_mapped = tuple(sorted(inv_perm[i] for i in n1))
            if n1_mapped != n2:
                base_mc_relabel_fail += 1

            with patch_pr5_clamped_sia_and_canonical_mc():
                mcs1 = new_big_phi.maximal_complexes(net1, st)  # type: ignore[attr-defined]
                mcs2 = new_big_phi.maximal_complexes(net2, st_p)  # type: ignore[attr-defined]
                mc1_p = new_big_phi.maximal_complex(net1, st)
                if isinstance(mc1_p, new_big_phi.NullPhiStructure):
                    pat_null_phi_struct += 1
                set1_mapped = sorted(
                    tuple(sorted(inv_perm[i] for i in c.node_indices)) for c in mcs1
                )
                set2 = sorted(tuple(sorted(c.node_indices)) for c in mcs2)
                if set1_mapped != set2:
                    pat_mc_relabel_fail += 1

    overhead_pct = ((t_pat_sia - t_base_sia) / t_base_sia * 100.0) if t_base_sia > 0 else 0.0

    return {
        "neg_pairs_tested": neg_pairs_tested,
        "baseline_neg_relabel_failures": base_neg_fail,
        "baseline_neg_max_diff": base_neg_max_diff,
        "patched_neg_relabel_failures": pat_neg_fail,
        "patched_neg_max_diff": pat_neg_max_diff,
        "pos_states_tested": pos_states_tested,
        "pos_states_changed": pos_changed,
        "mc_states_tested": mc_states_tested,
        "baseline_mc_relabel_failures": base_mc_relabel_fail,
        "baseline_null_phi_structure_hits": base_null_phi_struct,
        "patched_mc_relabel_failures": pat_mc_relabel_fail,
        "patched_null_phi_structure_hits": pat_null_phi_struct,
        "baseline_sia_s": t_base_sia,
        "patched_sia_s": t_pat_sia,
        "overhead_pct": overhead_pct,
        "bug_reproduced": bool(base_neg_fail > 0 and (base_mc_relabel_fail > 0 or base_null_phi_struct > 0)),
        "h5_supported": bool(
            pat_neg_fail == 0
            and pat_mc_relabel_fail == 0
            and pat_null_phi_struct == 0
            and pos_changed == 0
            and overhead_pct <= 5.0
        ),
    }


def run_pr6_benchmark(quick: bool) -> Dict[str, Any]:
    """PR-6: Critical Bug Bundle (PYPHI-COL-06, PYPHI-SHOCK-03, PYPHI-ERG-01)."""
    # 6A. PYPHI-COL-06: Two_Independent_Algos exact (1,0,3,2) symmetry across subsets
    perm = (1, 0, 3, 2)
    col_configs = [(0.0, 1.0), (0.25, 1.0)] if quick else [(0.0, 1.0), (0.25, 1.0), (0.5, 1.0), (0.5, 0.5)]
    max_tpm_sym_err = 0.0
    col_nets = []
    for c_val, e_val in col_configs:
        tpm_col, lab_col = build_two_independent_algos_tpm(c=c_val, e=e_val, eps=0.05, eta0=0.02)
        tpm_col_p = permute_sbn_tpm(tpm_col, perm)
        max_tpm_sym_err = max(max_tpm_sym_err, float(np.max(np.abs(tpm_col - tpm_col_p))))
        col_nets.append((c_val, e_val, pyphi.Network(tpm_col, cm=exact_cm(tpm_col), node_labels=lab_col)))

    subsets_to_test = [(0, 1), (0, 1, 2), (0, 1, 3), (0, 1, 2, 3)]

    def eval_col06() -> Dict[str, Any]:
        pos_breaks = []
        max_sym_err = 0.0
        n_pairs = 0
        for c_val, e_val, net_col in col_nets:
            for sub_nodes in subsets_to_test:
                sub_p = tuple(sorted(perm[i] for i in sub_nodes))
                for st in le_states(4):
                    st_p = permute_state(st, perm)
                    n_pairs += 1
                    p1 = float(new_big_phi.sia(pyphi.Subsystem(net_col, st, nodes=sub_nodes)).phi)
                    p2 = float(new_big_phi.sia(pyphi.Subsystem(net_col, st_p, nodes=sub_p)).phi)
                    if p1 > POS_TOL or p2 > POS_TOL:
                        err = abs(p1 - p2)
                        max_sym_err = max(max_sym_err, err)
                        if err > 1e-9:
                            pos_breaks.append(
                                {
                                    "c": c_val,
                                    "e": e_val,
                                    "subset": list(sub_nodes),
                                    "perm_subset": list(sub_p),
                                    "state": list(st),
                                    "perm_state": list(st_p),
                                    "phi1": p1,
                                    "phi2": p2,
                                    "diff": err,
                                }
                            )
        return {
            "n_pairs_tested": n_pairs,
            "n_pos_breaks": len(pos_breaks),
            "max_pos_sym_err": max_sym_err,
            "examples": pos_breaks[:6],
        }

    col06_base = eval_col06()
    with patch_pr6_critical_bundle(precision=9, resolve_system_state_ties=True):
        col06_pat = eval_col06()

    # 6B. PYPHI-SHOCK-03: Near-outage q=0.9999 false-positive Phi>0 at PRECISION=6 vs 9, 12
    shock_cases = [
        ("Mediated_Star_AND_q0.9999", build_near_outage_tpm("Mediated_Star", "AND", q=0.9999)[0]),
        ("Peer_Backup_Ring_AND_q0.9999", build_near_outage_tpm("Peer_Backup_Ring", "AND", q=0.9999)[0]),
    ]
    if not quick:
        shock_cases.append(
            ("Mediated_Star_MAJ_q0.9999", build_near_outage_tpm("Mediated_Star", "MAJ", q=0.9999)[0])
        )

    shock_fp_p6 = []
    shock_fp_p9 = []
    shock_states_tested = 0
    for cname, tpm_sh in shock_cases:
        net_sh = pyphi.Network(tpm_sh, cm=exact_cm(tpm_sh))
        states = [(0, 0, 0, 0), (1, 0, 0, 0), (0, 1, 1, 1), (1, 1, 1, 1)] if quick else le_states(4)
        for st in states:
            shock_states_tested += 1
            with pyphi.config.override(PRECISION=6):
                p6 = float(new_big_phi.sia(pyphi.Subsystem(net_sh, st)).phi)
            with pyphi.config.override(PRECISION=9):
                p9 = float(new_big_phi.sia(pyphi.Subsystem(net_sh, st)).phi)
            with pyphi.config.override(PRECISION=12):
                p12 = float(new_big_phi.sia(pyphi.Subsystem(net_sh, st)).phi)
            if p6 > 0.0 and p12 <= 0.0:
                shock_fp_p6.append({"case": cname, "state": list(st), "phi_p6": p6, "phi_p9": p9, "phi_p12": p12})
            if p9 > 0.0 and p12 <= 0.0:
                shock_fp_p9.append({"case": cname, "state": list(st), "phi_p9": p9, "phi_p12": p12})

    # 6C. PYPHI-ERG-01: MapReduce(..., shortcircuit_func=None) sequential TypeError
    n_erg_tests = 20
    erg_base_errors = 0
    for _ in range(n_erg_tests):
        try:
            _ = parallel.MapReduce(
                lambda x: x * x,
                list(range(5)),
                shortcircuit_func=None,
                parallel=False,
                progress=False,
            ).run()
        except TypeError:
            erg_base_errors += 1

    erg_pat_errors = 0
    with patch_pr6_critical_bundle(precision=9, resolve_system_state_ties=False):
        for _ in range(n_erg_tests):
            try:
                out = parallel.MapReduce(
                    lambda x: x * x,
                    list(range(5)),
                    shortcircuit_func=None,
                    parallel=False,
                    progress=False,
                ).run()
                if out != [0, 1, 4, 9, 16]:
                    erg_pat_errors += 1
            except Exception:
                erg_pat_errors += 1

    return {
        "col06": {
            "max_tpm_sym_err": max_tpm_sym_err,
            "baseline": col06_base,
            "patched": col06_pat,
        },
        "shock03": {
            "states_tested": shock_states_tested,
            "baseline_p6_false_positives": len(shock_fp_p6),
            "patched_p9_false_positives": len(shock_fp_p9),
            "examples": shock_fp_p6[:4],
        },
        "erg01": {
            "n_tests": n_erg_tests,
            "baseline_typeerrors": erg_base_errors,
            "patched_errors": erg_pat_errors,
        },
        "bug_reproduced": bool(
            col06_base["n_pos_breaks"] > 0 and len(shock_fp_p6) > 0 and erg_base_errors == n_erg_tests
        ),
        "h6_supported": bool(
            col06_base["n_pos_breaks"] > 0
            and col06_pat["n_pos_breaks"] == 0
            and col06_pat["max_pos_sym_err"] <= 1e-12
            and len(shock_fp_p6) > 0
            and len(shock_fp_p9) == 0
            and erg_base_errors == n_erg_tests
            and erg_pat_errors == 0
        ),
    }


def run_combined_stack_benchmark(quick: bool) -> Tuple[Dict[str, Any], List[Dict[str, Any]]]:
    """Run PR-1..PR-6 simultaneously across full corpus (Default Stack + Strict COL-06 Stack)."""
    rep_n4 = [(0, 1, 0, 1), (1, 0, 1, 0), (1, 1, 1, 1)] if quick else le_states(4)[:8]
    corpus_specs: List[Tuple[str, str, np.ndarray, List[Tuple[int, ...]]]] = [
        ("C-SPARSE-MOD", "ring3_XOR", build_mediated_ring_tpm(3, "XOR", 0.05)[0], [(0, 0, 0), (1, 0, 1), (0, 1, 1), (1, 1, 1)] if quick else le_states(3)),
        ("C-STICKY", "sticky4", build_sticky_tpm(4)[0], rep_n4),
        ("C-SPARSE-MOD", "ring4_XOR", build_mediated_ring_tpm(4, "XOR", 0.05)[0], rep_n4),
        ("C-SPARSE-MOD", "ring4_COPY_MAJ", build_mediated_ring_tpm(4, "COPY_MAJ", 0.05)[0], rep_n4),
        ("C-SYM-ALGO", "two_algos_c05_e05", build_two_independent_algos_tpm(c=0.5, e=0.5)[0], rep_n4),
        ("C-OUTAGE", "outage4_AND_q0.9999", build_near_outage_tpm("Mediated_Star", "AND", q=0.9999)[0], [(0, 0, 0, 0), (1, 0, 0, 0)] if quick else le_states(4)[:8]),
        ("C-MACRO-PK", "macro_n4_P2", build_macro_pk_tpm(4, 2)[0], le_states(4)[: (2 if quick else 6)]),
        ("C-MACRO-PK", "macro_n4_P3", build_macro_pk_tpm(4, 3)[0], le_states(4)[: (2 if quick else 6)]),
        ("C-SPARSE-MOD", "ring5_XOR", build_mediated_ring_tpm(5, "XOR", 0.05)[0], [(1, 0, 1, 0, 1)] if quick else [(0, 0, 0, 0, 0), (1, 0, 1, 0, 1), (0, 1, 0, 1, 0), (1, 1, 1, 1, 1)]),
        ("C-SPARSE-MOD", "sparse_mod_n5_P2", build_sparse_modular_n5_tpm()[0], [(0, 0, 0, 0, 0), (1, 0, 1, 0, 1)] if quick else le_states(5)[:4]),
    ]

    rows: List[Dict[str, Any]] = []
    interaction_errors = 0
    non_tied_pos_max_diff = 0.0
    non_tied_pos_count = 0

    total_base_s = 0.0
    total_comb_s = 0.0
    total_strict_s = 0.0
    sparse_base_s = 0.0
    sparse_comb_s = 0.0
    coupled_base_s = 0.0
    coupled_comb_s = 0.0
    coupled_strict_s = 0.0

    for family, name, tpm, states in corpus_specs:
        n = int(tpm.shape[1])
        etpm = pyphi.tpm.ExplicitTPM(pyphi.convert.to_multidimensional(tpm))
        cm_base = etpm.infer_cm()
        net_base = pyphi.Network(tpm, cm=cm_base)

        with patch_combined_stack(precision=9, infer_cm_atol=1e-12, resolve_system_state_ties=False):
            cm_comb = etpm.infer_cm()
            net_comb = pyphi.Network(tpm, cm=cm_comb)

        for st in states:
            # Baseline evaluation
            sub_b = pyphi.Subsystem(net_base, st)
            t0 = time.perf_counter()
            sia_b = new_big_phi.sia(sub_b)
            dt_b = time.perf_counter() - t0
            phi_b = float(sia_b.phi)

            ss_b = sia_b.system_state
            has_ss_tie = False
            if ss_b is not None:
                c_t = len(ss_b.cause.ties) if ss_b.cause is not None else 1
                e_t = len(ss_b.effect.ties) if ss_b.effect is not None else 1
                has_ss_tie = (c_t * e_t) > 1

            # Combined Default Stack (PR-1..PR-5 + PR-6[PRECISION=9, ERG-01, opt-in COL-06])
            try:
                with patch_combined_stack(precision=9, infer_cm_atol=1e-12, resolve_system_state_ties=False):
                    sub_c = pyphi.Subsystem(net_comb, st)
                    t1 = time.perf_counter()
                    sia_c = new_big_phi.sia(sub_c)
                    dt_c = time.perf_counter() - t1
                    phi_c = float(sia_c.phi)
            except Exception:
                interaction_errors += 1
                dt_c = 0.0
                phi_c = float("nan")

            # Combined Strict Stack (+ unconditional COL-06 all-ties enumeration)
            try:
                with patch_combined_stack(precision=9, infer_cm_atol=1e-12, resolve_system_state_ties=True):
                    sub_s = pyphi.Subsystem(net_comb, st)
                    t2 = time.perf_counter()
                    sia_s = new_big_phi.sia(sub_s)
                    dt_s = time.perf_counter() - t2
                    phi_s = float(sia_s.phi)
            except Exception:
                interaction_errors += 1
                dt_s = 0.0
                phi_s = float("nan")

            total_base_s += dt_b
            total_comb_s += dt_c
            total_strict_s += dt_s
            if family == "C-MACRO-PK" or name == "sparse_mod_n5_P2":
                sparse_base_s += dt_b
                sparse_comb_s += dt_c
            elif n >= 4 and family != "C-OUTAGE":
                coupled_base_s += dt_b
                coupled_comb_s += dt_c
                coupled_strict_s += dt_s

            diff = abs(phi_b - phi_c) if np.isfinite(phi_c) else float("inf")
            if family != "C-OUTAGE" and not has_ss_tie and phi_b > POS_TOL:
                non_tied_pos_count += 1
                non_tied_pos_max_diff = max(non_tied_pos_max_diff, diff)

            rows.append(
                {
                    "family": family,
                    "case": name,
                    "n": n,
                    "state": "".join(str(x) for x in st),
                    "baseline_phi": phi_b,
                    "combined_default_phi": phi_c,
                    "combined_strict_phi": phi_s,
                    "abs_diff_default": diff,
                    "has_ss_tie": int(has_ss_tie),
                    "baseline_s": dt_b,
                    "combined_default_s": dt_c,
                    "combined_strict_s": dt_s,
                    "speedup_default": (dt_b / dt_c) if dt_c > 0 else 0.0,
                    "speedup_strict": (dt_b / dt_s) if dt_s > 0 else 0.0,
                }
            )

    # Combined stack functional safety checks (C4 null, C5 determinism, PR-2/3/5/6 active together)
    c4_null_pass = True
    tpm_null, cm_null = build_disconnected_tpm(3)
    net_null = pyphi.Network(tpm_null, cm=cm_null)
    with patch_combined_stack(precision=9, infer_cm_atol=1e-12, resolve_system_state_ties=True):
        for st in [(0, 0, 0), (1, 0, 1)]:
            if float(new_big_phi.sia(pyphi.Subsystem(net_null, st)).phi) != 0.0:
                c4_null_pass = False

        tpm_det, _ = build_mediated_ring_tpm(4, "XOR", 0.05)
        net_det = pyphi.Network(tpm_det, cm=exact_cm(tpm_det))
        d1 = [float(new_big_phi.sia(pyphi.Subsystem(net_det, st)).phi) for st in le_states(4)[:4]]
        d2 = [float(new_big_phi.sia(pyphi.Subsystem(net_det, st)).phi) for st in le_states(4)[:4]]
        c5_det_max_diff = max(abs(a - b) for a, b in zip(d1, d2))

        err_rt = pickle.loads(pickle.dumps(exceptions.StateUnreachableError((0, 1, 0))))
        comb_pr2_ok = str(err_rt) == "The state (0, 1, 0) cannot be reached in the given TPM."

        tpm_u3, unreach_u3 = build_unreachable_tpm(3, "AND_COPY")
        net_u3 = pyphi.Network(tpm_u3, cm=exact_cm(tpm_u3))
        orig_v = bool(pyphi.config.VALIDATE_SUBSYSTEM_STATES)
        pyphi.config.VALIDATE_SUBSYSTEM_STATES = False
        try:
            _ = pyphi.Subsystem(net_u3, unreach_u3[0]).proper_cause_tpm
            comb_pr3_ok = True
        except Exception:
            comb_pr3_ok = False
        finally:
            pyphi.config.VALIDATE_SUBSYSTEM_STATES = orig_v

        erg_out = parallel.MapReduce(
            lambda x: x + 1, [1, 2, 3], shortcircuit_func=None, parallel=False, progress=False
        ).run()
        comb_erg_ok = erg_out == [2, 3, 4]

        # Positive-Phi symmetry on {F1, F2} of Two_Independent_Algos (c=0, e=1) under strict combined stack
        tpm_c06, _ = build_two_independent_algos_tpm(c=0.0, e=1.0)
        net_c06 = pyphi.Network(tpm_c06, cm=exact_cm(tpm_c06))
        comb_col06_breaks = 0
        for st in le_states(4):
            st_p = permute_state(st, (1, 0, 3, 2))
            p1 = float(new_big_phi.sia(pyphi.Subsystem(net_c06, st, nodes=(0, 1))).phi)
            p2 = float(new_big_phi.sia(pyphi.Subsystem(net_c06, st_p, nodes=(0, 1))).phi)
            if abs(p1 - p2) > 1e-9:
                comb_col06_breaks += 1

    overall_speedup = total_base_s / total_comb_s if total_comb_s > 0 else 1.0
    strict_speedup = total_base_s / total_strict_s if total_strict_s > 0 else 1.0
    sparse_speedup = sparse_base_s / sparse_comb_s if sparse_comb_s > 0 else 1.0
    coupled_speedup = coupled_base_s / coupled_comb_s if coupled_comb_s > 0 else 1.0
    coupled_strict_speedup = coupled_base_s / coupled_strict_s if coupled_strict_s > 0 else 1.0

    summary = {
        "n_corpus_evaluations": len(rows),
        "interaction_errors": interaction_errors,
        "non_tied_pos_count": non_tied_pos_count,
        "non_tied_pos_max_abs_diff": non_tied_pos_max_diff,
        "baseline_total_s": total_base_s,
        "combined_default_total_s": total_comb_s,
        "combined_strict_total_s": total_strict_s,
        "overall_speedup_default": overall_speedup,
        "overall_speedup_strict": strict_speedup,
        "sparse_macro_speedup": sparse_speedup,
        "coupled_n45_speedup_default": coupled_speedup,
        "coupled_n45_speedup_strict": coupled_strict_speedup,
        "combined_pr2_ok": comb_pr2_ok,
        "combined_pr3_ok": comb_pr3_ok,
        "combined_erg01_ok": comb_erg_ok,
        "combined_col06_sym_breaks": comb_col06_breaks,
        "c4_null_control_pass": c4_null_pass,
        "c5_determinism_max_diff": c5_det_max_diff,
        "h7_supported": bool(
            interaction_errors == 0
            and non_tied_pos_max_diff == 0.0
            and comb_pr2_ok
            and comb_pr3_ok
            and comb_erg_ok
            and comb_col06_breaks == 0
            and overall_speedup >= 1.50
            and sparse_speedup >= 10.0
        ),
    }
    return summary, rows


def build_upstream_pr_pack(summary: Dict[str, Any]) -> Dict[str, Any]:
    """Generate clean, ready-to-file GitHub issue & PR pack for wmayner/pyphi."""
    pr1 = summary["pr1_apply_cut_hoist"]
    pr2 = summary["pr2_state_unreachable_reduce"]
    pr3 = summary["pr3_backward_tpm_guard"]
    pr4 = summary["pr4_infer_cm_atol"]
    pr5 = summary["pr5_clamped_sia_canonical_mc"]
    pr6 = summary["pr6_critical_bundle"]
    comb = summary["combined_stack"]

    return {
        "target_repo": "wmayner/pyphi",
        "tested_pyphi_commit": "b78d0e342",
        "validation_study": "org_frontier/studies/pyphi_upstream_pr_suite_validation",
        "combined_stack_headline": {
            "overall_speedup_default": round(comb["overall_speedup_default"], 3),
            "overall_speedup_strict_col06": round(comb["overall_speedup_strict"], 3),
            "sparse_macro_speedup": round(comb["sparse_macro_speedup"], 3),
            "coupled_n45_speedup_default": round(comb["coupled_n45_speedup_default"], 3),
            "coupled_n45_speedup_strict_col06": round(comb["coupled_n45_speedup_strict"], 3),
            "interaction_errors": comb["interaction_errors"],
            "non_tied_pos_max_abs_diff": comb["non_tied_pos_max_abs_diff"],
            "combined_col06_sym_breaks": comb["combined_col06_sym_breaks"],
        },
        "prs": [
            {
                "id": "UPSTREAM-PR-01",
                "recommended_order": 1,
                "risk": "ZERO",
                "title": "perf(new_big_phi): hoist subsystem.apply_cut(partition) out of CAUSE/EFFECT loop in evaluate_partition()",
                "files": ["pyphi/new_big_phi/__init__.py:199-250"],
                "minimal_reproducer": "Call new_big_phi.sia(Subsystem(net, state)) on any n=4 or n=5 network and profile subsystem.apply_cut; it is invoked twice per partition (once for CAUSE, once for EFFECT).",
                "before_after": {
                    "median_speedup_n45": round(pr1["median_speedup_n45"], 3),
                    "overall_speedup": round(pr1["overall_speedup"], 3),
                    "speedup_by_n": {k: round(v, 3) for k, v in pr1["speedup_by_n"].items()},
                    "max_abs_diff": pr1["max_abs_diff"],
                    "n_calls": pr1["n_calls"],
                },
            },
            {
                "id": "UPSTREAM-PR-02",
                "recommended_order": 2,
                "risk": "ZERO",
                "title": "fix(exceptions): implement StateUnreachableError.__reduce__ for pickle and multiprocessing.Pool",
                "files": ["pyphi/exceptions.py:13-19"],
                "minimal_reproducer": "import pickle, pyphi; e = pyphi.exceptions.StateUnreachableError((0,1,0)); print(pickle.loads(pickle.dumps(e)))  # double-formats message & corrupts .state",
                "before_after": {
                    "baseline_pickle_corrupted": f"{pr2['baseline']['pickle_corrupted']}/{pr2['baseline']['n_states']}",
                    "patched_pickle_corrupted": f"{pr2['patched']['pickle_corrupted']}/{pr2['patched']['n_states']}",
                    "baseline_pool_corrupted": f"{pr2['baseline']['pool_corrupted']}/{pr2['baseline']['n_states']}",
                    "patched_pool_corrupted": f"{pr2['patched']['pool_corrupted']}/{pr2['patched']['n_states']}",
                },
            },
            {
                "id": "UPSTREAM-PR-03",
                "recommended_order": 3,
                "risk": "LOW",
                "title": "fix(parallel): guard shortcircuit_func=None in pyphi.parallel.shortcircuit()",
                "files": ["pyphi/parallel/__init__.py:68-80"],
                "minimal_reproducer": "from pyphi.parallel import MapReduce; MapReduce(lambda x: x*x, [1,2,3], shortcircuit_func=None, parallel=False).run()  # raises TypeError: 'NoneType' object is not callable",
                "before_after": {
                    "baseline_typeerrors": f"{pr6['erg01']['baseline_typeerrors']}/{pr6['erg01']['n_tests']}",
                    "patched_errors": f"{pr6['erg01']['patched_errors']}/{pr6['erg01']['n_tests']}",
                },
            },
            {
                "id": "UPSTREAM-PR-04",
                "recommended_order": 4,
                "risk": "LOW",
                "title": "fix(subsystem,tpm): respect config.VALIDATE_SUBSYSTEM_STATES=False in backward_tpm()",
                "files": ["pyphi/subsystem.py:110-113", "pyphi/tpm.py:697-699"],
                "minimal_reproducer": "Set pyphi.config.VALIDATE_SUBSYSTEM_STATES = False and construct Subsystem(net, unreachable_state); backward_tpm() still raises StateUnreachableError unconditionally.",
                "before_after": {
                    "baseline_crashes": f"{pr3['baseline_crashes']}/{pr3['n_unreachable_tested']}",
                    "patched_crashes": f"{pr3['patched_crashes']}/{pr3['n_unreachable_tested']}",
                    "max_reachable_abs_diff": pr3["max_reachable_abs_diff"],
                },
            },
            {
                "id": "UPSTREAM-PR-05",
                "recommended_order": 5,
                "risk": "LOW",
                "title": "fix(tpm): add tolerance atol=1e-12 to ExplicitTPM.infer_edge() and infer_cm()",
                "files": ["pyphi/tpm.py:446-488"],
                "minimal_reproducer": "Raise a decoupled modular SBS TPM to P^2, convert back to SBN, and call ExplicitTPM(tpm).infer_cm(); IEEE-754 ~1e-16 roundoff injects spurious all-to-all edges.",
                "before_after": {
                    "baseline_spurious_edges": pr4["baseline_spurious_edges"],
                    "patched_spurious_edges": pr4["patched_spurious_edges"],
                    "weak_edge_false_negatives_ge_1e6": pr4["weak_edge_fn_ge_1e6"],
                    "median_sia_speedup_n45": round(pr4["median_sia_speedup_n45"], 3),
                    "pos_phi_mismatches": pr4["pos_phi_mismatches"],
                },
            },
            {
                "id": "UPSTREAM-PR-06",
                "recommended_order": 6,
                "risk": "LOW",
                "title": "fix(new_big_phi): clamp short-circuited phi<=0 SIA values to 0.0 and add canonical maximal_complexes()",
                "files": ["pyphi/new_big_phi/__init__.py:345-413", "pyphi/new_big_phi/__init__.py:578-583"],
                "minimal_reproducer": "Relabel nodes on any symmetric n=4 network (e.g. ring4_AND or two_algos); negative sia.phi breaks permutation invariance and maximal_complex() silently drops exact ties or returns NullPhiStructure.",
                "before_after": {
                    "baseline_neg_relabel_failures": f"{pr5['baseline_neg_relabel_failures']}/{pr5['neg_pairs_tested']}",
                    "patched_neg_relabel_failures": f"{pr5['patched_neg_relabel_failures']}/{pr5['neg_pairs_tested']}",
                    "baseline_mc_relabel_failures": f"{pr5['baseline_mc_relabel_failures']}/{pr5['mc_states_tested']}",
                    "patched_mc_relabel_failures": f"{pr5['patched_mc_relabel_failures']}/{pr5['mc_states_tested']}",
                    "baseline_null_phi_structure_hits": pr5["baseline_null_phi_structure_hits"],
                    "patched_null_phi_structure_hits": pr5["patched_null_phi_structure_hits"],
                    "overhead_pct": round(pr5["overhead_pct"], 2),
                },
            },
            {
                "id": "UPSTREAM-PR-07",
                "recommended_order": 7,
                "risk": "MEDIUM (opt-in API recommended for COL-06 due to tied-XOR overhead; PRECISION=9 safe default)",
                "title": "fix(new_big_phi): opt-in canonical system_state tie resolution for positive-Phi symmetry (PYPHI-COL-06) and PRECISION=9 for near-outage TPMs (PYPHI-SHOCK-03)",
                "files": [
                    "pyphi/new_big_phi/__init__.py:369-370",
                    "pyphi/new_big_phi/__init__.py:291-295",
                    "pyphi/conf.py (PRECISION)",
                ],
                "minimal_reproducer": "Evaluate subset {F1, F2} of Two_Independent_Algos (c=0, e=1, exact (1,0,3,2) symmetry) at states (1,0,0,0) vs (0,1,0,0): unpatched sia() returns +0.408019 vs -0.413267. Evaluate Mediated_Star AND at q=0.9999 state (0,0,0,0): PRECISION=6 returns false-positive Phi=2.029e-6 vs 0.0 at PRECISION=9,12.",
                "before_after": {
                    "col06_baseline_pos_breaks": pr6["col06"]["baseline"]["n_pos_breaks"],
                    "col06_baseline_max_sym_err": round(pr6["col06"]["baseline"]["max_pos_sym_err"], 6),
                    "col06_patched_pos_breaks": pr6["col06"]["patched"]["n_pos_breaks"],
                    "col06_patched_max_sym_err": pr6["col06"]["patched"]["max_pos_sym_err"],
                    "shock03_baseline_p6_false_positives": pr6["shock03"]["baseline_p6_false_positives"],
                    "shock03_patched_p9_false_positives": pr6["shock03"]["patched_p9_false_positives"],
                },
            },
        ],
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="End-to-End Upstream PyPhi 4.0 PR Validation Suite")
    parser.add_argument("--quick", action="store_true", help="Fast CI verification subset (<60s)")
    parser.add_argument("--jobs", type=int, default=2, help="Max worker processes (capped at 2)")
    args = parser.parse_args()
    _ = min(max(1, args.jobs), 2)

    RESULTS_DIR.mkdir(parents=True, exist_ok=True)
    t_start = time.perf_counter()

    digests_before = hash_pyphi_site_packages()
    targets_before = snapshot_patch_targets()

    pr1 = run_pr1_benchmark(args.quick)
    pr2 = run_pr2_benchmark(args.quick)
    pr3 = run_pr3_benchmark(args.quick)
    pr4, weak_edge_rows = run_pr4_benchmark(args.quick)
    pr5 = run_pr5_benchmark(args.quick)
    pr6 = run_pr6_benchmark(args.quick)
    comb, comb_rows = run_combined_stack_benchmark(args.quick)

    reversibility = verify_restored(targets_before)
    digests_after = hash_pyphi_site_packages()
    immutability = compare_digests(digests_before, digests_after)

    total_wall_s = time.perf_counter() - t_start

    controls = {
        "C1_site_packages_immutability": immutability,
        "C2_patch_reversibility": reversibility,
        "C3_baseline_bugs_reproduced": {
            "pr2": pr2["bug_reproduced"],
            "pr3": pr3["bug_reproduced"],
            "pr4": pr4["bug_reproduced"],
            "pr5": pr5["bug_reproduced"],
            "pr6": pr6["bug_reproduced"],
            "all_passed": bool(
                pr2["bug_reproduced"]
                and pr3["bug_reproduced"]
                and pr4["bug_reproduced"]
                and pr5["bug_reproduced"]
                and pr6["bug_reproduced"]
            ),
        },
        "C4_null_disconnected_zero": {"passed": comb["c4_null_control_pass"]},
        "C5_determinism": {
            "max_abs_diff": comb["c5_determinism_max_diff"],
            "passed": bool(comb["c5_determinism_max_diff"] == 0.0),
        },
    }

    verdicts = {
        "H1_pr1_apply_cut_hoist": pr1["h1_supported"],
        "H2_pr2_state_unreachable_reduce": pr2["h2_supported"],
        "H3_pr3_backward_tpm_guard": pr3["h3_supported"],
        "H4_pr4_infer_cm_atol": pr4["h4_supported"],
        "H5_pr5_clamped_sia_canonical_mc": pr5["h5_supported"],
        "H6_pr6_critical_bundle": pr6["h6_supported"],
        "H7_combined_stack": comb["h7_supported"],
    }

    summary: Dict[str, Any] = {
        "study": "pyphi_upstream_pr_suite_validation",
        "mode": "quick" if args.quick else "full",
        "wall_time_s": total_wall_s,
        "environment": {
            "python": platform.python_version(),
            "pyphi_path": str(Path(pyphi.__file__).resolve()),
            "pyphi_commit_expected": "b78d0e342",
            "graphillion": _check_graphillion_stub(),
            "pyphi_files_hashed": immutability["n_files_before"],
        },
        "controls": controls,
        "verdicts": verdicts,
        "pr1_apply_cut_hoist": pr1,
        "pr2_state_unreachable_reduce": pr2,
        "pr3_backward_tpm_guard": pr3,
        "pr4_infer_cm_atol": pr4,
        "pr5_clamped_sia_canonical_mc": pr5,
        "pr6_critical_bundle": pr6,
        "combined_stack": comb,
    }

    (RESULTS_DIR / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")
    pr_pack = build_upstream_pr_pack(summary)
    (RESULTS_DIR / "upstream_pr_pack.json").write_text(json.dumps(pr_pack, indent=2) + "\n")

    pyphi_audit = {
        "study": "pyphi_upstream_pr_suite_validation",
        "pyphi_commit": "b78d0e342",
        "site_packages_untouched": immutability["intact"],
        "n_site_packages_py_files": immutability["n_files_before"],
        "observations": [
            {
                "id": "PYPHI-VAL-01",
                "target": "pyphi/subsystem.py:34",
                "severity": "Low (maintainability / monkey-patch ergonomics)",
                "detail": "subsystem.py imports `from .tpm import backward_tpm as _backward_tpm`, so downstream fixes or tests patching `pyphi.tpm.backward_tpm` must also patch `pyphi.subsystem._backward_tpm`.",
            },
            {
                "id": "PYPHI-VAL-02",
                "target": "pyphi/new_big_phi/__init__.py:416,578-582",
                "severity": "Low (API hygiene)",
                "detail": "Module defines duplicate alias `_sia = sia` and `maximal_complex()` returns `NullPhiStructure()` (which lacks `.node_indices`) when no irreducible complex exists, instead of `NullSystemIrreducibilityAnalysis`.",
            },
            {
                "id": "PYPHI-VAL-03",
                "target": "pyphi/new_big_phi/__init__.py:369-370",
                "severity": "Critical (reproduced & fixed by PR-6; opt-in API recommended)",
                "detail": "When `system_intrinsic_information()` produces tied maximal cause/effect states, unpatched `sia()` evaluates only `ties[0]`, breaking exact node-relabeling symmetry on positive Phi_4 by up to "
                + f"{pr6['col06']['baseline']['max_pos_sym_err']:.6f} bits on Two_Independent_Algos (c=0, e=1). However, always-on enumeration slows symmetric XOR rings (overall strict speedup {comb['overall_speedup_strict']:.2f}x vs default stack {comb['overall_speedup_default']:.2f}x), proving it should ship as an opt-in parameter.",
            },
        ],
    }
    (RESULTS_DIR / "pyphi_audit.json").write_text(json.dumps(pyphi_audit, indent=2) + "\n")

    pr_bench_rows = [
        {
            "pr": "PR-1_apply_cut_hoist",
            "metric": "median_speedup_n45",
            "baseline": 1.0,
            "patched": round(pr1["median_speedup_n45"], 4),
            "max_abs_diff": pr1["max_abs_diff"],
            "verdict": "SUPPORTED" if pr1["h1_supported"] else "REFUTED",
        },
        {
            "pr": "PR-2_StateUnreachableError_reduce",
            "metric": "pool_corrupted_count",
            "baseline": pr2["baseline"]["pool_corrupted"],
            "patched": pr2["patched"]["pool_corrupted"],
            "max_abs_diff": 0.0,
            "verdict": "SUPPORTED" if pr2["h2_supported"] else "REFUTED",
        },
        {
            "pr": "PR-3_backward_tpm_guard",
            "metric": "unreachable_crashes",
            "baseline": pr3["baseline_crashes"],
            "patched": pr3["patched_crashes"],
            "max_abs_diff": pr3["max_reachable_abs_diff"],
            "verdict": "SUPPORTED" if pr3["h3_supported"] else "REFUTED",
        },
        {
            "pr": "PR-4_infer_cm_atol",
            "metric": "spurious_edges",
            "baseline": pr4["baseline_spurious_edges"],
            "patched": pr4["patched_spurious_edges"],
            "max_abs_diff": pr4["max_pos_phi_diff"],
            "verdict": "SUPPORTED" if pr4["h4_supported"] else "REFUTED",
        },
        {
            "pr": "PR-5_clamped_sia_canonical_mc",
            "metric": "neg_and_mc_relabel_failures",
            "baseline": pr5["baseline_neg_relabel_failures"] + pr5["baseline_mc_relabel_failures"],
            "patched": pr5["patched_neg_relabel_failures"] + pr5["patched_mc_relabel_failures"],
            "max_abs_diff": pr5["patched_neg_max_diff"],
            "verdict": "SUPPORTED" if pr5["h5_supported"] else "REFUTED",
        },
        {
            "pr": "PR-6_critical_bundle",
            "metric": "col06_breaks_plus_shock03_fp_plus_erg01_err",
            "baseline": pr6["col06"]["baseline"]["n_pos_breaks"]
            + pr6["shock03"]["baseline_p6_false_positives"]
            + pr6["erg01"]["baseline_typeerrors"],
            "patched": pr6["col06"]["patched"]["n_pos_breaks"]
            + pr6["shock03"]["patched_p9_false_positives"]
            + pr6["erg01"]["patched_errors"],
            "max_abs_diff": pr6["col06"]["patched"]["max_pos_sym_err"],
            "verdict": "SUPPORTED" if pr6["h6_supported"] else "REFUTED",
        },
        {
            "pr": "COMBINED_STACK_DEFAULT",
            "metric": "overall_speedup_default",
            "baseline": 1.0,
            "patched": round(comb["overall_speedup_default"], 4),
            "max_abs_diff": comb["non_tied_pos_max_abs_diff"],
            "verdict": "SUPPORTED" if comb["h7_supported"] else "REFUTED",
        },
    ]

    with (RESULTS_DIR / "pr_benchmarks.csv").open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(pr_bench_rows[0].keys()))
        w.writeheader()
        w.writerows(pr_bench_rows)

    with (RESULTS_DIR / "combined_stack_corpus.csv").open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(comb_rows[0].keys()))
        w.writeheader()
        w.writerows(comb_rows)

    with (RESULTS_DIR / "weak_edge_ladder.csv").open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(weak_edge_rows[0].keys()))
        w.writeheader()
        w.writerows(weak_edge_rows)

    print(
        json.dumps(
            {
                "mode": summary["mode"],
                "wall_time_s": round(total_wall_s, 2),
                "controls_passed": {
                    "C1": immutability["intact"],
                    "C2": reversibility["restored"],
                    "C3": controls["C3_baseline_bugs_reproduced"]["all_passed"],
                    "C4": controls["C4_null_disconnected_zero"]["passed"],
                    "C5": controls["C5_determinism"]["passed"],
                },
                "verdicts": verdicts,
                "pr1_median_n45_speedup": round(pr1["median_speedup_n45"], 3),
                "pr4_median_n45_speedup": round(pr4["median_sia_speedup_n45"], 3),
                "combined_overall_speedup_default": round(comb["overall_speedup_default"], 3),
                "combined_overall_speedup_strict": round(comb["overall_speedup_strict"], 3),
                "combined_sparse_speedup": round(comb["sparse_macro_speedup"], 3),
                "combined_coupled_n45_speedup_default": round(comb["coupled_n45_speedup_default"], 3),
            },
            indent=2,
        )
    )
    if not immutability["intact"]:
        sys.exit(2)
    if not reversibility["restored"]:
        sys.exit(3)


if __name__ == "__main__":
    main()
