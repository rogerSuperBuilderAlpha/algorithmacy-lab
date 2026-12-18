#!/usr/bin/env python3
"""Exact IIT 4.0 study: Hierarchical Two-Tier Organization (n = 5).

Nodes: (E, M_H, M_A, W1, W2) at indices (0, 1, 2, 3, 4).
  - E   (0): Top executive
  - M_H (1): Middle-tier human manager
  - M_A (2): Middle-tier algorithmic manager
  - W1  (3): Frontline worker 1 (paired vertically with M_H)
  - W2  (4): Frontline worker 2 (paired vertically with M_A)

Sweeps:
  - Main grid (27 networks): v in {0.0, 0.5, 1.0} x h in {0.0, 0.5, 1.0}
    x rule in {AND, XOR, MAJ} at eps = 0.05.
  - Corner noise sweep (45 additional unique networks; 54 corner evaluations):
    corners (v=1,h=0), (v=0,h=1), (v=1,h=1) x {AND, XOR, MAJ}
    x eps in {0.0, 0.01, 0.05, 0.15, 0.30, 0.50}.
"""

from __future__ import annotations

import argparse
import itertools
import json
import os
import pickle
import sys
import time
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
from typing import Any

os.environ["PYPHI_WELCOME_OFF"] = "yes"

import numpy as np
import pyphi
import pyphi.convert as pyphi_convert
import pyphi.new_big_phi as nbp
import pyphi.partition as pyphi_partition
import pyphi.tpm as pyphi_tpm
from pyphi.exceptions import StateUnreachableError

NODES = ("E", "M_H", "M_A", "W1", "W2")
N_NODES = 5
RULES = ("AND", "XOR", "MAJ")
V_GRID = (0.0, 0.5, 1.0)
H_GRID = (0.0, 0.5, 1.0)
NOISE_GRID = (0.0, 0.01, 0.05, 0.15, 0.30, 0.50)
CORNERS = ((1.0, 0.0), (0.0, 1.0), (1.0, 1.0))
C2_PERM = (4, 2, 0, 3, 1)  # new_idx -> old_idx mapping

CANDIDATE_SUBSETS: tuple[tuple[int, ...], ...] = tuple(
    combo
    for k in range(2, N_NODES + 1)
    for combo in itertools.combinations(range(N_NODES), k)
)
ALL_STATES: tuple[tuple[int, ...], ...] = tuple(
    tuple(int(b) for b in pyphi_convert.le_index2state(idx, N_NODES))
    for idx in range(1 << N_NODES)
)


def _configure_pyphi() -> None:
    pyphi.config.PROGRESS_BARS = False
    pyphi.config.PARALLEL = False
    pyphi.config.VALIDATE_SUBSYSTEM_STATES = True


def g2(a: int, b: int, rule: str) -> float:
    s = a + b
    if rule == "AND":
        return 1.0 if s == 2 else 0.0
    if rule == "XOR":
        return float(s % 2)
    if rule == "MAJ":
        return 0.5 * s
    raise ValueError(f"Unknown rule: {rule}")


def g3(a: int, b: int, c: int, rule: str) -> float:
    s = a + b + c
    if rule == "AND":
        return 1.0 if s == 3 else 0.0
    if rule == "XOR":
        return float(s % 2)
    if rule == "MAJ":
        return 1.0 if s >= 2 else 0.0
    raise ValueError(f"Unknown rule: {rule}")


def build_tpm_and_cm(
    v: float, h: float, rule: str, eps: float
) -> tuple[np.ndarray, np.ndarray]:
    """Return (state-by-node 32x5 TPM in LOLI order, 5x5 analytic CM)."""
    tpm = np.zeros((1 << N_NODES, N_NODES), dtype=float)
    for idx, state in enumerate(ALL_STATES):
        e, mh, ma, w1, w2 = state
        q_e = (1.0 - v) * 0.5 + v * g2(mh, ma, rule)
        q_mh = (
            (1.0 - v) * (1.0 - h) * 0.5
            + v * (1.0 - h) * g2(e, w1, rule)
            + (1.0 - v) * h * float(ma)
            + v * h * g3(e, w1, ma, rule)
        )
        q_ma = (
            (1.0 - v) * (1.0 - h) * 0.5
            + v * (1.0 - h) * g2(e, w2, rule)
            + (1.0 - v) * h * float(mh)
            + v * h * g3(e, w2, mh, rule)
        )
        q_w1 = (
            (1.0 - v) * (1.0 - h) * 0.5
            + v * (1.0 - h) * float(mh)
            + (1.0 - v) * h * float(w2)
            + v * h * g2(mh, w2, rule)
        )
        q_w2 = (
            (1.0 - v) * (1.0 - h) * 0.5
            + v * (1.0 - h) * float(ma)
            + (1.0 - v) * h * float(w1)
            + v * h * g2(ma, w1, rule)
        )
        qs = (q_e, q_mh, q_ma, q_w1, q_w2)
        for i, q in enumerate(qs):
            tpm[idx, i] = (1.0 - 2.0 * eps) * q + eps

    cm = np.zeros((N_NODES, N_NODES), dtype=int)
    if v > 0.0:
        for src, dst in ((0, 1), (1, 0), (0, 2), (2, 0), (1, 3), (3, 1), (2, 4), (4, 2)):
            cm[src, dst] = 1
    if h > 0.0:
        for src, dst in ((1, 2), (2, 1), (3, 4), (4, 3)):
            cm[src, dst] = 1
    return tpm, cm


