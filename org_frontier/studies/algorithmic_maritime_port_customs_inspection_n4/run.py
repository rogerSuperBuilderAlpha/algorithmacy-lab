#!/usr/bin/env python3
"""Exact IIT 4.0 study & PyPhi 4.0 upstream audit:
Algorithmic Maritime Port Customs Targeting & Physical Inspection Triad (n = 4).

Nodes:
  0: B (Shipper / Customs Broker)
  1: O (Customs Officer)
  2: A (Risk-Targeting Scanner AI)
  3: P (Port Authority)
"""

from __future__ import annotations

import argparse
import hashlib
import itertools
import json
import os
import pathlib
import pickle
import sys
import time
from concurrent.futures import ProcessPoolExecutor

os.environ["PYPHI_WELCOME_OFF"] = "yes"

import numpy as np
import pyphi
from pyphi import convert, exceptions, network, new_big_phi, partition, tpm as pyphi_tpm

pyphi.config.PROGRESS_BARS = False
pyphi.config.PARALLEL = False

NODE_LABELS = ("B", "O", "A", "P")
RULES = ("AND", "XOR", "MAJ")
GRID_VALS = (0.0, 0.25, 0.50, 0.75, 1.0)
NOISE_VALS = (0.01, 0.05, 0.15, 0.30, 0.50)
ANCHORS = ((0.0, 0.0), (1.0, 0.0), (0.0, 1.0), (1.0, 1.0))
MULTI_SUBSYSTEMS = tuple(
    sub
    for k in range(2, 5)
    for sub in itertools.combinations(range(4), k)
)
TOL = 1e-9


def pyphi_tree_sha256() -> tuple[int, str]:
    base = pathlib.Path(pyphi.__file__).resolve().parent
    files = sorted(base.rglob("*.py"))
    h = hashlib.sha256()
    for f in files:
        rel = f.relative_to(base).as_posix()
        h.update(rel.encode("utf-8"))
        h.update(b"\0")
        h.update(f.read_bytes())
        h.update(b"\0")
    return len(files), h.hexdigest()


def rule2(x: int, y: int, rule: str) -> float:
    if rule == "AND":
        return 1.0 if (x + y == 2) else 0.0
    if rule == "XOR":
        return 1.0 if ((x + y) % 2 == 1) else 0.0
    if rule == "MAJ":
        return (x + y) / 2.0
    raise ValueError(f"Unknown rule: {rule}")


def rule3(x: int, y: int, z: int, rule: str) -> float:
    s = x + y + z
    if rule == "AND":
        return 1.0 if s == 3 else 0.0
    if rule == "XOR":
        return 1.0 if (s % 2 == 1) else 0.0
    if rule == "MAJ":
        return 1.0 if s >= 2 else 0.0
    raise ValueError(f"Unknown rule: {rule}")


def build_tpm_and_cm(a: float, d: float, rule: str, eps: float) -> tuple[np.ndarray, np.ndarray]:
    """Build 16x4 state-by-node TPM (little-endian state indexing) and exact causal CM."""
    tpm = np.zeros((16, 4), dtype=np.float64)
    for idx in range(16):
        b, o, ai, p = convert.le_index2state(idx, 4)
        q_b = (1.0 - a) * (1.0 - d) * o + d * rule2(o, p, rule) + a * (1.0 - d) * 0.5
        q_o = (
            (1.0 - a) * (1.0 - d) * b
            + (1.0 - a) * d * rule2(b, p, rule)
            + a * d * rule3(b, ai, p, rule)
            + a * (1.0 - d) * 0.5
        )
        q_a = (1.0 - a) * 0.5 + a * (1.0 - d) * p + a * d * rule2(o, p, rule)
        q_p = (
            (1.0 - a) * (1.0 - d) * 0.5
            + (1.0 - a) * d * rule2(b, o, rule)
            + a * (1.0 - d) * ai
            + a * d * rule3(b, o, ai, rule)
        )
        for j, q in enumerate((q_b, q_o, q_a, q_p)):
            tpm[idx, j] = (1.0 - 2.0 * eps) * q + eps

    cm = np.zeros((4, 4), dtype=int)
    for i in range(4):
        bit = 1 << i
        for j in range(4):
            for idx in range(16):
                if (idx & bit) == 0:
                    if abs(tpm[idx, j] - tpm[idx | bit, j]) > 1e-12:
                        cm[i, j] = 1
                        break
    return tpm, cm


def sub_label(sub: tuple[int, ...]) -> str:
    return "".join(NODE_LABELS[i] for i in sub)


