#!/usr/bin/env python3
"""Human Pair Coalition vs. Competing Dual-AI Ensemble (n = 5) — Exact IIT 4.0 Study.

Nodes (H1, H2, A1, A2, O) = indices (0, 1, 2, 3, 4).
Evaluates exact pyphi.new_big_phi.sia() over all 26 multi-node subsets x 32 states
across 87 unique n = 5 networks (27 main-grid + 60 corner-noise), plus controls C1-C3
and an empirical PyPhi 4.0 upstream defect audit.
"""

from __future__ import annotations

import argparse
import hashlib
import inspect
import itertools
import json
import os
import pathlib
import pickle
import time
from concurrent.futures import ProcessPoolExecutor
from typing import Any

os.environ.setdefault("PYPHI_WELCOME_OFF", "yes")

import numpy as np
import pyphi
from pyphi import exceptions as pyphi_exc
from pyphi import new_big_phi, partition, tpm as pyphi_tpm
from pyphi.network import Network
from pyphi.subsystem import Subsystem

pyphi.config.PROGRESS_BARS = False
pyphi.config.PARALLEL = False

NODE_LABELS = ("H1", "H2", "A1", "A2", "O")
N_NODES = 5
ALL_STATES = tuple(
    tuple((idx >> i) & 1 for i in range(N_NODES)) for idx in range(1 << N_NODES)
)
MULTI_SUBSETS = tuple(
    comb
    for r in range(2, N_NODES + 1)
    for comb in itertools.combinations(range(N_NODES), r)
)
assert len(MULTI_SUBSETS) == 26

RULES = ("AND", "XOR", "MAJ")
COUPLING_GRID = (0.0, 0.5, 1.0)
CORNERS = ((0.0, 0.0), (1.0, 0.0), (0.0, 1.0), (1.0, 1.0))
NOISE_GRID = (0.0, 0.01, 0.05, 0.15, 0.30, 0.50)

SUBSET_KEY = lambda s: ",".join(NODE_LABELS[i] for i in s)
FULL5 = (0, 1, 2, 3, 4)
HUMAN_TRIAD = (0, 1, 4)
AI_TRIAD = (2, 3, 4)
HUMAN_PAIR = (0, 1)
AI_PAIR = (2, 3)


def g3(x: int, y: int, o: int, rule: str) -> int:
    s = x + y + o
    if rule == "AND":
        return 1 if s == 3 else 0
    if rule == "XOR":
        return s & 1
    if rule == "MAJ":
        return 1 if s >= 2 else 0
    raise ValueError(f"Unknown rule: {rule}")


def g4(h1: int, h2: int, a1: int, a2: int, rule: str) -> int:
    s = h1 + h2 + a1 + a2
    if rule == "AND":
        return 1 if s == 4 else 0
    if rule == "XOR":
        return s & 1
    if rule == "MAJ":
        return 1 if s >= 3 else 0
    raise ValueError(f"Unknown rule: {rule}")


def build_tpm_and_cm(
    p_h: float, p_a: float, rule: str, eps: float
) -> tuple[np.ndarray, np.ndarray]:
    """Build exact (32, 5) state-by-node TPM (little-endian state order) and (5, 5) analytic CM."""
    tpm = np.zeros((1 << N_NODES, N_NODES), dtype=np.float64)
    for idx, (h1, h2, a1, a2, o) in enumerate(ALL_STATES):
        q_h1 = (1.0 - p_h) * o + p_h * g3(h1, h2, o, rule)
        q_h2 = (1.0 - p_h) * o + p_h * g3(h2, h1, o, rule)
        q_a1 = (1.0 - p_a) * o + p_a * g3(a1, a2, o, rule)
        q_a2 = (1.0 - p_a) * o + p_a * g3(a2, a1, o, rule)
        q_o = float(g4(h1, h2, a1, a2, rule))
        qs = (q_h1, q_h2, q_a1, q_a2, q_o)
        for j, q in enumerate(qs):
            tpm[idx, j] = (1.0 - 2.0 * eps) * q + eps

    cm = np.zeros((N_NODES, N_NODES), dtype=int)
    if abs(eps - 0.5) > 1e-12:
        for i in (0, 1, 2, 3):
            cm[i, 4] = 1
            cm[4, i] = 1
        if p_h > 0.0:
            cm[0, 0] = cm[0, 1] = cm[1, 0] = cm[1, 1] = 1
        if p_a > 0.0:
            cm[2, 2] = cm[2, 3] = cm[3, 2] = cm[3, 3] = 1
    return tpm, cm


def verify_analytic_cm(tpm: np.ndarray, cm: np.ndarray) -> bool:
    """Verify C3: cm[src, dst] == 1 iff flipping src changes tpm[:, dst] for >=1 state."""
    inferred = np.zeros((N_NODES, N_NODES), dtype=int)
    for src in range(N_NODES):
        bit = 1 << src
        for idx in range(1 << N_NODES):
            if idx & bit:
                continue
            diff = np.abs(tpm[idx] - tpm[idx | bit])
            for dst in range(N_NODES):
                if diff[dst] > 1e-12:
                    inferred[src, dst] = 1
    return bool(np.array_equal(inferred, cm))


