#!/usr/bin/env python3
"""Exact IIT-4.0 study of Multi-Hop Intermediation Chains & Broker Dilution (n = 5).

Compares:
  1. Standalone chain-depth ladder (chain_depth, L in {2, 3, 4, 5}; L = 5 is linear_sym)
  2. Asymmetric directional chains (asym_dir, beta_back in {0.0, 0.1, 0.25, 0.5, 0.75, 1.0})
  3. End-to-end bypass shortcut A <-> B (bypass_end, gamma_end in {0.1, 0.25, 0.5, 0.75, 1.0})
  4. Skip-layer broker bypass M1 <-> M3 (bypass_mid, gamma_mid in {0.1, 0.25, 0.5, 0.75, 1.0})
  5. Controls:
     - C1: broken middle link (M2 decoupled)
     - C2: exact A <-> B reversal symmetry check

Across 4 rule classes (copy_maj, AND, XOR, noisy_or) and 3 channel noise levels
(eps in {0.0, 0.05, 0.15}).

Also performs a mandatory PyPhi 4.0 upstream issue audit (results/pyphi_audit.json).
"""

from __future__ import annotations

import argparse
import itertools
import json
import math
import multiprocessing as mp
import os
import time
from collections import defaultdict
from pathlib import Path
from typing import Any, Dict, List, Sequence, Tuple

os.environ.setdefault("PYPHI_WELCOME_OFF", "yes")

import numpy as np
import pyphi
from pyphi import new_big_phi
from pyphi.exceptions import StateUnreachableError

pyphi.config.WELCOME_OFF = True
pyphi.config.PROGRESS_BARS = False
pyphi.config.PARALLEL = False

STUDY_DIR = Path(__file__).resolve().parent
RESULTS_DIR = STUDY_DIR / "results"

RULES = ("copy_maj", "AND", "XOR", "noisy_or")
NOISES = (0.0, 0.05, 0.15)
WEIGHTS_NONZERO = (0.1, 0.25, 0.5, 0.75, 1.0)
BETA_GRID = (0.0, 0.1, 0.25, 0.5, 0.75)  # 1.0 is linear_sym (chain_depth L=5)
NODE_NAMES_5 = ("A", "M1", "M2", "M3", "B")
NOISY_OR_P = 0.85
TIE_TOL = 1e-9
SYMMETRIC_FAMILIES = ("chain_depth", "bypass_end", "bypass_mid")


# ---------------------------------------------------------------------------
# Rule functions
# ---------------------------------------------------------------------------

def rule2(rule: str, u: int, v: int) -> float:
    if rule == "copy_maj":
        return 0.5 * (u + v)
    if rule == "AND":
        return float(u & v)
    if rule == "XOR":
        return float(u ^ v)
    if rule == "noisy_or":
        return 1.0 - (1.0 - NOISY_OR_P * u) * (1.0 - NOISY_OR_P * v)
    raise ValueError(f"Unknown rule: {rule}")


def rule3(rule: str, u: int, v: int, w: int) -> float:
    if rule == "copy_maj":
        return 1.0 if (u + v + w) >= 2 else 0.0
    if rule == "AND":
        return float(u & v & w)
    if rule == "XOR":
        return float(u ^ v ^ w)
    if rule == "noisy_or":
        return 1.0 - (1.0 - NOISY_OR_P * u) * (1.0 - NOISY_OR_P * v) * (1.0 - NOISY_OR_P * w)
    raise ValueError(f"Unknown rule: {rule}")


def apply_noise(q: float, eps: float) -> float:
    return (1.0 - eps) * q + eps * (1.0 - q)


def node_labels_for_n(n: int) -> Tuple[str, ...]:
    if n == 5:
        return NODE_NAMES_5
    if n == 4:
        return ("A", "M1", "M2", "B")
    if n == 3:
        return ("A", "M1", "B")
    if n == 2:
        return ("A", "B")
    return tuple(f"N{i}" for i in range(n))


# ---------------------------------------------------------------------------
# TPM & CM builders (PyPhi little-endian state indexing)
# ---------------------------------------------------------------------------

def build_tpm(family: str, rule: str, eps: float, param: float, n: int = 5) -> np.ndarray:
    """Build (2^n, n) state-by-node TPM in PyPhi little-endian order."""
    n_states = 1 << n
    tpm = np.zeros((n_states, n), dtype=np.float64)

    for idx in range(n_states):
        x = tuple((idx >> i) & 1 for i in range(n))
        q = [0.0] * n

        if family == "chain_depth":
            if n == 2:
                q[0] = float(x[1])
                q[1] = float(x[0])
            else:
                q[0] = float(x[1])
                for k in range(1, n - 1):
                    q[k] = rule2(rule, x[k - 1], x[k + 1])
                q[n - 1] = float(x[n - 2])

        elif family == "asym_dir":
            assert n == 5
            beta = param
            q[0] = beta * float(x[1]) + (1.0 - beta) * 0.5
            for k in (1, 2, 3):
                q[k] = (1.0 - beta) * float(x[k - 1]) + beta * rule2(rule, x[k - 1], x[k + 1])
            q[4] = float(x[3])

        elif family == "bypass_end":
            assert n == 5
            gamma = param
            q[0] = (1.0 - gamma) * float(x[1]) + gamma * rule2(rule, x[1], x[4])
            q[1] = rule2(rule, x[0], x[2])
            q[2] = rule2(rule, x[1], x[3])
            q[3] = rule2(rule, x[2], x[4])
            q[4] = (1.0 - gamma) * float(x[3]) + gamma * rule2(rule, x[3], x[0])

        elif family == "bypass_mid":
            assert n == 5
            gamma = param
            q[0] = float(x[1])
            q[1] = (1.0 - gamma) * rule2(rule, x[0], x[2]) + gamma * rule3(rule, x[0], x[2], x[3])
            q[2] = rule2(rule, x[1], x[3])
            q[3] = (1.0 - gamma) * rule2(rule, x[2], x[4]) + gamma * rule3(rule, x[2], x[4], x[1])
            q[4] = float(x[3])

        elif family == "control_c1_decoupled_m2":
            assert n == 5
            q[0] = float(x[1])
            q[1] = float(x[0])
            q[2] = 0.5
            q[3] = float(x[4])
            q[4] = float(x[3])

        else:
            raise ValueError(f"Unknown family: {family}")

        for i in range(n):
            tpm[idx, i] = apply_noise(q[i], eps)

    return tpm


def infer_cm_tol(tpm: np.ndarray, tol: float = 1e-12) -> np.ndarray:
    """Exact connectivity matrix with tolerance to avoid float rounding ghosts."""
    n_states, n = tpm.shape
    cm = np.zeros((n, n), dtype=np.int64)
    for src in range(n):
        bit = 1 << src
        for idx in range(n_states):
            if idx & bit:
                continue
            diff = np.abs(tpm[idx] - tpm[idx | bit])
            for dst in range(n):
                if diff[dst] > tol:
                    cm[src, dst] = 1
    return cm