def permute_tpm_and_cm(
    tpm: np.ndarray, cm: np.ndarray, perm: tuple[int, ...]
) -> tuple[np.ndarray, np.ndarray]:
    """Permute node labels so new node i is old node perm[i]."""
    n = len(perm)
    new_tpm = np.zeros_like(tpm)
    for new_idx, new_state in enumerate(ALL_STATES):
        old_state = [0] * n
        for new_i, old_i in enumerate(perm):
            old_state[old_i] = new_state[new_i]
        old_idx = sum(bit << i for i, bit in enumerate(old_state))
        for new_i, old_i in enumerate(perm):
            new_tpm[new_idx, new_i] = tpm[old_idx, old_i]
    new_cm = np.zeros_like(cm)
    for ni, oi in enumerate(perm):
        for nj, oj in enumerate(perm):
            new_cm[ni, nj] = cm[oi, oj]
    return new_tpm, new_cm


def _evaluate_network(task: tuple[float, float, str, float]) -> dict[str, Any]:
    _configure_pyphi()
    v, h, rule, eps = task
    t0 = time.perf_counter()
    tpm, cm = build_tpm_and_cm(v, h, rule, eps)
    net = pyphi.Network(tpm, cm=cm, node_labels=NODES)

    total_sia_calls = 0
    neg_raw_count = 0
    min_raw_phi = float("inf")
    max_raw_phi = float("-inf")
    unreachable_errors = 0
    pickle_doubled_count = 0
    unreachable_full_states = 0

    phi5_clamped_list: list[float] = []
    phi5_raw_list: list[float] = []
    win_phi_list: list[float] = []
    win_size_counts: dict[str, int] = {"0": 0, "2": 0, "3": 0, "4": 0, "5": 0}
    win_complex_counts: dict[str, int] = {}
    exec_included_count = 0
    full_win_count = 0
    reachable_states_with_winner = 0
    mh_included_count = 0
    ma_included_count = 0
    w1_included_count = 0
    w2_included_count = 0

    for state in ALL_STATES:
        best_phi = -1.0
        best_subset: tuple[int, ...] = ()
        state_phi5_raw = None
        state_phi5_clamped = 0.0
        any_reachable = False

        for subset in CANDIDATE_SUBSETS:
            try:
                sub = pyphi.Subsystem(net, state, subset)
            except StateUnreachableError as exc:
                unreachable_errors += 1
                try:
                    rt = pickle.loads(pickle.dumps(exc))
                    if len(str(rt)) > len(str(exc)):
                        pickle_doubled_count += 1
                except Exception:
                    pass
                if len(subset) == N_NODES:
                    unreachable_full_states += 1
                continue

            any_reachable = True
            res = nbp.sia(sub)
            total_sia_calls += 1
            raw_phi = float(res.phi)
            if raw_phi < 0.0:
                neg_raw_count += 1
            if raw_phi < min_raw_phi:
                min_raw_phi = raw_phi
            if raw_phi > max_raw_phi:
                max_raw_phi = raw_phi
            clamped_phi = max(0.0, raw_phi)

            if len(subset) == N_NODES:
                state_phi5_raw = raw_phi
                state_phi5_clamped = clamped_phi

            if clamped_phi > best_phi + 1e-12 or (
                abs(clamped_phi - best_phi) <= 1e-12
                and (len(subset) > len(best_subset) or (len(subset) == len(best_subset) and subset < best_subset))
            ):
                best_phi = clamped_phi
                best_subset = subset

        phi5_clamped_list.append(state_phi5_clamped)
        if state_phi5_raw is not None:
            phi5_raw_list.append(state_phi5_raw)

        if any_reachable and best_phi > 1e-12:
            reachable_states_with_winner += 1
            win_phi_list.append(best_phi)
            win_size_counts[str(len(best_subset))] += 1
            key = ",".join(NODES[i] for i in best_subset)
            win_complex_counts[key] = win_complex_counts.get(key, 0) + 1
            if 0 in best_subset:
                exec_included_count += 1
            if 1 in best_subset:
                mh_included_count += 1
            if 2 in best_subset:
                ma_included_count += 1
            if 3 in best_subset:
                w1_included_count += 1
            if 4 in best_subset:
                w2_included_count += 1
            if len(best_subset) == N_NODES:
                full_win_count += 1
        else:
            win_phi_list.append(0.0)
            win_size_counts["0"] += 1
            win_complex_counts["NONE"] = win_complex_counts.get("NONE", 0) + 1

    dt = time.perf_counter() - t0
    n_states = len(ALL_STATES)
    top_complexes = sorted(
        win_complex_counts.items(), key=lambda kv: (-kv[1], kv[0])
    )[:5]
    return {
        "v": v,
        "h": h,
        "rule": rule,
        "eps": eps,
        "cm_edges": int(cm.sum()),
        "runtime_s": round(dt, 4),
        "sia_calls": total_sia_calls,
        "negative_raw_count": neg_raw_count,
        "min_raw_phi": None if min_raw_phi == float("inf") else min_raw_phi,
        "max_raw_phi": None if max_raw_phi == float("-inf") else max_raw_phi,
        "unreachable_errors": unreachable_errors,
        "pickle_doubled_count": pickle_doubled_count,
        "unreachable_full_states": unreachable_full_states,
        "mean_phi5_clamped": float(np.mean(phi5_clamped_list)),
        "max_phi5_clamped": float(np.max(phi5_clamped_list)),
        "mean_phi5_raw_reachable": float(np.mean(phi5_raw_list)) if phi5_raw_list else None,
        "mean_win_phi": float(np.mean(win_phi_list)),
        "max_win_phi": float(np.max(win_phi_list)),
        "exec_inclusion_rate": exec_included_count / n_states,
        "mh_inclusion_rate": mh_included_count / n_states,
        "ma_inclusion_rate": ma_included_count / n_states,
        "w1_inclusion_rate": w1_included_count / n_states,
        "w2_inclusion_rate": w2_included_count / n_states,
        "full_win_rate": full_win_count / n_states,
        "positive_winner_rate": reachable_states_with_winner / n_states,
        "win_size_counts": win_size_counts,
        "top_winning_complexes": top_complexes,
    }


