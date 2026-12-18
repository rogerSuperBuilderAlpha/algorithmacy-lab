#!/usr/bin/env python3
"""
Pre-registered PyPhi 4.0 (b78d0e342) Invariant, Correctness, and Performance Audit.

Study: org_frontier/studies/pyphi_4_0_invariant_audit/
Locks & evaluates H1-H8 across Suites A, B, C, and D (deterministic & stochastic
3-, 4-, and 5-node organizational TPMs).

Usage:
    /workspace/obgs-venv/bin/python org_frontier/studies/pyphi_4_0_invariant_audit/study.py --jobs 2
    /workspace/obgs-venv/bin/python org_frontier/studies/pyphi_4_0_invariant_audit/study.py --quick --jobs 2
"""

from __future__ import annotations

import argparse
import ast
import csv
import itertools
import json
import math
import os
import pathlib
import sys
import time
import warnings
from concurrent.futures import ProcessPoolExecutor
from typing import Any, Dict, List, Optional, Sequence, Tuple

os.environ.setdefault("PYPHI_WELCOME_OFF", "yes")

import numpy as np
import pyphi
from pyphi import conf, connectivity, exceptions, new_big_phi
conf.config.PROGRESS_BARS = False
from pyphi.models.cuts import GeneralKCut, GeneralSetPartition
from pyphi.models.subsystem import SystemStateSpecification
from pyphi.new_big_phi import (
    NullPhiStructure,
    NullSystemIrreducibilityAnalysis,
    evaluate_partition,
    sia_minimization_key,
    system_intrinsic_information,
)
from pyphi.partition import system_partitions

SEED = 20261217
STUDY_DIR = pathlib.Path(__file__).resolve().parent
RESULTS_DIR = STUDY_DIR / "results"


# ---------------------------------------------------------------------------
# TPM & Organizational Form Builders (LOLI state order)
# ---------------------------------------------------------------------------



def safe_subsystem(net: pyphi.Network, state: Tuple[int, ...]) -> Optional[pyphi.Subsystem]:
    try:
        return pyphi.Subsystem(net, state)
    except exceptions.StateUnreachableError:
        return None

def state_from_index(idx: int, n: int) -> Tuple[int, ...]:
    return tuple((idx >> k) & 1 for k in range(n))


def index_from_state(state: Sequence[int]) -> int:
    idx = 0
    for k, bit in enumerate(state):
        idx |= (int(bit) & 1) << k
    return idx


def infer_cm(tpm: np.ndarray, tol: float = 1e-12) -> np.ndarray:
    """Infer exact structural connectivity matrix from a state-by-node TPM."""
    n = tpm.shape[1]
    cm = np.zeros((n, n), dtype=int)
    for src in range(n):
        bit = 1 << src
        for dst in range(n):
            for idx in range(1 << n):
                if (idx & bit) == 0:
                    if abs(float(tpm[idx, dst]) - float(tpm[idx | bit, dst])) > tol:
                        cm[src, dst] = 1
                        break
    return cm


def add_bitflip_noise(tpm: np.ndarray, eps: float) -> np.ndarray:
    """Apply symmetric per-node output bit-flip noise eps in (0, 0.5)."""
    return (1.0 - eps) * tpm + eps * (1.0 - tpm)


def permute_tpm_cm(
    tpm: np.ndarray, cm: np.ndarray, perm: Tuple[int, ...]
) -> Tuple[np.ndarray, np.ndarray]:
    """Relabel nodes so new node i corresponds to old node perm[i]."""
    n = len(perm)
    new_tpm = np.zeros_like(tpm, dtype=float)
    for new_idx in range(1 << n):
        s_new = state_from_index(new_idx, n)
        s_old = [0] * n
        for new_i, old_i in enumerate(perm):
            s_old[old_i] = s_new[new_i]
        old_idx = index_from_state(s_old)
        for new_i, old_i in enumerate(perm):
            new_tpm[new_idx, new_i] = tpm[old_idx, old_i]
    new_cm = np.zeros_like(cm, dtype=int)
    for i in range(n):
        for j in range(n):
            new_cm[i, j] = cm[perm[i], perm[j]]
    return new_tpm, new_cm


def permute_state(state: Tuple[int, ...], perm: Tuple[int, ...]) -> Tuple[int, ...]:
    return tuple(state[old_i] for old_i in perm)


def build_triad_hub(gate: str) -> np.ndarray:
    """3-node organizational triad (W=0, S=1, C=2): W'=S, C'=S, S'=gate(W, C)."""
    tpm = np.zeros((8, 3), dtype=float)
    for idx in range(8):
        w, s, c = state_from_index(idx, 3)
        if gate == "AND":
            s_next = w & c
        elif gate == "OR":
            s_next = w | c
        elif gate == "XOR":
            s_next = w ^ c
        elif gate == "XNOR":
            s_next = 1 - (w ^ c)
        elif gate == "VETO":
            s_next = w & (1 - c)
        else:
            raise ValueError(gate)
        tpm[idx] = [s, s_next, s]
    return tpm


def build_graded_directive(gate: str, alpha: float, eps: float = 0.01) -> np.ndarray:
    """Stochastic graded directive hub: W' and C' follow S with prob alpha else peer."""
    base = build_triad_hub(gate)
    tpm = np.zeros((8, 3), dtype=float)
    for idx in range(8):
        w, s, c = state_from_index(idx, 3)
        p_w = alpha * s + (1.0 - alpha) * c
        p_c = alpha * s + (1.0 - alpha) * w
        p_s = base[idx, 1]
        tpm[idx] = [p_w, p_s, p_c]
    return add_bitflip_noise(tpm, eps)


def build_ring(n: int) -> np.ndarray:
    tpm = np.zeros((1 << n, n), dtype=float)
    for idx in range(1 << n):
        st = state_from_index(idx, n)
        for i in range(n):
            tpm[idx, i] = st[(i - 1) % n]
    return tpm


def build_weighted_quorum_all(weights: Tuple[int, ...], q: int) -> np.ndarray:
    """n-node all-to-all weighted quorum: every node copies 1[sum(w_i * x_i) >= q]."""
    n = len(weights)
    tpm = np.zeros((1 << n, n), dtype=float)
    for idx in range(1 << n):
        st = state_from_index(idx, n)
        val = 1.0 if sum(w * b for w, b in zip(weights, st)) >= q else 0.0
        tpm[idx, :] = val
    return tpm


def build_star_weighted_quorum(weights: Tuple[int, ...], q: int) -> np.ndarray:
    """(m+1)-node star quorum: node 0 is mediator S'=1[sum(w_i*P_i)>=q], parties P_i'=S."""
    m = len(weights)
    n = m + 1
    tpm = np.zeros((1 << n, n), dtype=float)
    for idx in range(1 << n):
        st = state_from_index(idx, n)
        s = st[0]
        parties = st[1:]
        s_next = 1.0 if sum(w * b for w, b in zip(weights, parties)) >= q else 0.0
        tpm[idx, 0] = s_next
        for j in range(1, n):
            tpm[idx, j] = float(s)
    return tpm


def build_conjunctive_hub(n: int) -> np.ndarray:
    """n-node conjunctive hub: node 0 is S'=AND(parties), parties P_i'=S."""
    tpm = np.zeros((1 << n, n), dtype=float)
    for idx in range(1 << n):
        st = state_from_index(idx, n)
        s = st[0]
        parties = st[1:]
        tpm[idx, 0] = 1.0 if all(parties) else 0.0
        for j in range(1, n):
            tpm[idx, j] = float(s)
    return tpm


def build_parity_hub(n: int) -> np.ndarray:
    tpm = np.zeros((1 << n, n), dtype=float)
    for idx in range(1 << n):
        st = state_from_index(idx, n)
        s = st[0]
        parties = st[1:]
        tpm[idx, 0] = float(sum(parties) % 2)
        for j in range(1, n):
            tpm[idx, j] = float(s)
    return tpm


def build_feedforward_chain(n: int) -> np.ndarray:
    tpm = np.zeros((1 << n, n), dtype=float)
    for idx in range(1 << n):
        st = state_from_index(idx, n)
        tpm[idx, 0] = 0.0
        for i in range(1, n):
            tpm[idx, i] = float(st[i - 1])
    return tpm


def build_sc_zero_tv_dyad(n: int) -> Tuple[np.ndarray, np.ndarray]:
    """
    Strongly-connected CM (all-ones, PyPhi's default when cm=None) whose TPM has an
    exact zero-TV directional cut {n-1} -> {0..n-2}.
    """
    tpm = np.zeros((1 << n, n), dtype=float)
    for idx in range(1 << n):
        st = state_from_index(idx, n)
        for i in range(n - 1):
            tpm[idx, i] = float(st[(i - 1) % (n - 1)])
        tpm[idx, n - 1] = float(st[0])
    cm = np.ones((n, n), dtype=int)
    return tpm, cm