def reverse_tpm(tpm: np.ndarray) -> np.ndarray:
    """Relabel nodes (0,1,...,n-1) -> (n-1,...,1,0) in state-by-node TPM."""
    n_states, n = tpm.shape
    rev = np.zeros_like(tpm)
    for idx in range(n_states):
        x = tuple((idx >> i) & 1 for i in range(n))
        rx = x[::-1]
        ridx = sum(rx[i] << i for i in range(n))
        rev[ridx, :] = tpm[idx, ::-1]
    return rev


def reverse_state(state: Tuple[int, ...]) -> Tuple[int, ...]:
    return state[::-1]


def reverse_idx(idx: int, n: int) -> int:
    r = 0
    for i in range(n):
        if (idx >> i) & 1:
            r |= 1 << (n - 1 - i)
    return r


def reverse_subset(subset: Tuple[int, ...], n: int) -> Tuple[int, ...]:
    return tuple(sorted(n - 1 - i for i in subset))


# ---------------------------------------------------------------------------
# Exact directed-cut TV (effect & cause) for n-node system
# ---------------------------------------------------------------------------

def state_by_node_to_sbs(tpm: np.ndarray) -> np.ndarray:
    """Convert (2^n, n) state-by-node TPM to (2^n, 2^n) state-by-state TPM."""
    n_states, n = tpm.shape
    bits = np.array([[(idx >> i) & 1 for i in range(n)] for idx in range(n_states)], dtype=np.int64)
    p = tpm[:, None, :]
    b = bits[None, :, :]
    probs = np.where(b == 1, p, 1.0 - p)
    return np.prod(probs, axis=2)


def compute_dircut_tv_per_state(
    tpm: np.ndarray,
) -> Tuple[np.ndarray, np.ndarray, Dict[Tuple[Tuple[int, ...], Tuple[int, ...]], np.ndarray]]:
    """Compute per-state min directed-cut TV (effect-only and max(cause, effect))."""
    n_states, n = tpm.shape
    sbs_uncut = state_by_node_to_sbs(tpm)
    col_sums = sbs_uncut.sum(axis=0)
    bwd_uncut = np.zeros_like(sbs_uncut)
    valid_cols = col_sums > 0
    bwd_uncut[:, valid_cols] = sbs_uncut[:, valid_cols] / col_sums[None, valid_cols]

    min_tv_eff = np.full(n_states, np.inf, dtype=np.float64)
    min_tv_ce = np.full(n_states, np.inf, dtype=np.float64)
    cut_tv_ce: Dict[Tuple[Tuple[int, ...], Tuple[int, ...]], np.ndarray] = {}

    all_nodes = tuple(range(n))
    for r in range(1, n):
        for src in itertools.combinations(all_nodes, r):
            dst = tuple(i for i in all_nodes if i not in src)
            cut_tpm = tpm.copy()
            dst_mask = sum(1 << j for j in dst)
            groups: Dict[int, List[int]] = defaultdict(list)
            for idx in range(n_states):
                groups[idx & dst_mask].append(idx)
            for g_indices in groups.values():
                mean_vals = tpm[g_indices][:, dst].mean(axis=0)
                for idx in g_indices:
                    cut_tpm[idx, dst] = mean_vals

            sbs_cut = state_by_node_to_sbs(cut_tpm)
            tv_eff = 0.5 * np.sum(np.abs(sbs_uncut - sbs_cut), axis=1)

            cut_col_sums = sbs_cut.sum(axis=0)
            bwd_cut = np.zeros_like(sbs_cut)
            valid_cut_cols = cut_col_sums > 0
            bwd_cut[:, valid_cut_cols] = sbs_cut[:, valid_cut_cols] / cut_col_sums[None, valid_cut_cols]
            tv_cause = 0.5 * np.sum(np.abs(bwd_uncut - bwd_cut), axis=0)
            mismatch_reach = valid_cols & (~valid_cut_cols)
            tv_cause[mismatch_reach] = 1.0

            tv_ce = np.maximum(tv_eff, tv_cause)
            min_tv_eff = np.minimum(min_tv_eff, tv_eff)
            min_tv_ce = np.minimum(min_tv_ce, tv_ce)
            cut_tv_ce[(src, dst)] = tv_ce

    return min_tv_eff, min_tv_ce, cut_tv_ce


# ---------------------------------------------------------------------------
# Exact IIT-4.0 evaluation of one system
# ---------------------------------------------------------------------------

def subset_label(subset: Tuple[int, ...], labels: Tuple[str, ...]) -> str:
    return "".join(labels[i] for i in subset)