def _evaluate_c2_pair(task: tuple[float, float, str, float]) -> dict[str, Any]:
    _configure_pyphi()
    v, h, rule, eps = task
    tpm, cm = build_tpm_and_cm(v, h, rule, eps)
    p_tpm, p_cm = permute_tpm_and_cm(tpm, cm, C2_PERM)
    net = pyphi.Network(tpm, cm=cm, node_labels=NODES)
    p_labels = tuple(NODES[i] for i in C2_PERM)
    p_net = pyphi.Network(p_tpm, cm=p_cm, node_labels=p_labels)
    inv_perm = [0] * N_NODES
    for new_i, old_i in enumerate(C2_PERM):
        inv_perm[old_i] = new_i

    checks = 0
    raw_asym = 0
    clamped_asym = 0
    max_raw_diff = 0.0
    max_clamped_diff = 0.0
    sia_calls = 0
    neg_raw = 0
    min_raw = float("inf")

    for state in ALL_STATES[::2]:
        p_state = tuple(state[old_i] for old_i in C2_PERM)
        for subset in CANDIDATE_SUBSETS:
            p_subset = tuple(sorted(inv_perm[old_i] for old_i in subset))
            r1 = nbp.sia(pyphi.Subsystem(net, state, subset))
            r2 = nbp.sia(pyphi.Subsystem(p_net, p_state, p_subset))
            sia_calls += 2
            p1, p2 = float(r1.phi), float(r2.phi)
            for p in (p1, p2):
                if p < 0.0:
                    neg_raw += 1
                if p < min_raw:
                    min_raw = p
            raw_diff = abs(p1 - p2)
            cl_diff = abs(max(0.0, p1) - max(0.0, p2))
            checks += 1
            if raw_diff > 1e-9:
                raw_asym += 1
            if cl_diff > 1e-9:
                clamped_asym += 1
            if raw_diff > max_raw_diff:
                max_raw_diff = raw_diff
            if cl_diff > max_clamped_diff:
                max_clamped_diff = cl_diff

    return {
        "v": v,
        "h": h,
        "rule": rule,
        "eps": eps,
        "checks": checks,
        "sia_calls": sia_calls,
        "neg_raw": neg_raw,
        "min_raw": min_raw,
        "raw_asym": raw_asym,
        "clamped_asym": clamped_asym,
        "max_raw_diff": max_raw_diff,
        "max_clamped_diff": max_clamped_diff,
    }


def check_c3_engine_integrity() -> dict[str, Any]:
    pyphi_pkg = Path(pyphi.__file__).resolve().parent
    ref_pkg = Path("/workspace/pyphi-b78/pyphi")
    pkg_files = sorted(p.relative_to(pyphi_pkg) for p in pyphi_pkg.rglob("*.py"))
    modified: list[str] = []
    if ref_pkg.exists():
        for rel in pkg_files:
            ref_f = ref_pkg / rel
            if not ref_f.exists() or (pyphi_pkg / rel).read_bytes() != ref_f.read_bytes():
                modified.append(str(rel))
    stub_path = pyphi_pkg.parent / "graphillion.py"
    return {
        "pyphi_path": str(pyphi_pkg),
        "reference_path": str(ref_pkg),
        "total_py_files": len(pkg_files),
        "modified_files_count": len(modified),
        "modified_files": modified,
        "graphillion_stub_present": stub_path.exists(),
        "graphillion_stub_path": str(stub_path),
        "pass": len(modified) == 0,
    }