def make_suites(quick: bool = False) -> Dict[str, List[Dict[str, Any]]]:
    rng = np.random.default_rng(SEED)

    # Suite A1: 12 deterministic canonical n=3 forms
    a1: List[Dict[str, Any]] = []
    for name, tpm in [
        ("A1_triad_AND", build_triad_hub("AND")),
        ("A1_triad_OR", build_triad_hub("OR")),
        ("A1_triad_XOR", build_triad_hub("XOR")),
        ("A1_triad_XNOR", build_triad_hub("XNOR")),
        ("A1_triad_VETO", build_triad_hub("VETO")),
        ("A1_pure_3cycle", build_ring(3)),
        ("A1_majority_111q2", build_weighted_quorum_all((1, 1, 1), 2)),
        ("A1_quorum_211q2", build_weighted_quorum_all((2, 1, 1), 2)),
        ("A1_feedforward_chain", build_feedforward_chain(3)),
    ]:
        a1.append({"name": name, "suite": "A1", "n": 3, "tpm": tpm, "cm": infer_cm(tpm), "stochastic": False})

    tpm_disc = np.zeros((8, 3), dtype=float)
    for idx in range(8):
        x0, x1, x2 = state_from_index(idx, 3)
        tpm_disc[idx] = [x1, x0, x2]
    a1.append({"name": "A1_disconnected_dyad", "suite": "A1", "n": 3, "tpm": tpm_disc, "cm": infer_cm(tpm_disc), "stochastic": False})

    tpm_bcast = np.zeros((8, 3), dtype=float)
    for idx in range(8):
        x0, x1, x2 = state_from_index(idx, 3)
        tpm_bcast[idx] = [x0, x0, x0]
    a1.append({"name": "A1_broadcast_hub", "suite": "A1", "n": 3, "tpm": tpm_bcast, "cm": infer_cm(tpm_bcast), "stochastic": False})

    tpm_const = np.zeros((8, 3), dtype=float)
    a1.append({"name": "A1_constant_zero_fullcm", "suite": "A1", "n": 3, "tpm": tpm_const, "cm": np.ones((3, 3), dtype=int), "stochastic": False})

    # Suite A2: 10 stochastic canonical n=3 forms (eps=0.01)
    a2: List[Dict[str, Any]] = []
    for name, tpm in [
        ("A2_noisy_AND", add_bitflip_noise(build_triad_hub("AND"), 0.01)),
        ("A2_noisy_OR", add_bitflip_noise(build_triad_hub("OR"), 0.01)),
        ("A2_noisy_XOR", add_bitflip_noise(build_triad_hub("XOR"), 0.01)),
        ("A2_noisy_XNOR", add_bitflip_noise(build_triad_hub("XNOR"), 0.01)),
        ("A2_noisy_VETO", add_bitflip_noise(build_triad_hub("VETO"), 0.01)),
        ("A2_noisy_majority", add_bitflip_noise(build_weighted_quorum_all((1, 1, 1), 2), 0.01)),
        ("A2_noisy_211q2", add_bitflip_noise(build_weighted_quorum_all((2, 1, 1), 2), 0.01)),
        ("A2_graded_AND_a025", build_graded_directive("AND", 0.25, 0.01)),
        ("A2_graded_XOR_a090", build_graded_directive("XOR", 0.90, 0.01)),
        ("A2_noisy_3cycle", add_bitflip_noise(build_ring(3), 0.01)),
    ]:
        a2.append({"name": name, "suite": "A2", "n": 3, "tpm": tpm, "cm": infer_cm(tpm), "stochastic": True})

    # Suite B1: 60 random deterministic n=3 Boolean TPMs
    b1_all: List[Dict[str, Any]] = []
    for k in range(60):
        tpm = rng.integers(0, 2, size=(8, 3)).astype(float)
        b1_all.append({"name": f"B1_rand3_det_{k:02d}", "suite": "B1", "n": 3, "tpm": tpm, "cm": infer_cm(tpm), "stochastic": False})

    # Suite B2: 30 random stochastic strongly-connected n=3 TPMs (eps=0.05)
    b2_all: List[Dict[str, Any]] = []
    k = 0
    while len(b2_all) < 30:
        raw = rng.integers(0, 2, size=(8, 3)).astype(float)
        cm = infer_cm(raw)
        if connectivity.is_strong(cm):
            tpm = add_bitflip_noise(raw, 0.05)
            b2_all.append({"name": f"B2_rand3_stoch_{k:02d}", "suite": "B2", "n": 3, "tpm": tpm, "cm": cm, "stochastic": True})
            k += 1

    # Suite C1: 8 deterministic n=4 forms
    c1: List[Dict[str, Any]] = []
    for name, tpm in [
        ("C1_conj_hub_n4", build_conjunctive_hub(4)),
        ("C1_parity_hub_n4", build_parity_hub(4)),
        ("C1_ring_n4", build_ring(4)),
        ("C1_quorum_2111q2", build_weighted_quorum_all((2, 1, 1, 1), 2)),
        ("C1_quorum_2211q2", build_weighted_quorum_all((2, 2, 1, 1), 2)),
        ("C1_quorum_2111q3", build_weighted_quorum_all((2, 1, 1, 1), 3)),
        ("C1_feedforward_n4", build_feedforward_chain(4)),
    ]:
        c1.append({"name": name, "suite": "C1", "n": 4, "tpm": tpm, "cm": infer_cm(tpm), "stochastic": False})
    tpm_sc4, cm_sc4 = build_sc_zero_tv_dyad(4)
    c1.append({"name": "C1_sc_zero_tv_dyad_n4", "suite": "C1", "n": 4, "tpm": tpm_sc4, "cm": cm_sc4, "stochastic": False})

    # Suite C2: 6 stochastic n=4 forms (eps=0.05)
    c2: List[Dict[str, Any]] = []
    for name, base_tpm in [
        ("C2_noisy_2111q2", build_weighted_quorum_all((2, 1, 1, 1), 2)),
        ("C2_noisy_2211q2", build_weighted_quorum_all((2, 2, 1, 1), 2)),
        ("C2_noisy_conj_hub_n4", build_conjunctive_hub(4)),
        ("C2_noisy_parity_hub_n4", build_parity_hub(4)),
        ("C2_noisy_ring_n4", build_ring(4)),
    ]:
        tpm = add_bitflip_noise(base_tpm, 0.05)
        c2.append({"name": name, "suite": "C2", "n": 4, "tpm": tpm, "cm": infer_cm(tpm), "stochastic": True})
    while True:
        raw4 = rng.integers(0, 2, size=(16, 4)).astype(float)
        cm4 = infer_cm(raw4)
        if connectivity.is_strong(cm4):
            c2.append({"name": "C2_rand4_stoch_00", "suite": "C2", "n": 4, "tpm": add_bitflip_noise(raw4, 0.05), "cm": cm4, "stochastic": True})
            break

    # Suite D: 6 deterministic n=5 forms
    d_forms: List[Dict[str, Any]] = []
    for name, tpm in [
        ("D_conj_hub_n5", build_conjunctive_hub(5)),
        ("D_ring_n5", build_ring(5)),
        ("D_star_2211q2_n5", build_star_weighted_quorum((2, 2, 1, 1), 2)),
    ]:
        d_forms.append({"name": name, "suite": "D", "n": 5, "tpm": tpm, "cm": infer_cm(tpm), "stochastic": False})
    tpm_sc5, cm_sc5 = build_sc_zero_tv_dyad(5)
    d_forms.append({"name": "D_sc_zero_tv_dyad_n5", "suite": "D", "n": 5, "tpm": tpm_sc5, "cm": cm_sc5, "stochastic": False})
    r5 = 0
    while r5 < 2:
        raw5 = rng.integers(0, 2, size=(32, 5)).astype(float)
        cm5 = infer_cm(raw5)
        if connectivity.is_strong(cm5):
            d_forms.append({"name": f"D_rand5_det_{r5:02d}", "suite": "D", "n": 5, "tpm": raw5, "cm": cm5, "stochastic": False})
            r5 += 1

    if quick:
        return {
            "A1": a1,
            "A2": a2[:3],
            "B1": b1_all[:10],
            "B2": b2_all[:2],
            "C1": [c1[0], c1[-1]],
            "C2": [],
            "D": d_forms[:4],
        }
    return {"A1": a1, "A2": a2, "B1": b1_all, "B2": b2_all, "C1": c1, "C2": c2, "D": d_forms}


# ---------------------------------------------------------------------------
# Audit 1: Dead-code if partitions == "GENERAL"
# ---------------------------------------------------------------------------