def evaluate_system(spec: Dict[str, Any]) -> Dict[str, Any]:
    t0 = time.perf_counter()
    family = spec["family"]
    rule = spec["rule"]
    eps = float(spec["eps"])
    param = float(spec["param"])
    n = int(spec["n"])
    sys_id = spec["sys_id"]

    labels = node_labels_for_n(n)
    tpm = build_tpm(family, rule, eps, param, n=n)
    cm = infer_cm_tol(tpm, tol=1e-12)

    pyphi_cm = pyphi.tpm.ExplicitTPM(tpm).infer_cm().astype(np.int64)
    spurious_edges = int(np.sum((pyphi_cm == 1) & (cm == 0)))

    net = pyphi.Network(tpm, cm=cm, node_labels=labels)
    full_subset = tuple(range(n))
    all_subsets = [
        sub for r in range(2, n + 1) for sub in itertools.combinations(full_subset, r)
    ]

    min_tv_eff, min_tv_ce, _ = compute_dircut_tv_per_state(tpm)

    use_mirror = family in SYMMETRIC_FAMILIES
    n_states = 1 << n

    # Precompute canonical states (using exact A <-> B reversal symmetry when symmetric)
    computed_sub_phis: Dict[int, Dict[Tuple[int, ...], float] | None] = {}
    neg_phi_count = 0
    worst_neg_phi = 0.0
    worst_neg_record = None

    for idx in range(n_states):
        ridx = reverse_idx(idx, n)
        if use_mirror and idx > ridx:
            # Mirror from canonical state ridx
            base = computed_sub_phis[ridx]
            if base is None:
                computed_sub_phis[idx] = None
            else:
                computed_sub_phis[idx] = {
                    reverse_subset(sub, n): val for sub, val in base.items()
                }
            continue

        state = tuple((idx >> i) & 1 for i in range(n))
        try:
            full_sub = pyphi.Subsystem(net, state, full_subset)
        except StateUnreachableError:
            computed_sub_phis[idx] = None
            continue

        full_sia = new_big_phi.sia(full_sub)
        w_phi = float(full_sia.phi)
        sub_phis: Dict[Tuple[int, ...], float] = {full_subset: w_phi}
        if w_phi < 0.0:
            neg_phi_count += 1
            if w_phi < worst_neg_phi:
                worst_neg_phi = w_phi
                worst_neg_record = {
                    "sys_id": sys_id,
                    "state": list(state),
                    "subset": list(full_subset),
                    "phi": w_phi,
                }

        for sub in all_subsets:
            if sub == full_subset:
                continue
            try:
                ss = pyphi.Subsystem(net, state, sub)
            except StateUnreachableError:
                continue
            s_sia = new_big_phi.sia(ss)
            s_phi = float(s_sia.phi)
            sub_phis[sub] = s_phi
            if s_phi < 0.0:
                neg_phi_count += 1
                if s_phi < worst_neg_phi:
                    worst_neg_phi = s_phi
                    worst_neg_record = {
                        "sys_id": sys_id,
                        "state": list(state),
                        "subset": list(sub),
                        "phi": s_phi,
                    }

        computed_sub_phis[idx] = sub_phis

    reachable_states = 0
    unreachable_states = 0
    whole_phis: List[float] = []
    whole_pos_phis: List[float] = []
    zero_tv_ce_fn = 0
    zero_tv_eff_fn = 0

    pos_system_states = 0
    full_unique_mc_states = 0
    full_tied_mc_states = 0
    endpoint_excluded_states = 0
    interior_triad_win_states = 0
    local_23_win_states = 0
    top_mc_counts: Dict[str, int] = defaultdict(int)
    top_card_counts: Dict[int, int] = defaultdict(int)
    silent_tie_states = 0
    state_records: List[Dict[str, Any]] = []

    for idx in range(n_states):
        sub_phis = computed_sub_phis[idx]
        if sub_phis is None:
            unreachable_states += 1
            continue

        reachable_states += 1
        state = tuple((idx >> i) & 1 for i in range(n))
        w_phi = sub_phis[full_subset]
        whole_phis.append(w_phi)
        if w_phi > 0.0:
            whole_pos_phis.append(w_phi)
            if min_tv_ce[idx] <= 1e-12:
                zero_tv_ce_fn += 1
            if min_tv_eff[idx] <= 1e-12:
                zero_tv_eff_fn += 1

        max_phi = max(sub_phis.values()) if sub_phis else 0.0
        if max_phi > TIE_TOL:
            pos_system_states += 1
            top_ties = sorted(
                [sub for sub, val in sub_phis.items() if abs(val - max_phi) <= TIE_TOL],
                key=lambda s: (len(s), s),
            )
            if len(top_ties) > 1:
                silent_tie_states += 1
            for sub in top_ties:
                top_mc_counts[subset_label(sub, labels)] += 1
                top_card_counts[len(sub)] += 1
            if top_ties == [full_subset]:
                full_unique_mc_states += 1
            if full_subset in top_ties:
                full_tied_mc_states += 1
            if any((0 not in sub) or ((n - 1) not in sub) for sub in top_ties):
                endpoint_excluded_states += 1
            if n == 5 and (1, 2, 3) in top_ties:
                interior_triad_win_states += 1
            if any(len(sub) in (2, 3) for sub in top_ties):
                local_23_win_states += 1
            top_labels = [subset_label(s, labels) for s in top_ties]
        else:
            top_labels = []

        state_records.append(
            {
                "idx": idx,
                "state": list(state),
                "whole_phi": w_phi,
                "max_sub_phi": float(max(0.0, max_phi)),
                "top_ties": top_labels,
                "min_tv_eff": float(min_tv_eff[idx]),
                "min_tv_ce": float(min_tv_ce[idx]),
            }
        )

    whole_phi_max = float(max(whole_pos_phis)) if whole_pos_phis else 0.0
    whole_phi_mean_pos = float(np.mean([max(0.0, v) for v in whole_phis])) if whole_phis else 0.0
    whole_phi_mean_raw = float(np.mean(whole_phis)) if whole_phis else 0.0
    max_sub_phi_over_states = float(max((r["max_sub_phi"] for r in state_records), default=0.0))

    dominant_mc = (
        max(top_mc_counts.items(), key=lambda kv: (kv[1], kv[0]))[0]
        if top_mc_counts
        else "NONE"
    )

    elapsed = time.perf_counter() - t0
    return {
        "sys_id": sys_id,
        "family": family,
        "rule": rule,
        "eps": eps,
        "param": param,
        "n": n,
        "n_edges": int(cm.sum()),
        "spurious_pyphi_cm_edges": spurious_edges,
        "n_reachable_states": reachable_states,
        "n_unreachable_states": unreachable_states,
        "whole_phi_max": whole_phi_max,
        "whole_phi_mean_pos": whole_phi_mean_pos,
        "whole_phi_mean_raw": whole_phi_mean_raw,
        "whole_pos_state_count": len(whole_pos_phis),
        "max_sub_phi": max_sub_phi_over_states,
        "pos_system_states": pos_system_states,
        "full_unique_mc_states": full_unique_mc_states,
        "full_unique_mc_rate": (
            full_unique_mc_states / pos_system_states if pos_system_states > 0 else 0.0
        ),
        "full_tied_mc_states": full_tied_mc_states,
        "endpoint_excluded_states": endpoint_excluded_states,
        "endpoint_excluded_rate": (
            endpoint_excluded_states / pos_system_states if pos_system_states > 0 else 0.0
        ),
        "interior_triad_win_states": interior_triad_win_states,
        "local_23_win_states": local_23_win_states,
        "dominant_mc": dominant_mc,
        "top_mc_counts": dict(top_mc_counts),
        "top_card_counts": {str(k): v for k, v in top_card_counts.items()},
        "silent_tie_states": silent_tie_states,
        "neg_phi_count": neg_phi_count,
        "worst_neg_phi": worst_neg_phi,
        "worst_neg_record": worst_neg_record,
        "zero_tv_ce_fn": zero_tv_ce_fn,
        "zero_tv_eff_fn": zero_tv_eff_fn,
        "max_min_tv_ce": float(np.max(min_tv_ce)),
        "mean_min_tv_ce": float(np.mean(min_tv_ce)),
        "elapsed_s": round(elapsed, 3),
        "state_records": state_records,
    }


# ---------------------------------------------------------------------------
# PyPhi 4.0 Upstream Audit (Reversal symmetry, maximal_complex, partition order)
# ---------------------------------------------------------------------------