def permute_tpm_and_cm(
    tpm: np.ndarray, cm: np.ndarray, perm: tuple[int, ...]
) -> tuple[np.ndarray, np.ndarray]:
    """Relabel nodes: new index k holds old node perm[k]."""
    new_tpm = np.zeros_like(tpm)
    for new_idx in range(1 << N_NODES):
        old_state = [0] * N_NODES
        for new_k, old_i in enumerate(perm):
            old_state[old_i] = (new_idx >> new_k) & 1
        old_idx = sum(old_state[i] << i for i in range(N_NODES))
        for new_k, old_i in enumerate(perm):
            new_tpm[new_idx, new_k] = tpm[old_idx, old_i]
    new_cm = np.zeros_like(cm)
    for new_src, old_src in enumerate(perm):
        for new_dst, old_dst in enumerate(perm):
            new_cm[new_src, new_dst] = cm[old_src, old_dst]
    return new_tpm, new_cm


def hash_pyphi_tree() -> dict[str, str]:
    """Compute SHA-256 of every .py file in site-packages/pyphi (C3 immutability)."""
    root = pathlib.Path(inspect.getfile(pyphi)).parent
    digests: dict[str, str] = {}
    for p in sorted(root.rglob("*.py")):
        rel = str(p.relative_to(root))
        digests[rel] = hashlib.sha256(p.read_bytes()).hexdigest()
    return digests


def evaluate_network_worker(task: tuple[float, float, str, float]) -> dict[str, Any]:
    """Evaluate all 26 subsets x 32 states for one (p_H, p_A, rule, eps) network."""
    pyphi.config.PROGRESS_BARS = False
    pyphi.config.PARALLEL = False
    p_h, p_a, rule, eps = task
    t0 = time.perf_counter()
    tpm, cm = build_tpm_and_cm(p_h, p_a, rule, eps)
    cm_exact = verify_analytic_cm(tpm, cm)
    net = Network(tpm, cm=cm, node_labels=NODE_LABELS)

    sia_calls = 0
    neg_raw_count = 0
    min_raw_phi = 0.0
    unreachable_count = 0
    pickle_double_count = 0
    pickle_sample: dict[str, Any] | None = None

    subset_phi_sums = {s: 0.0 for s in MULTI_SUBSETS}
    subset_counts = {s: 0 for s in MULTI_SUBSETS}
    subset_unique_wins = {s: 0 for s in MULTI_SUBSETS}
    subset_any_wins = {s: 0 for s in MULTI_SUBSETS}

    node_any_win_states = [0] * N_NODES
    node_weighted_win_states = [0.0] * N_NODES
    positive_states = 0
    reachable_states = 0
    winning_phi_sum = 0.0
    max_clamped_phi = 0.0

    for state in ALL_STATES:
        state_phis: dict[tuple[int, ...], float] = {}
        state_reachable = False
        for subset in MULTI_SUBSETS:
            try:
                sub = Subsystem(net, state, subset)
            except pyphi_exc.StateUnreachableError as err:
                unreachable_count += 1
                msg_before = str(err)
                try:
                    rt = pickle.loads(pickle.dumps(err))
                    msg_after = str(rt)
                    if msg_after != msg_before and msg_before in msg_after:
                        pickle_double_count += 1
                        if pickle_sample is None:
                            pickle_sample = {
                                "state": list(state),
                                "subset": [NODE_LABELS[i] for i in subset],
                                "before_len": len(msg_before),
                                "after_len": len(msg_after),
                            }
                except Exception:
                    pass
                continue

            state_reachable = True
            res = new_big_phi.sia(sub)
            sia_calls += 1
            raw_phi = float(res.phi)
            if raw_phi < -1e-12:
                neg_raw_count += 1
                if raw_phi < min_raw_phi:
                    min_raw_phi = raw_phi
            clamped = raw_phi if raw_phi > 0.0 else 0.0
            if clamped > max_clamped_phi:
                max_clamped_phi = clamped
            subset_phi_sums[subset] += clamped
            subset_counts[subset] += 1
            state_phis[subset] = clamped

        if not state_reachable:
            continue
        reachable_states += 1
        best = max(state_phis.values()) if state_phis else 0.0
        winning_phi_sum += best
        if best > 1e-12:
            positive_states += 1
            winners = [s for s, v in state_phis.items() if abs(v - best) <= 1e-9]
            if len(winners) == 1:
                subset_unique_wins[winners[0]] += 1
            for w in winners:
                subset_any_wins[w] += 1
            for i in range(N_NODES):
                if any(i in w for w in winners):
                    node_any_win_states[i] += 1
                node_weighted_win_states[i] += sum(1.0 for w in winners if i in w) / len(winners)

    subset_mean_phi = {
        SUBSET_KEY(s): (subset_phi_sums[s] / subset_counts[s] if subset_counts[s] else 0.0)
        for s in MULTI_SUBSETS
    }
    denom_pos = positive_states if positive_states > 0 else 1
    node_inclusion_any = {
        NODE_LABELS[i]: (node_any_win_states[i] / denom_pos if positive_states > 0 else 0.0)
        for i in range(N_NODES)
    }
    node_inclusion_weighted = {
        NODE_LABELS[i]: (node_weighted_win_states[i] / denom_pos if positive_states > 0 else 0.0)
        for i in range(N_NODES)
    }

    winner_summary = sorted(
        (
            {
                "subset": SUBSET_KEY(s),
                "size": len(s),
                "unique_wins": subset_unique_wins[s],
                "any_wins": subset_any_wins[s],
                "mean_phi": subset_mean_phi[SUBSET_KEY(s)],
            }
            for s in MULTI_SUBSETS
            if subset_any_wins[s] > 0
        ),
        key=lambda d: (-d["any_wins"], -d["mean_phi"]),
    )

    elapsed = time.perf_counter() - t0
    return {
        "p_H": p_h,
        "p_A": p_a,
        "rule": rule,
        "eps": eps,
        "cm_exact": cm_exact,
        "sia_calls": sia_calls,
        "reachable_states": reachable_states,
        "positive_states": positive_states,
        "unreachable_count": unreachable_count,
        "pickle_double_count": pickle_double_count,
        "pickle_sample": pickle_sample,
        "neg_raw_count": neg_raw_count,
        "min_raw_phi": min_raw_phi,
        "max_clamped_phi": max_clamped_phi,
        "mean_winning_phi": winning_phi_sum / reachable_states if reachable_states else 0.0,
        "mean_phi_5": subset_mean_phi[SUBSET_KEY(FULL5)],
        "mean_phi_H1H2O": subset_mean_phi[SUBSET_KEY(HUMAN_TRIAD)],
        "mean_phi_A1A2O": subset_mean_phi[SUBSET_KEY(AI_TRIAD)],
        "mean_phi_H1H2": subset_mean_phi[SUBSET_KEY(HUMAN_PAIR)],
        "mean_phi_A1A2": subset_mean_phi[SUBSET_KEY(AI_PAIR)],
        "full5_unique_wins": subset_unique_wins[FULL5],
        "full5_any_wins": subset_any_wins[FULL5],
        "full5_unique_win_rate": (
            subset_unique_wins[FULL5] / reachable_states if reachable_states else 0.0
        ),
        "node_inclusion_any": node_inclusion_any,
        "node_inclusion_weighted": node_inclusion_weighted,
        "top_winners": winner_summary[:8],
        "subset_mean_phi": subset_mean_phi,
        "elapsed_s": round(elapsed, 3),
    }