def run_pyphi_audit(
    total_sia_calls: int,
    total_neg_raw: int,
    global_min_raw: float,
    c2_agg: dict[str, Any],
    live_unreachable: int,
    live_pickle_doubled: int,
) -> dict[str, Any]:
    _configure_pyphi()
    defects: dict[str, Any] = {}

    # 1. Negative raw sia.phi
    defects["PYPHI-N5-01_negative_raw_sia_phi"] = {
        "reproduced": total_neg_raw > 0,
        "source": "pyphi/new_big_phi/__init__.py:369-413",
        "total_sia_calls": total_sia_calls,
        "negative_raw_count": total_neg_raw,
        "min_raw_phi": global_min_raw,
    }

    # 2. C2 relabeling asymmetry
    defects["PYPHI-N5-02_c2_relabeling_asymmetry"] = {
        "reproduced": c2_agg["raw_asym_count"] > 0 or c2_agg["clamped_asym_count"] > 0,
        "source": "pyphi/subsystem.py:977-1056; pyphi/new_big_phi/__init__.py:369-413",
        "total_checks": c2_agg["total_checks"],
        "raw_asym_count": c2_agg["raw_asym_count"],
        "max_raw_diff": c2_agg["max_raw_diff"],
        "clamped_asym_count": c2_agg["clamped_asym_count"],
        "max_clamped_diff": c2_agg["max_clamped_diff"],
    }

    # 3. cm=None slowdown and drift on sparse vertical hierarchy (8 edges vs 25)
    tpm3, cm3 = build_tpm_and_cm(1.0, 0.0, "AND", 0.05)
    net_exp = pyphi.Network(tpm3, cm=cm3, node_labels=NODES)
    net_none = pyphi.Network(tpm3, cm=None, node_labels=NODES)
    probe_states = ALL_STATES[:8]
    t0 = time.perf_counter()
    phis_exp = [float(nbp.sia(pyphi.Subsystem(net_exp, s, range(N_NODES))).phi) for s in probe_states]
    dt_exp = time.perf_counter() - t0
    t0 = time.perf_counter()
    phis_none = [float(nbp.sia(pyphi.Subsystem(net_none, s, range(N_NODES))).phi) for s in probe_states]
    dt_none = time.perf_counter() - t0
    max_raw_drift = max(abs(a - b) for a, b in zip(phis_exp, phis_none))
    max_cl_drift = max(abs(max(0.0, a) - max(0.0, b)) for a, b in zip(phis_exp, phis_none))
    slowdown = dt_none / max(dt_exp, 1e-9)
    defects["PYPHI-N5-03_cm_none_slowdown_and_drift"] = {
        "reproduced": (slowdown >= 1.25) or (max_raw_drift > 1e-9),
        "source": "pyphi/network.py:58-75",
        "probe_network": "(v=1.0, h=0.0, AND, eps=0.05)",
        "n_states_probed": len(probe_states),
        "dt_explicit_cm_s": round(dt_exp, 4),
        "dt_cm_none_s": round(dt_none, 4),
        "slowdown_x": round(slowdown, 3),
        "max_raw_phi_drift": max_raw_drift,
        "max_clamped_phi_drift": max_cl_drift,
        "explicit_cm_edges": int(cm3.sum()),
        "cm_none_edges": int(net_none.cm.sum()),
    }

    # 4. infer_cm ghost edge under 1e-9 perturbation
    rng = np.random.default_rng(20261218)
    pert = 1e-9
    tpm_pert = np.clip(tpm3 + rng.uniform(-pert, pert, size=tpm3.shape), 0.0, 1.0)
    inferred_cm = pyphi_tpm.ExplicitTPM(tpm_pert).infer_cm()
    ghost_edges = int(inferred_cm.sum()) - int(cm3.sum())
    net_ghost = pyphi.Network(tpm_pert, cm=inferred_cm, node_labels=NODES)
    t0 = time.perf_counter()
    phis_ghost = [float(nbp.sia(pyphi.Subsystem(net_ghost, s, range(N_NODES))).phi) for s in probe_states]
    dt_ghost = time.perf_counter() - t0
    ghost_drift = max(abs(a - b) for a, b in zip(phis_exp, phis_ghost))
    defects["PYPHI-N5-04_infer_cm_ghost_edge"] = {
        "reproduced": ghost_edges > 0,
        "source": "pyphi/tpm.py:478-488",
        "perturbation": pert,
        "true_edges": int(cm3.sum()),
        "inferred_edges": int(inferred_cm.sum()),
        "ghost_edges_added": ghost_edges,
        "dt_explicit_cm_s": round(dt_exp, 4),
        "dt_ghost_cm_s": round(dt_ghost, 4),
        "slowdown_x": round(dt_ghost / max(dt_exp, 1e-9), 3),
        "max_raw_phi_drift": ghost_drift,
    }

    # 5. _cut_matrices(5, symmetric=True) produces asymmetric matrices
    mats = list(pyphi_partition._cut_matrices(N_NODES, symmetric=True))
    asym_mats = sum(1 for m in mats if not np.array_equal(m, m.T))
    defects["PYPHI-N5-05_cut_matrices_symmetric_bug"] = {
        "reproduced": asym_mats > 0,
        "source": "pyphi/partition.py:721-745",
        "n": N_NODES,
        "total_matrices": len(mats),
        "asymmetric_count": asym_mats,
        "asymmetric_pct": round(100.0 * asym_mats / len(mats), 2),
    }

    # 6. StateUnreachableError pickle doubling
    defects["PYPHI-N5-06_state_unreachable_pickle_doubling"] = {
        "reproduced": live_pickle_doubled > 0,
        "source": "pyphi/exceptions.py:13-19",
        "live_unreachable_errors": live_unreachable,
        "pickle_doubled_count": live_pickle_doubled,
    }

    # 7. NullPhiStructure AttributeError on .subsystem
    tpm_null, cm_null = build_tpm_and_cm(1.0, 1.0, "AND", 0.50)
    net_null = pyphi.Network(tpm_null, cm=cm_null, node_labels=NODES)
    mc_null = nbp.maximal_complex(net_null, (0, 0, 0, 0, 0))
    attr_err = None
    try:
        _ = mc_null.subsystem
    except AttributeError as exc:
        attr_err = str(exc)
    defects["PYPHI-N5-07_null_phi_structure_attribute_error"] = {
        "reproduced": attr_err is not None,
        "source": "pyphi/new_big_phi/__init__.py:519-526",
        "returned_type": type(mc_null).__name__,
        "attribute_error": attr_err,
    }

    # 8. ExplicitTPM.conditionally_independent() crashes on 2D state-by-node TPM
    ci_err = None
    try:
        pyphi_tpm.ExplicitTPM(tpm3).conditionally_independent()
    except ValueError as exc:
        ci_err = str(exc)
    defects["PYPHI-N5-08_conditionally_independent_2d_crash"] = {
        "reproduced": ci_err is not None,
        "source": "pyphi/tpm.py:329-347",
        "tpm_shape": list(tpm3.shape),
        "value_error": ci_err,
    }

    # 9. backward_tpm ignores VALIDATE_SUBSYSTEM_STATES = False
    tpm_det, cm_det = build_tpm_and_cm(1.0, 0.0, "AND", 0.0)
    net_det = pyphi.Network(tpm_det, cm=cm_det, node_labels=NODES)
    bt_err = None
    bt_state = None
    pyphi.config.VALIDATE_SUBSYSTEM_STATES = False
    try:
        for s in ALL_STATES:
            try:
                pyphi.Subsystem(net_det, s, range(N_NODES))
            except StateUnreachableError as exc:
                bt_err = str(exc)
                bt_state = s
                break
    finally:
        pyphi.config.VALIDATE_SUBSYSTEM_STATES = True
    defects["PYPHI-N5-09_backward_tpm_ignores_validate_flag"] = {
        "reproduced": bt_err is not None,
        "source": "pyphi/tpm.py:675-709",
        "validate_flag": False,
        "state": list(bt_state) if bt_state is not None else None,
        "raised_error": bt_err,
    }

    # 10. maximal_complex relabeling flips on (v=1.0, h=1.0, MAJ, eps=0.05)
    tpm10, cm10 = build_tpm_and_cm(1.0, 1.0, "MAJ", 0.05)
    p_tpm10, p_cm10 = permute_tpm_and_cm(tpm10, cm10, C2_PERM)
    net10 = pyphi.Network(tpm10, cm=cm10, node_labels=NODES)
    p_net10 = pyphi.Network(p_tpm10, cm=p_cm10, node_labels=tuple(NODES[i] for i in C2_PERM))
    flips = 0
    null_returns = 0
    n_mc_states = 16
    for s in ALL_STATES[:n_mc_states]:
        ps = tuple(s[old_i] for old_i in C2_PERM)
        m1 = nbp.maximal_complex(net10, s)
        m2 = nbp.maximal_complex(p_net10, ps)
        if isinstance(m1, nbp.NullPhiStructure) or isinstance(m2, nbp.NullPhiStructure):
            null_returns += 1
            if type(m1) is not type(m2):
                flips += 1
            continue
        lbl1 = tuple(sorted(NODES[i] for i in m1.node_indices))
        lbl2 = tuple(sorted(NODES[C2_PERM[i]] for i in m2.node_indices))
        if lbl1 != lbl2:
            flips += 1
    defects["PYPHI-N5-10_maximal_complex_relabeling_flips"] = {
        "reproduced": flips > 0,
        "source": "pyphi/new_big_phi/__init__.py:578-582",
        "probe_network": "(v=1.0, h=1.0, MAJ, eps=0.05)",
        "states_checked": n_mc_states,
        "flips": flips,
        "live_null_returns": null_returns,
    }

    reproduced_count = sum(1 for d in defects.values() if d["reproduced"])
    return {
        "total_defects_checked": len(defects),
        "reproduced_count": reproduced_count,
        "defects": defects,
    }