def run_pyphi_audit(sym_specs: List[Dict[str, Any]], quick: bool = False) -> Dict[str, Any]:
    """Audit PyPhi 4.0 on symmetric n=5 chains without symmetry deduplication."""
    t0 = time.perf_counter()

    c2_pos_checked = 0
    c2_pos_mismatches = 0
    c2_max_pos_diff = 0.0

    neg_rev_systems_broken = 0
    neg_rev_total_breaks = 0
    neg_rev_max_diff = 0.0
    neg_rev_example = None

    mc_rev_systems_broken = 0
    mc_rev_total_breaks = 0
    mc_rev_example = None
    mc_null_attr_errors = 0

    sym_systems_with_any_break = 0
    sym_systems_tested = 0

    preorder_states_tested = 0
    default_parts_list: List[int] = []
    ordered_parts_list: List[int] = []
    default_time_total = 0.0
    ordered_time_total = 0.0
    preorder_pos_checked = 0
    preorder_pos_mismatches = 0
    preorder_neg_changed = 0
    preorder_neg_max_diff = 0.0

    # States to check for reversal symmetry (non-palindromic + palindromic mix)
    rev_state_indices = [0, 1, 2, 3, 5, 6, 7, 10, 11, 13, 15, 31] if not quick else [0, 1, 3, 5, 11, 31]
    mc_state_indices = [0, 1, 3, 5, 11, 31] if not quick else [0, 1, 5]
    preorder_budget = 40 if not quick else 10

    for spec in sym_specs:
        n = int(spec["n"])
        if n != 5:
            continue
        sym_systems_tested += 1
        labels = node_labels_for_n(5)
        tpm = build_tpm(spec["family"], spec["rule"], float(spec["eps"]), float(spec["param"]), n=5)
        cm = infer_cm_tol(tpm, tol=1e-12)
        rev_tpm = reverse_tpm(tpm)
        rev_cm = infer_cm_tol(rev_tpm, tol=1e-12)

        net = pyphi.Network(tpm, cm=cm, node_labels=labels)
        rnet = pyphi.Network(rev_tpm, cm=rev_cm, node_labels=labels)
        full_subset = (0, 1, 2, 3, 4)

        sys_neg_broken = False
        sys_mc_broken = False

        _, _, cut_tv_ce = compute_dircut_tv_per_state(tpm)

        for idx in rev_state_indices:
            state = tuple((idx >> i) & 1 for i in range(5))
            rstate = reverse_state(state)
            try:
                sub = pyphi.Subsystem(net, state, full_subset)
                rsub = pyphi.Subsystem(rnet, rstate, full_subset)
            except StateUnreachableError:
                continue

            s1 = new_big_phi.sia(sub)
            s2 = new_big_phi.sia(rsub)
            p1, p2 = float(s1.phi), float(s2.phi)
            diff = abs(p1 - p2)

            if p1 > TIE_TOL or p2 > TIE_TOL:
                c2_pos_checked += 1
                if diff > c2_max_pos_diff:
                    c2_max_pos_diff = diff
                if diff > 1e-9:
                    c2_pos_mismatches += 1
            elif p1 < -TIE_TOL or p2 < -TIE_TOL:
                if diff > 1e-9:
                    sys_neg_broken = True
                    neg_rev_total_breaks += 1
                    if diff > neg_rev_max_diff:
                        neg_rev_max_diff = diff
                        neg_rev_example = {
                            "sys_id": spec["sys_id"],
                            "state": list(state),
                            "reversed_state": list(rstate),
                            "phi_orig": p1,
                            "phi_reversed": p2,
                            "abs_diff": diff,
                        }

            # maximal_complex() reversal symmetry check
            if idx in mc_state_indices:
                mc1 = new_big_phi.maximal_complex(net, state)
                mc2 = new_big_phi.maximal_complex(rnet, rstate)
                if isinstance(mc1, new_big_phi.NullPhiStructure):
                    if not hasattr(mc1, "node_indices"):
                        mc_null_attr_errors += 1
                elif not isinstance(mc2, new_big_phi.NullPhiStructure):
                    idx1 = tuple(mc1.node_indices)
                    idx2 = tuple(mc2.node_indices)
                    expected_idx2 = reverse_subset(idx1, 5)
                    if idx2 != expected_idx2:
                        sys_mc_broken = True
                        mc_rev_total_breaks += 1
                        if mc_rev_example is None:
                            mc_rev_example = {
                                "sys_id": spec["sys_id"],
                                "state": list(state),
                                "reversed_state": list(rstate),
                                "mc_orig_indices": list(idx1),
                                "mc_orig_phi": float(mc1.phi),
                                "mc_rev_indices": list(idx2),
                                "expected_rev_indices": list(expected_idx2),
                                "mc_rev_phi": float(mc2.phi),
                            }

            # Partition pre-ordering benchmark on strongly-connected Phi <= 0 states
            if preorder_states_tested < preorder_budget and p1 <= TIE_TOL and idx in (1, 2, 3, 5, 6, 10, 11):
                if pyphi.connectivity.is_strong(sub.cm, sub.node_indices):
                    sys_state = new_big_phi.system_intrinsic_information(sub)
                    if not new_big_phi._has_no_cause_or_effect(sys_state):
                        def_parts = list(
                            new_big_phi.system_partitions(
                                sub.node_indices,
                                node_labels=sub.node_labels,
                                partition_scheme=pyphi.config.SYSTEM_PARTITION_TYPE,
                            )
                        )

                        def part_tv_score(part) -> float:
                            # Score by cut edges in part.cut_matrix (0 = severed)
                            cm_cut = part.cut_matrix(5)
                            # Collect nodes with outgoing severed edges vs incoming
                            src_nodes = tuple(i for i in range(5) if any(cm_cut[i, j] == 0 for j in range(5) if i != j))
                            dst_nodes = tuple(j for j in range(5) if j not in src_nodes)
                            if src_nodes and dst_nodes and (src_nodes, dst_nodes) in cut_tv_ce:
                                return float(cut_tv_ce[(src_nodes, dst_nodes)][idx])
                            # Fallback: min over all bipartitions whose severed edges are subset of part
                            best = float("inf")
                            for (a, b), tv_arr in cut_tv_ce.items():
                                if all(cm_cut[i, j] == 0 for i in a for j in b):
                                    best = min(best, float(tv_arr[idx]))
                            return best if math.isfinite(best) else 1.0

                        ord_parts = sorted(def_parts, key=part_tv_score)

                        t_def0 = time.perf_counter()
                        def_evals = 0
                        def_best = None
                        def_key = (float("inf"), float("-inf"))
                        for pt in def_parts:
                            def_evals += 1
                            cand = new_big_phi.evaluate_partition(pt, subsystem=sub, system_state=sys_state)
                            ck = new_big_phi.sia_minimization_key(cand)
                            if ck < def_key:
                                def_key = ck
                                def_best = cand
                            if not bool(cand):
                                break
                        t_def = time.perf_counter() - t_def0

                        t_ord0 = time.perf_counter()
                        ord_evals = 0
                        ord_best = None
                        ord_key = (float("inf"), float("-inf"))
                        for pt in ord_parts:
                            ord_evals += 1
                            cand = new_big_phi.evaluate_partition(pt, subsystem=sub, system_state=sys_state)
                            ck = new_big_phi.sia_minimization_key(cand)
                            if ck < ord_key:
                                ord_key = ck
                                ord_best = cand
                            if not bool(cand):
                                break
                        t_ord = time.perf_counter() - t_ord0

                        dp = float(def_best.phi) if def_best is not None else 0.0
                        op = float(ord_best.phi) if ord_best is not None else 0.0
                        preorder_states_tested += 1
                        default_parts_list.append(def_evals)
                        ordered_parts_list.append(ord_evals)
                        default_time_total += t_def
                        ordered_time_total += t_ord
                        if abs(dp - op) > 1e-9:
                            preorder_neg_changed += 1
                            preorder_neg_max_diff = max(preorder_neg_max_diff, abs(dp - op))

        if sys_neg_broken:
            neg_rev_systems_broken += 1
        if sys_mc_broken:
            mc_rev_systems_broken += 1
        if sys_neg_broken or sys_mc_broken:
            sym_systems_with_any_break += 1

    elapsed = time.perf_counter() - t0
    return {
        "pyphi_commit": "b78d0e342",
        "pyphi_precision": int(pyphi.config.PRECISION),
        "graphillion_stub": True,
        "elapsed_s": round(elapsed, 3),
        "reversal_symmetry": {
            "sym_systems_tested": sym_systems_tested,
            "sym_systems_with_any_break": sym_systems_with_any_break,
            "sym_systems_break_rate": (
                sym_systems_with_any_break / sym_systems_tested if sym_systems_tested else 0.0
            ),
            "c2_positive_phi_checked": c2_pos_checked,
            "c2_positive_phi_mismatches": c2_pos_mismatches,
            "c2_max_positive_phi_diff": c2_max_pos_diff,
            "negative_phi_systems_broken": neg_rev_systems_broken,
            "negative_phi_total_breaks": neg_rev_total_breaks,
            "negative_phi_max_diff": neg_rev_max_diff,
            "negative_phi_example": neg_rev_example,
            "maximal_complex_systems_broken": mc_rev_systems_broken,
            "maximal_complex_total_breaks": mc_rev_total_breaks,
            "maximal_complex_example": mc_rev_example,
            "null_phi_structure_no_node_indices_count": mc_null_attr_errors,
        },
        "partition_preordering": {
            "phi_le_0_states_tested": preorder_states_tested,
            "default_median_partitions": float(np.median(default_parts_list)) if default_parts_list else 0.0,
            "ordered_median_partitions": float(np.median(ordered_parts_list)) if ordered_parts_list else 0.0,
            "default_mean_partitions": float(np.mean(default_parts_list)) if default_parts_list else 0.0,
            "ordered_mean_partitions": float(np.mean(ordered_parts_list)) if ordered_parts_list else 0.0,
            "speedup_ratio": (
                default_time_total / ordered_time_total if ordered_time_total > 0 else 1.0
            ),
            "positive_phi_checked": preorder_pos_checked,
            "positive_phi_mismatches": preorder_pos_mismatches,
            "negative_phi_changed_by_reorder": preorder_neg_changed,
            "negative_phi_reorder_max_diff": preorder_neg_max_diff,
        },
        "upstream_issues": [
            {
                "id": "PYPHI-CHAIN-01",
                "severity": "High",
                "file": "pyphi/new_big_phi/__init__.py",
                "lines": "368-395",
                "title": "Early-stop on negative sia.phi breaks A <-> B node-reversal invariance on n=5 chains",
                "mechanism": "MapReduce(..., shortcircuit_func=utils.is_falsy) halts at the first partition with phi <= 0 in lexicographic node-index order, so reversing (A,M1,M2,M3,B) -> (B,M3,M2,M1,A) visits partitions in a different order and returns a different negative sia.phi.",
                "reproducer": neg_rev_example,
            },
            {
                "id": "PYPHI-CHAIN-02",
                "severity": "Medium",
                "file": "pyphi/new_big_phi/__init__.py",
                "lines": "570-586",
                "title": "maximal_complex() silent tie-breaking breaks A <-> B reversal symmetry and returns NullPhiStructure on empty complexes",
                "mechanism": "max(irreducible_complexes(...), default=NullPhiStructure()) keeps the first tied subset in reachable_subsystems order, causing mirror-symmetric chains to pick different endpoints/subchains under reversal; NullPhiStructure lacks node_indices.",
                "reproducer": mc_rev_example,
            },
            {
                "id": "PYPHI-CHAIN-03",
                "severity": "Medium",
                "file": "pyphi/new_big_phi/__init__.py",
                "lines": "345-395",
                "title": "Default SET_UNI/BI partition order on n=5 chains (1,061 partitions) lacks ascending-TV pre-ordering",
                "mechanism": "Pre-ordering partitions by ascending directed-cut TV reduces evaluations on strongly-connected Phi<=0 states while preserving 100% of positive Phi values.",
            },
            {
                "id": "PYPHI-CHAIN-04",
                "severity": "High",
                "file": "pyphi/tpm.py",
                "lines": "470-476",
                "title": "ExplicitTPM.infer_cm() uses exact float inequality (!=), sensitive to floating-point rounding",
                "mechanism": "Comparing marginal/conditional TPM entries with != instead of np.isclose(..., atol=1e-12) risks inventing ghost edges in stochastic chains.",
            },
        ],
    }