def run_c2_relabeling_worker(
    task: tuple[float, float, str, float, str, tuple[int, ...], int]
) -> dict[str, Any]:
    """Check C2 node-relabeling invariance on one network and permutation."""
    pyphi.config.PROGRESS_BARS = False
    pyphi.config.PARALLEL = False
    p_h, p_a, rule, eps, perm_name, perm, max_states = task
    tpm, cm = build_tpm_and_cm(p_h, p_a, rule, eps)
    p_tpm, p_cm = permute_tpm_and_cm(tpm, cm, perm)
    net_orig = Network(tpm, cm=cm, node_labels=NODE_LABELS)
    p_labels = tuple(NODE_LABELS[i] for i in perm)
    net_perm = Network(p_tpm, cm=p_cm, node_labels=p_labels)

    inv_perm = [0] * N_NODES
    for new_k, old_i in enumerate(perm):
        inv_perm[old_i] = new_k

    total_checks = 0
    raw_asym_count = 0
    max_raw_diff = 0.0
    max_raw_example: dict[str, Any] | None = None
    clamped_asym_count = 0
    max_clamped_diff = 0.0
    max_clamped_example: dict[str, Any] | None = None

    for state in ALL_STATES[:max_states]:
        p_state = tuple(state[old_i] for old_i in perm)
        for subset in MULTI_SUBSETS:
            p_subset = tuple(sorted(inv_perm[i] for i in subset))
            sub_o = Subsystem(net_orig, state, subset)
            sub_p = Subsystem(net_perm, p_state, p_subset)
            raw_o = float(new_big_phi.sia(sub_o).phi)
            raw_p = float(new_big_phi.sia(sub_p).phi)
            c_o = max(0.0, raw_o)
            c_p = max(0.0, raw_p)
            total_checks += 1
            rd = abs(raw_o - raw_p)
            if rd > 1e-9:
                raw_asym_count += 1
                if rd > max_raw_diff:
                    max_raw_diff = rd
                    max_raw_example = {
                        "state": list(state),
                        "subset": [NODE_LABELS[i] for i in subset],
                        "raw_orig": raw_o,
                        "raw_perm": raw_p,
                        "diff": rd,
                    }
            cd = abs(c_o - c_p)
            if cd > 1e-9:
                clamped_asym_count += 1
                if cd > max_clamped_diff:
                    max_clamped_diff = cd
                    max_clamped_example = {
                        "state": list(state),
                        "subset": [NODE_LABELS[i] for i in subset],
                        "clamped_orig": c_o,
                        "clamped_perm": c_p,
                        "diff": cd,
                    }

    return {
        "p_H": p_h,
        "p_A": p_a,
        "rule": rule,
        "eps": eps,
        "perm_name": perm_name,
        "perm": list(perm),
        "total_checks": total_checks,
        "raw_asym_count": raw_asym_count,
        "max_raw_diff": max_raw_diff,
        "max_raw_example": max_raw_example,
        "clamped_asym_count": clamped_asym_count,
        "max_clamped_diff": max_clamped_diff,
        "max_clamped_example": max_clamped_example,
    }


