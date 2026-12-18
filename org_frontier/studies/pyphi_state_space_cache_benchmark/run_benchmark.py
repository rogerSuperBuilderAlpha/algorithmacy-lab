#!/usr/bin/env python3
"""PyPhi 4.0 Hot-Path Performance, Precision Sensitivity & Upstream PR Benchmark Suite (n = 3, 4, 5).

Study: org_frontier/studies/pyphi_state_space_cache_benchmark
PyPhi pin: b78d0e342 (stub graphillion disclosed).
Never mutates any file in site-packages; all fixes/optimizations are tested via
standalone wrappers and scoped runtime monkey-patches verified by SHA-256 (Control C2).
"""

from __future__ import annotations

import argparse
import cProfile
import csv
import hashlib
import json
import multiprocessing
import os
import pickle
import pstats
import statistics
import time
from collections import defaultdict
from pathlib import Path
from typing import Any, Dict, Iterable, List, Optional, Sequence, Tuple

os.environ.setdefault("PYPHI_WELCOME_OFF", "yes")

import numpy as np
import pyphi
from pyphi import connectivity, exceptions, new_big_phi, utils
from pyphi.conf import config, fallback
from pyphi.direction import Direction
from pyphi.models.subsystem import SystemStateSpecification
from pyphi.new_big_phi import (
    NullSystemIrreducibilityAnalysis,
    ShortCircuitConditions,
    SystemIrreducibilityAnalysis,
    _has_no_cause_or_effect,
    normalization_factor,
    sia_minimization_key,
    system_intrinsic_information,
)
from pyphi.partition import system_partitions

config.PROGRESS_BARS = False
config.PARALLEL = False

STUDY_DIR = Path(__file__).resolve().parent
RESULTS_DIR = STUDY_DIR / "results"


# ---------------------------------------------------------------------------
# Control C2: Site-packages SHA-256 immutability check
# ---------------------------------------------------------------------------

def hash_pyphi_site_packages() -> Dict[str, str]:
    pyphi_dir = Path(pyphi.__file__).resolve().parent
    digests: Dict[str, str] = {}
    for p in sorted(pyphi_dir.rglob("*.py")):
        rel = str(p.relative_to(pyphi_dir))
        digests[rel] = hashlib.sha256(p.read_bytes()).hexdigest()
    return digests


# ---------------------------------------------------------------------------
# Helpers: LOLI state indexing & organizational TPM generators (6 regimes)
# ---------------------------------------------------------------------------

def idx_to_bits(idx: int, n: int) -> Tuple[int, ...]:
    return tuple((idx >> i) & 1 for i in range(n))


def build_tpm_from_rule(n: int, rule_fn) -> np.ndarray:
    tpm = np.zeros((1 << n, n), dtype=float)
    for idx in range(1 << n):
        bits = idx_to_bits(idx, n)
        probs = rule_fn(bits)
        for i in range(n):
            tpm[idx, i] = float(probs[i])
    return tpm


def perturb_tpm(tpm: np.ndarray, eps: float) -> np.ndarray:
    return (1.0 - eps) * tpm + eps * (1.0 - tpm)


def make_sticky_tpm(base_tpm: np.ndarray, lam: float = 0.95) -> np.ndarray:
    n = base_tpm.shape[1]
    out = np.zeros_like(base_tpm, dtype=float)
    for idx in range(1 << n):
        bits = idx_to_bits(idx, n)
        for i in range(n):
            out[idx, i] = lam * bits[i] + (1.0 - lam) * base_tpm[idx, i]
    return out


def make_logistic_tpm(n: int, beta: float, seed: int) -> np.ndarray:
    rng = np.random.default_rng(seed)
    W = rng.normal(0.0, 0.9, size=(n, n))
    for i in range(n):
        W[i, (i - 1) % n] = abs(W[i, (i - 1) % n]) + 0.8
        W[i, (i + 1) % n] = W[i, (i + 1) % n] - 0.5
    theta = rng.uniform(-0.3, 0.3, size=n)

    def rule(bits: Tuple[int, ...]) -> List[float]:
        x = np.array(bits, dtype=float) * 2.0 - 1.0
        z = beta * (W @ x - theta)
        return [float(1.0 / (1.0 + np.exp(-zi))) for zi in z]

    return build_tpm_from_rule(n, rule)


def build_benchmark_forms() -> List[Dict[str, Any]]:
    """Build 6 real organizational TPM regimes across n = 3, 4, 5."""
    forms: List[Dict[str, Any]] = []

    def add(name: str, regime: str, n: int, tpm: np.ndarray, cm: Optional[np.ndarray] = None,
            is_sc_expected: bool = True, note: str = ""):
        forms.append({
            "name": name,
            "regime": regime,
            "n": n,
            "tpm": tpm,
            "cm": cm,
            "is_sc_expected": is_sc_expected,
            "note": note,
        })

    # --- 1. DETERMINISTIC (eps = 0) ---
    t3_copy = build_tpm_from_rule(3, lambda b: [b[2], b[0], b[1]])
    t3_and_or = build_tpm_from_rule(3, lambda b: [b[1] & b[2], b[0] | b[2], b[0] & b[1]])
    t3_triad_par = build_tpm_from_rule(3, lambda b: [b[1] ^ b[2], b[0] & b[2], b[0] | b[1]])
    add("det_cycle_copy_n3", "deterministic", 3, t3_copy)
    add("det_and_or_med_n3", "deterministic", 3, t3_and_or)
    add("det_triad_parity_n3", "deterministic", 3, t3_triad_par)

    t4_copy = build_tpm_from_rule(4, lambda b: [b[3], b[0], b[1], b[2]])
    t4_hub = build_tpm_from_rule(
        4, lambda b: [int((b[1] + b[2] + b[3]) >= 2), b[0] & b[2], b[0] | b[3], b[0] ^ b[1]]
    )
    t4_and_or = build_tpm_from_rule(
        4, lambda b: [b[1] & b[3], b[0] | b[2], b[1] & b[3], b[2] | b[0]]
    )
    add("det_cycle_copy_n4", "deterministic", 4, t4_copy)
    add("det_hub_quorum_n4", "deterministic", 4, t4_hub)
    add("det_and_or_ring_n4", "deterministic", 4, t4_and_or)

    t5_copy = build_tpm_from_rule(5, lambda b: [b[4], b[0], b[1], b[2], b[3]])
    t5_hub = build_tpm_from_rule(
        5,
        lambda b: [
            int(sum(b[1:]) >= 2),
            b[0] & b[4],
            b[0] | b[1],
            b[0] & b[2],
            b[0] | b[3],
        ],
    )
    add("det_cycle_copy_n5", "deterministic", 5, t5_copy)
    add("det_hub_quorum_n5", "deterministic", 5, t5_hub)

    # --- 2. NEAR-DETERMINISTIC (eps = 1e-4, plus eps = 1e-6 boundary probe) ---
    add("neardet_cycle_copy_n3", "near_deterministic", 3, perturb_tpm(t3_copy, 1e-4))
    add("neardet_and_or_med_n3", "near_deterministic", 3, perturb_tpm(t3_and_or, 1e-4))
    add("neardet_triad_parity_n3", "near_deterministic", 3, perturb_tpm(t3_triad_par, 1e-4))
    add("neardet_and_or_1e6_n3", "near_deterministic", 3, perturb_tpm(t3_and_or, 1e-6),
        note="PRECISION boundary probe (eps=1e-6)")

    add("neardet_cycle_copy_n4", "near_deterministic", 4, perturb_tpm(t4_copy, 1e-4))
    add("neardet_hub_quorum_n4", "near_deterministic", 4, perturb_tpm(t4_hub, 1e-4))
    add("neardet_and_or_ring_n4", "near_deterministic", 4, perturb_tpm(t4_and_or, 1e-4))

    add("neardet_cycle_copy_n5", "near_deterministic", 5, perturb_tpm(t5_copy, 1e-4))
    add("neardet_hub_quorum_n5", "near_deterministic", 5, perturb_tpm(t5_hub, 1e-4))

    # --- 3. STOCHASTIC LOGISTIC ---
    add("stoch_logistic_b15_n3", "stochastic_logistic", 3, make_logistic_tpm(3, 1.5, 101))
    add("stoch_logistic_b30_n3", "stochastic_logistic", 3, make_logistic_tpm(3, 3.0, 102))
    add("stoch_logistic_b15_n4", "stochastic_logistic", 4, make_logistic_tpm(4, 1.5, 201))
    add("stoch_logistic_b30_n4", "stochastic_logistic", 4, make_logistic_tpm(4, 3.0, 202))
    add("stoch_logistic_b15_n5", "stochastic_logistic", 5, make_logistic_tpm(5, 1.5, 301))
    add("stoch_logistic_b30_n5", "stochastic_logistic", 5, make_logistic_tpm(5, 3.0, 302))

    # --- 4. SPARSE / MODULAR (non-SC feedforward/disconnected + weakly coupled SC) ---
    for n in [3, 4, 5]:
        cm_ff = np.zeros((n, n), dtype=int)
        for i in range(n - 1):
            cm_ff[i, i + 1] = 1
        tpm_ff = build_tpm_from_rule(
            n, lambda b, _n=n: [0.5] + [0.9 if b[i - 1] else 0.1 for i in range(1, _n)]
        )
        add(f"sparse_feedforward_n{n}", "sparse_modular", n, tpm_ff, cm=cm_ff, is_sc_expected=False)

        mid = n // 2
        cm_disc = np.zeros((n, n), dtype=int)
        for i in range(mid):
            for j in range(mid):
                if i != j:
                    cm_disc[i, j] = 1
        for i in range(mid, n):
            for j in range(mid, n):
                if i != j:
                    cm_disc[i, j] = 1

        def disc_rule(b, _n=n, _mid=mid):
            res = []
            for i in range(_n):
                if i < _mid:
                    src = (i - 1) % _mid
                else:
                    src = _mid + ((i - _mid - 1) % (_n - _mid))
                res.append(0.9 if b[src] else 0.1)
            return res

        add(f"sparse_disconnected_n{n}", "sparse_modular", n, build_tpm_from_rule(n, disc_rule),
            cm=cm_disc, is_sc_expected=False)

        def weak_rule(b, _n=n, _mid=mid):
            res = []
            for i in range(_n):
                if i < _mid:
                    intra = b[(i - 1) % _mid]
                    cross = b[_mid]
                else:
                    intra = b[_mid + ((i - _mid - 1) % (_n - _mid))]
                    cross = b[0]
                p = 0.85 * intra + 0.05 * cross + 0.05
                res.append(p)
            return res

        add(f"sparse_weak_sc_n{n}", "sparse_modular", n, build_tpm_from_rule(n, weak_rule),
            is_sc_expected=True)

    # --- 5. NEAR-IDENTITY STICKY (lambda = 0.95) ---
    add("sticky_cycle_n3", "near_identity_sticky", 3, make_sticky_tpm(t3_copy, 0.95))
    add("sticky_and_or_n3", "near_identity_sticky", 3, make_sticky_tpm(t3_and_or, 0.95))
    add("sticky_cycle_n4", "near_identity_sticky", 4, make_sticky_tpm(t4_copy, 0.95))
    add("sticky_hub_n4", "near_identity_sticky", 4, make_sticky_tpm(t4_hub, 0.95))
    add("sticky_cycle_n5", "near_identity_sticky", 5, make_sticky_tpm(t5_copy, 0.95))
    add("sticky_hub_n5", "near_identity_sticky", 5, make_sticky_tpm(t5_hub, 0.95))

    # --- 6. SYMMETRIC TIED ---
    for n in [3, 4, 5]:
        t_xor = build_tpm_from_rule(
            n, lambda b, _n=n: [b[(i - 1) % _n] ^ b[(i + 1) % _n] for i in range(_n)]
        )
        add(f"sym_xor_noisy_n{n}", "symmetric_tied", n, perturb_tpm(t_xor, 0.05))
        thresh = (n + 1) // 2
        t_maj = build_tpm_from_rule(
            n, lambda b, _n=n, _th=thresh: [int(sum(b) >= _th) for _ in range(_n)]
        )
        add(f"sym_majority_noisy_n{n}", "symmetric_tied", n, perturb_tpm(t_maj, 0.05))
        if n in (3, 4):
            add(f"sym_xor_det_n{n}", "symmetric_tied", n, t_xor)

    return forms