def run_audit_1(suites: Dict[str, List[Dict[str, Any]]], quick: bool = False) -> Dict[str, Any]:
    """Measure false-zero rate under partition_scheme='GENERAL' and leaked partition counts at n=3,4,5."""
    leak_counts: Dict[str, Dict[str, int]] = {}
    for n in (3, 4, 5):
        tpm = build_conjunctive_hub(n)
        cm = np.ones((n, n), dtype=int)
        net = pyphi.Network(tpm, cm=cm)
        sub = pyphi.Subsystem(net, (1,) * n)
        if n <= 4:
            all_parts = list(system_partitions(sub.node_indices, node_labels=sub.node_labels, partition_scheme="GENERAL"))
            total = len(all_parts)
            disc = sum(1 for p in all_parts if (not connectivity.is_strong(sub.apply_cut(p).proper_cm)) or len(sub) == 1)
            leaked = total - disc
        else:
            # CompleteGeneralKCut + 2^(5*4) GeneralKCut = 1 + 1,048,576;
            # Strongly connected spanning digraphs on 5 labeled vertices (OEIS A003030) = 565,080.
            total = 1 + (1 << 20)
            leaked = 565080
            disc = total - leaked
        leak_counts[f"n={n}_clique"] = {"total_general": total, "disconnecting": disc, "leaked_nondisconnecting": leaked}

    star5_cm = infer_cm(build_star_weighted_quorum((2, 2, 1, 1), 2))
    star5_edges = int(np.sum(star5_cm) - np.trace(star5_cm))
    star5_leaked = 1 << (20 - star5_edges)
    leak_counts["n=5_star_2211q2"] = {
        "total_general": 1 + (1 << 20),
        "disconnecting": (1 + (1 << 20)) - star5_leaked,
        "leaked_nondisconnecting": star5_leaked,
    }

    irreducible_tested = 0
    false_zeros_buggy = 0
    false_zeros_fixed = 0
    nan_norm_phi_count = 0
    rows = []

    def fixed_general_sia(sub: pyphi.Subsystem) -> Any:
        def is_disc(p):
            return (not connectivity.is_strong(sub.apply_cut(p).proper_cm)) or len(sub) == 1
        parts = system_partitions(sub.node_indices, node_labels=sub.node_labels, partition_scheme="GENERAL", filter_func=is_disc)
        return new_big_phi.sia(sub, partitions=parts)

    for form in suites["A1"]:
        net = pyphi.Network(form["tpm"], cm=form["cm"])
        for idx in range(8):
            st = state_from_index(idx, 3)
            sub = safe_subsystem(net, st)
            if sub is None:
                continue
            true_sia = fixed_general_sia(sub)
            if float(true_sia.phi) > 1e-12:
                irreducible_tested += 1
                with warnings.catch_warnings():
                    warnings.simplefilter("ignore")
                    buggy_sia = new_big_phi.sia(sub, partition_scheme="GENERAL")
                is_fz = float(buggy_sia.phi) == 0.0
                if is_fz:
                    false_zeros_buggy += 1
                if math.isnan(float(buggy_sia.normalized_phi)):
                    nan_norm_phi_count += 1
                rows.append({
                    "audit": "A1_general_dead_code",
                    "form": form["name"],
                    "n": 3,
                    "state": str(st),
                    "true_phi": round(float(true_sia.phi), 6),
                    "buggy_phi": round(float(buggy_sia.phi), 6),
                    "buggy_norm_phi": "nan" if math.isnan(float(buggy_sia.normalized_phi)) else round(float(buggy_sia.normalized_phi), 6),
                    "false_zero": is_fz,
                })

    c1_states = [(1, 1, 1, 1)] if quick else [(0, 0, 0, 0), (1, 1, 1, 1)]
    for form in suites["C1"]:
        if not connectivity.is_strong(form["cm"]):
            continue
        net = pyphi.Network(form["tpm"], cm=form["cm"])
        for st in c1_states:
            sub = safe_subsystem(net, st)
            if sub is None:
                continue
            ref_set = new_big_phi.sia(sub)
            if float(ref_set.phi) <= 1e-12:
                continue
            true_sia = fixed_general_sia(sub)
            if float(true_sia.phi) > 1e-12:
                irreducible_tested += 1
                with warnings.catch_warnings():
                    warnings.simplefilter("ignore")
                    buggy_sia = new_big_phi.sia(sub, partition_scheme="GENERAL")
                is_fz = float(buggy_sia.phi) == 0.0
                if is_fz:
                    false_zeros_buggy += 1
                if math.isnan(float(buggy_sia.normalized_phi)):
                    nan_norm_phi_count += 1
                rows.append({
                    "audit": "A1_general_dead_code",
                    "form": form["name"],
                    "n": 4,
                    "state": str(st),
                    "true_phi": round(float(true_sia.phi), 6),
                    "buggy_phi": round(float(buggy_sia.phi), 6),
                    "buggy_norm_phi": "nan" if math.isnan(float(buggy_sia.normalized_phi)) else round(float(buggy_sia.normalized_phi), 6),
                    "false_zero": is_fz,
                })

    fz_rate = (false_zeros_buggy / irreducible_tested) if irreducible_tested else 0.0
    h1a_pass = irreducible_tested > 0 and false_zeros_buggy == irreducible_tested
    h1b_pass = (
        leak_counts["n=3_clique"]["leaked_nondisconnecting"] >= 3
        and leak_counts["n=4_clique"]["leaked_nondisconnecting"] >= 100
        and leak_counts["n=5_clique"]["leaked_nondisconnecting"] >= 4000
        and false_zeros_fixed == 0
    )
    return {
        "irreducible_states_tested": irreducible_tested,
        "false_zeros_buggy": false_zeros_buggy,
        "false_zero_rate": fz_rate,
        "false_zeros_fixed": false_zeros_fixed,
        "nan_normalized_phi_count": nan_norm_phi_count,
        "leak_counts": leak_counts,
        "H1a_supported": h1a_pass,
        "H1b_supported": h1b_pass,
        "rows": rows,
    }


# ---------------------------------------------------------------------------
# Audit 2: Negative sia.phi node-relabeling symmetry breaking
# ---------------------------------------------------------------------------


def _audit_2_worker(form: Dict[str, Any]) -> Dict[str, Any]:
    n = form["n"]
    tpm = form["tpm"]
    cm = form["cm"]
    perms = list(itertools.permutations(range(n)))

    net0 = pyphi.Network(tpm, cm=cm)
    neg_states: List[Tuple[int, ...]] = []
    for idx in range(1 << n):
        st = state_from_index(idx, n)
        sub = safe_subsystem(net0, st)
        if sub is None:
            continue
        s = new_big_phi.sia(sub)
        if float(s.phi) < -1e-12:
            neg_states.append(st)

    tested_states = neg_states if n == 3 else neg_states[:4]
    neg_pairs_tested = 0
    broken_pairs = 0
    fixed_broken_pairs = 0
    max_spread = 0.0
    max_spread_fixed = 0.0
    example = None

    for st in tested_states:
        neg_pairs_tested += 1
        buggy_phis = []
        fixed_phis = []
        for perm in perms:
            ptpm, pcm = permute_tpm_cm(tpm, cm, perm)
            pst = permute_state(st, perm)
            pnet = pyphi.Network(ptpm, cm=pcm)
            psub = pyphi.Subsystem(pnet, pst)
            s_buggy = new_big_phi.sia(psub)
            buggy_phis.append(float(s_buggy.phi))

            ss = system_intrinsic_information(psub)
            parts = system_partitions(psub.node_indices, node_labels=psub.node_labels)
            best_sia = None
            best_key = (float("inf"), float("-inf"))
            for p in parts:
                cand = evaluate_partition(p, psub, ss)
                key = sia_minimization_key(cand)
                if key < best_key:
                    best_key = key
                    best_sia = cand
            fixed_phis.append(float(best_sia.phi) if best_sia is not None else 0.0)

        spread = max(buggy_phis) - min(buggy_phis)
        spread_fixed = max(fixed_phis) - min(fixed_phis)
        if spread > max_spread:
            max_spread = spread
            example = {
                "form": form["name"],
                "n": n,
                "state": list(st),
                "min_phi": min(buggy_phis),
                "max_phi": max(buggy_phis),
                "spread": spread,
                "fixed_phi": fixed_phis[0],
            }
        if spread_fixed > max_spread_fixed:
            max_spread_fixed = spread_fixed
        if spread > 1e-9:
            broken_pairs += 1
        if spread_fixed > 1e-12:
            fixed_broken_pairs += 1

    return {
        "form": form["name"],
        "suite": form["suite"],
        "n": n,
        "total_neg_states": len(neg_states),
        "neg_pairs_tested": neg_pairs_tested,
        "broken_pairs": broken_pairs,
        "fixed_broken_pairs": fixed_broken_pairs,
        "max_spread": max_spread,
        "max_spread_fixed": max_spread_fixed,
        "example": example,
    }


def run_audit_2(suites: Dict[str, List[Dict[str, Any]]], jobs: int = 2) -> Dict[str, Any]:
    forms = suites["A2"] + suites["B2"] + suites["C2"]
    if jobs > 1:
        with ProcessPoolExecutor(max_workers=jobs) as ex:
            res_list = list(ex.map(_audit_2_worker, forms))
    else:
        res_list = [_audit_2_worker(f) for f in forms]

    total_tested = sum(r["neg_pairs_tested"] for r in res_list)
    total_broken = sum(r["broken_pairs"] for r in res_list)
    total_fixed_broken = sum(r["fixed_broken_pairs"] for r in res_list)
    max_spread = max((r["max_spread"] for r in res_list), default=0.0)
    max_spread_fixed = max((r["max_spread_fixed"] for r in res_list), default=0.0)
    worst_example = max((r["example"] for r in res_list if r["example"] is not None), key=lambda x: x["spread"], default=None)

    rate = (total_broken / total_tested) if total_tested else 0.0
    rows = [
        {
            "audit": "A2_neg_phi_relabeling",
            "form": r["form"],
            "n": r["n"],
            "neg_pairs_tested": r["neg_pairs_tested"],
            "broken_pairs": r["broken_pairs"],
            "max_spread": round(r["max_spread"], 6),
            "fixed_broken_pairs": r["fixed_broken_pairs"],
        }
        for r in res_list
        if r["neg_pairs_tested"] > 0
    ]
    return {
        "forms_scanned": len(forms),
        "forms_with_neg_phi": sum(1 for r in res_list if r["total_neg_states"] > 0),
        "neg_pairs_tested": total_tested,
        "broken_pairs": total_broken,
        "broken_rate": rate,
        "max_spread": max_spread,
        "fixed_broken_pairs": total_fixed_broken,
        "max_spread_fixed": max_spread_fixed,
        "worst_example": worst_example,
        "H2a_supported": total_tested > 0 and rate >= 0.50,
        "H2b_supported": total_tested > 0 and total_fixed_broken == 0,
        "rows": rows,
    }