def run_pyphi_upstream_audit(
    network_results: list[dict[str, Any]],
    c2_results: list[dict[str, Any]],
    quick: bool = False,
) -> dict[str, Any]:
    """Run targeted empirical probes for PyPhi 4.0 upstream defects at n = 5."""
    pyphi.config.PROGRESS_BARS = False
    pyphi.config.PARALLEL = False
    defects: dict[str, Any] = {}

    # 1. Negative raw sia.phi values across sweep
    total_neg = sum(r["neg_raw_count"] for r in network_results)
    total_sia = sum(r["sia_calls"] for r in network_results)
    min_raw = min((r["min_raw_phi"] for r in network_results), default=0.0)
    defects["PYPHI-N5-01_negative_raw_sia_phi"] = {
        "reproduced": total_neg > 0,
        "source": "pyphi/new_big_phi/__init__.py:369-413",
        "total_sia_calls": total_sia,
        "negative_raw_count": total_neg,
        "min_raw_phi": min_raw,
    }

    # 2. C2 node-relabeling asymmetries (raw & clamped)
    c2_total = sum(r["total_checks"] for r in c2_results)
    c2_raw_asym = sum(r["raw_asym_count"] for r in c2_results)
    c2_clamped_asym = sum(r["clamped_asym_count"] for r in c2_results)
    c2_max_raw = max((r["max_raw_diff"] for r in c2_results), default=0.0)
    c2_max_clamped = max((r["max_clamped_diff"] for r in c2_results), default=0.0)
    defects["PYPHI-N5-02_c2_relabeling_asymmetry"] = {
        "reproduced": c2_raw_asym > 0 or c2_clamped_asym > 0,
        "source": "pyphi/subsystem.py:977-1056; pyphi/new_big_phi/__init__.py:369-413",
        "total_checks": c2_total,
        "raw_asym_count": c2_raw_asym,
        "max_raw_diff": c2_max_raw,
        "clamped_asym_count": c2_clamped_asym,
        "max_clamped_diff": c2_max_clamped,
    }

    # 3. Network(tpm, cm=None) slowdown & Phi drift on sparse (0.0, 0.0, AND, 0.05)
    tpm0, cm0 = build_tpm_and_cm(0.0, 0.0, "AND", 0.05)
    net_cm = Network(tpm0, cm=cm0, node_labels=NODE_LABELS)
    net_none = Network(tpm0, cm=None, node_labels=NODE_LABELS)
    probe_states = ALL_STATES[:2] if quick else ALL_STATES[:8]
    t0 = time.perf_counter()
    phis_cm = [float(new_big_phi.sia(Subsystem(net_cm, st, FULL5)).phi) for st in probe_states]
    dt_cm = time.perf_counter() - t0
    t0 = time.perf_counter()
    phis_none = [float(new_big_phi.sia(Subsystem(net_none, st, FULL5)).phi) for st in probe_states]
    dt_none = time.perf_counter() - t0
    max_raw_drift_none = max(abs(a - b) for a, b in zip(phis_cm, phis_none))
    max_clamped_drift_none = max(
        abs(max(0.0, a) - max(0.0, b)) for a, b in zip(phis_cm, phis_none)
    )
    slowdown_none = dt_none / dt_cm if dt_cm > 0 else 0.0
    defects["PYPHI-N5-03_cm_none_slowdown_and_drift"] = {
        "reproduced": slowdown_none > 2.0 or max_raw_drift_none > 1e-9,
        "source": "pyphi/network.py:58-75",
        "probe_network": "(p_H=0.0, p_A=0.0, AND, eps=0.05)",
        "n_states_probed": len(probe_states),
        "dt_explicit_cm_s": round(dt_cm, 4),
        "dt_cm_none_s": round(dt_none, 4),
        "slowdown_x": round(slowdown_none, 2),
        "max_raw_phi_drift": max_raw_drift_none,
        "max_clamped_phi_drift": max_clamped_drift_none,
        "explicit_cm_edges": int(cm0.sum()),
        "cm_none_edges": int(net_none.cm.sum()),
    }

    # 4. ExplicitTPM.infer_cm() 1e-9 ghost-edge slowdown
    tpm_ghost = tpm0.copy()
    tpm_ghost[0, 0] += 1e-9
    cm_ghost = pyphi_tpm.ExplicitTPM(tpm_ghost).infer_cm()
    ghost_extra_edges = int(cm_ghost.sum() - cm0.sum())
    net_ghost = Network(tpm_ghost, cm=cm_ghost, node_labels=NODE_LABELS)
    t0 = time.perf_counter()
    phis_ghost = [float(new_big_phi.sia(Subsystem(net_ghost, st, FULL5)).phi) for st in probe_states]
    dt_ghost = time.perf_counter() - t0
    slowdown_ghost = dt_ghost / dt_cm if dt_cm > 0 else 0.0
    max_drift_ghost = max(abs(a - b) for a, b in zip(phis_cm, phis_ghost))
    defects["PYPHI-N5-04_infer_cm_ghost_edge"] = {
        "reproduced": ghost_extra_edges > 0,
        "source": "pyphi/tpm.py:478-488",
        "perturbation": 1e-9,
        "true_edges": int(cm0.sum()),
        "inferred_edges": int(cm_ghost.sum()),
        "ghost_edges_added": ghost_extra_edges,
        "dt_explicit_cm_s": round(dt_cm, 4),
        "dt_ghost_cm_s": round(dt_ghost, 4),
        "slowdown_x": round(slowdown_ghost, 2),
        "max_raw_phi_drift": max_drift_ghost,
    }

    # 5. _cut_matrices(5, symmetric=True) asymmetric matrices
    mats = list(partition._cut_matrices(5, symmetric=True))
    asym_mats = sum(1 for m in mats if not np.array_equal(m, m.T))
    defects["PYPHI-N5-05_cut_matrices_symmetric_bug"] = {
        "reproduced": asym_mats > 0,
        "source": "pyphi/partition.py:721-745",
        "n": 5,
        "total_matrices": len(mats),
        "asymmetric_count": asym_mats,
        "asymmetric_pct": round(100.0 * asym_mats / len(mats), 2) if mats else 0.0,
    }

    # 6. Live StateUnreachableError + pickle message doubling
    total_unreachable = sum(r["unreachable_count"] for r in network_results)
    total_pickle_double = sum(r["pickle_double_count"] for r in network_results)
    if total_unreachable == 0:
        tpm_det, cm_det = build_tpm_and_cm(1.0, 1.0, "AND", 0.0)
        net_det = Network(tpm_det, cm=cm_det, node_labels=NODE_LABELS)
        for st in ALL_STATES:
            try:
                Subsystem(net_det, st, FULL5)
            except pyphi_exc.StateUnreachableError as err:
                total_unreachable += 1
                m0 = str(err)
                m1 = str(pickle.loads(pickle.dumps(err)))
                if m1 != m0 and m0 in m1:
                    total_pickle_double += 1
    defects["PYPHI-N5-06_state_unreachable_pickle_doubling"] = {
        "reproduced": total_pickle_double > 0,
        "source": "pyphi/exceptions.py:13-19",
        "live_unreachable_errors": total_unreachable,
        "pickle_doubled_count": total_pickle_double,
    }

    # 7. NullPhiStructure AttributeError on .subsystem
    ps_null = new_big_phi.NullPhiStructure()
    null_attr_error: str | None = None
    try:
        _ = ps_null.subsystem
    except AttributeError as err:
        null_attr_error = str(err)
    defects["PYPHI-N5-07_null_phi_structure_attribute_error"] = {
        "reproduced": isinstance(ps_null, new_big_phi.NullPhiStructure)
        and null_attr_error is not None,
        "source": "pyphi/new_big_phi/__init__.py:519-526",
        "returned_type": type(ps_null).__name__,
        "attribute_error": null_attr_error,
    }

    # 8. ExplicitTPM.conditionally_independent() broadcast ValueError on valid 2D TPM
    ci_error: str | None = None
    try:
        pyphi_tpm.ExplicitTPM(tpm0).conditionally_independent()
    except ValueError as err:
        ci_error = str(err)
    defects["PYPHI-N5-08_conditionally_independent_2d_crash"] = {
        "reproduced": ci_error is not None,
        "source": "pyphi/tpm.py:329-347",
        "tpm_shape": list(tpm0.shape),
        "value_error": ci_error,
    }

    # 9. backward_tpm ignoring VALIDATE_SUBSYSTEM_STATES = False
    btpm_error: str | None = None
    tpm_det, cm_det = build_tpm_and_cm(1.0, 1.0, "AND", 0.0)
    prev_val = pyphi.config.VALIDATE_SUBSYSTEM_STATES
    try:
        pyphi.config.VALIDATE_SUBSYSTEM_STATES = False
        net_det = Network(tpm_det, cm=cm_det, node_labels=NODE_LABELS)
        for st in ALL_STATES:
            try:
                pyphi_tpm.backward_tpm(net_det.tpm, st, FULL5)
            except pyphi_exc.StateUnreachableError as err:
                btpm_error = str(err)
                break
    finally:
        pyphi.config.VALIDATE_SUBSYSTEM_STATES = prev_val
    defects["PYPHI-N5-09_backward_tpm_ignores_validate_flag"] = {
        "reproduced": btpm_error is not None,
        "source": "pyphi/tpm.py:675-709",
        "validate_flag": False,
        "raised_error": btpm_error,
    }

    # 10. maximal_complex() relabeling flips & live NullPhiStructure returns on (1.0, 1.0, MAJ, 0.05)
    tpm_sym, cm_sym = build_tpm_and_cm(1.0, 1.0, "MAJ", 0.05)
    rev_perm = (4, 3, 2, 1, 0)
    tpm_rev, cm_rev = permute_tpm_and_cm(tpm_sym, cm_sym, rev_perm)
    net_sym = Network(tpm_sym, cm=cm_sym, node_labels=NODE_LABELS)
    net_rev = Network(tpm_rev, cm=cm_rev, node_labels=tuple(NODE_LABELS[i] for i in rev_perm))
    mc_states = ALL_STATES[:4] if quick else ALL_STATES[:16]
    mc_flips = 0
    live_null_mc = 0
    for st in mc_states:
        st_rev = tuple(st[i] for i in rev_perm)
        mc_o = new_big_phi.maximal_complex(net_sym, st)
        mc_r = new_big_phi.maximal_complex(net_rev, st_rev)
        try:
            nodes_o = frozenset(NODE_LABELS[i] for i in mc_o.node_indices)
        except AttributeError:
            live_null_mc += 1
            nodes_o = frozenset()
        try:
            nodes_r = frozenset(NODE_LABELS[rev_perm[i]] for i in mc_r.node_indices)
        except AttributeError:
            live_null_mc += 1
            nodes_r = frozenset()
        if nodes_o != nodes_r:
            mc_flips += 1
    defects["PYPHI-N5-07_null_phi_structure_attribute_error"]["live_maximal_complex_null_errors"] = live_null_mc
    defects["PYPHI-N5-10_maximal_complex_relabeling_flips"] = {
        "reproduced": mc_flips > 0,
        "source": "pyphi/new_big_phi/__init__.py:578-582",
        "probe_network": "(p_H=1.0, p_A=1.0, MAJ, eps=0.05)",
        "states_checked": len(mc_states),
        "flips": mc_flips,
        "live_null_returns": live_null_mc,
    }

    reproduced_count = sum(1 for d in defects.values() if d["reproduced"])
    return {
        "total_defects_checked": len(defects),
        "reproduced_count": reproduced_count,
        "defects": defects,
    }