def evaluate_network_cell(args: tuple[float, float, str, float]) -> dict:
    """Evaluate all 16 states x 11 multi-node subsystems for one (a, d, rule, eps) cell."""
    a, d, rule, eps = args
    pyphi.config.PROGRESS_BARS = False
    pyphi.config.PARALLEL = False

    tpm, cm = build_tpm_and_cm(a, d, rule, eps)
    net = pyphi.Network(tpm, cm=cm, node_labels=NODE_LABELS)

    reachable_states = 0
    unreachable_states = 0
    positive_phi_states = 0
    total_sia_calls = 0
    negative_sia_calls = 0
    min_raw_phi = float("inf")
    max_clamped_phi = 0.0

    phi4_vals = []
    max_phi_vals = []
    unique_winner_counts: dict[str, int] = {}
    node_inclusion_pos = {lbl: 0.0 for lbl in NODE_LABELS}
    node_inclusion_all = {lbl: 0.0 for lbl in NODE_LABELS}
    unique_4node_wins = 0
    unreachable_error_samples: list[str] = []

    for idx in range(16):
        state = convert.le_index2state(idx, 4)
        try:
            full_subsys = pyphi.Subsystem(net, state, (0, 1, 2, 3))
        except exceptions.StateUnreachableError as exc:
            unreachable_states += 1
            if len(unreachable_error_samples) < 2:
                unreachable_error_samples.append(str(exc))
            continue

        reachable_states += 1
        state_clamped: dict[tuple[int, ...], float] = {}
        for sub in MULTI_SUBSYSTEMS:
            try:
                subsys = full_subsys if len(sub) == 4 else pyphi.Subsystem(net, state, sub)
            except exceptions.StateUnreachableError as exc:
                if len(unreachable_error_samples) < 2:
                    unreachable_error_samples.append(str(exc))
                continue
            sia_res = new_big_phi.sia(subsys)
            raw_phi = float(sia_res.phi)
            clamped_phi = max(0.0, raw_phi)
            total_sia_calls += 1
            if raw_phi < -1e-12:
                negative_sia_calls += 1
            if raw_phi < min_raw_phi:
                min_raw_phi = raw_phi
            if clamped_phi > max_clamped_phi:
                max_clamped_phi = clamped_phi
            state_clamped[sub] = clamped_phi

        phi4 = state_clamped.get((0, 1, 2, 3), 0.0)
        phi4_vals.append(phi4)
        best_phi = max(state_clamped.values()) if state_clamped else 0.0
        max_phi_vals.append(best_phi)

        if best_phi > TOL:
            positive_phi_states += 1
            winners = [sub for sub, val in state_clamped.items() if best_phi - val <= TOL]
            if len(winners) == 1:
                w_lbl = sub_label(winners[0])
                unique_winner_counts[w_lbl] = unique_winner_counts.get(w_lbl, 0) + 1
                if len(winners[0]) == 4:
                    unique_4node_wins += 1
            else:
                tie_lbl = "TIE(" + "|".join(sub_label(w) for w in winners) + ")"
                unique_winner_counts[tie_lbl] = unique_winner_counts.get(tie_lbl, 0) + 1

            w_weight = 1.0 / len(winners)
            for w in winners:
                for node_i in w:
                    node_inclusion_pos[NODE_LABELS[node_i]] += w_weight
                    node_inclusion_all[NODE_LABELS[node_i]] += w_weight

    if min_raw_phi == float("inf"):
        min_raw_phi = 0.0

    inc_pos = {
        lbl: (node_inclusion_pos[lbl] / positive_phi_states if positive_phi_states > 0 else 0.0)
        for lbl in NODE_LABELS
    }
    inc_all = {
        lbl: (node_inclusion_all[lbl] / reachable_states if reachable_states > 0 else 0.0)
        for lbl in NODE_LABELS
    }

    return {
        "a": a,
        "d": d,
        "rule": rule,
        "eps": eps,
        "cm_edges": int(cm.sum()),
        "reachable_states": reachable_states,
        "unreachable_states": unreachable_states,
        "positive_phi_states": positive_phi_states,
        "total_sia_calls": total_sia_calls,
        "negative_sia_calls": negative_sia_calls,
        "min_raw_phi": round(min_raw_phi, 12),
        "max_clamped_phi": round(max_clamped_phi, 12),
        "mean_phi4": float(np.mean(phi4_vals)) if phi4_vals else 0.0,
        "mean_max_phi": float(np.mean(max_phi_vals)) if max_phi_vals else 0.0,
        "unique_4node_wins": unique_4node_wins,
        "unique_4node_rate_pos": (
            unique_4node_wins / positive_phi_states if positive_phi_states > 0 else 0.0
        ),
        "unique_4node_rate_all": (
            unique_4node_wins / reachable_states if reachable_states > 0 else 0.0
        ),
        "winner_counts": unique_winner_counts,
        "node_inclusion_pos": inc_pos,
        "node_inclusion_all": inc_all,
        "unreachable_error_samples": unreachable_error_samples,
    }


def run_control_c1() -> dict:
    tpm = np.full((16, 4), 0.5, dtype=np.float64)
    cm = np.zeros((4, 4), dtype=int)
    net = pyphi.Network(tpm, cm=cm, node_labels=NODE_LABELS)
    max_clamped = 0.0
    max_abs_raw = 0.0
    calls = 0
    for idx in range(16):
        state = convert.le_index2state(idx, 4)
        for sub in MULTI_SUBSYSTEMS:
            subsys = pyphi.Subsystem(net, state, sub)
            raw = float(new_big_phi.sia(subsys).phi)
            clamped = max(0.0, raw)
            max_clamped = max(max_clamped, clamped)
            max_abs_raw = max(max_abs_raw, abs(raw))
            calls += 1
    return {
        "calls": calls,
        "max_clamped_phi": max_clamped,
        "max_abs_raw_phi": max_abs_raw,
        "passed": (calls == 176 and max_clamped <= 1e-12),
    }