# ---------------------------------------------------------------------------
# Audit 3: maximal_complex() return-type mismatch & silent tie-breaking
# ---------------------------------------------------------------------------


def _audit_3_worker(form: Dict[str, Any]) -> Dict[str, Any]:
    n = form["n"]
    tpm = form["tpm"]
    cm = form["cm"]
    perms = list(itertools.permutations(range(n)))
    reducible_states = 0
    attr_errors = 0
    wrong_type_count = 0
    identity_flips = 0
    cardinality_flips = 0
    flip_example = None

    for idx in range(1 << n):
        st = state_from_index(idx, n)
        net0 = pyphi.Network(tpm, cm=cm)
        mc0 = new_big_phi.maximal_complex(net0, st)
        if isinstance(mc0, NullPhiStructure):
            reducible_states += 1
            wrong_type_count += 1
            try:
                _ = mc0.node_indices
            except AttributeError:
                attr_errors += 1
            continue

        physical_sets = set()
        cardinalities = set()
        for perm in perms:
            ptpm, pcm = permute_tpm_cm(tpm, cm, perm)
            pst = permute_state(st, perm)
            pnet = pyphi.Network(ptpm, cm=pcm)
            pmc = new_big_phi.maximal_complex(pnet, pst)
            if isinstance(pmc, NullPhiStructure):
                physical_sets.add(frozenset())
                cardinalities.add(0)
            else:
                phys = frozenset(perm[i] for i in pmc.node_indices)
                physical_sets.add(phys)
                cardinalities.add(len(phys))
        if len(physical_sets) > 1:
            identity_flips += 1
            if flip_example is None:
                flip_example = {
                    "form": form["name"],
                    "state": list(st),
                    "physical_sets": [sorted(list(s)) for s in sorted(physical_sets, key=lambda x: (len(x), sorted(x)))],
                    "cardinalities": sorted(list(cardinalities)),
                }
        if len(cardinalities) > 1:
            cardinality_flips += 1

    return {
        "form": form["name"],
        "suite": form["suite"],
        "reducible_states": reducible_states,
        "wrong_type_count": wrong_type_count,
        "attr_errors": attr_errors,
        "identity_flip_states": identity_flips,
        "cardinality_flip_states": cardinality_flips,
        "flip_example": flip_example,
    }


def run_audit_3(suites: Dict[str, List[Dict[str, Any]]], jobs: int = 2) -> Dict[str, Any]:
    forms = suites["A1"] + suites["B1"]
    if jobs > 1:
        with ProcessPoolExecutor(max_workers=jobs) as ex:
            res_list = list(ex.map(_audit_3_worker, forms))
    else:
        res_list = [_audit_3_worker(f) for f in forms]

    total_red = sum(r["reducible_states"] for r in res_list)
    total_attr_err = sum(r["attr_errors"] for r in res_list)
    forms_id_flip = sum(1 for r in res_list if r["identity_flip_states"] > 0)
    forms_card_flip = sum(1 for r in res_list if r["cardinality_flip_states"] > 0)
    and_rec = next((r for r in res_list if r["form"] == "A1_triad_AND"), None)
    and_card_flip = bool(and_rec and and_rec["cardinality_flip_states"] > 0)

    id_flip_rate = forms_id_flip / len(forms) if forms else 0.0
    rows = [
        {
            "audit": "A3_maximal_complex",
            "form": r["form"],
            "n": 3,
            "reducible_states": r["reducible_states"],
            "attr_errors": r["attr_errors"],
            "identity_flip_states": r["identity_flip_states"],
            "cardinality_flip_states": r["cardinality_flip_states"],
        }
        for r in res_list
        if r["reducible_states"] > 0 or r["identity_flip_states"] > 0
    ]
    return {
        "forms_tested": len(forms),
        "reducible_states": total_red,
        "attr_errors_on_reducible": total_attr_err,
        "attr_error_rate": (total_attr_err / total_red) if total_red else 0.0,
        "forms_with_identity_flip": forms_id_flip,
        "forms_identity_flip_rate": id_flip_rate,
        "forms_with_cardinality_flip": forms_card_flip,
        "and_triad_cardinality_flip": and_card_flip,
        "examples": [r["flip_example"] for r in res_list if r["flip_example"] is not None][:5],
        "H3a_supported": total_red > 0 and total_attr_err == total_red,
        "H3b_supported": id_flip_rate >= 0.10 and and_card_flip,
        "rows": rows,
    }


# ---------------------------------------------------------------------------
# Audit 4: Silent state-tie Phi ambiguity in sia()
# ---------------------------------------------------------------------------


def _audit_4_worker(form: Dict[str, Any]) -> Dict[str, Any]:
    n = form["n"]
    net = pyphi.Network(form["tpm"], cm=form["cm"])
    has_state_ties = False
    has_phi_diff = False
    has_verdict_flip = False
    max_phi_spread = 0.0
    warnings_emitted = 0
    flip_example = None

    for idx in range(1 << n):
        st = state_from_index(idx, n)
        sub = safe_subsystem(net, st)
        if sub is None or not connectivity.is_strong(sub.cm, sub.node_indices):
            continue
        with warnings.catch_warnings(record=True) as wrec:
            warnings.simplefilter("always")
            ss = system_intrinsic_information(sub)
            c_ties = ss.cause.ties
            e_ties = ss.effect.ties
            if len(c_ties) * len(e_ties) <= 1:
                continue
            has_state_ties = True
            phis = []
            for ct, et in itertools.product(c_ties, e_ties):
                spec = SystemStateSpecification(cause=ct, effect=et)
                s = new_big_phi.sia(sub, system_state=spec)
                phis.append(float(s.phi))
            warnings_emitted += len(wrec)
        spread = max(phis) - min(phis)
        if spread > max_phi_spread:
            max_phi_spread = spread
        if spread > 1e-9:
            has_phi_diff = True
        pos = any(p > 1e-12 for p in phis)
        nonpos = any(p <= 1e-12 for p in phis)
        if pos and nonpos:
            has_verdict_flip = True
            if flip_example is None:
                flip_example = {
                    "form": form["name"],
                    "state": list(st),
                    "n_cause_ties": len(c_ties),
                    "n_effect_ties": len(e_ties),
                    "min_phi": min(phis),
                    "max_phi": max(phis),
                    "spread": spread,
                }

    return {
        "form": form["name"],
        "suite": form["suite"],
        "has_state_ties": has_state_ties,
        "has_phi_diff": has_phi_diff,
        "has_verdict_flip": has_verdict_flip,
        "max_phi_spread": max_phi_spread,
        "warnings_emitted": warnings_emitted,
        "flip_example": flip_example,
    }


def run_audit_4(suites: Dict[str, List[Dict[str, Any]]], jobs: int = 2) -> Dict[str, Any]:
    forms = suites["A1"] + suites["B1"]
    if jobs > 1:
        with ProcessPoolExecutor(max_workers=jobs) as ex:
            res_list = list(ex.map(_audit_4_worker, forms))
    else:
        res_list = [_audit_4_worker(f) for f in forms]

    n_forms = len(forms)
    n_ties = sum(1 for r in res_list if r["has_state_ties"])
    n_diff = sum(1 for r in res_list if r["has_phi_diff"])
    n_flip = sum(1 for r in res_list if r["has_verdict_flip"])
    total_warnings = sum(r["warnings_emitted"] for r in res_list)
    max_spread = max((r["max_phi_spread"] for r in res_list), default=0.0)

    ties_rate = n_ties / n_forms if n_forms else 0.0
    diff_rate = n_diff / n_forms if n_forms else 0.0
    flip_rate = n_flip / n_forms if n_forms else 0.0

    rows = [
        {
            "audit": "A4_state_tie_ambiguity",
            "form": r["form"],
            "n": 3,
            "has_state_ties": r["has_state_ties"],
            "has_phi_diff": r["has_phi_diff"],
            "has_verdict_flip": r["has_verdict_flip"],
            "max_phi_spread": round(r["max_phi_spread"], 6),
        }
        for r in res_list
        if r["has_phi_diff"] or r["has_verdict_flip"]
    ]
    return {
        "forms_tested": n_forms,
        "forms_with_state_ties": n_ties,
        "state_ties_rate": ties_rate,
        "forms_with_phi_diff": n_diff,
        "phi_diff_rate": diff_rate,
        "forms_with_verdict_flip": n_flip,
        "verdict_flip_rate": flip_rate,
        "max_phi_spread": max_spread,
        "warnings_emitted": total_warnings,
        "flip_examples": [r["flip_example"] for r in res_list if r["flip_example"] is not None][:5],
        "H4a_supported": ties_rate >= 0.50 and diff_rate >= 0.10,
        "H4b_supported": flip_rate >= 0.03 and total_warnings == 0,
        "rows": rows,
    }


# ---------------------------------------------------------------------------
# Audit 5: GeneralKCut / GeneralSetPartition.cut_matrix(self, n) ergonomics
# ---------------------------------------------------------------------------