def evaluate_hypotheses(
    main_grid: list[dict[str, Any]],
    corner_sweep: list[dict[str, Any]],
    audit: dict[str, Any],
    c1_pass: bool,
    c3: dict[str, Any],
) -> dict[str, Any]:
    by_main = {(r["v"], r["h"], r["rule"]): r for r in main_grid}

    # H1
    horiz_phi5 = [by_main[(0.0, 1.0, rule)]["mean_phi5_clamped"] for rule in RULES]
    vert_phi5 = [by_main[(1.0, 0.0, rule)]["mean_phi5_clamped"] for rule in RULES]
    mat_phi5 = [by_main[(1.0, 1.0, rule)]["mean_phi5_clamped"] for rule in RULES]
    mean_horiz = float(np.mean(horiz_phi5))
    mean_vert = float(np.mean(vert_phi5))
    mean_mat = float(np.mean(mat_phi5))
    h1_pass = (
        all(x == 0.0 for x in horiz_phi5)
        and mean_vert > 0.05
        and mean_mat > 0.05
        and mean_mat > mean_vert
    )

    # H2
    exec_horiz = float(np.mean([by_main[(0.0, 1.0, r)]["exec_inclusion_rate"] for r in RULES]))
    exec_vert_by_rule = {r: by_main[(1.0, 0.0, r)]["exec_inclusion_rate"] for r in RULES}
    exec_mat_by_rule = {r: by_main[(1.0, 1.0, r)]["exec_inclusion_rate"] for r in RULES}
    mean_exec_vert = float(np.mean(list(exec_vert_by_rule.values())))
    mean_exec_mat = float(np.mean(list(exec_mat_by_rule.values())))
    max_drop_pp = max(
        (exec_vert_by_rule[r] - exec_mat_by_rule[r]) * 100.0 for r in RULES
    )
    h2_pass = (
        exec_horiz == 0.0
        and mean_exec_vert >= 0.75
        and max_drop_pp >= 10.0
    )

    # H3
    overall_full_win = float(np.mean([r["full_win_rate"] for r in main_grid]))
    v0_full_win = float(np.mean([r["full_win_rate"] for r in main_grid if r["v"] == 0.0]))
    mat_xor_full_win = by_main[(1.0, 1.0, "XOR")]["full_win_rate"]
    max_full_win = max(r["full_win_rate"] for r in main_grid)
    h3_pass = (
        overall_full_win < 0.50
        and v0_full_win == 0.0
        and mat_xor_full_win >= 0.50
        and abs(mat_xor_full_win - max_full_win) <= 1e-12
    )

    # H4
    connected = [r for r in main_grid if r["v"] > 0.0]
    rule_means = {
        rule: float(np.mean([r["mean_phi5_clamped"] for r in connected if r["rule"] == rule]))
        for rule in RULES
    }
    xor_and_ratio = (
        rule_means["XOR"] / rule_means["AND"] if rule_means["AND"] > 0 else float("inf")
    )
    h4_pass = (
        rule_means["XOR"] > rule_means["MAJ"] > rule_means["AND"]
        and xor_and_ratio >= 2.0
    )

    # H5
    by_corner = {(r["v"], r["h"], r["rule"], r["eps"]): r for r in corner_sweep}
    monotone_checks: dict[str, bool] = {}
    det_drops: dict[str, bool] = {}
    pos_eps = (0.01, 0.05, 0.15, 0.30, 0.50)
    for v, h in ((1.0, 0.0), (1.0, 1.0)):
        for rule in RULES:
            seq = [by_corner[(v, h, rule, e)]["mean_phi5_clamped"] for e in pos_eps]
            key = f"v={v},h={h},{rule}"
            monotone_checks[key] = all(
                seq[i] >= seq[i + 1] - 1e-12 for i in range(len(seq) - 1)
            ) and seq[-1] == 0.0
            phi_0 = by_corner[(v, h, rule, 0.0)]["mean_phi5_clamped"]
            det_drops[key] = phi_0 < seq[0] - 1e-12
    h5_pass = all(monotone_checks.values()) and c1_pass

    # H6
    h6_pass = c3["pass"] and audit["reproduced_count"] >= 8

    return {
        "H1": {
            "supported": h1_pass,
            "mean_phi5_horiz": mean_horiz,
            "mean_phi5_vert": mean_vert,
            "mean_phi5_matrix": mean_mat,
            "per_rule_vert": dict(zip(RULES, vert_phi5)),
            "per_rule_matrix": dict(zip(RULES, mat_phi5)),
        },
        "H2": {
            "supported": h2_pass,
            "exec_inclusion_horiz": exec_horiz,
            "mean_exec_inclusion_vert": mean_exec_vert,
            "mean_exec_inclusion_matrix": mean_exec_mat,
            "per_rule_vert": exec_vert_by_rule,
            "per_rule_matrix": exec_mat_by_rule,
            "max_drop_vert_to_matrix_pp": max_drop_pp,
        },
        "H3": {
            "supported": h3_pass,
            "overall_full_win_rate": overall_full_win,
            "v0_full_win_rate": v0_full_win,
            "matrix_xor_full_win_rate": mat_xor_full_win,
            "max_full_win_rate": max_full_win,
        },
        "H4": {
            "supported": h4_pass,
            "connected_rule_means": rule_means,
            "xor_to_and_ratio": xor_and_ratio,
        },
        "H5": {
            "supported": h5_pass,
            "monotone_over_positive_eps": monotone_checks,
            "eps0_drop_vs_eps001": det_drops,
        },
        "H6": {
            "supported": h6_pass,
            "reproduced_count": audit["reproduced_count"],
            "total_defects_checked": audit["total_defects_checked"],
            "c3_pass": c3["pass"],
        },
    }