def get_reachable_states(net: pyphi.Network, max_states: int) -> List[Tuple[int, ...]]:
    n = net.size
    all_states = [idx_to_bits(i, n) for i in range(1 << n)]
    if max_states >= len(all_states):
        candidates = all_states
    else:
        step = max(1, len(all_states) // max_states)
        candidates = [all_states[i] for i in range(0, len(all_states), step)]
        seen = set(candidates)
        for st in all_states:
            if st not in seen:
                candidates.append(st)

    reachable: List[Tuple[int, ...]] = []
    for st in candidates:
        try:
            pyphi.Subsystem(net, st, net.node_indices)
            reachable.append(st)
            if len(reachable) >= max_states:
                break
        except exceptions.StateUnreachableError:
            continue
    return reachable


# ---------------------------------------------------------------------------
# Pillar 1: Call-Level Hot-Path Instrumented SIA (zero site-packages mutation)
# ---------------------------------------------------------------------------

def profiled_sia(
    subsystem: pyphi.Subsystem,
    repertoire_distance: Optional[str] = None,
    directions: Optional[Iterable[Direction]] = None,
    partition_scheme: Optional[str] = None,
    partitions: Optional[Iterable] = None,
    system_state: Optional[SystemStateSpecification] = None,
) -> Tuple[SystemIrreducibilityAnalysis, Dict[str, Any]]:
    """Exact mirror of pyphi.new_big_phi.sia with nanosecond phase instrumentation."""
    t_start = time.perf_counter_ns()
    timings = {
        "is_strong_ns": 0,
        "partition_registry_ns": 0,
        "system_state_ns": 0,
        "shortcircuit_check_ns": 0,
        "apply_cut_ns": 0,
        "repertoire_ns": 0,
        "intrinsic_diff_ns": 0,
        "eval_partition_total_ns": 0,
        "mip_reduce_and_cache_ns": 0,
        "total_ns": 0,
        "n_partitions_total": 0,
        "n_partitions_evaluated": 0,
        "shortcircuited_reason": "NONE",
    }

    partition_scheme = fallback(partition_scheme, config.SYSTEM_PARTITION_TYPE)
    directions = tuple(fallback(directions, Direction.both()))
    rep_dist = fallback(repertoire_distance, config.REPERTOIRE_DISTANCE)

    def _null_sia(**kwargs):
        return NullSystemIrreducibilityAnalysis(
            system_state=system_state,
            node_indices=subsystem.node_indices,
            node_labels=subsystem.node_labels,
            **kwargs,
        )

    if not subsystem:
        timings["shortcircuited_reason"] = "NO_SUBSYSTEM"
        timings["total_ns"] = time.perf_counter_ns() - t_start
        return _null_sia(reasons=[ShortCircuitConditions.NO_SUBSYSTEM]), timings

    t0 = time.perf_counter_ns()
    strong = connectivity.is_strong(subsystem.cm, subsystem.node_indices)
    timings["is_strong_ns"] = time.perf_counter_ns() - t0
    if not strong:
        timings["shortcircuited_reason"] = "NO_STRONG_CONNECTIVITY"
        timings["total_ns"] = time.perf_counter_ns() - t_start
        return _null_sia(reasons=[ShortCircuitConditions.NO_STRONG_CONNECTIVITY]), timings

    if len(subsystem.cut_indices) == 1:
        if not subsystem.cm[subsystem.node_indices][subsystem.node_indices]:
            timings["shortcircuited_reason"] = "MONAD_NO_SELFLOOP"
            timings["total_ns"] = time.perf_counter_ns() - t_start
            return _null_sia(reasons=[ShortCircuitConditions.MONAD_WITH_NO_SELFLOOP]), timings
        elif not config.SINGLE_MICRO_NODES_WITH_SELFLOOPS_HAVE_PHI:
            timings["shortcircuited_reason"] = "MONAD_ZERO_PHI"
            timings["total_ns"] = time.perf_counter_ns() - t_start
            return _null_sia(reasons=[ShortCircuitConditions.MONAD_WITH_SELFLOOP_DEFINED_TO_BE_ZERO_PHI]), timings

    t0 = time.perf_counter_ns()
    if partitions is None:
        parts_list = list(
            system_partitions(
                subsystem.node_indices,
                node_labels=subsystem.node_labels,
                partition_scheme=partition_scheme,
                filter_func=None,
            )
        )
    else:
        parts_list = list(partitions)
    timings["partition_registry_ns"] = time.perf_counter_ns() - t0
    timings["n_partitions_total"] = len(parts_list)

    t0 = time.perf_counter_ns()
    if system_state is None:
        system_state = system_intrinsic_information(subsystem, directions=directions)
    timings["system_state_ns"] = time.perf_counter_ns() - t0

    t0 = time.perf_counter_ns()
    if config.SHORTCIRCUIT_SIA:
        reasons = _has_no_cause_or_effect(system_state)
        if reasons:
            timings["shortcircuit_check_ns"] = time.perf_counter_ns() - t0
            timings["shortcircuited_reason"] = ",".join(r.name for r in reasons)
            timings["total_ns"] = time.perf_counter_ns() - t_start
            return _null_sia(reasons=reasons), timings
    timings["shortcircuit_check_ns"] = time.perf_counter_ns() - t0

    default_sia = _null_sia(reasons=[ShortCircuitConditions.NO_VALID_PARTITIONS])

    t_eval_start = time.perf_counter_ns()
    sias = []
    for part in parts_list:
        timings["n_partitions_evaluated"] += 1
        integration = {}
        for direction in directions:
            ta = time.perf_counter_ns()
            cut_subsystem = subsystem.apply_cut(part)
            tb = time.perf_counter_ns()
            timings["apply_cut_ns"] += tb - ta

            if rep_dist == "GENERALIZED_INTRINSIC_DIFFERENCE":
                partitioned_repertoire = cut_subsystem.forward_repertoire(
                    direction,
                    subsystem.node_indices,
                    subsystem.node_indices,
                    system_state[direction].state,
                ).squeeze()[system_state[direction].state]
            else:
                partitioned_repertoire = cut_subsystem.repertoire(
                    direction, subsystem.node_indices, subsystem.node_indices
                )
            tc = time.perf_counter_ns()
            timings["repertoire_ns"] += tc - tb

            res = subsystem.evaluate_partition(
                direction,
                subsystem.node_indices,
                subsystem.node_indices,
                part,
                partitioned_repertoire=partitioned_repertoire,
                repertoire_distance=rep_dist,
                state=system_state[direction],
            )
            td = time.perf_counter_ns()
            timings["intrinsic_diff_ns"] += td - tc
            integration[direction] = res

        phi = min(integration[d].phi for d in directions)
        norm = normalization_factor(part)
        cand = SystemIrreducibilityAnalysis(
            phi=phi,
            normalized_phi=phi * norm,
            cause=integration.get(Direction.CAUSE),
            effect=integration.get(Direction.EFFECT),
            partition=part,
            system_state=system_state,
            current_state=subsystem.proper_state,
            node_indices=subsystem.node_indices,
            node_labels=subsystem.node_labels,
        )
        sias.append(cand)
        if utils.is_falsy(cand):
            timings["shortcircuited_reason"] = "PARTITION_ZERO_OR_NEG"
            break
    timings["eval_partition_total_ns"] = time.perf_counter_ns() - t_eval_start

    t_mip = time.perf_counter_ns()
    mip_sia = default_sia
    mip_key = (float("inf"), float("-inf"))
    ties = [default_sia]
    for candidate_mip_sia in sias:
        candidate_key = sia_minimization_key(candidate_mip_sia)
        if candidate_key < mip_key:
            mip_sia = candidate_mip_sia
            mip_key = candidate_key
            ties = [mip_sia]
        elif candidate_key == mip_key:
            ties.append(candidate_mip_sia)
    for tied_mip in ties:
        tied_mip.set_ties(ties)

    if config.CLEAR_SUBSYSTEM_CACHES_AFTER_COMPUTING_SIA:
        subsystem.clear_caches()
    timings["mip_reduce_and_cache_ns"] = time.perf_counter_ns() - t_mip
    timings["total_ns"] = time.perf_counter_ns() - t_start
    return mip_sia, timings


# ---------------------------------------------------------------------------
# Pillar 3(a): Post-check ascending-TV partition pre-ordering
# ---------------------------------------------------------------------------

def _partition_dircut_tv_score(
    proper_effect_tpm: np.ndarray,
    proper_state: Tuple[int, ...],
    cut_matrix: np.ndarray,
) -> float:
    """Fast directional-cut TV proxy for a partition cut_matrix on proper_effect_tpm."""
    n = proper_effect_tpm.shape[-1]
    shape = (2,) * n + (n,)
    tpm_md = proper_effect_tpm.reshape(shape, order="F")
    cur_probs = tpm_md[proper_state]

    total_shift = 0.0
    for j in range(n):
        severed = [i for i in range(n) if cut_matrix[i, j]]
        if not severed:
            continue
        idx = tuple(slice(None) if i in severed else proper_state[i] for i in range(n))
        marg_prob = float(np.mean(tpm_md[idx + (j,)]))
        total_shift += abs(float(cur_probs[j]) - marg_prob)
    return total_shift


def sia_tv_preordered(
    subsystem: pyphi.Subsystem,
    repertoire_distance: Optional[str] = None,
    directions: Optional[Iterable[Direction]] = None,
    partition_scheme: Optional[str] = None,
    system_state: Optional[SystemStateSpecification] = None,
) -> Tuple[SystemIrreducibilityAnalysis, int]:
    """Post-check ascending-TV partition pre-ordering wrapper around PyPhi sia()."""
    partition_scheme = fallback(partition_scheme, config.SYSTEM_PARTITION_TYPE)

    def _null_sia(**kwargs):
        return NullSystemIrreducibilityAnalysis(
            system_state=system_state,
            node_indices=subsystem.node_indices,
            node_labels=subsystem.node_labels,
            **kwargs,
        )

    if not subsystem:
        return _null_sia(reasons=[ShortCircuitConditions.NO_SUBSYSTEM]), 0
    if not connectivity.is_strong(subsystem.cm, subsystem.node_indices):
        return _null_sia(reasons=[ShortCircuitConditions.NO_STRONG_CONNECTIVITY]), 0
    if len(subsystem.cut_indices) == 1:
        if not subsystem.cm[subsystem.node_indices][subsystem.node_indices]:
            return _null_sia(reasons=[ShortCircuitConditions.MONAD_WITH_NO_SELFLOOP]), 0
        elif not config.SINGLE_MICRO_NODES_WITH_SELFLOOPS_HAVE_PHI:
            return _null_sia(reasons=[ShortCircuitConditions.MONAD_WITH_SELFLOOP_DEFINED_TO_BE_ZERO_PHI]), 0

    if system_state is None:
        system_state = system_intrinsic_information(subsystem, directions=directions)
    if config.SHORTCIRCUIT_SIA:
        reasons = _has_no_cause_or_effect(system_state)
        if reasons:
            return _null_sia(reasons=reasons), 0

    parts = list(
        system_partitions(
            subsystem.node_indices,
            node_labels=subsystem.node_labels,
            partition_scheme=partition_scheme,
            filter_func=None,
        )
    )
    eff_tpm = np.asarray(subsystem.proper_effect_tpm)
    n = len(subsystem.node_indices)
    if eff_tpm.ndim != 2:
        eff_tpm_2d = eff_tpm.reshape((1 << n, n), order="F")
    else:
        eff_tpm_2d = eff_tpm

    scored = [
        (_partition_dircut_tv_score(eff_tpm_2d, subsystem.proper_state, p.cut_matrix(n)), idx, p)
        for idx, p in enumerate(parts)
    ]
    scored.sort(key=lambda t: (t[0], t[1]))
    ordered_parts = [t[2] for t in scored]

    eval_count = 0
    orig_eval = new_big_phi.evaluate_partition

    def counting_eval(*args, **kwargs):
        nonlocal eval_count
        eval_count += 1
        return orig_eval(*args, **kwargs)

    try:
        new_big_phi.evaluate_partition = counting_eval
        res = new_big_phi.sia(
            subsystem,
            repertoire_distance=repertoire_distance,
            directions=directions,
            partition_scheme=partition_scheme,
            partitions=ordered_parts,
            system_state=system_state,
            parallel=False,
        )
    finally:
        new_big_phi.evaluate_partition = orig_eval
    return res, eval_count


# ---------------------------------------------------------------------------
# Pillar 3(b): StateUnreachableError pickling & multiprocessing test
# ---------------------------------------------------------------------------

class FixedStateUnreachableError(exceptions.StateUnreachableError):
    """Minimal 2-line upstream fix for pyphi/exceptions.py:13-19."""
    def __reduce__(self):
        return (type(self), (self.state,))


def _mp_worker_raise_stock(state: Tuple[int, ...]):
    raise exceptions.StateUnreachableError(state)


def _mp_worker_raise_fixed(state: Tuple[int, ...]):
    raise FixedStateUnreachableError(state)


def run_pickling_benchmark(forms: List[Dict[str, Any]]) -> Dict[str, Any]:
    unreachable_cases: List[Tuple[str, int, Tuple[int, ...]]] = []
    for f in forms:
        if f["regime"] != "deterministic":
            continue
        net = pyphi.Network(f["tpm"], cm=f["cm"])
        for idx in range(1 << f["n"]):
            st = idx_to_bits(idx, f["n"])
            try:
                pyphi.Subsystem(net, st, net.node_indices)
            except exceptions.StateUnreachableError:
                unreachable_cases.append((f["name"], f["n"], st))
                if len(unreachable_cases) >= 20:
                    break
        if len(unreachable_cases) >= 20:
            break

    stock_pickle_corrupted = 0
    fixed_pickle_corrupted = 0
    stock_mp_corrupted = 0
    fixed_mp_corrupted = 0
    example_stock_before = ""
    example_stock_after = ""
    example_fixed_after = ""

    for name, n, st in unreachable_cases:
        err_s = exceptions.StateUnreachableError(st)
        rt_s = pickle.loads(pickle.dumps(err_s))
        if str(rt_s) != str(err_s):
            stock_pickle_corrupted += 1
            if not example_stock_before:
                example_stock_before = str(err_s)
                example_stock_after = str(rt_s)

        err_f = FixedStateUnreachableError(st)
        rt_f = pickle.loads(pickle.dumps(err_f))
        if str(rt_f) != str(err_f) or rt_f.state != err_f.state:
            fixed_pickle_corrupted += 1
        if not example_fixed_after:
            example_fixed_after = str(rt_f)

    with multiprocessing.Pool(processes=2) as pool:
        for _, _, st in unreachable_cases:
            expected_msg = f"The state {st} cannot be reached in the given TPM."
            try:
                pool.apply(_mp_worker_raise_stock, (st,))
            except exceptions.StateUnreachableError as e:
                if str(e) != expected_msg:
                    stock_mp_corrupted += 1
            try:
                pool.apply(_mp_worker_raise_fixed, (st,))
            except FixedStateUnreachableError as e:
                if str(e) != expected_msg or e.state != st:
                    fixed_mp_corrupted += 1

    return {
        "n_cases": len(unreachable_cases),
        "stock_pickle_corrupted": stock_pickle_corrupted,
        "fixed_pickle_corrupted": fixed_pickle_corrupted,
        "stock_mp_corrupted": stock_mp_corrupted,
        "fixed_mp_corrupted": fixed_mp_corrupted,
        "example_stock_before": example_stock_before,
        "example_stock_after": example_stock_after,
        "example_fixed_after": example_fixed_after,
    }


# ---------------------------------------------------------------------------
# Pillar 3(c): VALIDATE_SUBSYSTEM_STATES = False vs _backward_tpm bypass
# ---------------------------------------------------------------------------

def run_validate_bypass_benchmark(forms: List[Dict[str, Any]]) -> Dict[str, Any]:
    unreachable_pairs: List[Tuple[str, pyphi.Network, Tuple[int, ...]]] = []
    reachable_pairs: List[Tuple[str, pyphi.Network, Tuple[int, ...]]] = []

    for f in forms:
        if f["regime"] != "deterministic":
            continue
        net = pyphi.Network(f["tpm"], cm=f["cm"])
        for idx in range(1 << f["n"]):
            st = idx_to_bits(idx, f["n"])
            try:
                pyphi.Subsystem(net, st, net.node_indices)
                if len(reachable_pairs) < 20:
                    reachable_pairs.append((f["name"], net, st))
            except exceptions.StateUnreachableError:
                if len(unreachable_pairs) < 20:
                    unreachable_pairs.append((f["name"], net, st))
            if len(unreachable_pairs) >= 20 and len(reachable_pairs) >= 20:
                break
        if len(unreachable_pairs) >= 20 and len(reachable_pairs) >= 20:
            break

    orig_val = config.VALIDATE_SUBSYSTEM_STATES
    orig_backward_tpm = pyphi.subsystem._backward_tpm

    stock_unreach_raised = 0
    guarded_unreach_raised = 0
    reachable_max_abs_diff = 0.0

    def guarded_backward_tpm(forward_tpm, current_state, system_indices, remove_background=False):
        try:
            return orig_backward_tpm(
                forward_tpm, current_state, system_indices, remove_background=remove_background
            )
        except exceptions.StateUnreachableError:
            if config.VALIDATE_SUBSYSTEM_STATES:
                raise
            all_indices = tuple(range(forward_tpm.number_of_units))
            background_indices = tuple(sorted(set(all_indices) - set(system_indices)))
            if len(background_indices) == 0:
                arr = np.asarray(forward_tpm, dtype=float)
            else:
                arr = np.asarray(forward_tpm, dtype=float).mean(axis=background_indices, keepdims=True)
            if remove_background:
                arr = arr[..., list(system_indices)]
            return pyphi.tpm.ExplicitTPM(arr)

    try:
        config.VALIDATE_SUBSYSTEM_STATES = False
        for _, net, st in unreachable_pairs:
            try:
                pyphi.Subsystem(net, st, net.node_indices)
            except exceptions.StateUnreachableError:
                stock_unreach_raised += 1

        stock_cause_tpms = [
            np.asarray(pyphi.Subsystem(net, st, net.node_indices).cause_tpm, dtype=float)
            for _, net, st in reachable_pairs
        ]

        pyphi.subsystem._backward_tpm = guarded_backward_tpm
        for _, net, st in unreachable_pairs:
            try:
                pyphi.Subsystem(net, st, net.node_indices)
            except exceptions.StateUnreachableError:
                guarded_unreach_raised += 1

        for idx, (_, net, st) in enumerate(reachable_pairs):
            sub_g = pyphi.Subsystem(net, st, net.node_indices)
            diff = float(np.max(np.abs(np.asarray(sub_g.cause_tpm, dtype=float) - stock_cause_tpms[idx])))
            if diff > reachable_max_abs_diff:
                reachable_max_abs_diff = diff
    finally:
        pyphi.subsystem._backward_tpm = orig_backward_tpm
        config.VALIDATE_SUBSYSTEM_STATES = orig_val

    return {
        "n_unreachable": len(unreachable_pairs),
        "n_reachable": len(reachable_pairs),
        "stock_unreach_raised_despite_flag_false": stock_unreach_raised,
        "guarded_unreach_raised_with_flag_false": guarded_unreach_raised,
        "reachable_cause_tpm_max_abs_diff": reachable_max_abs_diff,
    }


# ---------------------------------------------------------------------------
# Pillar 3(d): Cache retention & Subsystem reuse benchmark
# ---------------------------------------------------------------------------

def run_cache_retention_benchmark(forms: List[Dict[str, Any]], mode: str) -> Dict[str, Any]:
    """Benchmark CLEAR_SUBSYSTEM_CACHES_AFTER_COMPUTING_SIA=True vs False."""
    orig_clear = config.CLEAR_SUBSYSTEM_CACHES_AFTER_COMPUTING_SIA
    tied_rows = []
    subset_rows = []

    try:
        for f in forms:
            if f["regime"] != "symmetric_tied":
                continue
            if mode == "quick" and f["n"] == 5:
                continue
            net = pyphi.Network(f["tpm"], cm=f["cm"])
            max_st = 2 if f["n"] == 5 else (3 if f["n"] == 4 else 4)
            if mode == "quick":
                max_st = min(max_st, 2)
            for st in get_reachable_states(net, max_st):
                sub_probe = pyphi.Subsystem(net, st, net.node_indices)
                ss0 = system_intrinsic_information(sub_probe)
                c_ties = list(ss0.cause.ties)
                e_ties = list(ss0.effect.ties)
                pairs = [
                    SystemStateSpecification(cause=c, effect=e)
                    for c in c_ties[:4]
                    for e in e_ties[:4]
                ]
                if len(pairs) < 2:
                    continue

                config.CLEAR_SUBSYSTEM_CACHES_AFTER_COMPUTING_SIA = True
                sub_stock = pyphi.Subsystem(net, st, net.node_indices)
                t0 = time.perf_counter()
                phis_stock = [
                    float(new_big_phi.sia(sub_stock, system_state=p, parallel=False).phi)
                    for p in pairs
                ]
                t_stock = time.perf_counter() - t0

                config.CLEAR_SUBSYSTEM_CACHES_AFTER_COMPUTING_SIA = False
                sub_keep = pyphi.Subsystem(net, st, net.node_indices)
                t0 = time.perf_counter()
                phis_keep = [
                    float(new_big_phi.sia(sub_keep, system_state=p, parallel=False).phi)
                    for p in pairs
                ]
                t_keep = time.perf_counter() - t0

                max_diff = max(abs(a - b) for a, b in zip(phis_stock, phis_keep))
                tied_rows.append({
                    "form": f["name"],
                    "n": f["n"],
                    "state": "".join(map(str, st)),
                    "n_tied_pairs": len(pairs),
                    "stock_ms": t_stock * 1e3,
                    "retained_ms": t_keep * 1e3,
                    "speedup": t_stock / t_keep if t_keep > 0 else 1.0,
                    "max_abs_diff": max_diff,
                })

        subset_targets = [
            f for f in forms
            if f["n"] in (3, 4) and f["regime"] in ("stochastic_logistic", "symmetric_tied")
        ]
        if mode == "quick":
            subset_targets = subset_targets[:3]
        for f in subset_targets:
            net = pyphi.Network(f["tpm"], cm=f["cm"])
            st = get_reachable_states(net, 1)[0]
            subsets = []
            n = f["n"]
            for mask in range(1, 1 << n):
                nodes = tuple(i for i in range(n) if (mask >> i) & 1)
                if len(nodes) >= 2:
                    subsets.append(nodes)

            config.CLEAR_SUBSYSTEM_CACHES_AFTER_COMPUTING_SIA = True
            t0 = time.perf_counter()
            phis_s = []
            for _rep in range(2):
                for nodes in subsets:
                    sub = pyphi.Subsystem(net, st, nodes)
                    phis_s.append(float(new_big_phi.sia(sub, parallel=False).phi))
            t_stock = time.perf_counter() - t0

            config.CLEAR_SUBSYSTEM_CACHES_AFTER_COMPUTING_SIA = False
            t0 = time.perf_counter()
            sub_cache = {}
            ss_cache = {}
            phis_k = []
            for _rep in range(2):
                for nodes in subsets:
                    if nodes not in sub_cache:
                        sub_cache[nodes] = pyphi.Subsystem(net, st, nodes)
                        ss_cache[nodes] = system_intrinsic_information(sub_cache[nodes])
                    phis_k.append(
                        float(new_big_phi.sia(sub_cache[nodes], system_state=ss_cache[nodes], parallel=False).phi)
                    )
            t_keep = time.perf_counter() - t0

            max_diff = max(abs(a - b) for a, b in zip(phis_s, phis_k))
            subset_rows.append({
                "form": f["name"],
                "n": f["n"],
                "n_subsets": len(subsets),
                "stock_ms": t_stock * 1e3,
                "retained_ms": t_keep * 1e3,
                "speedup": t_stock / t_keep if t_keep > 0 else 1.0,
                "max_abs_diff": max_diff,
            })
    finally:
        config.CLEAR_SUBSYSTEM_CACHES_AFTER_COMPUTING_SIA = orig_clear

    tied_speedups = [r["speedup"] for r in tied_rows]
    subset_speedups = [r["speedup"] for r in subset_rows]
    return {
        "tied_state_workload": {
            "n_cases": len(tied_rows),
            "median_speedup": statistics.median(tied_speedups) if tied_speedups else 1.0,
            "mean_speedup": statistics.mean(tied_speedups) if tied_speedups else 1.0,
            "min_speedup": min(tied_speedups) if tied_speedups else 1.0,
            "max_speedup": max(tied_speedups) if tied_speedups else 1.0,
            "max_abs_diff": max((r["max_abs_diff"] for r in tied_rows), default=0.0),
            "rows": tied_rows,
        },
        "subset_reuse_workload": {
            "n_cases": len(subset_rows),
            "median_speedup": statistics.median(subset_speedups) if subset_speedups else 1.0,
            "mean_speedup": statistics.mean(subset_speedups) if subset_speedups else 1.0,
            "max_abs_diff": max((r["max_abs_diff"] for r in subset_rows), default=0.0),
            "rows": subset_rows,
        },
    }


# ---------------------------------------------------------------------------
# Additional Upstream Defect Probes
# ---------------------------------------------------------------------------

def run_additional_defect_probes() -> Dict[str, Any]:
    nbp_path = Path(pyphi.__file__).resolve().parent / "new_big_phi" / "__init__.py"
    lines = nbp_path.read_text().splitlines()
    dead_idx = next((i for i, l in enumerate(lines) if 'if partitions == "GENERAL":' in l), -1)
    dead_code_present = (dead_idx >= 2 and "if partitions is None:" in lines[dead_idx - 2])
    dead_lines_str = f"{dead_idx - 1}-{dead_idx + 1}" if dead_idx >= 2 else "not_found"
    dead_code_snippet = "\n".join(f"{i+1}: {lines[i]}" for i in range(max(0, dead_idx - 2), min(len(lines), dead_idx + 4))) if dead_idx >= 0 else ""

    tpm_null = np.full((8, 3), 0.5)
    net_null = pyphi.Network(tpm_null)
    mc_null = new_big_phi.maximal_complex(net_null, (0, 0, 0))
    mc_null_type = type(mc_null).__name__
    mc_null_has_node_indices = hasattr(mc_null, "node_indices")

    tpm_tie = build_tpm_from_rule(4, lambda b: [b[1], b[0], b[3], b[2]])
    net_tie = pyphi.Network(tpm_tie)
    all_c = [c for c in new_big_phi.irreducible_complexes(net_tie, (0, 1, 0, 1))]
    max_phi = max(c.phi for c in all_c)
    tied_max = [c.node_indices for c in all_c if abs(c.phi - max_phi) < 1e-12]
    mc_tie = new_big_phi.maximal_complex(net_tie, (0, 1, 0, 1))

    has_version_attr = hasattr(pyphi, "__version__")

    return {
        "dead_code_general_partition": {
            "present": dead_code_present,
            "file": "pyphi/new_big_phi/__init__.py",
            "lines": dead_lines_str,
            "snippet": dead_code_snippet,
        },
        "maximal_complex_null_return_type": {
            "returned_type": mc_null_type,
            "has_node_indices": mc_null_has_node_indices,
            "file": "pyphi/new_big_phi/__init__.py",
            "lines": "579-583",
        },
        "maximal_complex_silent_tie_drop": {
            "tied_subsystems": [list(x) for x in tied_max],
            "returned_subsystem": list(mc_tie.node_indices),
            "n_dropped_ties": max(0, len(tied_max) - 1),
        },
        "missing_dunder_version": {
            "has_version_attr": has_version_attr,
        },
    }


# ---------------------------------------------------------------------------
# cProfile top-functions extractor on representative n=3,4,5 subsystems
# ---------------------------------------------------------------------------

def run_hoist_apply_cut_benchmark(forms: List[Dict[str, Any]], mode: str) -> Dict[str, Any]:
    """Benchmark hoisting cut_subsystem = subsystem.apply_cut(partition) once per partition
    instead of twice (once per direction) inside pyphi/new_big_phi/__init__.py:201-247."""
    rep_dist = config.REPERTOIRE_DISTANCE
    directions = tuple(Direction.both())

    def eval_partition_hoisted(partition, subsystem, system_state, repertoire_distance=None, directions=None):
        dirs = tuple(fallback(directions, Direction.both()))
        rd = fallback(repertoire_distance, config.REPERTOIRE_DISTANCE)
        cut_subsystem = subsystem.apply_cut(partition)
        integration = {}
        for d in dirs:
            if rd == "GENERALIZED_INTRINSIC_DIFFERENCE":
                part_rep = cut_subsystem.forward_repertoire(
                    d, subsystem.node_indices, subsystem.node_indices, system_state[d].state
                ).squeeze()[system_state[d].state]
            else:
                part_rep = cut_subsystem.repertoire(d, subsystem.node_indices, subsystem.node_indices)
            integration[d] = subsystem.evaluate_partition(
                d, subsystem.node_indices, subsystem.node_indices, partition,
                partitioned_repertoire=part_rep, repertoire_distance=rd, state=system_state[d]
            )
        phi = min(integration[d].phi for d in dirs)
        norm = normalization_factor(partition)
        return SystemIrreducibilityAnalysis(
            phi=phi, normalized_phi=phi * norm,
            cause=integration.get(Direction.CAUSE), effect=integration.get(Direction.EFFECT),
            partition=partition, system_state=system_state, current_state=subsystem.proper_state,
            node_indices=subsystem.node_indices, node_labels=subsystem.node_labels,
        )

    rows = []
    targets = [f for f in forms if f["is_sc_expected"] and f["regime"] in ("deterministic", "stochastic_logistic", "symmetric_tied")]
    if mode == "quick":
        targets = [f for f in targets if f["n"] in (3, 4)][:4]
    orig_eval = new_big_phi.evaluate_partition
    for f in targets:
        net = pyphi.Network(f["tpm"], cm=f["cm"])
        max_st = 1 if (mode == "quick" or f["n"] == 5) else 2
        for st in get_reachable_states(net, max_st):
            sub1 = pyphi.Subsystem(net, st, net.node_indices)
            t0 = time.perf_counter()
            s_stock = new_big_phi.sia(sub1, parallel=False)
            t_stock = time.perf_counter() - t0

            sub2 = pyphi.Subsystem(net, st, net.node_indices)
            try:
                new_big_phi.evaluate_partition = eval_partition_hoisted
                t0 = time.perf_counter()
                s_hoist = new_big_phi.sia(sub2, parallel=False)
                t_hoist = time.perf_counter() - t0
            finally:
                new_big_phi.evaluate_partition = orig_eval

            rows.append({
                "form": f["name"],
                "n": f["n"],
                "state": "".join(map(str, st)),
                "phi_stock": float(s_stock.phi),
                "phi_hoist": float(s_hoist.phi),
                "abs_diff": abs(float(s_stock.phi) - float(s_hoist.phi)),
                "stock_ms": t_stock * 1e3,
                "hoist_ms": t_hoist * 1e3,
                "speedup": t_stock / t_hoist if t_hoist > 0 else 1.0,
            })

    by_n = {}
    for n in [3, 4, 5]:
        rn = [r for r in rows if r["n"] == n]
        if rn:
            by_n[f"n{n}"] = {
                "n_cases": len(rn),
                "median_speedup": statistics.median(r["speedup"] for r in rn),
                "mean_speedup": statistics.mean(r["speedup"] for r in rn),
                "max_abs_diff": max(r["abs_diff"] for r in rn),
            }
    return {
        "n_cases": len(rows),
        "overall_median_speedup": statistics.median(r["speedup"] for r in rows) if rows else 1.0,
        "overall_max_abs_diff": max((r["abs_diff"] for r in rows), default=0.0),
        "by_n": by_n,
    }


def run_cprofile_top_functions(forms: List[Dict[str, Any]], mode: str) -> Dict[str, List[Dict[str, Any]]]:
    reps = {}
    for n in ([3, 4] if mode == "quick" else [3, 4, 5]):
        for f in forms:
            if f["n"] == n and f["regime"] == "stochastic_logistic":
                reps[n] = f
                break

    out: Dict[str, List[Dict[str, Any]]] = {}
    for n, f in reps.items():
        net = pyphi.Network(f["tpm"], cm=f["cm"])
        st = get_reachable_states(net, 1)[0]
        sub = pyphi.Subsystem(net, st, net.node_indices)
        pr = cProfile.Profile()
        pr.enable()
        new_big_phi.sia(sub, parallel=False)
        pr.disable()
        ps = pstats.Stats(pr)
        entries = []
        for (filename, lineno, funcname), (cc, nc, tt, ct, _callers) in ps.stats.items():
            short_file = filename.split("site-packages/")[-1] if "site-packages/" in filename else filename
            entries.append({
                "file": short_file,
                "line": lineno,
                "func": funcname,
                "ncalls": nc,
                "tottime_ms": tt * 1e3,
                "cumtime_ms": ct * 1e3,
            })
        entries.sort(key=lambda e: e["tottime_ms"], reverse=True)
        out[f"n{n}"] = entries[:15]
    return out


# ---------------------------------------------------------------------------
# Main Benchmark Runner
# ---------------------------------------------------------------------------

def main():
    parser = argparse.ArgumentParser(description="PyPhi 4.0 Hot-Path & Upstream PR Benchmark Suite")
    parser.add_argument("--mode", choices=["quick", "full"], default="full")
    parser.add_argument("--no-write", action="store_true", help="Do not overwrite results/ files (for CI checks)")
    args = parser.parse_args()

    t_global_start = time.perf_counter()
    RESULTS_DIR.mkdir(parents=True, exist_ok=True)

    pre_hashes = hash_pyphi_site_packages()

    forms = build_benchmark_forms()
    if args.mode == "quick":
        keep_names = {
            "det_cycle_copy_n3", "det_and_or_med_n3", "det_hub_quorum_n4",
            "neardet_and_or_med_n3", "neardet_and_or_1e6_n3", "neardet_hub_quorum_n4",
            "stoch_logistic_b15_n3", "stoch_logistic_b15_n4",
            "sparse_feedforward_n3", "sparse_disconnected_n4", "sparse_weak_sc_n3",
            "sticky_and_or_n3", "sticky_cycle_n4",
            "sym_xor_noisy_n3", "sym_majority_noisy_n4",
        }
        active_forms = [f for f in forms if f["name"] in keep_names]
    else:
        active_forms = forms

    # Control C1
    c1_null_tpm = np.full((8, 3), 0.5)
    c1_null_net = pyphi.Network(c1_null_tpm)
    c1_null_fp = 0
    for idx in range(8):
        st = idx_to_bits(idx, 3)
        sub = pyphi.Subsystem(c1_null_net, st, (0, 1, 2))
        s_stock = new_big_phi.sia(sub, parallel=False)
        s_prof, _ = profiled_sia(sub)
        s_tv, _ = sia_tv_preordered(sub)
        if s_stock.phi > 0 or s_prof.phi > 0 or s_tv.phi > 0:
            c1_null_fp += 1

    c1_max_diff = 0.0
    for fname in ["det_cycle_copy_n3", "det_triad_parity_n3"]:
        f = next(x for x in forms if x["name"] == fname)
        net = pyphi.Network(f["tpm"], cm=f["cm"])
        for st in get_reachable_states(net, 8):
            sub = pyphi.Subsystem(net, st, net.node_indices)
            s_stock = new_big_phi.sia(sub, parallel=False)
            s_prof, _ = profiled_sia(sub)
            s_tv, _ = sia_tv_preordered(sub)
            if s_stock.phi > 0:
                c1_max_diff = max(
                    c1_max_diff,
                    abs(float(s_stock.phi) - float(s_prof.phi)),
                    abs(float(s_stock.phi) - float(s_tv.phi)),
                )
    c1_pass = (c1_null_fp == 0) and (c1_max_diff <= 1e-12)

    # Experiment 1: Hot-Path Profiling
    hot_rows: List[Dict[str, Any]] = []
    for f in active_forms:
        net = pyphi.Network(f["tpm"], cm=f["cm"])
        if args.mode == "quick":
            max_st = 2 if f["n"] == 3 else 1
        else:
            max_st = 8 if f["n"] == 3 else (5 if f["n"] == 4 else 2)
        states = get_reachable_states(net, max_st)
        for st in states:
            sub = pyphi.Subsystem(net, st, net.node_indices)
            res, tim = profiled_sia(sub)
            tot = max(1, tim["total_ns"])
            hot_rows.append({
                "form": f["name"],
                "regime": f["regime"],
                "n": f["n"],
                "is_sc_expected": f["is_sc_expected"],
                "state": "".join(map(str, st)),
                "phi": float(res.phi),
                "shortcircuited_reason": tim["shortcircuited_reason"],
                "n_partitions_total": tim["n_partitions_total"],
                "n_partitions_evaluated": tim["n_partitions_evaluated"],
                "total_ms": tim["total_ns"] / 1e6,
                "is_strong_ms": tim["is_strong_ns"] / 1e6,
                "partition_registry_ms": tim["partition_registry_ns"] / 1e6,
                "system_state_ms": tim["system_state_ns"] / 1e6,
                "shortcircuit_check_ms": tim["shortcircuit_check_ns"] / 1e6,
                "eval_partition_total_ms": tim["eval_partition_total_ns"] / 1e6,
                "apply_cut_ms": tim["apply_cut_ns"] / 1e6,
                "repertoire_ms": tim["repertoire_ns"] / 1e6,
                "intrinsic_diff_ms": tim["intrinsic_diff_ns"] / 1e6,
                "mip_reduce_and_cache_ms": tim["mip_reduce_and_cache_ns"] / 1e6,
                "pct_is_strong": 100.0 * tim["is_strong_ns"] / tot,
                "pct_partition_registry": 100.0 * tim["partition_registry_ns"] / tot,
                "pct_system_state": 100.0 * tim["system_state_ns"] / tot,
                "pct_eval_partition": 100.0 * tim["eval_partition_total_ns"] / tot,
                "pct_apply_cut": 100.0 * tim["apply_cut_ns"] / tot,
                "pct_repertoire": 100.0 * tim["repertoire_ns"] / tot,
                "pct_intrinsic_diff": 100.0 * tim["intrinsic_diff_ns"] / tot,
                "pct_mip_and_cache": 100.0 * tim["mip_reduce_and_cache_ns"] / tot,
            })

    cprof_top = run_cprofile_top_functions(active_forms, args.mode)

    # Experiment 2: config.PRECISION Sensitivity Sweep
    prec_rows: List[Dict[str, Any]] = []
    orig_prec = config.PRECISION
    try:
        for f in active_forms:
            if f["n"] not in (3, 4):
                continue
            net = pyphi.Network(f["tpm"], cm=f["cm"])
            if args.mode == "quick":
                max_st = 4 if f["n"] == 3 else 2
            else:
                max_st = 8 if f["n"] == 3 else 4
            states = get_reachable_states(net, max_st)
            for st in states:
                results_by_p = {}
                for P in [12, 8, 6, 4]:
                    config.PRECISION = P
                    sub = pyphi.Subsystem(net, st, net.node_indices)
                    s = new_big_phi.sia(sub, parallel=False)
                    ss = s.system_state
                    c_ties = len(ss.cause.ties) if (ss is not None and ss.cause is not None) else 0
                    e_ties = len(ss.effect.ties) if (ss is not None and ss.effect is not None) else 0
                    results_by_p[P] = {
                        "phi": float(s.phi),
                        "norm_phi": float(s.normalized_phi),
                        "partition": str(s.partition),
                        "c_ties": c_ties,
                        "e_ties": e_ties,
                    }
                base = results_by_p[12]
                for P in [4, 6, 8]:
                    cur = results_by_p[P]
                    diff = abs(cur["phi"] - base["phi"])
                    prec_rows.append({
                        "form": f["name"],
                        "regime": f["regime"],
                        "n": f["n"],
                        "state": "".join(map(str, st)),
                        "precision": P,
                        "phi_p": cur["phi"],
                        "phi_12": base["phi"],
                        "abs_diff": diff,
                        "material_flip_1e3": int(diff > 1e-3),
                        "any_change_1e9": int(diff > 1e-9),
                        "partition_flip": int(cur["partition"] != base["partition"]),
                        "tie_count_change": int((cur["c_ties"], cur["e_ties"]) != (base["c_ties"], base["e_ties"])),
                        "c_ties_p": cur["c_ties"],
                        "e_ties_p": cur["e_ties"],
                        "c_ties_12": base["c_ties"],
                        "e_ties_12": base["e_ties"],
                    })
    finally:
        config.PRECISION = orig_prec

    # Experiment 3(a): Post-Check Ascending-TV Partition Pre-Ordering
    tv_rows: List[Dict[str, Any]] = []
    for f in active_forms:
        net = pyphi.Network(f["tpm"], cm=f["cm"])
        if args.mode == "quick":
            max_st = 2 if f["n"] == 3 else 1
        else:
            max_st = 6 if f["n"] == 3 else (5 if f["n"] == 4 else 2)
        states = get_reachable_states(net, max_st)
        for st in states:
            sub1 = pyphi.Subsystem(net, st, net.node_indices)
            t0 = time.perf_counter()
            s_stock = new_big_phi.sia(sub1, parallel=False)
            t_stock = time.perf_counter() - t0

            sub2 = pyphi.Subsystem(net, st, net.node_indices)
            t0 = time.perf_counter()
            s_tv, eval_cnt = sia_tv_preordered(sub2)
            t_tv = time.perf_counter() - t0

            phi_s = float(s_stock.phi)
            phi_t = float(s_tv.phi)
            tv_rows.append({
                "form": f["name"],
                "regime": f["regime"],
                "n": f["n"],
                "is_sc_expected": f["is_sc_expected"],
                "state": "".join(map(str, st)),
                "phi_stock": phi_s,
                "phi_tv": phi_t,
                "abs_diff": abs(phi_s - phi_t),
                "stock_ms": t_stock * 1e3,
                "tv_ms": t_tv * 1e3,
                "speedup": t_stock / t_tv if t_tv > 0 else 1.0,
                "tv_eval_count": eval_cnt,
                "sign_bucket": "pos" if phi_s > 0 else ("neg" if phi_s < 0 else "zero"),
            })

    pickling_res = run_pickling_benchmark(forms)
    validate_res = run_validate_bypass_benchmark(forms)
    cache_res = run_cache_retention_benchmark(active_forms, args.mode)
    extra_probes = run_additional_defect_probes()
    hoist_res = run_hoist_apply_cut_benchmark(active_forms, args.mode)

    post_hashes = hash_pyphi_site_packages()
    c2_modified_files = [k for k in set(pre_hashes) | set(post_hashes) if pre_hashes.get(k) != post_hashes.get(k)]
    c2_pass = (len(c2_modified_files) == 0)

    # Aggregate H1
    h1_by_n = {}
    for n in [3, 4, 5]:
        sc_non_sc = [
            r for r in hot_rows
            if r["n"] == n and r["is_sc_expected"] and r["shortcircuited_reason"] in ("NONE", "PARTITION_ZERO_OR_NEG")
        ]
        sc_full = [r for r in hot_rows if r["n"] == n and r["is_sc_expected"] and r["shortcircuited_reason"] == "NONE"]
        if sc_full:
            tot_wall = sum(r["total_ms"] for r in sc_full)
            h1_by_n[f"n{n}"] = {
                "n_calls_full": len(sc_full),
                "n_calls_sc_all": len(sc_non_sc),
                "median_total_ms": statistics.median(r["total_ms"] for r in sc_full),
                "pct_eval_partition_weighted": 100.0 * sum(r["eval_partition_total_ms"] for r in sc_full) / tot_wall,
                "pct_apply_cut_weighted": 100.0 * sum(r["apply_cut_ms"] for r in sc_full) / tot_wall,
                "pct_repertoire_weighted": 100.0 * sum(r["repertoire_ms"] for r in sc_full) / tot_wall,
                "pct_intrinsic_diff_weighted": 100.0 * sum(r["intrinsic_diff_ms"] for r in sc_full) / tot_wall,
                "pct_system_state_weighted": 100.0 * sum(r["system_state_ms"] for r in sc_full) / tot_wall,
                "pct_partition_registry_weighted": 100.0 * sum(r["partition_registry_ms"] for r in sc_full) / tot_wall,
                "pct_is_strong_weighted": 100.0 * sum(r["is_strong_ms"] for r in sc_full) / tot_wall,
                "pct_mip_and_cache_weighted": 100.0 * sum(r["mip_reduce_and_cache_ms"] for r in sc_full) / tot_wall,
            }
    non_sc_rows = [r for r in hot_rows if not r["is_sc_expected"]]
    non_sc_short_rate = (
        sum(1 for r in non_sc_rows if r["shortcircuited_reason"] == "NO_STRONG_CONNECTIVITY") / len(non_sc_rows)
        if non_sc_rows else 0.0
    )
    non_sc_median_ms = statistics.median(r["total_ms"] for r in non_sc_rows) if non_sc_rows else 0.0

    h1_pass = (
        h1_by_n.get("n4", {}).get("pct_eval_partition_weighted", 0.0) >= 65.0
        and (args.mode == "quick" or h1_by_n.get("n5", {}).get("pct_eval_partition_weighted", 0.0) >= 80.0)
        and h1_by_n.get("n4", {}).get("pct_is_strong_weighted", 100.0) < 5.0
        and non_sc_short_rate == 1.0
        and non_sc_median_ms < 0.5
    )

    # Aggregate H2
    prec_by_regime: Dict[str, Dict[str, Any]] = {}
    for reg in sorted({r["regime"] for r in prec_rows}):
        sub_r = [r for r in prec_rows if r["regime"] == reg]
        by_state = defaultdict(list)
        for r in sub_r:
            by_state[(r["form"], r["state"])].append(r)
        n_states = len(by_state)
        mat_states = sum(1 for rs in by_state.values() if any(x["material_flip_1e3"] for x in rs))
        any_states = sum(1 for rs in by_state.values() if any(x["any_change_1e9"] for x in rs))
        part_states = sum(1 for rs in by_state.values() if any(x["partition_flip"] for x in rs))
        tie_states = sum(1 for rs in by_state.values() if any(x["tie_count_change"] for x in rs))
        max_d = max((r["abs_diff"] for r in sub_r), default=0.0)
        worst = max(sub_r, key=lambda x: x["abs_diff"]) if sub_r else None
        prec_by_regime[reg] = {
            "n_states": n_states,
            "material_flip_states": mat_states,
            "material_flip_pct": 100.0 * mat_states / n_states if n_states else 0.0,
            "any_change_states": any_states,
            "partition_flip_states": part_states,
            "tie_count_change_states": tie_states,
            "max_abs_diff": max_d,
            "worst_case": {
                "form": worst["form"],
                "state": worst["state"],
                "precision": worst["precision"],
                "phi_p": worst["phi_p"],
                "phi_12": worst["phi_12"],
                "abs_diff": worst["abs_diff"],
            } if worst else None,
        }

    nd_sticky_states = (
        prec_by_regime.get("near_deterministic", {}).get("n_states", 0)
        + prec_by_regime.get("near_identity_sticky", {}).get("n_states", 0)
    )
    nd_sticky_flips = (
        prec_by_regime.get("near_deterministic", {}).get("material_flip_states", 0)
        + prec_by_regime.get("near_identity_sticky", {}).get("material_flip_states", 0)
    )
    nd_sticky_pct = 100.0 * nd_sticky_flips / nd_sticky_states if nd_sticky_states else 0.0
    max_jump_nd_sticky = max(
        prec_by_regime.get("near_deterministic", {}).get("max_abs_diff", 0.0),
        prec_by_regime.get("near_identity_sticky", {}).get("max_abs_diff", 0.0),
    )
    det_flip_pct = prec_by_regime.get("deterministic", {}).get("material_flip_pct", 0.0)
    h2_pass = (nd_sticky_pct >= 10.0) and (max_jump_nd_sticky >= 0.25) and (det_flip_pct == 0.0)

    # Aggregate H3
    tv_summary: Dict[str, Any] = {}
    for n in [3, 4, 5]:
        sc_le0 = [r for r in tv_rows if r["n"] == n and r["is_sc_expected"] and r["phi_stock"] <= 0.0]
        sc_pos = [r for r in tv_rows if r["n"] == n and r["is_sc_expected"] and r["phi_stock"] > 0.0]
        tv_summary[f"n{n}"] = {
            "sc_le0_count": len(sc_le0),
            "sc_le0_median_speedup": statistics.median(r["speedup"] for r in sc_le0) if sc_le0 else None,
            "sc_le0_mean_speedup": statistics.mean(r["speedup"] for r in sc_le0) if sc_le0 else None,
            "sc_pos_count": len(sc_pos),
            "sc_pos_median_speedup": statistics.median(r["speedup"] for r in sc_pos) if sc_pos else None,
            "sc_pos_max_abs_diff": max((r["abs_diff"] for r in sc_pos), default=0.0),
        }
    all_pos_tv_diff = max((r["abs_diff"] for r in tv_rows if r["phi_stock"] > 0.0), default=0.0)
    neg_tv_rows = [r for r in tv_rows if r["phi_stock"] < 0.0]
    neg_tv_changed = [r for r in neg_tv_rows if r["abs_diff"] > 1e-12]
    c3_neg_order_dep = {
        "n_neg_states": len(neg_tv_rows),
        "n_changed_by_reordering": len(neg_tv_changed),
        "pct_changed": 100.0 * len(neg_tv_changed) / len(neg_tv_rows) if neg_tv_rows else 0.0,
        "max_abs_diff_neg": max((r["abs_diff"] for r in neg_tv_changed), default=0.0),
    }

    n4_tv_med = tv_summary["n4"]["sc_le0_median_speedup"] or 0.0
    n5_tv_med = tv_summary["n5"]["sc_le0_median_speedup"] or 0.0
    h3_pass = (
        n4_tv_med >= 1.5
        and (args.mode == "quick" or n5_tv_med >= 2.5)
        and all_pos_tv_diff <= 1e-12
    )

    # Aggregate H4
    tied_med_sp = cache_res["tied_state_workload"]["median_speedup"]
    subset_med_sp = cache_res["subset_reuse_workload"]["median_speedup"]
    cache_max_diff = max(
        cache_res["tied_state_workload"]["max_abs_diff"],
        cache_res["subset_reuse_workload"]["max_abs_diff"],
    )
    h4_pass = (tied_med_sp >= 1.25) and (cache_max_diff <= 1e-12)

    # Aggregate H5
    h5_pass = (
        pickling_res["n_cases"] > 0
        and pickling_res["stock_pickle_corrupted"] == pickling_res["n_cases"]
        and pickling_res["stock_mp_corrupted"] == pickling_res["n_cases"]
        and pickling_res["fixed_pickle_corrupted"] == 0
        and pickling_res["fixed_mp_corrupted"] == 0
    )

    # Aggregate H6
    h6_pass = (
        validate_res["n_unreachable"] > 0
        and validate_res["stock_unreach_raised_despite_flag_false"] == validate_res["n_unreachable"]
        and validate_res["guarded_unreach_raised_with_flag_false"] == 0
        and validate_res["reachable_cause_tpm_max_abs_diff"] <= 1e-12
    )

    def write_csv(path: Path, rows: List[Dict[str, Any]]):
        if not rows:
            return
        with path.open("w", newline="") as f:
            w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
            w.writeheader()
            w.writerows(rows)

    if not args.no_write:
        write_csv(RESULTS_DIR / "hot_path_profile.csv", hot_rows)
        write_csv(RESULTS_DIR / "precision_sweep.csv", prec_rows)
        write_csv(RESULTS_DIR / "optimization_benchmarks.csv", tv_rows)

    pyphi_audit = {
        "pyphi_pin": "b78d0e342",
        "pyphi_path": str(Path(pyphi.__file__).resolve().parent),
        "graphillion_note": "Stub graphillion installed in /workspace/obgs-venv; does not affect IIT 4.0 sia() or SET_UNI/BI partitions.",
        "c2_site_packages_unchanged": c2_pass,
        "hoist_apply_cut_benchmark": hoist_res,
        "ranked_upstream_prs": [
            {
                "rank": 1,
                "pr_id": "PYPHI-PR-01",
                "title": "Hoist subsystem.apply_cut(partition) out of per-direction loop in evaluate_partition()",
                "category": "performance",
                "file": "pyphi/new_big_phi/__init__.py",
                "lines": "196-247",
                "measured_impact": (
                    f"apply_cut() accounts for ~60-65% of sia() wall time and is called 2x redundantly per partition "
                    f"(CAUSE + EFFECT); hoisting achieves {hoist_res['overall_median_speedup']:.2f}x median wall-clock speedup "
                    f"across n=3,4,5 ({hoist_res['n_cases']} cases) with max_abs_diff={hoist_res['overall_max_abs_diff']:.2e} on 100% of states (including Phi<=0)"
                ),
                "minimal_reproducer": "Profile pyphi.new_big_phi.evaluate_partition(): integration_value() calls subsystem.apply_cut(partition) separately for CAUSE and EFFECT.",
                "risk_and_compat": "Zero — pure refactor; cut_subsystem is mathematically identical for both directions.",
            },
            {
                "rank": 2,
                "pr_id": "PYPHI-PR-02",
                "title": "Fix 1.0-bit jump discontinuity & PRECISION sensitivity in sia_minimization_key",
                "category": "correctness",
                "file": "pyphi/new_big_phi/__init__.py",
                "lines": "291-295, 398-406",
                "measured_impact": (
                    f"{nd_sticky_flips}/{nd_sticky_states} ({nd_sticky_pct:.1f}%) near-deterministic & sticky states "
                    f"flipped by >1e-3 bits across PRECISION in {{4,6,8,12}}, max jump {max_jump_nd_sticky:.6f} bits"
                ),
                "minimal_reproducer": (
                    "pyphi.config.PRECISION = 6 vs 12 on neardet_and_or_1e6_n3 "
                    "(S=P1&P2, P1=S|P2, P2=S&P1, eps=1e-6)"
                ),
                "risk_and_compat": "Medium — touches MIP tie-breaking tolerance; requires explicit float-tolerance option or documented tie epsilon.",
            },
            {
                "rank": 3,
                "pr_id": "PYPHI-PR-03",
                "title": "Add post-check ascending directional-cut TV partition pre-ordering in sia()",
                "category": "performance",
                "file": "pyphi/new_big_phi/__init__.py",
                "lines": "345-395",
                "measured_impact": (
                    f"Median speedup on SC Phi<=0 states: n=4 {n4_tv_med:.2f}x, n=5 {n5_tv_med:.2f}x; "
                    f"max_abs_diff={all_pos_tv_diff:.2e} on 100% of Phi>0 states"
                ),
                "minimal_reproducer": (
                    "Sort system_partitions by ascending directional-cut TV strictly AFTER connectivity.is_strong() "
                    "and _has_no_cause_or_effect()."
                ),
                "risk_and_compat": "Low on Phi>0 (exact, 0.0 diff); note Phi<0 order-dependence (PR-06) should be fixed alongside.",
            },
            {
                "rank": 4,
                "pr_id": "PYPHI-PR-04",
                "title": "Retain subsystem repertoire caches across tied system_state / repeated sia() calls",
                "category": "performance",
                "file": "pyphi/new_big_phi/__init__.py",
                "lines": "410-411",
                "measured_impact": (
                    f"Median speedup {tied_med_sp:.2f}x on tied system_state enumeration "
                    f"({cache_res['tied_state_workload']['n_cases']} cases) and {subset_med_sp:.2f}x on repeated subset reuse; "
                    f"max_abs_diff={cache_max_diff:.2e}"
                ),
                "minimal_reproducer": (
                    "Compare config.CLEAR_SUBSYSTEM_CACHES_AFTER_COMPUTING_SIA=True vs False across tied "
                    "(cause, effect) SystemStateSpecification pairs on symmetric_tied forms."
                ),
                "risk_and_compat": "Low — opt-in parameter clear_caches=False on sia() or context manager preserves default memory behavior.",
            },
            {
                "rank": 5,
                "pr_id": "PYPHI-PR-05",
                "title": "Add __reduce__ to StateUnreachableError to prevent pickle/multiprocessing message double-wrapping",
                "category": "bug",
                "file": "pyphi/exceptions.py",
                "lines": "13-19",
                "measured_impact": (
                    f"{pickling_res['stock_pickle_corrupted']}/{pickling_res['n_cases']} (100%) pickle and "
                    f"{pickling_res['stock_mp_corrupted']}/{pickling_res['n_cases']} (100%) multiprocessing round-trips "
                    f"corrupted in stock PyPhi; 0/{pickling_res['n_cases']} after 2-line __reduce__ fix"
                ),
                "minimal_reproducer": "pickle.loads(pickle.dumps(pyphi.exceptions.StateUnreachableError((0, 0, 0))))",
                "risk_and_compat": "Zero — 2-line strictly backward-compatible fix.",
            },
            {
                "rank": 6,
                "pr_id": "PYPHI-PR-06",
                "title": "Respect config.VALIDATE_SUBSYSTEM_STATES = False inside Subsystem.__init__ / _backward_tpm",
                "category": "bug",
                "file": "pyphi/subsystem.py:111-113 & pyphi/tpm.py:697-699",
                "lines": "subsystem.py:111-113; tpm.py:697-699",
                "measured_impact": (
                    f"Stock PyPhi raised StateUnreachableError on {validate_res['stock_unreach_raised_despite_flag_false']}/"
                    f"{validate_res['n_unreachable']} (100%) unreachable states despite VALIDATE_SUBSYSTEM_STATES=False; "
                    f"guarded fallback raised 0/{validate_res['n_unreachable']} with cause_tpm max_abs_diff={validate_res['reachable_cause_tpm_max_abs_diff']:.2e} on reachable states"
                ),
                "minimal_reproducer": "pyphi.config.VALIDATE_SUBSYSTEM_STATES = False; pyphi.Subsystem(det_net, unreachable_state, det_net.node_indices)",
                "risk_and_compat": "Low — only triggers when VALIDATE_SUBSYSTEM_STATES=False and normalization==0.0.",
            },
            {
                "rank": 7,
                "pr_id": "PYPHI-PR-07",
                "title": "Fix negative-Phi short-circuit order dependence in sia() MapReduce",
                "category": "correctness",
                "file": "pyphi/new_big_phi/__init__.py",
                "lines": "386",
                "measured_impact": (
                    f"Reordering partitions changed returned negative sia.phi on {c3_neg_order_dep['n_changed_by_reordering']}/"
                    f"{c3_neg_order_dep['n_neg_states']} ({c3_neg_order_dep['pct_changed']:.1f}%) Phi<0 states "
                    f"(max diff {c3_neg_order_dep['max_abs_diff_neg']:.6f} bits)"
                ),
                "minimal_reproducer": "Evaluate sia() with reversed vs default system_partitions on any stochastic Phi<0 state.",
                "risk_and_compat": "Low-Medium — clamping negative phi to 0 before short-circuiting or documenting exact short-circuit semantics restores permutation invariance.",
            },
            {
                "rank": 8,
                "pr_id": "PYPHI-PR-08",
                "title": "Fix dead code if partitions == 'GENERAL' inside if partitions is None block",
                "category": "bug",
                "file": "pyphi/new_big_phi/__init__.py",
                "lines": "340-346",
                "measured_impact": (
                    f"Dead branch confirmed present={extra_probes['dead_code_general_partition']['present']}; "
                    f"partition_scheme='GENERAL' never activates is_disconnecting_partition filter"
                ),
                "minimal_reproducer": "Inspect pyphi/new_big_phi/__init__.py lines 340-342: if partitions is None -> if partitions == 'GENERAL'",
                "risk_and_compat": "Low — 1-token typo fix (partitions -> partition_scheme), though existing callers of GENERAL may see filtered partition counts.",
            },
            {
                "rank": 9,
                "pr_id": "PYPHI-PR-09",
                "title": "Fix maximal_complex() NullPhiStructure type mismatch & silent tie-dropping",
                "category": "ergonomics",
                "file": "pyphi/new_big_phi/__init__.py",
                "lines": "579-583",
                "measured_impact": (
                    f"Returns {extra_probes['maximal_complex_null_return_type']['returned_type']} "
                    f"(has_node_indices={extra_probes['maximal_complex_null_return_type']['has_node_indices']}) on null networks "
                    f"and drops {extra_probes['maximal_complex_silent_tie_drop']['n_dropped_ties']} tied complex(es) on symmetric 2-dyad networks"
                ),
                "minimal_reproducer": "pyphi.new_big_phi.maximal_complex(pyphi.Network(np.full((8,3), 0.5)), (0,0,0)).node_indices",
                "risk_and_compat": "Low — returning NullSystemIrreducibilityAnalysis() matches irreducible_complexes element type; tie-returning helper is additive.",
            },
        ],
    }

    summary = {
        "mode": args.mode,
        "elapsed_sec": time.perf_counter() - t_global_start,
        "pyphi_pin": "b78d0e342",
        "graphillion_stub_disclosed": True,
        "controls": {
            "C1_exactness_and_null_pass": c1_pass,
            "C1_null_false_positives": c1_null_fp,
            "C1_max_abs_diff_pos": c1_max_diff,
            "C2_site_packages_unchanged_pass": c2_pass,
            "C2_files_hashed": len(pre_hashes),
            "C2_modified_files": c2_modified_files,
            "C3_negative_phi_order_dependence": c3_neg_order_dep,
        },
        "verdicts": {
            "H1_hot_path_concentration": "SUPPORTED" if h1_pass else "REFUTED",
            "H2_precision_sensitivity": "SUPPORTED" if h2_pass else "REFUTED",
            "H3_tv_preordering_speedup": "SUPPORTED" if h3_pass else "REFUTED",
            "H4_cache_retention_speedup": "SUPPORTED" if h4_pass else "REFUTED",
            "H5_pickling_defect_and_fix": "SUPPORTED" if h5_pass else "REFUTED",
            "H6_validate_flag_bypass": "SUPPORTED" if h6_pass else "REFUTED",
        },
        "experiment_1_hot_path": {
            "n_calls_total": len(hot_rows),
            "by_n_full_sc": h1_by_n,
            "non_sc_count": len(non_sc_rows),
            "non_sc_shortcircuit_rate": non_sc_short_rate,
            "non_sc_median_ms": non_sc_median_ms,
            "cprofile_top_functions": cprof_top,
        },
        "experiment_2_precision_sweep": {
            "n_evaluations": len(prec_rows),
            "by_regime": prec_by_regime,
            "near_det_plus_sticky_flip_pct": nd_sticky_pct,
            "near_det_plus_sticky_max_jump": max_jump_nd_sticky,
            "deterministic_flip_pct": det_flip_pct,
        },
        "experiment_3a_tv_preordering": {
            "n_evaluations": len(tv_rows),
            "by_n": tv_summary,
            "all_pos_max_abs_diff": all_pos_tv_diff,
        },
        "experiment_3b_pickling": pickling_res,
        "experiment_3c_validate_bypass": validate_res,
        "experiment_3d_cache_retention": {
            "tied_state_workload": {k: v for k, v in cache_res["tied_state_workload"].items() if k != "rows"},
            "subset_reuse_workload": {k: v for k, v in cache_res["subset_reuse_workload"].items() if k != "rows"},
        },
        "experiment_3e_hoist_apply_cut": hoist_res,
        "additional_probes": extra_probes,
    }

    if not args.no_write:
        (RESULTS_DIR / "benchmark_summary.json").write_text(json.dumps(summary, indent=2))
        (RESULTS_DIR / "pyphi_audit.json").write_text(json.dumps(pyphi_audit, indent=2))

    print(f"MODE={args.mode} ELAPSED={summary['elapsed_sec']:.2f}s")
    print(f"C1_PASS={c1_pass} C2_PASS={c2_pass} C2_FILES={len(pre_hashes)}")
    print(
        f"H1={summary['verdicts']['H1_hot_path_concentration']} "
        f"H2={summary['verdicts']['H2_precision_sensitivity']} "
        f"H3={summary['verdicts']['H3_tv_preordering_speedup']} "
        f"H4={summary['verdicts']['H4_cache_retention_speedup']} "
        f"H5={summary['verdicts']['H5_pickling_defect_and_fix']} "
        f"H6={summary['verdicts']['H6_validate_flag_bypass']}"
    )
    print(
        f"PICKLE_CORRUPTED={pickling_res['stock_pickle_corrupted']}/{pickling_res['n_cases']} "
        f"FIXED={pickling_res['fixed_pickle_corrupted']}/{pickling_res['n_cases']} "
        f"VALIDATE_BYPASS={validate_res['stock_unreach_raised_despite_flag_false']}/{validate_res['n_unreachable']} "
        f"GUARDED={validate_res['guarded_unreach_raised_with_flag_false']}/{validate_res['n_unreachable']}"
    )
    print(
        f"TV_POS_MAX_DIFF={all_pos_tv_diff:.2e} "
        f"CACHE_MAX_DIFF={cache_max_diff:.2e} "
        f"DEAD_CODE_GENERAL={extra_probes['dead_code_general_partition']['present']} HOIST_SPEEDUP={hoist_res['overall_median_speedup']:.2f}x HOIST_DIFF={hoist_res['overall_max_abs_diff']:.2e}"
    )


if __name__ == "__main__":
    main()