def evaluate_hypotheses(
    network_results: list[dict[str, Any]],
    c1_pass: bool,
    c2_results: list[dict[str, Any]],
    audit: dict[str, Any],
) -> dict[str, Any]:
    """Score H1-H6 against pre-registered criteria."""
    by_key = {
        (r["p_H"], r["p_A"], r["rule"], r["eps"]): r for r in network_results
    }

    # H1: At (p_H=1.0, p_A=0.0, eps=0.05), human pair mean inclusion >= 0.80 and > AI pair,
    # and mean_phi_H1H2O > mean_phi_A1A2O for all 3 rules.
    h1_details = {}
    h1_all = True
    for rule in RULES:
        r = by_key.get((1.0, 0.0, rule, 0.05))
        if r is None:
            h1_all = False
            continue
        h_inc = 0.5 * (r["node_inclusion_any"]["H1"] + r["node_inclusion_any"]["H2"])
        a_inc = 0.5 * (r["node_inclusion_any"]["A1"] + r["node_inclusion_any"]["A2"])
        ok = (
            h_inc >= 0.80
            and h_inc > a_inc
            and r["mean_phi_H1H2O"] > r["mean_phi_A1A2O"] + 1e-9
        )
        h1_details[rule] = {
            "human_pair_inclusion": round(h_inc, 4),
            "ai_pair_inclusion": round(a_inc, 4),
            "mean_phi_H1H2O": round(r["mean_phi_H1H2O"], 6),
            "mean_phi_A1A2O": round(r["mean_phi_A1A2O"], 6),
            "pass": ok,
        }
        if not ok:
            h1_all = False

    # H2: At (1.0, 1.0, eps=0.05), XOR unique 5-node win rate >= 0.50, AND/MAJ < 0.50
    h2_details = {}
    for rule in RULES:
        r = by_key.get((1.0, 1.0, rule, 0.05))
        if r is not None:
            h2_details[rule] = {
                "full5_unique_win_rate": round(r["full5_unique_win_rate"], 4),
                "full5_unique_wins": r["full5_unique_wins"],
                "full5_any_wins": r["full5_any_wins"],
                "mean_phi_5": round(r["mean_phi_5"], 6),
                "top_winner": r["top_winners"][0] if r["top_winners"] else None,
            }
    h2_pass = (
        h2_details.get("XOR", {}).get("full5_unique_win_rate", 0.0) >= 0.50
        and h2_details.get("AND", {}).get("full5_unique_win_rate", 1.0) < 0.50
        and h2_details.get("MAJ", {}).get("full5_unique_win_rate", 1.0) < 0.50
    )

    # H3: At (0.0, 0.0, eps=0.05), mean_phi_5 < 0.05 for all 3 rules, and XOR (1,1)/(0,0) >= 2x
    h3_base = {}
    h3_low = True
    for rule in RULES:
        r = by_key.get((0.0, 0.0, rule, 0.05))
        if r is None:
            h3_low = False
            continue
        h3_base[rule] = round(r["mean_phi_5"], 6)
        if r["mean_phi_5"] >= 0.05:
            h3_low = False
    xor_00 = by_key.get((0.0, 0.0, "XOR", 0.05), {}).get("mean_phi_5", 0.0)
    xor_11 = by_key.get((1.0, 1.0, "XOR", 0.05), {}).get("mean_phi_5", 0.0)
    xor_amp = (xor_11 / xor_00) if xor_00 > 1e-12 else (float("inf") if xor_11 > 0 else 0.0)
    h3_pass = h3_low and (xor_amp >= 2.0)

    # H4: Grand mean Phi_5 over 27-cell main grid orders XOR > AND > MAJ
    main_grid = [r for r in network_results if abs(r["eps"] - 0.05) < 1e-12]
    grand_means = {}
    for rule in RULES:
        vals = [r["mean_phi_5"] for r in main_grid if r["rule"] == rule]
        grand_means[rule] = round(sum(vals) / len(vals), 6) if vals else 0.0
    h4_pass = grand_means["XOR"] > grand_means["AND"] > grand_means["MAJ"]

    # H5: Monotonic decay across all 12 corner-rule curves eps in [0.0, 0.50]
    monotonic_curves = 0
    total_curves = 0
    curve_details = {}
    for p_h, p_a in CORNERS:
        for rule in RULES:
            pts = [
                by_key[(p_h, p_a, rule, e)]["mean_winning_phi"]
                for e in NOISE_GRID
                if (p_h, p_a, rule, e) in by_key
            ]
            if len(pts) == len(NOISE_GRID):
                total_curves += 1
                is_mono = all(pts[i + 1] <= pts[i] + 1e-9 for i in range(len(pts) - 1)) and (
                    abs(pts[-1]) <= 1e-12
                )
                if is_mono:
                    monotonic_curves += 1
                curve_details[f"({p_h},{p_a},{rule})"] = {
                    "values": [round(v, 6) for v in pts],
                    "monotonic": is_mono,
                }
    h5_pass = total_curves == 12 and monotonic_curves == 12

    # H6: >= 7 distinct PyPhi 4.0 defects reproduced
    h6_pass = audit["reproduced_count"] >= 7

    return {
        "H1": {"verdict": "SUPPORTED" if h1_all else "REFUTED", "details": h1_details},
        "H2": {"verdict": "SUPPORTED" if h2_pass else "REFUTED", "details": h2_details},
        "H3": {
            "verdict": "SUPPORTED" if h3_pass else "REFUTED",
            "details": {
                "baseline_00_mean_phi_5": h3_base,
                "xor_11_mean_phi_5": round(xor_11, 6),
                "xor_amplification_x": round(xor_amp, 4) if xor_amp != float("inf") else "inf",
            },
        },
        "H4": {
            "verdict": "SUPPORTED" if h4_pass else "REFUTED",
            "details": {"grand_mean_phi_5_main_grid": grand_means},
        },
        "H5": {
            "verdict": "SUPPORTED" if h5_pass else "REFUTED",
            "details": {
                "monotonic_curves": monotonic_curves,
                "total_curves": total_curves,
                "curves": curve_details,
            },
        },
        "H6": {
            "verdict": "SUPPORTED" if h6_pass else "REFUTED",
            "details": {
                "reproduced_count": audit["reproduced_count"],
                "total_checked": audit["total_defects_checked"],
            },
        },
    }