def run_quick() -> None:
    _configure_pyphi()
    t0 = time.perf_counter()
    quick_states = (
        (0, 0, 0, 0, 0),
        (1, 1, 1, 1, 1),
        (1, 1, 0, 1, 0),
        (0, 1, 1, 0, 1),
    )
    tasks = [
        (0.0, 1.0, "XOR", 0.05),
        (1.0, 0.0, "XOR", 0.05),
        (1.0, 1.0, "XOR", 0.05),
        (1.0, 0.0, "AND", 0.05),
        (1.0, 1.0, "AND", 0.05),
        (1.0, 1.0, "XOR", 0.50),
    ]
    for v, h, rule, eps in tasks:
        tpm, cm = build_tpm_and_cm(v, h, rule, eps)
        net = pyphi.Network(tpm, cm=cm, node_labels=NODES)
        phi5_vals = []
        win_vals = []
        exec_inc = 0
        full_win = 0
        for s in quick_states:
            best_phi = -1.0
            best_sub: tuple[int, ...] = ()
            p5 = 0.0
            for subset in CANDIDATE_SUBSETS:
                p = max(0.0, float(nbp.sia(pyphi.Subsystem(net, s, subset)).phi))
                if len(subset) == N_NODES:
                    p5 = p
                if p > best_phi + 1e-12 or (
                    abs(p - best_phi) <= 1e-12
                    and (len(subset) > len(best_sub) or (len(subset) == len(best_sub) and subset < best_sub))
                ):
                    best_phi = p
                    best_sub = subset
            phi5_vals.append(p5)
            if best_phi > 1e-12:
                win_vals.append(best_phi)
                if 0 in best_sub:
                    exec_inc += 1
                if len(best_sub) == N_NODES:
                    full_win += 1
            else:
                win_vals.append(0.0)
        n_q = len(quick_states)
        print(
            f"v={v:.1f} h={h:.1f} rule={rule} eps={eps:.2f} "
            f"phi5={float(np.mean(phi5_vals)):.6f} win_phi={float(np.mean(win_vals)):.6f} "
            f"exec_inc={exec_inc / n_q:.4f} full_win={full_win / n_q:.4f}"
        )
    print(f"quick_done elapsed={time.perf_counter() - t0:.2f}s")