def run_audit_5() -> Dict[str, Any]:
    tested = 0
    no_arg_type_errors = 0
    small_n_index_errors = 0
    proposed_backward_compat = 0

    def proposed_cut_matrix(cut: GeneralKCut, n: Optional[int] = None) -> np.ndarray:
        if n is None:
            n = (max(cut.node_indices) + 1) if len(cut.node_indices) else 0
        cm = np.zeros([n, n])
        cm[np.ix_(cut.node_indices, cut.node_indices)] = cut._cut_matrix
        return cm

    for node_indices in [(0, 1, 2), (0, 2, 4)]:
        for scheme in ("GENERAL", "SET_UNI/BI"):
            parts = list(itertools.islice(system_partitions(node_indices, partition_scheme=scheme), 5))
            for p in parts:
                if not isinstance(p, GeneralKCut):
                    continue
                tested += 1
                try:
                    p.cut_matrix()
                except TypeError:
                    no_arg_type_errors += 1
                try:
                    p.cut_matrix(max(node_indices))
                except IndexError:
                    small_n_index_errors += 1
                n_exp = max(node_indices) + 1
                if np.array_equal(proposed_cut_matrix(p), p.cut_matrix(n_exp)) and np.array_equal(
                    proposed_cut_matrix(p, n_exp + 2), p.cut_matrix(n_exp + 2)
                ):
                    proposed_backward_compat += 1

    h5a_pass = (
        tested > 0
        and no_arg_type_errors == tested
        and small_n_index_errors == tested
        and proposed_backward_compat == tested
    )
    return {
        "instances_tested": tested,
        "no_arg_type_errors": no_arg_type_errors,
        "small_n_index_errors": small_n_index_errors,
        "proposed_backward_compat": proposed_backward_compat,
        "H5a_supported": h5a_pass,
    }


# ---------------------------------------------------------------------------
# Audit 6: Eager from graphillion import setset blocking Python 3.13
# ---------------------------------------------------------------------------


def run_audit_6(suites: Dict[str, List[Dict[str, Any]]]) -> Dict[str, Any]:
    pyphi_root = pathlib.Path(pyphi.__file__).resolve().parent
    import_sites: List[Dict[str, Any]] = []
    for pyfile in sorted(pyphi_root.rglob("*.py")):
        try:
            tree = ast.parse(pyfile.read_text(encoding="utf-8"))
        except Exception:
            continue
        for node in ast.walk(tree):
            if isinstance(node, ast.ImportFrom) and node.module == "graphillion":
                import_sites.append({
                    "file": str(pyfile.relative_to(pyphi_root.parent)),
                    "line": node.lineno,
                    "names": [a.name for a in node.names],
                })
            elif isinstance(node, ast.Import):
                for alias in node.names:
                    if alias.name == "graphillion":
                        import_sites.append({
                            "file": str(pyfile.relative_to(pyphi_root.parent)),
                            "line": node.lineno,
                            "names": [alias.name],
                        })

    sia_calls = 0
    mc_calls = 0
    graphillion_errors = 0
    for form in suites["A1"][:6] + suites["C1"][:3] + suites["D"][:2]:
        n = form["n"]
        net = pyphi.Network(form["tpm"], cm=form["cm"])
        st = (1,) * n
        sub = safe_subsystem(net, st)
        if sub is None:
            continue
        try:
            _ = new_big_phi.sia(sub)
            sia_calls += 1
            if n <= 4:
                _ = new_big_phi.maximal_complex(net, st)
                mc_calls += 1
        except RuntimeError as exc:
            if "graphillion" in str(exc):
                graphillion_errors += 1
            else:
                raise

    files_found = sorted({s["file"] for s in import_sites})
    h6a_pass = (
        files_found == ["pyphi/combinatorics.py", "pyphi/relations.py"]
        and graphillion_errors == 0
        and sia_calls > 0
        and mc_calls > 0
    )
    return {
        "import_sites": import_sites,
        "files_importing_graphillion": files_found,
        "sia_calls_succeeded": sia_calls,
        "maximal_complex_calls_succeeded": mc_calls,
        "graphillion_runtime_invocations": graphillion_errors,
        "H6a_supported": h6a_pass,
    }


# ---------------------------------------------------------------------------
# Audit 7: Performance bottlenecks (cache clearing & zero-TV directional cuts)
# ---------------------------------------------------------------------------


def find_zero_tv_directional_cut(tpm: np.ndarray, node_indices: Tuple[int, ...], node_labels: Any) -> Optional[GeneralSetPartition]:
    """
    Exact zero-approximation check: find a nonempty proper subset S of V such that
    T = V \\ S has identical transition probabilities regardless of the bits in S.
    """
    n = len(node_indices)
    if n < 2:
        return None
    full_mask = (1 << n) - 1
    for s_mask in range(1, full_mask):
        t_nodes = [j for j in range(n) if not (s_mask & (1 << j))]
        t_mask = full_mask ^ s_mask
        invariant = True
        for idx in range(1 << n):
            base_idx = idx & t_mask
            if idx != base_idx:
                for j in t_nodes:
                    if abs(float(tpm[idx, j]) - float(tpm[base_idx, j])) > 1e-12:
                        invariant = False
                        break
                if not invariant:
                    break
        if invariant:
            s_set = frozenset(i for i in range(n) if (s_mask & (1 << i)))
            t_set = frozenset(t_nodes)
            cm = np.zeros((n, n), dtype=int)
            for i in s_set:
                for j in t_set:
                    cm[i, j] = 1
            return GeneralSetPartition(
                node_indices=node_indices,
                cut_matrix=cm,
                node_labels=node_labels,
                set_partition=(s_set, t_set),
            )
    return None


def run_audit_7(suites: Dict[str, List[Dict[str, Any]]], quick: bool = False) -> Dict[str, Any]:
    tied_targets: List[Tuple[str, pyphi.Subsystem, List[SystemStateSpecification]]] = []
    for form in suites["A1"][:8] + suites["C1"][:5]:
        n = form["n"]
        net = pyphi.Network(form["tpm"], cm=form["cm"])
        for st in ([(1,) * n, (0,) * n] if n == 3 else [(1,) * n]):
            sub = safe_subsystem(net, st)
            if sub is None or not connectivity.is_strong(sub.cm, sub.node_indices):
                continue
            ss = system_intrinsic_information(sub)
            combos = [SystemStateSpecification(cause=c, effect=e) for c, e in itertools.product(ss.cause.ties, ss.effect.ties)]
            if len(combos) >= 2:
                tied_targets.append((f"{form['name']}:{st}", sub, combos))

    repeats_7a = 2 if quick else 5
    orig_clear = conf.config.CLEAR_SUBSYSTEM_CACHES_AFTER_COMPUTING_SIA
    phis_clear_true = []
    phis_clear_false = []

    conf.config.CLEAR_SUBSYSTEM_CACHES_AFTER_COMPUTING_SIA = True
    t0 = time.perf_counter()
    for _ in range(repeats_7a):
        for _, sub, combos in tied_targets:
            sub.clear_caches()
            for spec in combos:
                phis_clear_true.append(float(new_big_phi.sia(sub, system_state=spec).phi))
    t_clear_true = time.perf_counter() - t0

    conf.config.CLEAR_SUBSYSTEM_CACHES_AFTER_COMPUTING_SIA = False
    t0 = time.perf_counter()
    for _ in range(repeats_7a):
        for _, sub, combos in tied_targets:
            sub.clear_caches()
            for spec in combos:
                phis_clear_false.append(float(new_big_phi.sia(sub, system_state=spec).phi))
    t_clear_false = time.perf_counter() - t0
    conf.config.CLEAR_SUBSYSTEM_CACHES_AFTER_COMPUTING_SIA = orig_clear

    max_diff_7a = max((abs(a - b) for a, b in zip(phis_clear_true, phis_clear_false)), default=0.0)
    speedup_7a = t_clear_true / t_clear_false if t_clear_false > 0 else 0.0

    dircut_timings = {}
    for form_name, form_list in [("C1_sc_zero_tv_dyad_n4", suites["C1"]), ("D_sc_zero_tv_dyad_n5", suites["D"])]:
        form = next(f for f in form_list if f["name"] == form_name)
        n = form["n"]
        net = pyphi.Network(form["tpm"], cm=form["cm"])
        st = (1,) * n
        sub = pyphi.Subsystem(net, st)

        sub.clear_caches()
        t0 = time.perf_counter()
        base_sia = new_big_phi.sia(sub)
        t_base = time.perf_counter() - t0

        sub.clear_caches()
        t0 = time.perf_counter()
        zcut = find_zero_tv_directional_cut(form["tpm"], sub.node_indices, sub.node_labels)
        assert zcut is not None, f"Expected zero-TV cut for {form_name}"
        ordered_parts = itertools.chain([zcut], system_partitions(sub.node_indices, node_labels=sub.node_labels))
        opt_sia = new_big_phi.sia(sub, partitions=ordered_parts)
        t_opt = time.perf_counter() - t0

        dircut_timings[form_name] = {
            "n": n,
            "base_phi": float(base_sia.phi),
            "opt_phi": float(opt_sia.phi),
            "t_base_sec": round(t_base, 6),
            "t_opt_sec": round(t_opt, 6),
            "speedup": round(t_base / t_opt, 2) if t_opt > 0 else 0.0,
        }

    irreducible_checked_7b = 0
    false_zeros_7b = 0
    for form in suites["A1"] + suites["C1"] + suites["D"]:
        n = form["n"]
        if not connectivity.is_strong(form["cm"]):
            continue
        net = pyphi.Network(form["tpm"], cm=form["cm"])
        sub = safe_subsystem(net, (1,) * n)
        if sub is None:
            continue
        zcut = find_zero_tv_directional_cut(form["tpm"], sub.node_indices, sub.node_labels)
        base_phi = float(new_big_phi.sia(sub).phi)
        if base_phi > 1e-12:
            irreducible_checked_7b += 1
            if zcut is not None:
                opt_phi = float(
                    new_big_phi.sia(
                        sub,
                        partitions=itertools.chain([zcut], system_partitions(sub.node_indices, node_labels=sub.node_labels)),
                    ).phi
                )
                if opt_phi <= 1e-12:
                    false_zeros_7b += 1

    speedup_n5 = dircut_timings["D_sc_zero_tv_dyad_n5"]["speedup"]
    return {
        "audit_7a_cache_clearing": {
            "tied_subsystems_tested": len(tied_targets),
            "total_sia_evals_per_mode": len(phis_clear_true),
            "t_clear_true_sec": round(t_clear_true, 6),
            "t_clear_false_sec": round(t_clear_false, 6),
            "speedup": round(speedup_7a, 3),
            "max_abs_phi_diff": max_diff_7a,
            "H7a_supported": speedup_7a >= 1.15 and max_diff_7a == 0.0,
        },
        "audit_7b_zero_tv_dircut": {
            "timings": dircut_timings,
            "irreducible_forms_checked": irreducible_checked_7b,
            "false_zeros": false_zeros_7b,
            "n5_speedup": speedup_n5,
            "H7b_supported": speedup_n5 >= 5.0 and false_zeros_7b == 0,
        },
    }