def permute_tpm_and_cm(tpm: np.ndarray, cm: np.ndarray, perm: tuple[int, ...]) -> tuple[np.ndarray, np.ndarray]:
    """Permute nodes so new node k corresponds to old node perm[k]."""
    n = len(perm)
    new_tpm = np.zeros_like(tpm)
    for new_idx in range(1 << n):
        new_state = convert.le_index2state(new_idx, n)
        old_state = [0] * n
        for new_k, old_k in enumerate(perm):
            old_state[old_k] = new_state[new_k]
        old_idx = convert.state2le_index(tuple(old_state))
        for new_k, old_k in enumerate(perm):
            new_tpm[new_idx, new_k] = tpm[old_idx, old_k]
    new_cm = cm[np.ix_(perm, perm)]
    return new_tpm, new_cm


def run_control_c2(anchors: list[tuple[float, float, str]]) -> dict:
    perm = (3, 2, 1, 0)
    rev_labels = tuple(NODE_LABELS[i] for i in perm)
    max_tpm_err = 0.0
    total_pairs = 0
    raw_asym_count = 0
    clamped_asym_count = 0
    max_raw_diff = 0.0
    max_clamped_diff = 0.0
    worst_raw_example = None
    worst_clamped_example = None
    mc_singleton_count = 0
    mc_null_no_node_indices = 0
    mc_total = 0
    mc_flip_count = 0

    for a, d, rule in anchors:
        tpm, cm = build_tpm_and_cm(a, d, rule, 0.05)
        rev_tpm, rev_cm = permute_tpm_and_cm(tpm, cm, perm)
        # Verify exact isomorphism round-trip
        back_tpm, _ = permute_tpm_and_cm(rev_tpm, rev_cm, perm)
        max_tpm_err = max(max_tpm_err, float(np.max(np.abs(tpm - back_tpm))))

        net1 = pyphi.Network(tpm, cm=cm, node_labels=NODE_LABELS)
        net2 = pyphi.Network(rev_tpm, cm=rev_cm, node_labels=rev_labels)

        for idx in range(16):
            st1 = convert.le_index2state(idx, 4)
            st2 = tuple(st1[i] for i in perm)

            # Check maximal_complex() behavior as well
            mc1 = new_big_phi.maximal_complex(net1, st1)
            mc2 = new_big_phi.maximal_complex(net2, st2)
            mc_total += 1
            if not hasattr(mc1, "node_indices"):
                mc_null_no_node_indices += 1
                nodes1 = ()
            else:
                nodes1 = tuple(sorted(NODE_LABELS[i] for i in mc1.node_indices))
            if not hasattr(mc2, "node_indices"):
                nodes2 = ()
            else:
                nodes2 = tuple(sorted(rev_labels[i] for i in mc2.node_indices))
            if len(nodes1) == 1:
                mc_singleton_count += 1
            if nodes1 != nodes2:
                mc_flip_count += 1

            for sub1 in MULTI_SUBSYSTEMS:
                sub2 = tuple(sorted(perm.index(i) for i in sub1))
                phi1 = float(new_big_phi.sia(pyphi.Subsystem(net1, st1, sub1)).phi)
                phi2 = float(new_big_phi.sia(pyphi.Subsystem(net2, st2, sub2)).phi)
                raw_diff = abs(phi1 - phi2)
                c1, c2 = max(0.0, phi1), max(0.0, phi2)
                clamped_diff = abs(c1 - c2)
                total_pairs += 1
                if raw_diff > TOL:
                    raw_asym_count += 1
                    if raw_diff > max_raw_diff:
                        max_raw_diff = raw_diff
                        worst_raw_example = {
                            "anchor": [a, d, rule],
                            "state": list(st1),
                            "subsystem": sub_label(sub1),
                            "orig_phi": phi1,
                            "rev_phi": phi2,
                            "abs_diff": raw_diff,
                        }
                if clamped_diff > TOL:
                    clamped_asym_count += 1
                    if clamped_diff > max_clamped_diff:
                        max_clamped_diff = clamped_diff
                        worst_clamped_example = {
                            "anchor": [a, d, rule],
                            "state": list(st1),
                            "subsystem": sub_label(sub1),
                            "orig_clamped": c1,
                            "rev_clamped": c2,
                            "abs_diff": clamped_diff,
                        }

    return {
        "anchors_tested": len(anchors),
        "total_subsystem_pairs": total_pairs,
        "max_tpm_isomorphism_error": max_tpm_err,
        "raw_asym_count": raw_asym_count,
        "max_raw_diff": max_raw_diff,
        "worst_raw_example": worst_raw_example,
        "clamped_asym_count": clamped_asym_count,
        "max_clamped_diff": max_clamped_diff,
        "worst_clamped_example": worst_clamped_example,
        "maximal_complex_total": mc_total,
        "maximal_complex_singletons": mc_singleton_count,
        "maximal_complex_null_missing_node_indices": mc_null_no_node_indices,
        "maximal_complex_relabel_flips": mc_flip_count,
        "tpm_isomorphism_passed": (max_tpm_err == 0.0),
        "clamped_invariance_passed": (clamped_asym_count == 0),
    }