def run_full(jobs: int) -> None:
    _configure_pyphi()
    jobs = max(1, min(jobs, 2))
    t_start = time.perf_counter()

    # Build unique network tasks: 27 main + 45 additional corner noise tasks = 72 unique
    main_tasks = [
        (v, h, rule, 0.05)
        for v in V_GRID
        for h in H_GRID
        for rule in RULES
    ]
    corner_tasks = [
        (v, h, rule, eps)
        for (v, h) in CORNERS
        for rule in RULES
        for eps in NOISE_GRID
    ]
    unique_tasks = list(dict.fromkeys(main_tasks + corner_tasks))

    if jobs == 1:
        results_list = [_evaluate_network(t) for t in unique_tasks]
    else:
        with ProcessPoolExecutor(max_workers=jobs) as ex:
            results_list = list(ex.map(_evaluate_network, unique_tasks))

    by_task = {(r["v"], r["h"], r["rule"], r["eps"]): r for r in results_list}
    main_grid = [by_task[t] for t in main_tasks]
    corner_sweep = [by_task[t] for t in corner_tasks]

    # C1 null check across all eps=0.50 corner networks
    c1_rows = [r for r in corner_sweep if r["eps"] == 0.50]
    c1_max_phi = max(max(r["max_phi5_clamped"], r["max_win_phi"]) for r in c1_rows)
    c1_pass = c1_max_phi == 0.0

    # C2 relabeling invariance on 6 connected corners at eps=0.05
    c2_tasks = [
        (v, h, rule, 0.05)
        for (v, h) in ((1.0, 0.0), (1.0, 1.0))
        for rule in RULES
    ]
    if jobs == 1:
        c2_rows = [_evaluate_c2_pair(t) for t in c2_tasks]
    else:
        with ProcessPoolExecutor(max_workers=jobs) as ex:
            c2_rows = list(ex.map(_evaluate_c2_pair, c2_tasks))

    c2_agg = {
        "perm": list(C2_PERM),
        "networks_checked": len(c2_rows),
        "total_checks": sum(r["checks"] for r in c2_rows),
        "raw_asym_count": sum(r["raw_asym"] for r in c2_rows),
        "clamped_asym_count": sum(r["clamped_asym"] for r in c2_rows),
        "max_raw_diff": max(r["max_raw_diff"] for r in c2_rows),
        "max_clamped_diff": max(r["max_clamped_diff"] for r in c2_rows),
        "pass_clamped": sum(r["clamped_asym"] for r in c2_rows) == 0,
        "per_network": c2_rows,
    }

    # C3 engine integrity
    c3 = check_c3_engine_integrity()

    # Global counters across unique networks + C2
    total_sia_calls = sum(r["sia_calls"] for r in results_list) + sum(r["sia_calls"] for r in c2_rows)
    total_neg_raw = sum(r["negative_raw_count"] for r in results_list) + sum(r["neg_raw"] for r in c2_rows)
    mins = [r["min_raw_phi"] for r in results_list if r["min_raw_phi"] is not None] + [
        r["min_raw"] for r in c2_rows if r["min_raw"] < float("inf")
    ]
    global_min_raw = min(mins) if mins else 0.0
    live_unreachable = sum(r["unreachable_errors"] for r in results_list)
    live_pickle_doubled = sum(r["pickle_doubled_count"] for r in results_list)

    # PyPhi 4.0 upstream audit
    audit = run_pyphi_audit(
        total_sia_calls=total_sia_calls,
        total_neg_raw=total_neg_raw,
        global_min_raw=global_min_raw,
        c2_agg=c2_agg,
        live_unreachable=live_unreachable,
        live_pickle_doubled=live_pickle_doubled,
    )

    hypotheses = evaluate_hypotheses(main_grid, corner_sweep, audit, c1_pass, c3)
    total_runtime = round(time.perf_counter() - t_start, 2)

    out_dir = Path(__file__).resolve().parent / "results"
    out_dir.mkdir(parents=True, exist_ok=True)

    summary = {
        "study": "hierarchical_two_tier_org_n5",
        "nodes": list(NODES),
        "n_nodes": N_NODES,
        "unique_networks": len(unique_tasks),
        "main_grid_networks": len(main_grid),
        "corner_sweep_evaluations": len(corner_sweep),
        "total_sia_calls": total_sia_calls,
        "total_runtime_s": total_runtime,
        "jobs": jobs,
        "controls": {
            "C1_null_eps_050": {
                "networks_checked": len(c1_rows),
                "max_clamped_phi": c1_max_phi,
                "pass": c1_pass,
            },
            "C2_relabeling_invariance": c2_agg,
            "C3_engine_integrity": c3,
        },
        "hypotheses": hypotheses,
        "main_grid": main_grid,
        "corner_sweep": corner_sweep,
    }

    (out_dir / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")
    (out_dir / "pyphi_audit.json").write_text(json.dumps(audit, indent=2) + "\n")

    print(
        f"DONE unique_networks={len(unique_tasks)} total_sia_calls={total_sia_calls} "
        f"runtime_s={total_runtime:.2f} C1={c1_pass} C2_clamped={c2_agg['pass_clamped']} "
        f"C3={c3['pass']} audit={audit['reproduced_count']}/{audit['total_defects_checked']}"
    )
    for hk, hv in hypotheses.items():
        print(f"  {hk}: supported={hv['supported']}")


def main() -> None:
    parser = argparse.ArgumentParser(description="Hierarchical Two-Tier Org (n=5) IIT 4.0 study")
    parser.add_argument("--quick", action="store_true", help="Run fast deterministic CI subset")
    parser.add_argument("--jobs", type=int, default=2, help="Parallel worker processes (max 2)")
    args = parser.parse_args()
    if args.quick:
        run_quick()
    else:
        run_full(jobs=args.jobs)


if __name__ == "__main__":
    main()