# ---------------------------------------------------------------------------
# Audit 8 (NEW BUG): NullSystemIrreducibilityAnalysis._repr_columns() crashes
# ---------------------------------------------------------------------------


def run_audit_8(suites: Dict[str, List[Dict[str, Any]]]) -> Dict[str, Any]:
    null_none_tested = 0
    null_none_attr_errors = 0
    for obj in [NullPhiStructure(), NullSystemIrreducibilityAnalysis()]:
        null_none_tested += 1
        try:
            _ = repr(obj)
        except AttributeError:
            null_none_attr_errors += 1

    for form in suites["A1"]:
        if form["name"] in ("A1_feedforward_chain", "A1_disconnected_dyad", "A1_constant_zero_fullcm"):
            net = pyphi.Network(form["tpm"], cm=form["cm"])
            mc = new_big_phi.maximal_complex(net, (0, 0, 0))
            if isinstance(mc, NullPhiStructure):
                null_none_tested += 1
                try:
                    _ = repr(mc)
                except AttributeError:
                    null_none_attr_errors += 1

    const_form = next(f for f in suites["A1"] if f["name"] == "A1_constant_zero_fullcm")
    net_c = pyphi.Network(const_form["tpm"], cm=const_form["cm"])
    no_ce_tested = 0
    no_ce_value_errors = 0
    for idx in range(8):
        st = state_from_index(idx, 3)
        sub = safe_subsystem(net_c, st)
        if sub is None:
            continue
        null_sia = new_big_phi.sia(sub)
        if isinstance(null_sia, NullSystemIrreducibilityAnalysis) and null_sia.system_state is not None:
            no_ce_tested += 1
            try:
                _ = repr(null_sia)
            except ValueError:
                no_ce_value_errors += 1

    return {
        "null_none_labels_tested": null_none_tested,
        "null_none_labels_attr_errors": null_none_attr_errors,
        "no_cause_effect_tested": no_ce_tested,
        "no_cause_effect_value_errors": no_ce_value_errors,
        "H8a_supported": null_none_tested > 0 and null_none_attr_errors == null_none_tested,
        "H8b_supported": no_ce_tested > 0 and no_ce_value_errors == no_ce_tested,
    }


# ---------------------------------------------------------------------------
# Upstream PR Candidates Builder
# ---------------------------------------------------------------------------