def build_task_list(quick: bool) -> list[tuple[float, float, str, float]]:
    if quick:
        return [
            (1.0, 1.0, "AND", 0.05),
            (1.0, 1.0, "XOR", 0.05),
            (1.0, 1.0, "MAJ", 0.05),
            (1.0, 1.0, "XOR", 0.50),
        ]
    tasks: set[tuple[float, float, str, float]] = set()
    for p_h in COUPLING_GRID:
        for p_a in COUPLING_GRID:
            for rule in RULES:
                tasks.add((p_h, p_a, rule, 0.05))
    for p_h, p_a in CORNERS:
        for rule in RULES:
            for eps in NOISE_GRID:
                tasks.add((p_h, p_a, rule, eps))
    assert len(tasks) == 87, f"Expected 87 unique networks, got {len(tasks)}"
    return sorted(tasks)


def main() -> int:
    parser = argparse.ArgumentParser(description="Human Coalition vs AI Ensemble n=5 IIT 4.0 Study")
    parser.add_argument("--quick", action="store_true", help="Fast CI verification mode (< 30 s)")
    parser.add_argument("--jobs", type=int, default=2, help="Parallel worker count")
    parser.add_argument("--no-write", action="store_true", help="Skip writing results/*.json")
    args = parser.parse_args()

    t_start = time.perf_counter()
    hashes_before = hash_pyphi_tree()
    tasks = build_task_list(args.quick)

    if args.jobs > 1:
        with ProcessPoolExecutor(max_workers=args.jobs) as ex:
            network_results = list(ex.map(evaluate_network_worker, tasks))
    else:
        network_results = [evaluate_network_worker(t) for t in tasks]

    null_nets = [r for r in network_results if abs(r["eps"] - 0.50) < 1e-12]
    c1_max_phi = max((r["max_clamped_phi"] for r in null_nets), default=0.0)
    c1_pass = len(null_nets) > 0 and c1_max_phi <= 1e-12

    rev_perm = (4, 3, 2, 1, 0)
    swap_perm = (2, 3, 0, 1, 4)
    if args.quick:
        c2_tasks = [
            (1.0, 1.0, "MAJ", 0.05, "reversal", rev_perm, 4),
            (1.0, 1.0, "AND", 0.05, "coalition_swap", swap_perm, 4),
        ]
    else:
        c2_tasks = []
        for p_h, p_a in ((0.0, 0.0), (1.0, 0.0), (1.0, 1.0)):
            for rule in RULES:
                c2_tasks.append((p_h, p_a, rule, 0.05, "reversal", rev_perm, 32))
                c2_tasks.append((p_h, p_a, rule, 0.05, "coalition_swap", swap_perm, 32))

    if args.jobs > 1:
        with ProcessPoolExecutor(max_workers=args.jobs) as ex:
            c2_results = list(ex.map(run_c2_relabeling_worker, c2_tasks))
    else:
        c2_results = [run_c2_relabeling_worker(t) for t in c2_tasks]

    audit = run_pyphi_upstream_audit(network_results, c2_results, quick=args.quick)

    hashes_after = hash_pyphi_tree()
    modified_pyphi_files = [
        k for k in set(hashes_before) | set(hashes_after)
        if hashes_before.get(k) != hashes_after.get(k)
    ]
    c3_cm_all_exact = all(r["cm_exact"] for r in network_results)
    c3_pass = c3_cm_all_exact and len(modified_pyphi_files) == 0

    total_sia = sum(r["sia_calls"] for r in network_results)
    total_c2_checks = sum(r["total_checks"] for r in c2_results)
    elapsed_total = round(time.perf_counter() - t_start, 2)

    if args.quick:
        by_key = {(r["p_H"], r["p_A"], r["rule"], r["eps"]): r for r in network_results}
        r_and = by_key[(1.0, 1.0, "AND", 0.05)]
        r_xor = by_key[(1.0, 1.0, "XOR", 0.05)]
        r_maj = by_key[(1.0, 1.0, "MAJ", 0.05)]
        print(f"MODE=quick networks={len(network_results)} sia_calls={total_sia} elapsed_s={elapsed_total}")
        print(f"C1_NULL max_phi={c1_max_phi:.6f} PASS={c1_pass}")
        print(f"C3_CM_EXACT={c3_cm_all_exact} PYPHI_FILES={len(hashes_before)} MODIFIED={len(modified_pyphi_files)} PASS={c3_pass}")
        print(f"AND(1.0,1.0) mean_phi_5={r_and['mean_phi_5']:.6f} mean_win={r_and['mean_winning_phi']:.6f} full5_unique={r_and['full5_unique_wins']}/32")
        print(f"XOR(1.0,1.0) mean_phi_5={r_xor['mean_phi_5']:.6f} mean_win={r_xor['mean_winning_phi']:.6f} full5_unique={r_xor['full5_unique_wins']}/32")
        print(f"MAJ(1.0,1.0) mean_phi_5={r_maj['mean_phi_5']:.6f} mean_win={r_maj['mean_winning_phi']:.6f} full5_unique={r_maj['full5_unique_wins']}/32")
        print(f"PYPHI_AUDIT reproduced={audit['reproduced_count']}/{audit['total_defects_checked']}")
        print("QUICK OK")
        return 0

    hypotheses = evaluate_hypotheses(network_results, c1_pass, c2_results, audit)

    summary = {
        "study": "human_coalition_vs_ai_ensemble_n5",
        "title": "Human Pair Coalition vs. Competing Dual-AI Ensemble (n = 5)",
        "nodes": list(NODE_LABELS),
        "n_nodes": N_NODES,
        "n_subsets": len(MULTI_SUBSETS),
        "n_states": len(ALL_STATES),
        "n_networks": len(network_results),
        "total_main_sia_calls": total_sia,
        "total_c2_relabeling_checks": total_c2_checks,
        "elapsed_s": elapsed_total,
        "controls": {
            "C1_eps_050_null": {
                "pass": c1_pass,
                "null_networks_checked": len(null_nets),
                "max_clamped_phi": c1_max_phi,
            },
            "C2_relabeling_invariance": {
                "total_checks": total_c2_checks,
                "raw_asym_count": sum(r["raw_asym_count"] for r in c2_results),
                "clamped_asym_count": sum(r["clamped_asym_count"] for r in c2_results),
                "max_raw_diff": max((r["max_raw_diff"] for r in c2_results), default=0.0),
                "max_clamped_diff": max((r["max_clamped_diff"] for r in c2_results), default=0.0),
                "details": c2_results,
            },
            "C3_analytic_cm_and_pyphi_immutability": {
                "pass": c3_pass,
                "all_analytic_cm_exact": c3_cm_all_exact,
                "pyphi_files_checked": len(hashes_before),
                "modified_pyphi_files": modified_pyphi_files,
            },
        },
        "hypotheses": hypotheses,
        "networks": network_results,
    }

    if not args.no_write:
        out_dir = pathlib.Path(__file__).resolve().parent / "results"
        out_dir.mkdir(parents=True, exist_ok=True)
        (out_dir / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")
        (out_dir / "pyphi_audit.json").write_text(json.dumps(audit, indent=2) + "\n")

    print(f"FULL RUN COMPLETE networks={len(network_results)} sia_calls={total_sia} c2_checks={total_c2_checks} elapsed_s={elapsed_total}")
    for h, info in hypotheses.items():
        print(f"  {h}: {info['verdict']}")
    print(f"  C1={c1_pass} C3={c3_pass} PYPHI_AUDIT={audit['reproduced_count']}/{audit['total_defects_checked']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