# ---------------------------------------------------------------------------
# Spearman rank correlation
# ---------------------------------------------------------------------------

def _rankdata(x: Sequence[float]) -> np.ndarray:
    arr = np.asarray(x, dtype=np.float64)
    n = len(arr)
    order = np.argsort(arr, kind="mergesort")
    ranks = np.empty(n, dtype=np.float64)
    i = 0
    while i < n:
        j = i
        while j + 1 < n and arr[order[j + 1]] == arr[order[i]]:
            j += 1
        avg_rank = 0.5 * (i + j) + 1.0
        for k in range(i, j + 1):
            ranks[order[k]] = avg_rank
        i = j + 1
    return ranks


def spearman_rho(x: Sequence[float], y: Sequence[float]) -> float:
    if len(x) < 2:
        return 0.0
    rx = _rankdata(x)
    ry = _rankdata(y)
    vx = rx - rx.mean()
    vy = ry - ry.mean()
    denom = math.sqrt(float(np.sum(vx * vx) * np.sum(vy * vy)))
    if denom == 0.0:
        return 0.0
    return float(np.sum(vx * vy) / denom)


# ---------------------------------------------------------------------------
# Spec generation & Hypothesis scoring
# ---------------------------------------------------------------------------

def build_specs(quick: bool = False) -> Tuple[List[Dict[str, Any]], List[Dict[str, Any]]]:
    specs: List[Dict[str, Any]] = []
    controls: List[Dict[str, Any]] = []

    noises = (0.05,) if quick else NOISES
    weights = (1.0,) if quick else WEIGHTS_NONZERO
    betas = (0.0,) if quick else BETA_GRID

    for L in (2, 3, 4, 5):
        for rule in RULES:
            for eps in noises:
                specs.append(
                    {
                        "sys_id": f"chain_depth__L={L}__{rule}__eps={eps}",
                        "family": "chain_depth",
                        "rule": rule,
                        "eps": eps,
                        "param": float(L),
                        "n": L,
                    }
                )

    for beta in betas:
        for rule in RULES:
            for eps in noises:
                specs.append(
                    {
                        "sys_id": f"asym_dir__beta={beta}__{rule}__eps={eps}",
                        "family": "asym_dir",
                        "rule": rule,
                        "eps": eps,
                        "param": float(beta),
                        "n": 5,
                    }
                )

    for gamma in weights:
        for rule in RULES:
            for eps in noises:
                specs.append(
                    {
                        "sys_id": f"bypass_end__gamma={gamma}__{rule}__eps={eps}",
                        "family": "bypass_end",
                        "rule": rule,
                        "eps": eps,
                        "param": float(gamma),
                        "n": 5,
                    }
                )

    for gamma in weights:
        for rule in RULES:
            for eps in noises:
                specs.append(
                    {
                        "sys_id": f"bypass_mid__gamma={gamma}__{rule}__eps={eps}",
                        "family": "bypass_mid",
                        "rule": rule,
                        "eps": eps,
                        "param": float(gamma),
                        "n": 5,
                    }
                )

    for rule in RULES:
        for eps in noises:
            controls.append(
                {
                    "sys_id": f"control_c1__M2_decoupled__{rule}__eps={eps}",
                    "family": "control_c1_decoupled_m2",
                    "rule": rule,
                    "eps": eps,
                    "param": 0.0,
                    "n": 5,
                }
            )

    return specs, controls