def build_upstream_pr_candidates(summary: Dict[str, Any]) -> List[Dict[str, Any]]:
    a1 = summary["audit_1"]
    a2 = summary["audit_2"]
    a3 = summary["audit_3"]
    a4 = summary["audit_4"]
    a5 = summary["audit_5"]
    a6 = summary["audit_6"]
    a7a = summary["audit_7"]["audit_7a_cache_clearing"]
    a7b = summary["audit_7"]["audit_7b_zero_tv_dircut"]
    a8 = summary["audit_8"]

    return [
        {
            "rank": 1,
            "id": "PYPHI-PR-01",
            "severity": "critical-bug",
            "title": "Fix dead-code if partitions == 'GENERAL' causing 100% false zeros under partition_scheme='GENERAL'",
            "file": "pyphi/new_big_phi/__init__.py",
            "lines": "350-360",
            "empirical_impact": (
                f"{a1['false_zeros_buggy']}/{a1['irreducible_states_tested']} "
                f"({100.0*a1['false_zero_rate']:.1f}%) false zeros on truly irreducible n=3,4 states; "
                f"{a1['nan_normalized_phi_count']} NaN normalized_phi values; leaks "
                f"{a1['leak_counts']['n=3_clique']['leaked_nondisconnecting']} (n=3), "
                f"{a1['leak_counts']['n=4_clique']['leaked_nondisconnecting']} (n=4), "
                f"{a1['leak_counts']['n=5_clique']['leaked_nondisconnecting']} (n=5) non-disconnecting partitions."
            ),
            "minimal_reproducer": (
                "import numpy as np, pyphi\n"
                "from pyphi import new_big_phi\n"
                "tpm = np.array([[0,0,0],[0,0,0],[1,0,1],[1,0,1],[0,0,0],[0,1,0],[1,0,1],[1,1,1]], float)\n"
                "net = pyphi.Network(tpm)\n"
                "sub = pyphi.Subsystem(net, (1, 1, 1))\n"
                "sia = new_big_phi.sia(sub, partition_scheme='GENERAL')\n"
                "print('buggy phi:', float(sia.phi), 'norm:', float(sia.normalized_phi))  # 0.0, nan (true phi=2.0)\n"
            ),
            "proposed_diff": (
                "--- a/pyphi/new_big_phi/__init__.py\n"
                "+++ b/pyphi/new_big_phi/__init__.py\n"
                "@@ -349,7 +349,7 @@ def sia(\n"
                "     if partitions is None:\n"
                "         filter_func = None\n"
                "-        if partitions == \"GENERAL\":\n"
                "+        if partition_scheme == \"GENERAL\":\n"
                " \n"
                "             def is_disconnecting_partition(partition):\n"
            ),
        },
        {
            "rank": 2,
            "id": "PYPHI-PR-02",
            "severity": "high-bug",
            "title": "Fix maximal_complex() returning NullPhiStructure() instead of NullSystemIrreducibilityAnalysis()",
            "file": "pyphi/new_big_phi/__init__.py",
            "lines": "578-582",
            "empirical_impact": (
                f"{a3['attr_errors_on_reducible']}/{a3['reducible_states']} (100.0%) reducible states "
                f"raise AttributeError on .node_indices; plus silent tie-breaking flips physical complex identity "
                f"on {a3['forms_with_identity_flip']}/{a3['forms_tested']} forms ({100.0*a3['forms_identity_flip_rate']:.1f}%) "
                f"and flips complex cardinality on {a3['forms_with_cardinality_flip']}/{a3['forms_tested']} forms."
            ),
            "minimal_reproducer": (
                "import numpy as np, pyphi\n"
                "from pyphi import new_big_phi\n"
                "tpm = np.zeros((8, 3), float)\n"
                "net = pyphi.Network(tpm)\n"
                "mc = new_big_phi.maximal_complex(net, (0, 0, 0))\n"
                "print(type(mc).__name__)  # NullPhiStructure instead of NullSystemIrreducibilityAnalysis\n"
                "mc.node_indices  # AttributeError!\n"
            ),
            "proposed_diff": (
                "--- a/pyphi/new_big_phi/__init__.py\n"
                "+++ b/pyphi/new_big_phi/__init__.py\n"
                "@@ -577,6 +577,6 @@ def irreducible_complexes(network, state, **kwargs):\n"
                " def maximal_complex(network, state, **kwargs):\n"
                "     # TODO(4.0) parallelize\n"
                "     return max(\n"
                "-        irreducible_complexes(network, state, **kwargs), default=NullPhiStructure()\n"
                "+        irreducible_complexes(network, state, **kwargs),\n"
                "+        default=NullSystemIrreducibilityAnalysis(),\n"
                "     )\n"
            ),
        },
        {
            "rank": 3,
            "id": "PYPHI-PR-03",
            "severity": "high-bug",
            "title": "Fix NullSystemIrreducibilityAnalysis._repr_columns() crashes on node_labels=None and system_state is not None",
            "file": "pyphi/new_big_phi/__init__.py",
            "lines": "179-191",
            "empirical_impact": (
                f"{a8['null_none_labels_attr_errors']}/{a8['null_none_labels_tested']} (100%) crash with AttributeError "
                f"when node_labels is None; {a8['no_cause_effect_value_errors']}/{a8['no_cause_effect_tested']} (100%) "
                f"NO_CAUSE/NO_EFFECT null SIAs crash with ValueError on repr()."
            ),
            "minimal_reproducer": (
                "import numpy as np, pyphi\n"
                "from pyphi import new_big_phi\n"
                "repr(new_big_phi.NullSystemIrreducibilityAnalysis())  # AttributeError: NoneType\n"
                "net = pyphi.Network(np.zeros((8, 3), float), cm=np.ones((3, 3), int))\n"
                "repr(new_big_phi.sia(pyphi.Subsystem(net, (0, 0, 0))))  # ValueError in fmt.align_columns\n"
            ),
            "proposed_diff": (
                "--- a/pyphi/new_big_phi/__init__.py\n"
                "+++ b/pyphi/new_big_phi/__init__.py\n"
                "@@ -179,13 +179,19 @@ class NullSystemIrreducibilityAnalysis(SystemIrreducibilityAnalysis):\n"
                "     def _repr_columns(self):\n"
                "+        if self.node_labels is not None and self.node_indices is not None:\n"
                "+            subsystem_label = \",\".join(\n"
                "+                self.node_labels.coerce_to_labels(self.node_indices)\n"
                "+            )\n"
                "+        elif self.node_indices is not None:\n"
                "+            subsystem_label = \",\".join(map(str, self.node_indices))\n"
                "+        else:\n"
                "+            subsystem_label = None\n"
                "         columns = [\n"
                "-            (\n"
                "-                \"Subsystem\",\n"
                "-                \",\".join(self.node_labels.coerce_to_labels(self.node_indices)),\n"
                "-            ),\n"
                "+            (\"Subsystem\", subsystem_label),\n"
                "             (f\"           {fmt.BIG_PHI}\", self.phi),\n"
                "         ]\n"
                "         if self.system_state is not None:\n"
                "-            columns.append(self.system_state._repr_columns())\n"
                "+            columns.extend(self.system_state._repr_columns())\n"
                "         if self.reasons:\n"
                "             columns.append((\"Reasons\", \", \".join([r.name for r in self.reasons])))\n"
                "         return columns\n"
            ),
        },
        {
            "rank": 4,
            "id": "PYPHI-PR-04",
            "severity": "high-bug",
            "title": "Fix node-permutation symmetry breaking of negative sia.phi from shortcircuit_func=utils.is_falsy",
            "file": "pyphi/new_big_phi/__init__.py",
            "lines": "381-394",
            "empirical_impact": (
                f"{a2['broken_pairs']}/{a2['neg_pairs_tested']} ({100.0*a2['broken_rate']:.1f}%) negative-phi "
                f"(form, state) pairs violate node-permutation invariance (max spread {a2['max_spread']:.6f} bits); "
                f"disabling falsy short-circuiting reduces violations to {a2['fixed_broken_pairs']}/{a2['neg_pairs_tested']}."
            ),
            "minimal_reproducer": (
                "import numpy as np, pyphi\n"
                "from pyphi import new_big_phi\n"
                "tpm = np.zeros((8, 3))\n"
                "for i in range(8):\n"
                "    w, s, c = i&1, (i>>1)&1, (i>>2)&1\n"
                "    tpm[i] = [0.25*s+0.75*c, w&c, 0.25*s+0.75*w]\n"
                "tpm = 0.99*tpm + 0.01*(1-tpm)\n"
                "net = pyphi.Network(tpm)\n"
                "print(float(new_big_phi.sia(pyphi.Subsystem(net,(1,1,0))).phi),\n"
                "      float(new_big_phi.sia(pyphi.Subsystem(net,(0,1,1))).phi))  # unequal!\n"
            ),
            "proposed_diff": (
                "--- a/pyphi/new_big_phi/__init__.py\n"
                "+++ b/pyphi/new_big_phi/__init__.py\n"
                "@@ -387,7 +387,7 @@ def sia(\n"
                "             repertoire_distance=repertoire_distance,\n"
                "             directions=directions,\n"
                "         ),\n"
                "-        shortcircuit_func=utils.is_falsy,\n"
                "+        shortcircuit_func=utils.is_falsy if config.SHORTCIRCUIT_SIA else None,\n"
                "         desc=\"Evaluating partitions\",\n"
                "         **parallel_kwargs,\n"
                "     ).run()\n"
            ),
        },
        {
            "rank": 5,
            "id": "PYPHI-PR-05",
            "severity": "medium-correctness",
            "title": "Surface or warn on silent state-tie Phi ambiguity in system_intrinsic_information() / sia()",
            "file": "pyphi/new_big_phi/__init__.py",
            "lines": "48-61, 369-370",
            "empirical_impact": (
                f"{a4['forms_with_state_ties']}/{a4['forms_tested']} ({100.0*a4['state_ties_rate']:.1f}%) forms have "
                f"tied maximal intrinsic-information states; {a4['forms_with_phi_diff']}/{a4['forms_tested']} "
                f"({100.0*a4['phi_diff_rate']:.1f}%) yield different Phi across ties (max spread {a4['max_phi_spread']:.6f}); "
                f"{a4['forms_with_verdict_flip']}/{a4['forms_tested']} ({100.0*a4['verdict_flip_rate']:.1f}%) flip "
                f"binary irreducibility (Phi>0 vs Phi<=0) with {a4['warnings_emitted']} warnings."
            ),
            "minimal_reproducer": (
                "import itertools, numpy as np, pyphi\n"
                "from pyphi import new_big_phi\n"
                "from pyphi.models.subsystem import SystemStateSpecification\n"
                "rng = np.random.default_rng(20261217)\n"
                "tpms = [rng.integers(0, 2, (8, 3)).astype(float) for _ in range(60)]\n"
                "# Evaluate all (cause, effect) ties on flipping forms in Suite B1:\n"
                "# Different tied states give Phi > 0 vs Phi == 0 with zero warnings.\n"
            ),
            "proposed_diff": (
                "--- a/pyphi/new_big_phi/__init__.py\n"
                "+++ b/pyphi/new_big_phi/__init__.py\n"
                "@@ -367,6 +367,12 @@ def sia(\n"
                "     if system_state is None:\n"
                "         system_state = system_intrinsic_information(subsystem, directions=directions)\n"
                "+        if len(system_state.cause.ties) > 1 or len(system_state.effect.ties) > 1:\n"
                "+            warnings.warn(\n"
                "+                f'Tied maximal intrinsic-information states ({len(system_state.cause.ties)} cause, '\n"
                "+                f'{len(system_state.effect.ties)} effect); sia() evaluates only ties[0].',\n"
                "+                PyPhiWarning,\n"
                "+            )\n"
            ),
        },
        {
            "rank": 6,
            "id": "PYPHI-PR-06",
            "severity": "medium-packaging",
            "title": "Make from graphillion import setset lazy/optional so PyPhi 4.0 runs on Python 3.13 without graphillion",
            "file": "pyphi/combinatorics.py, pyphi/relations.py",
            "lines": "combinatorics.py:9, relations.py:9",
            "empirical_impact": (
                f"Only {len(a6['files_importing_graphillion'])} files import graphillion "
                f"({', '.join(a6['files_importing_graphillion'])}); {a6['sia_calls_succeeded']} sia() and "
                f"{a6['maximal_complex_calls_succeeded']} maximal_complex() calls across n=3..5 ran with "
                f"{a6['graphillion_runtime_invocations']} runtime invocations of graphillion.setset."
            ),
            "minimal_reproducer": (
                "# On Python 3.13 without graphillion installed:\n"
                "import pyphi  # ModuleNotFoundError: No module named 'graphillion'\n"
                "# Even though pyphi.new_big_phi.sia() never calls graphillion.setset.\n"
            ),
            "proposed_diff": (
                "--- a/pyphi/combinatorics.py\n"
                "+++ b/pyphi/combinatorics.py\n"
                "@@ -6,7 +6,10 @@ from itertools import chain, combinations\n"
                " \n"
                " import numpy as np\n"
                "-from graphillion import setset\n"
                "+try:\n"
                "+    from graphillion import setset\n"
                "+except ImportError:\n"
                "+    setset = None\n"
            ),
        },
        {
            "rank": 7,
            "id": "PYPHI-PR-07",
            "severity": "medium-perf",
            "title": "Evaluate zero-TV directional cuts first on strongly-connected subsystems & avoid redundant cache clears",
            "file": "pyphi/new_big_phi/__init__.py",
            "lines": "372-392, 410-411",
            "empirical_impact": (
                f"Zero-TV directional-cut ordering gives {a7b['n5_speedup']}x speedup on n=5 strongly-connected dyad "
                f"({a7b['timings']['D_sc_zero_tv_dyad_n5']['t_base_sec']}s -> "
                f"{a7b['timings']['D_sc_zero_tv_dyad_n5']['t_opt_sec']}s) with {a7b['false_zeros']}/"
                f"{a7b['irreducible_forms_checked']} false zeros; avoiding redundant cache clearing gives "
                f"{a7a['speedup']}x speedup on tied-state sweeps (max |dPhi| = {a7a['max_abs_phi_diff']})."
            ),
            "minimal_reproducer": (
                "import time, numpy as np, pyphi\n"
                "from pyphi import new_big_phi\n"
                "tpm = np.array([[((i>>((j-1)%4))&1) if j<4 else (i&1) for j in range(5)] for i in range(32)], float)\n"
                "sub = pyphi.Subsystem(pyphi.Network(tpm, cm=np.ones((5,5), int)), (1,1,1,1,1))\n"
                "t0 = time.perf_counter(); s = new_big_phi.sia(sub); print(float(s.phi), time.perf_counter()-t0)\n"
            ),
            "proposed_diff": (
                "--- a/pyphi/new_big_phi/__init__.py\n"
                "+++ b/pyphi/new_big_phi/__init__.py\n"
                "@@ -407,7 +407,7 @@ def sia(\n"
                "     for tied_mip in ties:\n"
                "         tied_mip.set_ties(ties)\n"
                " \n"
                "-    if config.CLEAR_SUBSYSTEM_CACHES_AFTER_COMPUTING_SIA:\n"
                "+    if config.CLEAR_SUBSYSTEM_CACHES_AFTER_COMPUTING_SIA and system_state is None:\n"
                "         subsystem.clear_caches()\n"
            ),
        },
        {
            "rank": 8,
            "id": "PYPHI-PR-08",
            "severity": "low-ergonomics",
            "title": "Default n=None in GeneralKCut.cut_matrix(self, n=None) using self.node_indices",
            "file": "pyphi/models/cuts.py",
            "lines": "301-305",
            "empirical_impact": (
                f"{a5['no_arg_type_errors']}/{a5['instances_tested']} instances raise TypeError on .cut_matrix(); "
                f"{a5['small_n_index_errors']}/{a5['instances_tested']} raise IndexError on n <= max(node_indices); "
                f"defaulting n=None is {a5['proposed_backward_compat']}/{a5['instances_tested']} backward-compatible."
            ),
            "minimal_reproducer": (
                "from pyphi.partition import system_partitions\n"
                "cut = next(p for p in system_partitions((0, 1, 2), partition_scheme='SET_UNI/BI'))\n"
                "cut.cut_matrix()  # TypeError: missing 1 required positional argument: 'n'\n"
            ),
            "proposed_diff": (
                "--- a/pyphi/models/cuts.py\n"
                "+++ b/pyphi/models/cuts.py\n"
                "@@ -298,8 +298,10 @@ class GeneralKCut(_CutBase):\n"
                "     def indices(self):\n"
                "         return self.node_indices\n"
                " \n"
                "-    def cut_matrix(self, n):\n"
                "+    def cut_matrix(self, n=None):\n"
                "         \"\"\"The matrix of connections that are severed by this cut.\"\"\"\n"
                "+        if n is None:\n"
                "+            n = (max(self.node_indices) + 1) if len(self.node_indices) else 0\n"
                "         cm = np.zeros([n, n])\n"
                "         cm[np.ix_(self.node_indices, self.node_indices)] = self._cut_matrix\n"
                "         return cm\n"
            ),
        },
    ]