def _worker_raise_unreachable(_: int) -> str:
    tpm, cm = build_tpm_and_cm(0.0, 1.0, "AND", 0.0)
    net = pyphi.Network(tpm, cm=cm, node_labels=NODE_LABELS)
    for idx in range(16):
        st = convert.le_index2state(idx, 4)
        for sub in MULTI_SUBSYSTEMS:
            try:
                pyphi.Subsystem(net, st, sub)
            except exceptions.StateUnreachableError:
                raise
    return "no_unreachable"


def run_pyphi_audit(
    main_grid_results: list[dict],
    all_results: list[dict],
    c2_result: dict,
    quick: bool = False,
) -> dict:
    probes = {}

    # PYPHI-PORT-01: Negative raw sia.phi
    neg_main = sum(r["negative_sia_calls"] for r in main_grid_results)
    tot_main = sum(r["total_sia_calls"] for r in main_grid_results)
    neg_all = sum(r["negative_sia_calls"] for r in all_results)
    tot_all = sum(r["total_sia_calls"] for r in all_results)
    min_raw = min((r["min_raw_phi"] for r in all_results), default=0.0)
    probes["PYPHI-PORT-01"] = {
        "title": "Negative raw sia.phi returned on valid stochastic 4-node TPMs",
        "location": "pyphi/new_big_phi/__init__.py:297-413",
        "reproduced": neg_all > 0,
        "main_grid_negative_calls": neg_main,
        "main_grid_total_calls": tot_main,
        "full_sweep_negative_calls": neg_all,
        "full_sweep_total_calls": tot_all,
        "min_raw_phi": min_raw,
    }

    # PYPHI-PORT-02: Node-relabeling asymmetry
    probes["PYPHI-PORT-02"] = {
        "title": "Node-relabeling asymmetry in sia.phi under exact TPM isomorphism",
        "location": "pyphi/new_big_phi/__init__.py:297-413",
        "reproduced": (c2_result["raw_asym_count"] > 0 or c2_result["clamped_asym_count"] > 0),
        "raw_asym_count": c2_result["raw_asym_count"],
        "max_raw_diff": c2_result["max_raw_diff"],
        "worst_raw_example": c2_result["worst_raw_example"],
        "clamped_asym_count": c2_result["clamped_asym_count"],
        "max_clamped_diff": c2_result["max_clamped_diff"],
        "worst_clamped_example": c2_result["worst_clamped_example"],
    }

    # PYPHI-PORT-03: sbn2sbs -> sbs2sbn float drift mutating ExplicitTPM.infer_cm()
    mutated_nets = 0
    total_false_edges = 0
    max_rt_drift = 0.0
    tested_nets = 0
    grid_to_test = [(1.0, 0.0, "XOR"), (1.0, 1.0, "AND"), (0.5, 0.5, "MAJ")] if quick else [
        (a, d, rule) for a in GRID_VALS for d in GRID_VALS for rule in RULES
    ]
    for a, d, rule in grid_to_test:
        tpm, _ = build_tpm_and_cm(a, d, rule, 0.05)
        cm_orig = pyphi_tpm.ExplicitTPM(tpm).infer_cm()
        sbs = convert.state_by_node2state_by_state(tpm)
        sbn_rt = convert.to_2dimensional(convert.state_by_state2state_by_node(sbs))
        drift = float(np.max(np.abs(tpm - sbn_rt)))
        max_rt_drift = max(max_rt_drift, drift)
        cm_rt = pyphi_tpm.ExplicitTPM(sbn_rt).infer_cm()
        diff_edges = int(np.sum(cm_rt != cm_orig))
        tested_nets += 1
        if diff_edges > 0:
            mutated_nets += 1
            total_false_edges += diff_edges
    probes["PYPHI-PORT-03"] = {
        "title": "sbn2sbs -> sbs2sbn float round-trip drift mutates ExplicitTPM.infer_cm()",
        "location": "pyphi/convert.py:218-391; pyphi/tpm.py:478-488",
        "reproduced": mutated_nets > 0,
        "tested_networks": tested_nets,
        "mutated_networks": mutated_nets,
        "total_false_edges": total_false_edges,
        "max_roundtrip_drift": max_rt_drift,
    }

    # PYPHI-PORT-04: Network(tpm, cm=None) dense-CM slowdown and raw drift
    tpm_s, cm_s = build_tpm_and_cm(1.0, 0.0, "XOR", 0.05)
    net_sparse = pyphi.Network(tpm_s, cm=cm_s, node_labels=NODE_LABELS)
    net_dense = pyphi.Network(tpm_s, cm=None, node_labels=NODE_LABELS)
    st_probe = (1, 0, 1, 0)
    t0 = time.perf_counter()
    phi_sp = [float(new_big_phi.sia(pyphi.Subsystem(net_sparse, st_probe, sub)).phi) for sub in MULTI_SUBSYSTEMS]
    dt_sparse = time.perf_counter() - t0
    t0 = time.perf_counter()
    phi_dn = [float(new_big_phi.sia(pyphi.Subsystem(net_dense, st_probe, sub)).phi) for sub in MULTI_SUBSYSTEMS]
    dt_dense = time.perf_counter() - t0
    max_cm_none_raw_diff = max(abs(x - y) for x, y in zip(phi_sp, phi_dn))
    max_cm_none_clamped_diff = max(abs(max(0.0, x) - max(0.0, y)) for x, y in zip(phi_sp, phi_dn))
    slowdown_cm_none = dt_dense / dt_sparse if dt_sparse > 0 else 0.0
    probes["PYPHI-PORT-04"] = {
        "title": "Network(tpm, cm=None) dense-CM default causes severe slowdown and raw sia.phi drift",
        "location": "pyphi/network.py:58-75",
        "reproduced": (slowdown_cm_none > 3.0 or max_cm_none_raw_diff > TOL),
        "sparse_cm_edges": int(cm_s.sum()),
        "dense_cm_edges": int(net_dense.cm.sum()),
        "sparse_seconds": round(dt_sparse, 6),
        "dense_seconds": round(dt_dense, 6),
        "slowdown_factor": round(slowdown_cm_none, 2),
        "max_raw_phi_diff": max_cm_none_raw_diff,
        "max_clamped_phi_diff": max_cm_none_clamped_diff,
    }

    # PYPHI-PORT-05: 1e-9 ghost edge in TPM inflates infer_cm() and slows sia()
    tpm_ghost = tpm_s.copy()
    tpm_ghost[0, 0] += 1e-9
    cm_ghost = pyphi_tpm.ExplicitTPM(tpm_ghost).infer_cm()
    net_ghost = pyphi.Network(tpm_ghost, cm=cm_ghost, node_labels=NODE_LABELS)
    t0 = time.perf_counter()
    _ = [float(new_big_phi.sia(pyphi.Subsystem(net_ghost, st_probe, sub)).phi) for sub in MULTI_SUBSYSTEMS]
    dt_ghost = time.perf_counter() - t0
    slowdown_ghost = dt_ghost / dt_sparse if dt_sparse > 0 else 0.0
    probes["PYPHI-PORT-05"] = {
        "title": "Single 1e-9 ghost perturbation in TPM inflates ExplicitTPM.infer_cm() and slows sia()",
        "location": "pyphi/tpm.py:478-488",
        "reproduced": int(cm_ghost.sum()) > int(cm_s.sum()),
        "orig_cm_edges": int(cm_s.sum()),
        "ghost_cm_edges": int(cm_ghost.sum()),
        "added_false_edges": int(cm_ghost.sum() - cm_s.sum()),
        "slowdown_factor": round(slowdown_ghost, 2),
    }

    # PYPHI-PORT-06: NullPhiStructure missing .node_indices
    null_obj = new_big_phi.NullPhiStructure()
    has_node_indices = hasattr(null_obj, "node_indices")
    tpm_c1 = np.full((16, 4), 0.5, dtype=np.float64)
    net_c1 = pyphi.Network(tpm_c1, cm=np.zeros((4, 4), dtype=int), node_labels=NODE_LABELS)
    mc_c1_missing = 0
    for idx in range(16):
        st = convert.le_index2state(idx, 4)
        mc_c1 = new_big_phi.maximal_complex(net_c1, st)
        if not hasattr(mc_c1, "node_indices"):
            mc_c1_missing += 1
    probes["PYPHI-PORT-06"] = {
        "title": "NullPhiStructure missing .node_indices attribute on zero-Phi / decoupled systems",
        "location": "pyphi/new_big_phi/__init__.py:459,519-526",
        "reproduced": (not has_node_indices or mc_c1_missing > 0),
        "null_phi_structure_has_node_indices": has_node_indices,
        "c1_states_missing_node_indices": mc_c1_missing,
        "c2_states_missing_node_indices": c2_result["maximal_complex_null_missing_node_indices"],
    }

    # PYPHI-PORT-07: ExplicitTPM.conditionally_independent() ValueError on valid 2D SBN TPM
    ci_error = None
    try:
        pyphi_tpm.ExplicitTPM(tpm_s).conditionally_independent()
    except Exception as exc:
        ci_error = f"{type(exc).__name__}: {exc}"
    probes["PYPHI-PORT-07"] = {
        "title": "ExplicitTPM.conditionally_independent() raises ValueError on valid 2D SBN TPM",
        "location": "pyphi/tpm.py:329-347",
        "reproduced": ci_error is not None,
        "error": ci_error,
    }

    # PYPHI-PORT-08: StateUnreachableError pickle round-trip doubles message
    orig_err = exceptions.StateUnreachableError((0, 0, 0, 0))
    orig_msg = str(orig_err)
    rt_err = pickle.loads(pickle.dumps(orig_err))
    rt_msg = str(rt_err)
    pool_msg = None
    if not quick:
        with ProcessPoolExecutor(max_workers=1) as ex:
            fut = ex.submit(_worker_raise_unreachable, 0)
            try:
                fut.result()
            except exceptions.StateUnreachableError as exc:
                pool_msg = str(exc)
    probes["PYPHI-PORT-08"] = {
        "title": "StateUnreachableError pickle round-trip doubles error message",
        "location": "pyphi/exceptions.py:13-19",
        "reproduced": (len(rt_msg) > len(orig_msg)),
        "orig_len": len(orig_msg),
        "pickled_len": len(rt_msg),
        "orig_msg": orig_msg,
        "pickled_msg": rt_msg,
        "pool_live_msg": pool_msg,
        "pool_live_len": len(pool_msg) if pool_msg else None,
    }

    # PYPHI-PORT-09: _cut_matrices(4, symmetric=True) asymmetry
    mats = list(partition._cut_matrices(4, symmetric=True))
    asym_mats = sum(1 for m in mats if not np.array_equal(m, m.T))
    probes["PYPHI-PORT-09"] = {
        "title": "_cut_matrices(4, symmetric=True) returns asymmetric cut matrices",
        "location": "pyphi/partition.py:721",
        "reproduced": asym_mats > 0,
        "total_matrices": len(mats),
        "asymmetric_matrices": asym_mats,
    }

    # PYPHI-PORT-10: maximal_complex() singletons and relabeling flips
    probes["PYPHI-PORT-10"] = {
        "title": "maximal_complex() returns 1-node singletons and/or flips winner under node relabeling",
        "location": "pyphi/new_big_phi/__init__.py:578-582",
        "reproduced": (
            c2_result["maximal_complex_singletons"] > 0
            or c2_result["maximal_complex_relabel_flips"] > 0
        ),
        "total_states_checked": c2_result["maximal_complex_total"],
        "singleton_returns": c2_result["maximal_complex_singletons"],
        "relabel_flips": c2_result["maximal_complex_relabel_flips"],
    }

    reproduced_count = sum(1 for p in probes.values() if p["reproduced"])
    return {
        "reproduced_count": reproduced_count,
        "total_probes": len(probes),
        "probes": probes,
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--jobs", type=int, default=2)
    parser.add_argument("--quick", action="store_true")
    args = parser.parse_args()
    jobs = min(max(1, args.jobs), 2)

    t_start = time.perf_counter()
    py_count_before, sha_before = pyphi_tree_sha256()

    if args.quick:
        # Fast CI verification subset (< 15 s)
        quick_cells = [
            (0.0, 0.0, "XOR", 0.05),
            (1.0, 0.0, "XOR", 0.05),
            (1.0, 0.0, "AND", 0.05),
            (0.0, 1.0, "XOR", 0.05),
            (1.0, 1.0, "XOR", 0.05),
            (1.0, 1.0, "AND", 0.05),
            (1.0, 1.0, "MAJ", 0.05),
            (1.0, 1.0, "XOR", 0.50),
        ]
        results = [evaluate_network_cell(c) for c in quick_cells]
        c1 = run_control_c1()
        c2 = run_control_c2([(1.0, 0.0, "XOR"), (1.0, 1.0, "MAJ")])
        audit = run_pyphi_audit(results, results, c2, quick=True)
        py_count_after, sha_after = pyphi_tree_sha256()
        dt = time.perf_counter() - t_start

        for r in results:
            print(
                f"cell a={r['a']:.2f} d={r['d']:.2f} rule={r['rule']} eps={r['eps']:.2f} "
                f"phi4={r['mean_phi4']:.6f} max_phi={r['mean_max_phi']:.6f} "
                f"u4={r['unique_4node_wins']}/{r['positive_phi_states']} "
                f"incB={r['node_inclusion_pos']['B']:.4f} incO={r['node_inclusion_pos']['O']:.4f} "
                f"incA={r['node_inclusion_pos']['A']:.4f} incP={r['node_inclusion_pos']['P']:.4f}"
            )
        print(f"C1_decoupled passed={c1['passed']} calls={c1['calls']} max_phi={c1['max_clamped_phi']:.6f}")
        print(
            f"C2_relabel tpm_ok={c2['tpm_isomorphism_passed']} raw_asym={c2['raw_asym_count']} "
            f"clamped_asym={c2['clamped_asym_count']}"
        )
        print(
            f"PYPHI_AUDIT reproduced={audit['reproduced_count']}/{audit['total_probes']} "
            f"cut_asym={audit['probes']['PYPHI-PORT-09']['asymmetric_matrices']}/"
            f"{audit['probes']['PYPHI-PORT-09']['total_matrices']}"
        )
        print(
            f"PYPHI_INTEGRITY files={py_count_before}/{py_count_after} "
            f"unchanged={sha_before == sha_after} elapsed={dt:.2f}s"
        )
        return

    # Build full 135 unique cell list
    cell_set = set()
    main_grid_keys = []
    for a in GRID_VALS:
        for d in GRID_VALS:
            for rule in RULES:
                key = (a, d, rule, 0.05)
                cell_set.add(key)
                main_grid_keys.append(key)

    noise_keys = []
    for a, d in ANCHORS:
        for rule in RULES:
            for eps in NOISE_VALS:
                key = (a, d, rule, eps)
                cell_set.add(key)
                noise_keys.append(key)

    det_keys = []
    for a, d in ANCHORS:
        for rule in RULES:
            key = (a, d, rule, 0.0)
            cell_set.add(key)
            det_keys.append(key)

    all_keys = sorted(cell_set)
    print(f"Running {len(all_keys)} unique 4-node networks with --jobs {jobs}...", flush=True)

    with ProcessPoolExecutor(max_workers=jobs) as ex:
        all_results_list = list(ex.map(evaluate_network_cell, all_keys))

    by_key = {(r["a"], r["d"], r["rule"], r["eps"]): r for r in all_results_list}
    main_grid_results = [by_key[k] for k in main_grid_keys]

    c1 = run_control_c1()
    c2_anchors = [(a, d, rule) for a, d in ANCHORS for rule in RULES]
    c2 = run_control_c2(c2_anchors)

    # C3: eps = 0.50 collapse across all 12 anchor networks
    c3_cells = [by_key[(a, d, rule, 0.50)] for a, d in ANCHORS for rule in RULES]
    c3_max_phi = max(r["max_clamped_phi"] for r in c3_cells)
    c3_total_calls = sum(r["total_sia_calls"] for r in c3_cells)
    c3 = {
        "networks_checked": len(c3_cells),
        "total_calls": c3_total_calls,
        "max_clamped_phi": c3_max_phi,
        "passed": (len(c3_cells) == 12 and c3_total_calls == 2112 and c3_max_phi <= 1e-12),
    }

    audit = run_pyphi_audit(main_grid_results, all_results_list, c2, quick=False)

    # Evaluate H1-H6 verdicts
    # H1: (1.0, 0.0, eps=0.05) -> {A, P} uniquely wins 16/16 across AND, XOR, MAJ, B=O=0%, phi4=0
    h1_checks = {}
    for rule in RULES:
        r = by_key[(1.0, 0.0, rule, 0.05)]
        ap_wins = r["winner_counts"].get("AP", 0)
        h1_checks[rule] = {
            "AP_unique_wins": ap_wins,
            "reachable_states": r["reachable_states"],
            "B_inc": r["node_inclusion_pos"]["B"],
            "O_inc": r["node_inclusion_pos"]["O"],
            "mean_phi4": r["mean_phi4"],
            "ok": (
                ap_wins == 16
                and r["node_inclusion_pos"]["B"] == 0.0
                and r["node_inclusion_pos"]["O"] == 0.0
                and r["mean_phi4"] <= 1e-12
            ),
        }
    h1_supported = all(v["ok"] for v in h1_checks.values())

    # H2: (1.0, 1.0, eps=0.05) -> B >= 50% and O >= 50% across AND, XOR, MAJ (over positive-Phi states)
    h2_checks = {}
    for rule in RULES:
        r = by_key[(1.0, 1.0, rule, 0.05)]
        b_inc = r["node_inclusion_pos"]["B"]
        o_inc = r["node_inclusion_pos"]["O"]
        h2_checks[rule] = {
            "B_inc_pos": b_inc,
            "O_inc_pos": o_inc,
            "positive_phi_states": r["positive_phi_states"],
            "ok": (b_inc >= 0.50 and o_inc >= 0.50),
        }
    h2_supported = all(v["ok"] for v in h2_checks.values())

    # H3: (1.0, 1.0, eps=0.05) -> XOR unique 4-node >= 50% and mean_phi4 > AND & MAJ, while AND & MAJ < 50%
    r_xor = by_key[(1.0, 1.0, "XOR", 0.05)]
    r_and = by_key[(1.0, 1.0, "AND", 0.05)]
    r_maj = by_key[(1.0, 1.0, "MAJ", 0.05)]
    h3_supported = (
        r_xor["unique_4node_rate_pos"] >= 0.50
        and r_and["unique_4node_rate_pos"] < 0.50
        and r_maj["unique_4node_rate_pos"] < 0.50
        and r_xor["mean_phi4"] > r_and["mean_phi4"]
        and r_xor["mean_phi4"] > r_maj["mean_phi4"]
    )
    h3_details = {
        "XOR": {
            "unique_4node_wins": r_xor["unique_4node_wins"],
            "positive_phi_states": r_xor["positive_phi_states"],
            "unique_4node_rate_pos": r_xor["unique_4node_rate_pos"],
            "mean_phi4": r_xor["mean_phi4"],
        },
        "AND": {
            "unique_4node_wins": r_and["unique_4node_wins"],
            "positive_phi_states": r_and["positive_phi_states"],
            "unique_4node_rate_pos": r_and["unique_4node_rate_pos"],
            "mean_phi4": r_and["mean_phi4"],
        },
        "MAJ": {
            "unique_4node_wins": r_maj["unique_4node_wins"],
            "positive_phi_states": r_maj["positive_phi_states"],
            "unique_4node_rate_pos": r_maj["unique_4node_rate_pos"],
            "mean_phi4": r_maj["mean_phi4"],
        },
    }

    # H4: main-grid mean clamped Phi_4 orders XOR > AND > MAJ, and (0.0, 1.0, XOR, 0.05) -> {B, O, P} 16/16 with A=0%
    mean_phi4_by_rule = {
        rule: float(np.mean([by_key[(a, d, rule, 0.05)]["mean_phi4"] for a in GRID_VALS for d in GRID_VALS]))
        for rule in RULES
    }
    r_man_xor = by_key[(0.0, 1.0, "XOR", 0.05)]
    bop_wins = r_man_xor["winner_counts"].get("BOP", 0)
    h4_supported = (
        mean_phi4_by_rule["XOR"] > mean_phi4_by_rule["AND"] > mean_phi4_by_rule["MAJ"]
        and bop_wins == 16
        and r_man_xor["node_inclusion_pos"]["A"] == 0.0
    )
    h4_details = {
        "main_grid_mean_phi4_by_rule": mean_phi4_by_rule,
        "manual_discretion_XOR_BOP_wins": bop_wins,
        "manual_discretion_XOR_A_inc": r_man_xor["node_inclusion_pos"]["A"],
    }

    # H5: 12 anchor noise curves monotonically non-increasing over eps in {0.01, 0.05, 0.15, 0.30, 0.50} to 0.0
    h5_curves = {}
    monotonic_count = 0
    for a, d in ANCHORS:
        for rule in RULES:
            vals = [by_key[(a, d, rule, eps)]["mean_max_phi"] for eps in NOISE_VALS]
            is_mono = all(vals[i + 1] <= vals[i] + TOL for i in range(len(vals) - 1)) and vals[-1] <= 1e-12
            if is_mono:
                monotonic_count += 1
            h5_curves[f"({a},{d},{rule})"] = {
                "values": vals,
                "monotonic": is_mono,
            }
    h5_supported = (monotonic_count == 12)

    # H6: >= 6 distinct upstream PyPhi 4.0 defects reproduced
    h6_supported = audit["reproduced_count"] >= 6

    py_count_after, sha_after = pyphi_tree_sha256()
    elapsed = time.perf_counter() - t_start

    out_dir = pathlib.Path(__file__).resolve().parent / "results"
    out_dir.mkdir(parents=True, exist_ok=True)

    summary = {
        "study": "algorithmic_maritime_port_customs_inspection_n4",
        "date": "2026-12-18",
        "pyphi_commit": "b78d0e342",
        "pyphi_files_checked": py_count_before,
        "pyphi_sha256_before": sha_before,
        "pyphi_sha256_after": sha_after,
        "pyphi_unmodified": (sha_before == sha_after and py_count_before == py_count_after),
        "elapsed_seconds": round(elapsed, 2),
        "unique_networks": len(all_results_list),
        "total_sweep_sia_calls": sum(r["total_sia_calls"] for r in all_results_list),
        "main_grid_sia_calls": sum(r["total_sia_calls"] for r in main_grid_results),
        "controls": {"C1": c1, "C2": c2, "C3": c3},
        "hypotheses": {
            "H1": {"supported": h1_supported, "details": h1_checks},
            "H2": {"supported": h2_supported, "details": h2_checks},
            "H3": {"supported": h3_supported, "details": h3_details},
            "H4": {"supported": h4_supported, "details": h4_details},
            "H5": {
                "supported": h5_supported,
                "monotonic_curves": monotonic_count,
                "total_curves": 12,
                "curves": h5_curves,
            },
            "H6": {
                "supported": h6_supported,
                "reproduced_count": audit["reproduced_count"],
                "total_probes": audit["total_probes"],
            },
        },
        "cells": all_results_list,
    }

    (out_dir / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")
    (out_dir / "pyphi_audit.json").write_text(json.dumps(audit, indent=2) + "\n")

    print(f"DONE in {elapsed:.2f}s | unique_networks={len(all_results_list)} | total_sia={summary['total_sweep_sia_calls']}")
    print(f"PyPhi integrity: {py_count_before} files, unchanged={summary['pyphi_unmodified']}, sha256={sha_before[:16]}...")
    print(f"Controls: C1={c1['passed']}, C2_tpm={c2['tpm_isomorphism_passed']} (clamped_asym={c2['clamped_asym_count']}, raw_asym={c2['raw_asym_count']}), C3={c3['passed']}")
    for hk in ("H1", "H2", "H3", "H4", "H5", "H6"):
        print(f"  {hk}: {'SUPPORTED' if summary['hypotheses'][hk]['supported'] else 'REFUTED'}")
    print(f"Audit: {audit['reproduced_count']}/{audit['total_probes']} PyPhi 4.0 defects reproduced")


if __name__ == "__main__":
    main()