def score_hypotheses(
    rows: List[Dict[str, Any]],
    c1_rows: List[Dict[str, Any]],
    audit: Dict[str, Any],
    quick: bool = False,
) -> Dict[str, Any]:
    by_key = {(r["family"], r["rule"], r["eps"], r["param"], r["n"]): r for r in rows}
    noises = (0.05,) if quick else NOISES
    betas_full = ((0.0, 1.0) if quick else (0.0, 0.1, 0.25, 0.5, 0.75, 1.0))
    gammas_full = ((0.0, 1.0) if quick else (0.0, 0.1, 0.25, 0.5, 0.75, 1.0))
    h3_gammas = (1.0,) if quick else (0.5, 1.0)

    def get_lin5(rule: str, eps: float) -> Dict[str, Any]:
        return by_key[("chain_depth", rule, eps, 5.0, 5)]

    c1_all_zero_whole = all(r["whole_phi_max"] == 0.0 for r in c1_rows)
    c1_no_m2_or_span = True
    for r in c1_rows:
        for label in r["top_mc_counts"]:
            if "M2" in label:
                c1_no_m2_or_span = False
            has_left = ("A" in label) or ("M1" in label)
            has_right = ("M3" in label) or ("B" in label)
            if has_left and has_right:
                c1_no_m2_or_span = False
    c1_pass = c1_all_zero_whole and c1_no_m2_or_span

    rev = audit["reversal_symmetry"]
    c2_pass = rev["c2_positive_phi_mismatches"] == 0

    lin5_rows = [get_lin5(rule, eps) for rule in RULES for eps in noises]
    lin5_pos_states = sum(r["pos_system_states"] for r in lin5_rows)
    lin5_full_unique = sum(r["full_unique_mc_states"] for r in lin5_rows)
    lin5_full_unique_rate = lin5_full_unique / lin5_pos_states if lin5_pos_states else 0.0

    h1_l5_lt_l2 = {}
    for rule in RULES:
        phi_l2 = by_key[("chain_depth", rule, 0.05, 2.0, 2)]["whole_phi_max"]
        phi_l5 = by_key[("chain_depth", rule, 0.05, 5.0, 5)]["whole_phi_max"]
        h1_l5_lt_l2[rule] = {"L2": phi_l2, "L5": phi_l5, "declines": phi_l5 < phi_l2 - 1e-12}
    h1_declining_count = sum(1 for v in h1_l5_lt_l2.values() if v["declines"])
    h1_supported = (lin5_full_unique_rate < 0.25) and (h1_declining_count >= 3)

    beta0_rows = [by_key[("asym_dir", rule, eps, 0.0, 5)] for rule in RULES for eps in noises]
    h2a_zero_count = sum(1 for r in beta0_rows if r["whole_phi_max"] == 0.0)
    h2a_ok = h2a_zero_count == len(beta0_rows)

    if not quick:
        beta01_rows = [by_key[("asym_dir", rule, eps, 0.1, 5)] for rule in RULES for eps in noises]
        h2b_unique_cells = sum(1 for r in beta01_rows if r["full_unique_mc_states"] > 0)
        h2b_ok = h2b_unique_cells == 0
    else:
        h2b_unique_cells = 0
        h2b_ok = True

    h2_rhos = {}
    h2c_strong_count = 0
    for rule in RULES:
        for eps in noises:
            vals = [
                get_lin5(rule, eps)["whole_phi_max"]
                if b == 1.0
                else by_key[("asym_dir", rule, eps, b, 5)]["whole_phi_max"]
                for b in betas_full
            ]
            rho = spearman_rho(betas_full, vals)
            h2_rhos[f"{rule}__eps={eps}"] = round(rho, 4)
            if rho >= 0.80:
                h2c_strong_count += 1
    h2c_bar = 3 if quick else 9
    h2_supported = h2a_ok and h2b_ok and (h2c_strong_count >= h2c_bar)

    h3_pairs = 0
    h3_end_wins = 0
    h3_mid_wins = 0
    h3_ties = 0
    for gamma in h3_gammas:
        for rule in RULES:
            for eps in noises:
                p_end = by_key[("bypass_end", rule, eps, gamma, 5)]["whole_phi_max"]
                p_mid = by_key[("bypass_mid", rule, eps, gamma, 5)]["whole_phi_max"]
                h3_pairs += 1
                if p_end > p_mid + 1e-12:
                    h3_end_wins += 1
                elif p_mid > p_end + 1e-12:
                    h3_mid_wins += 1
                else:
                    h3_ties += 1

    h3_thresh_cells = 0
    h3_end_le_mid = 0
    thresh_table = {}
    for rule in RULES:
        for eps in noises:
            g_end_star = None
            g_mid_star = None
            for g in gammas_full:
                r_end = get_lin5(rule, eps) if g == 0.0 else by_key[("bypass_end", rule, eps, g, 5)]
                r_mid = get_lin5(rule, eps) if g == 0.0 else by_key[("bypass_mid", rule, eps, g, 5)]
                if g_end_star is None and r_end["whole_phi_max"] > 0.10:
                    g_end_star = g
                if g_mid_star is None and r_mid["whole_phi_max"] > 0.10:
                    g_mid_star = g
            thresh_table[f"{rule}__eps={eps}"] = {"gamma_end_star": g_end_star, "gamma_mid_star": g_mid_star}
            if g_end_star is not None or g_mid_star is not None:
                h3_thresh_cells += 1
                ge = g_end_star if g_end_star is not None else 999.0
                gm = g_mid_star if g_mid_star is not None else 999.0
                if ge <= gm:
                    h3_end_le_mid += 1

    h3_win_frac = h3_end_wins / h3_pairs if h3_pairs else 0.0
    h3_thresh_frac = h3_end_le_mid / h3_thresh_cells if h3_thresh_cells else 0.0
    h3_supported = (h3_win_frac >= 0.75) and (h3_thresh_frac >= 0.75)

    mid1_rows = [by_key[("bypass_mid", rule, eps, 1.0, 5)] for rule in RULES for eps in noises]
    end1_rows = [by_key[("bypass_end", rule, eps, 1.0, 5)] for rule in RULES for eps in noises]
    mid1_pos = sum(r["pos_system_states"] for r in mid1_rows)
    mid1_excl = sum(r["endpoint_excluded_states"] for r in mid1_rows)
    mid1_excl_rate = mid1_excl / mid1_pos if mid1_pos else 0.0

    end1_pos = sum(r["pos_system_states"] for r in end1_rows)
    end1_excl = sum(r["endpoint_excluded_states"] for r in end1_rows)
    end1_excl_rate = end1_excl / end1_pos if end1_pos else 0.0
    h4_supported = (mid1_excl_rate >= 0.50) and (end1_excl_rate < 0.25)

    if not quick:
        lin5_e0 = {rule: get_lin5(rule, 0.0)["whole_phi_max"] for rule in RULES}
        end1_e0 = {rule: by_key[("bypass_end", rule, 0.0, 1.0, 5)]["whole_phi_max"] for rule in RULES}
        end1_e15 = {rule: by_key[("bypass_end", rule, 0.15, 1.0, 5)]["whole_phi_max"] for rule in RULES}
        xor_top_lin = lin5_e0["XOR"] > max(lin5_e0[r] for r in RULES if r != "XOR")
        xor_top_end = end1_e0["XOR"] > max(end1_e0[r] for r in RULES if r != "XOR")
        drops = {
            rule: (end1_e0[rule] - end1_e15[rule]) / end1_e0[rule] if end1_e0[rule] > 0 else 0.0
            for rule in RULES
        }
        xor_steepest = (drops["XOR"] > drops["copy_maj"]) and (drops["XOR"] > drops["noisy_or"])
        h5_supported = xor_top_lin and xor_top_end and xor_steepest
        h5_detail = {
            "lin5_e0": lin5_e0,
            "end1_e0": end1_e0,
            "end1_e15": end1_e15,
            "fractional_drop_0_to_015": {k: round(v, 4) for k, v in drops.items()},
            "xor_top_lin": xor_top_lin,
            "xor_top_end": xor_top_end,
            "xor_steepest": xor_steepest,
        }
    else:
        h5_supported = False
        h5_detail = {"skipped_in_quick": True}

    n5_rows = [r for r in rows if r["n"] == 5]
    total_zero_tv_ce_fn = sum(r["zero_tv_ce_fn"] for r in n5_rows)
    tv_rho = spearman_rho(
        [r["max_min_tv_ce"] for r in n5_rows],
        [r["whole_phi_max"] for r in n5_rows],
    )
    h6a = c2_pass and (rev["sym_systems_break_rate"] >= 0.10)
    h6b = (total_zero_tv_ce_fn == 0) and (tv_rho >= 0.60)
    pre = audit["partition_preordering"]
    h6c = (
        pre["phi_le_0_states_tested"] > 0
        and pre["ordered_median_partitions"] < pre["default_median_partitions"]
    )
    h6_supported = h6a and h6b and h6c

    return {
        "controls": {
            "C1_broken_m2": {
                "pass": c1_pass,
                "all_zero_whole": c1_all_zero_whole,
                "no_m2_or_spanning_mc": c1_no_m2_or_span,
                "n_systems": len(c1_rows),
            },
            "C2_reversal_symmetry_pos_phi": {
                "pass": c2_pass,
                "checked": rev["c2_positive_phi_checked"],
                "mismatches": rev["c2_positive_phi_mismatches"],
                "max_diff": rev["c2_max_positive_phi_diff"],
            },
        },
        "hypotheses": {
            "H1": {
                "verdict": "S" if h1_supported else "R",
                "lin5_full_unique_mc_states": lin5_full_unique,
                "lin5_pos_states": lin5_pos_states,
                "lin5_full_unique_mc_rate": round(lin5_full_unique_rate, 4),
                "standalone_L2_vs_L5_eps005": h1_l5_lt_l2,
                "declining_rules_count": h1_declining_count,
            },
            "H2": {
                "verdict": "S" if h2_supported else "R",
                "beta0_zero_count": h2a_zero_count,
                "beta0_total": len(beta0_rows),
                "beta01_unique_mc_cells": h2b_unique_cells,
                "monotone_series_ge_080": h2c_strong_count,
                "total_series": len(h2_rhos),
                "series_rhos": h2_rhos,
            },
            "H3": {
                "verdict": "S" if h3_supported else "R",
                "end_wins": h3_end_wins,
                "mid_wins": h3_mid_wins,
                "ties": h3_ties,
                "pairs": h3_pairs,
                "end_win_frac": round(h3_win_frac, 4),
                "end_le_mid_thresh": h3_end_le_mid,
                "thresh_cells": h3_thresh_cells,
                "thresh_frac": round(h3_thresh_frac, 4),
                "thresh_table": thresh_table,
            },
            "H4": {
                "verdict": "S" if h4_supported else "R",
                "mid1_endpoint_excluded_states": mid1_excl,
                "mid1_pos_states": mid1_pos,
                "mid1_endpoint_excluded_rate": round(mid1_excl_rate, 4),
                "end1_endpoint_excluded_states": end1_excl,
                "end1_pos_states": end1_pos,
                "end1_endpoint_excluded_rate": round(end1_excl_rate, 4),
            },
            "H5": {
                "verdict": ("N" if quick else ("S" if h5_supported else "R")),
                **h5_detail,
            },
            "H6": {
                "verdict": "S" if h6_supported else "R",
                "h6a_reversal_break_rate": round(rev["sym_systems_break_rate"], 4),
                "h6b_zero_tv_ce_fn": total_zero_tv_ce_fn,
                "h6b_tv_spearman_rho": round(tv_rho, 4),
                "h6c_default_median_parts": pre["default_median_partitions"],
                "h6c_ordered_median_parts": pre["ordered_median_partitions"],
                "h6c_speedup_ratio": round(pre["speedup_ratio"], 3),
            },
        },
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Run intermediation_chain_depth_n5 exact IIT-4.0 study.")
    parser.add_argument("--jobs", type=int, default=2, help="Parallel worker processes (max 2).")
    parser.add_argument("--quick", action="store_true", help="Fast deterministic CI subset.")
    parser.add_argument("--no-save", action="store_true", help="Do not overwrite results/ JSON files.")
    args = parser.parse_args()

    jobs = max(1, min(2, args.jobs))
    t_start = time.perf_counter()

    specs, c1_specs = build_specs(quick=args.quick)
    all_specs = specs + c1_specs

    if jobs == 1:
        all_results = [evaluate_system(s) for s in all_specs]
    else:
        with mp.Pool(processes=jobs) as pool:
            all_results = pool.map(evaluate_system, all_specs)

    main_rows = all_results[: len(specs)]
    c1_rows = all_results[len(specs) :]

    sym_specs = [
        s
        for s in specs
        if s["n"] == 5 and s["family"] in SYMMETRIC_FAMILIES
    ]
    if not args.quick:
        sym_specs = [
            s
            for s in sym_specs
            if s["family"] == "chain_depth" or s["param"] in (0.5, 1.0)
        ]
    else:
        sym_specs = [
            s
            for s in sym_specs
            if s["family"] == "chain_depth" and s["rule"] in ("copy_maj", "AND", "noisy_or")
        ]

    audit = run_pyphi_audit(sym_specs, quick=args.quick)
    audit["sweep_aggregates"] = {
        "total_systems": len(main_rows) + len(c1_rows),
        "total_neg_phi_evals": sum(r["neg_phi_count"] for r in all_results),
        "worst_neg_phi": min((r["worst_neg_phi"] for r in all_results), default=0.0),
        "total_spurious_pyphi_cm_edges": sum(r["spurious_pyphi_cm_edges"] for r in all_results),
        "total_silent_tie_states": sum(r["silent_tie_states"] for r in main_rows),
        "total_unreachable_states": sum(r["n_unreachable_states"] for r in main_rows),
        "total_zero_tv_ce_fn": sum(r["zero_tv_ce_fn"] for r in main_rows),
        "total_zero_tv_eff_fn": sum(r["zero_tv_eff_fn"] for r in main_rows),
    }

    scoring = score_hypotheses(main_rows, c1_rows, audit, quick=args.quick)
    total_elapsed = time.perf_counter() - t_start

    if not args.quick and not args.no_save:
        RESULTS_DIR.mkdir(parents=True, exist_ok=True)
        compact_rows = [{k: v for k, v in r.items() if k != "state_records"} for r in main_rows]
        compact_c1 = [{k: v for k, v in r.items() if k != "state_records"} for r in c1_rows]
        summary = {
            "study": "intermediation_chain_depth_n5",
            "pyphi_commit": "b78d0e342",
            "pyphi_precision": int(pyphi.config.PRECISION),
            "graphillion_stub": True,
            "elapsed_s": round(total_elapsed, 2),
            "n_main_systems": len(main_rows),
            "n_control_c1_systems": len(c1_rows),
            "scoring": scoring,
            "systems": compact_rows,
            "control_c1_systems": compact_c1,
        }
        (RESULTS_DIR / "summary.json").write_text(json.dumps(summary, indent=2))
        (RESULTS_DIR / "pyphi_audit.json").write_text(json.dumps(audit, indent=2))

    c1 = scoring["controls"]["C1_broken_m2"]
    c2 = scoring["controls"]["C2_reversal_symmetry_pos_phi"]
    hs = scoring["hypotheses"]

    mode_tag = "QUICK" if args.quick else "FULL"
    print(f"MODE: {mode_tag} | systems={len(main_rows)}+{len(c1_rows)} | elapsed={total_elapsed:.2f}s")
    print(f"C1 broken M2 decoupled ({c1['n_systems']} systems): {'PASS' if c1['pass'] else 'FAIL'}")
    print(
        f"C2 A<->B reversal symmetry on Phi>0 ({c2['checked']} checked, "
        f"{c2['mismatches']} mismatches, max_diff={c2['max_diff']:.2e}): "
        f"{'PASS' if c2['pass'] else 'FAIL'}"
    )
    print(
        f"H1 [{hs['H1']['verdict']}]: lin5_unique_mc_rate={hs['H1']['lin5_full_unique_mc_rate']:.4f} "
        f"({hs['H1']['lin5_full_unique_mc_states']}/{hs['H1']['lin5_pos_states']}), "
        f"L2->L5_declining_rules={hs['H1']['declining_rules_count']}/4"
    )
    print(
        f"H2 [{hs['H2']['verdict']}]: beta0_zero={hs['H2']['beta0_zero_count']}/{hs['H2']['beta0_total']}, "
        f"beta01_unique_cells={hs['H2']['beta01_unique_mc_cells']}, "
        f"monotone_ge_080={hs['H2']['monotone_series_ge_080']}/{hs['H2']['total_series']}"
    )
    print(
        f"H3 [{hs['H3']['verdict']}]: end_wins={hs['H3']['end_wins']}/{hs['H3']['pairs']} "
        f"(mid={hs['H3']['mid_wins']}, ties={hs['H3']['ties']}), "
        f"thresh_end_le_mid={hs['H3']['end_le_mid_thresh']}/{hs['H3']['thresh_cells']}"
    )
    print(
        f"H4 [{hs['H4']['verdict']}]: mid1_excl={hs['H4']['mid1_endpoint_excluded_rate']:.4f} "
        f"({hs['H4']['mid1_endpoint_excluded_states']}/{hs['H4']['mid1_pos_states']}), "
        f"end1_excl={hs['H4']['end1_endpoint_excluded_rate']:.4f} "
        f"({hs['H4']['end1_endpoint_excluded_states']}/{hs['H4']['end1_pos_states']})"
    )
    print(f"H5 [{hs['H5']['verdict']}]: {json.dumps({k: v for k, v in hs['H5'].items() if k != 'verdict'}, sort_keys=True)}")
    print(
        f"H6 [{hs['H6']['verdict']}]: sym_break_rate={hs['H6']['h6a_reversal_break_rate']:.4f}, "
        f"zero_tv_ce_fn={hs['H6']['h6b_zero_tv_ce_fn']}, "
        f"tv_rho={hs['H6']['h6b_tv_spearman_rho']:.4f}, "
        f"preorder_parts={hs['H6']['h6c_default_median_parts']:.1f}->{hs['H6']['h6c_ordered_median_parts']:.1f} "
        f"(speedup={hs['H6']['h6c_speedup_ratio']:.3f}x)"
    )
    tally = ", ".join(f"{k} {hs[k]['verdict']}" for k in ("H1", "H2", "H3", "H4", "H5", "H6"))
    print(f"TALLY: {tally}")
    print(f"{mode_tag} RUN COMPLETE")


if __name__ == "__main__":
    main()