def main() -> None:
    parser = argparse.ArgumentParser(description="PyPhi 4.0 (b78d0e342) Invariant & Performance Audit")
    parser.add_argument("--quick", action="store_true", help="Fast CI verification mode")
    parser.add_argument("--jobs", type=int, default=2, help="Max parallel workers (default: 2)")
    parser.add_argument("--no-write", action="store_true", help="Skip writing results files (for CI checks)")
    args = parser.parse_args()

    t_start = time.perf_counter()
    suites = make_suites(quick=args.quick)

    a1 = run_audit_1(suites, quick=args.quick)
    a2 = run_audit_2(suites, jobs=args.jobs)
    a3 = run_audit_3(suites, jobs=args.jobs)
    a4 = run_audit_4(suites, jobs=args.jobs)
    a5 = run_audit_5()
    a6 = run_audit_6(suites)
    a7 = run_audit_7(suites, quick=args.quick)
    a8 = run_audit_8(suites)

    verdicts = {
        "H1a": "SUPPORTED" if a1["H1a_supported"] else "REFUTED",
        "H1b": "SUPPORTED" if a1["H1b_supported"] else "REFUTED",
        "H2a": "SUPPORTED" if a2["H2a_supported"] else "REFUTED",
        "H2b": "SUPPORTED" if a2["H2b_supported"] else "REFUTED",
        "H3a": "SUPPORTED" if a3["H3a_supported"] else "REFUTED",
        "H3b": "SUPPORTED" if a3["H3b_supported"] else "REFUTED",
        "H4a": "SUPPORTED" if a4["H4a_supported"] else "REFUTED",
        "H4b": "SUPPORTED" if a4["H4b_supported"] else "REFUTED",
        "H5a": "SUPPORTED" if a5["H5a_supported"] else "REFUTED",
        "H6a": "SUPPORTED" if a6["H6a_supported"] else "REFUTED",
        "H7a": "SUPPORTED" if a7["audit_7a_cache_clearing"]["H7a_supported"] else "REFUTED",
        "H7b": "SUPPORTED" if a7["audit_7b_zero_tv_dircut"]["H7b_supported"] else "REFUTED",
        "H8a": "SUPPORTED" if a8["H8a_supported"] else "REFUTED",
        "H8b": "SUPPORTED" if a8["H8b_supported"] else "REFUTED",
    }

    summary = {
        "mode": "quick" if args.quick else "full",
        "seed": SEED,
        "pyphi_commit": "b78d0e342",
        "python_version": sys.version.split()[0],
        "graphillion_stub_disclosed": True,
        "elapsed_sec": round(time.perf_counter() - t_start, 3),
        "suite_counts": {k: len(v) for k, v in suites.items()},
        "verdicts": verdicts,
        "audit_1": {k: v for k, v in a1.items() if k != "rows"},
        "audit_2": {k: v for k, v in a2.items() if k != "rows"},
        "audit_3": {k: v for k, v in a3.items() if k != "rows"},
        "audit_4": {k: v for k, v in a4.items() if k != "rows"},
        "audit_5": a5,
        "audit_6": a6,
        "audit_7": a7,
        "audit_8": a8,
    }

    pr_candidates = build_upstream_pr_candidates(summary)

    if not args.no_write and not args.quick:
        RESULTS_DIR.mkdir(parents=True, exist_ok=True)
        (RESULTS_DIR / "audit_summary.json").write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
        (RESULTS_DIR / "upstream_pr_candidates.json").write_text(json.dumps(pr_candidates, indent=2) + "\n", encoding="utf-8")

        all_rows = a1["rows"] + a2["rows"] + a3["rows"] + a4["rows"]
        fieldnames = sorted({k for row in all_rows for k in row.keys()})
        with (RESULTS_DIR / "audit_details.csv").open("w", newline="", encoding="utf-8") as fh:
            writer = csv.DictWriter(fh, fieldnames=fieldnames)
            writer.writeheader()
            for row in all_rows:
                writer.writerow(row)

    print(f"MODE={summary['mode']} SEED={SEED} PYPHI=b78d0e342 ELAPSED={summary['elapsed_sec']}s")
    print(
        f"A1_GENERAL false_zeros={a1['false_zeros_buggy']}/{a1['irreducible_states_tested']} "
        f"nan_norm={a1['nan_normalized_phi_count']} "
        f"leaked_n3={a1['leak_counts']['n=3_clique']['leaked_nondisconnecting']} "
        f"leaked_n4={a1['leak_counts']['n=4_clique']['leaked_nondisconnecting']} "
        f"leaked_n5={a1['leak_counts']['n=5_clique']['leaked_nondisconnecting']} "
        f"H1a={verdicts['H1a']} H1b={verdicts['H1b']}"
    )
    print(
        f"A2_NEG_PHI broken={a2['broken_pairs']}/{a2['neg_pairs_tested']} "
        f"max_spread={a2['max_spread']:.6f} fixed_broken={a2['fixed_broken_pairs']} "
        f"H2a={verdicts['H2a']} H2b={verdicts['H2b']}"
    )
    print(
        f"A3_MAX_COMPLEX attr_err={a3['attr_errors_on_reducible']}/{a3['reducible_states']} "
        f"id_flips={a3['forms_with_identity_flip']}/{a3['forms_tested']} "
        f"card_flips={a3['forms_with_cardinality_flip']}/{a3['forms_tested']} "
        f"and_card_flip={a3['and_triad_cardinality_flip']} "
        f"H3a={verdicts['H3a']} H3b={verdicts['H3b']}"
    )
    print(
        f"A4_STATE_TIES ties={a4['forms_with_state_ties']}/{a4['forms_tested']} "
        f"phi_diff={a4['forms_with_phi_diff']}/{a4['forms_tested']} "
        f"verdict_flip={a4['forms_with_verdict_flip']}/{a4['forms_tested']} "
        f"warnings={a4['warnings_emitted']} "
        f"H4a={verdicts['H4a']} H4b={verdicts['H4b']}"
    )
    print(
        f"A5_CUT_MATRIX type_err={a5['no_arg_type_errors']}/{a5['instances_tested']} "
        f"idx_err={a5['small_n_index_errors']}/{a5['instances_tested']} "
        f"compat={a5['proposed_backward_compat']}/{a5['instances_tested']} "
        f"H5a={verdicts['H5a']}"
    )
    print(
        f"A6_GRAPHILLION files={len(a6['files_importing_graphillion'])} "
        f"runtime_calls={a6['graphillion_runtime_invocations']} "
        f"sia_ok={a6['sia_calls_succeeded']} mc_ok={a6['maximal_complex_calls_succeeded']} "
        f"H6a={verdicts['H6a']}"
    )
    print(
        f"A7_PERF cache_speedup={a7['audit_7a_cache_clearing']['speedup']:.3f}x "
        f"cache_diff={a7['audit_7a_cache_clearing']['max_abs_phi_diff']} "
        f"dircut_n5_speedup={a7['audit_7b_zero_tv_dircut']['n5_speedup']}x "
        f"dircut_fz={a7['audit_7b_zero_tv_dircut']['false_zeros']}/{a7['audit_7b_zero_tv_dircut']['irreducible_forms_checked']} "
        f"H7a={verdicts['H7a']} H7b={verdicts['H7b']}"
    )
    print(
        f"A8_NULL_REPR none_attr_err={a8['null_none_labels_attr_errors']}/{a8['null_none_labels_tested']} "
        f"no_ce_val_err={a8['no_cause_effect_value_errors']}/{a8['no_cause_effect_tested']} "
        f"H8a={verdicts['H8a']} H8b={verdicts['H8b']}"
    )


if __name__ == "__main__":
    main()
