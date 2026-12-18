"""Topology Density Spectrum: Directed 4-Cycle to Complete Clique K_4 (n = 4).

Exact IIT 4.0 pyphi.new_big_phi.sia() study sweeping seven canonical 4-node
directed topologies (C4, B4, chorded ring, W4, K4-e, K4, K4+) across five
update rules (AND, XOR, MAJ, THRESH_2, THRESH_3) to test IIT's
over-connection / redundancy-collapse hypothesis.
"""

from __future__ import annotations

import argparse
import concurrent.futures
import hashlib
import importlib.metadata
import itertools
import json
import os
import pathlib
import pickle
import time
import warnings
from typing import Any

import numpy as np

os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")

import pyphi
from pyphi import jsonify, new_big_phi
from pyphi.exceptions import StateUnreachableError
from pyphi.partition import _cut_matrices
from pyphi.tpm import ExplicitTPM

pyphi.config.PROGRESS_BARS = False
pyphi.config.PARALLEL = False
pyphi.config.VALIDATE_SUBSYSTEM_STATES = True

NODE_LABELS = ("A", "B", "C", "D")
N_NODES = 4
RULES = ("AND", "XOR", "MAJ", "THRESH_2", "THRESH_3")
TOPOS = ("C4", "B4", "CHORD", "W4", "K4E", "K4", "K4P")
DENSITY_ORDER = ("C4", "B4", "CHORD", "K4E", "W4", "K4", "K4P")
SPARSE_SET = ("C4", "B4", "CHORD")
MAIN_EPS = 0.05
NOISE_EPS = (0.0, 0.01, 0.05, 0.15, 0.30, 0.50)
NOISE_TOPOS = ("C4", "B4", "K4", "K4P")
NOISE_RULES = ("AND", "XOR", "MAJ")
EXPECTED_PYPHI_SHA256 = "54e4f3f404e52b9604cb7c08afd6eacc8c8d975a79bbe2c038d7089e5716d471"

# Automorphisms (perm[k] = old index placed at new index k)
C2_PERMS: dict[str, dict[str, tuple[int, ...]]] = {
    "C4": {
        "rotation": (3, 0, 1, 2),
        "rotation2": (2, 3, 0, 1),
        "reversal": (3, 2, 1, 0),
    },
    "K4": {
        "cycle3": (2, 0, 1, 3),
        "transposition": (1, 0, 2, 3),
        "reversal": (3, 2, 1, 0),
    },
}

SUBSETS: tuple[tuple[int, ...], ...] = tuple(
    s for k in (2, 3, 4) for s in itertools.combinations(range(N_NODES), k)
)
SUBSET_NAMES = {s: "".join(NODE_LABELS[i] for i in s) for s in SUBSETS}
STATES: tuple[tuple[int, ...], ...] = tuple(
    tuple((idx >> i) & 1 for i in range(N_NODES)) for idx in range(1 << N_NODES)
)
TOL = 1e-9


def compute_pyphi_disk_sha256() -> tuple[int, str]:
    pyphi_dir = pathlib.Path(pyphi.__file__).resolve().parent
    py_files = sorted(pyphi_dir.rglob("*.py"))
    lines = [f"{hashlib.sha256(p.read_bytes()).hexdigest()}  {p}\n" for p in py_files]
    return len(py_files), hashlib.sha256("".join(lines).encode("utf-8")).hexdigest()


def topology_edges(topo: str) -> set[tuple[int, int]]:
    """Directed edges (src, dst) on square A-B-C-D-A (0,1,2,3)."""
    ring = [(0, 1), (1, 2), (2, 3), (3, 0)]
    bidir_ring = set(ring) | {(d, s) for s, d in ring}
    if topo == "C4":
        return set(ring)
    if topo == "B4":
        return bidir_ring
    if topo == "CHORD":
        return bidir_ring | {(0, 2), (2, 0)}
    if topo == "W4":
        spokes = {(0, 1), (1, 0), (0, 2), (2, 0), (0, 3), (3, 0)}
        rim = {(1, 2), (2, 1), (2, 3), (3, 2), (1, 3), (3, 1)}
        return spokes | rim
    full = {(i, j) for i in range(4) for j in range(4) if i != j}
    if topo == "K4E":
        return full - {(2, 3)}
    if topo == "K4":
        return full
    if topo == "K4P":
        return full | {(i, i) for i in range(4)}
    raise ValueError(f"Unknown topology: {topo}")


def topology_cm(topo: str) -> np.ndarray:
    cm = np.zeros((N_NODES, N_NODES), dtype=int)
    for s, d in topology_edges(topo):
        cm[s, d] = 1
    return cm


def apply_rule(rule: str, inputs: list[int]) -> float:
    k = len(inputs)
    s = sum(inputs)
    if rule == "AND":
        return 1.0 if s == k else 0.0
    if rule == "XOR":
        return float(s % 2)
    if rule == "MAJ":
        if 2 * s > k:
            return 1.0
        if 2 * s < k:
            return 0.0
        return 0.5
    if rule == "THRESH_2":
        return 1.0 if s >= 2 else 0.0
    if rule == "THRESH_3":
        return 1.0 if s >= 3 else 0.0
    raise ValueError(f"Unknown rule: {rule}")


def build_tpm_and_cm(topo: str, rule: str, eps: float) -> tuple[np.ndarray, np.ndarray]:
    cm = topology_cm(topo)
    tpm = np.zeros((1 << N_NODES, N_NODES), dtype=float)
    for idx, state in enumerate(STATES):
        for j in range(N_NODES):
            inputs = [state[i] for i in range(N_NODES) if cm[i, j] == 1]
            p_det = apply_rule(rule, inputs)
            tpm[idx, j] = (1.0 - 2.0 * eps) * p_det + eps
    return tpm, cm


def permute_tpm_cm(
    tpm: np.ndarray, cm: np.ndarray, perm: tuple[int, ...]
) -> tuple[np.ndarray, np.ndarray]:
    """Relabel nodes so new index k corresponds to old index perm[k]."""
    n = len(perm)
    new_tpm = np.zeros_like(tpm)
    for new_idx in range(1 << n):
        new_state = tuple((new_idx >> k) & 1 for k in range(n))
        old_state = [0] * n
        for new_k, old_k in enumerate(perm):
            old_state[old_k] = new_state[new_k]
        old_idx = sum((old_state[i] << i) for i in range(n))
        for new_k, old_k in enumerate(perm):
            new_tpm[new_idx, new_k] = tpm[old_idx, old_k]
    new_cm = cm[np.ix_(perm, perm)].copy()
    return new_tpm, new_cm


def evaluate_cell(params: tuple[str, str, float]) -> dict[str, Any]:
    """Evaluate all 11 multi-node subsets x 16 states for one (topo, rule, eps) cell."""
    pyphi.config.PROGRESS_BARS = False
    pyphi.config.PARALLEL = False
    topo, rule, eps = params
    tpm, cm = build_tpm_and_cm(topo, rule, eps)
    net = pyphi.Network(tpm, cm=cm, node_labels=NODE_LABELS)

    subset_raw: dict[tuple[int, ...], list[float | None]] = {s: [] for s in SUBSETS}
    subset_clamped: dict[tuple[int, ...], list[float]] = {s: [] for s in SUBSETS}
    neg_count = 0
    min_raw = 0.0
    min_raw_example: dict[str, Any] | None = None
    unreachable_count = 0
    sia_calls = 0

    for state in STATES:
        for s in SUBSETS:
            sia_calls += 1
            try:
                res = new_big_phi.sia(pyphi.Subsystem(net, state, s))
                raw = float(res.phi)
                subset_raw[s].append(raw)
                subset_clamped[s].append(max(0.0, raw))
                if raw < -TOL:
                    neg_count += 1
                    if raw < min_raw:
                        min_raw = raw
                        min_raw_example = {
                            "topo": topo, "rule": rule, "eps": eps,
                            "subset": SUBSET_NAMES[s], "state": list(state), "raw_phi": raw,
                        }
            except StateUnreachableError:
                unreachable_count += 1
                subset_raw[s].append(None)
                subset_clamped[s].append(0.0)

    pos_states = 0
    unique_4_wins = 0
    unique_wins_by_subset: dict[str, int] = {SUBSET_NAMES[s]: 0 for s in SUBSETS}
    tie_states = 0
    winner_phis: list[float] = []
    node_inc_pos = [0, 0, 0, 0]

    for state_idx in range(len(STATES)):
        vals = {s: subset_clamped[s][state_idx] for s in SUBSETS}
        best = max(vals.values())
        winner_phis.append(best)
        if best <= TOL:
            continue
        pos_states += 1
        winners = [s for s, v in vals.items() if abs(v - best) <= TOL]
        for k in range(N_NODES):
            if any(k in s for s in winners):
                node_inc_pos[k] += 1
        if len(winners) == 1:
            win_s = winners[0]
            unique_wins_by_subset[SUBSET_NAMES[win_s]] += 1
            if win_s == (0, 1, 2, 3):
                unique_4_wins += 1
        else:
            tie_states += 1

    subset_means = {SUBSET_NAMES[s]: float(np.mean(subset_clamped[s])) for s in SUBSETS}
    subset_maxes = {SUBSET_NAMES[s]: float(np.max(subset_clamped[s])) for s in SUBSETS}

    return {
        "topo": topo,
        "rule": rule,
        "eps": eps,
        "edges": int(cm.sum()),
        "sia_calls": sia_calls,
        "unreachable_count": unreachable_count,
        "neg_raw_count": neg_count,
        "min_raw_phi": min_raw,
        "min_raw_example": min_raw_example,
        "mean_phi_4": subset_means["ABCD"],
        "max_phi_4": subset_maxes["ABCD"],
        "mean_winner_phi": float(np.mean(winner_phis)),
        "max_subset_phi": float(max(subset_maxes.values())),
        "pos_states": pos_states,
        "tie_states": tie_states,
        "unique_4_wins": unique_4_wins,
        "unique_4_rate_pos": (unique_4_wins / pos_states) if pos_states > 0 else 0.0,
        "node_inclusion_pos": {
            NODE_LABELS[k]: (node_inc_pos[k] / pos_states) if pos_states > 0 else 0.0
            for k in range(N_NODES)
        },
        "unique_wins_by_subset": {k: v for k, v in unique_wins_by_subset.items() if v > 0},
        "subset_means": subset_means,
    }


def _worker_raise_unreachable(state: tuple[int, ...]) -> None:
    raise StateUnreachableError(state)


def run_cells(params: list[tuple[str, str, float]], jobs: int) -> list[dict[str, Any]]:
    if jobs <= 1:
        return [evaluate_cell(p) for p in params]
    with concurrent.futures.ProcessPoolExecutor(max_workers=jobs) as ex:
        return list(ex.map(evaluate_cell, params))


def run_c1_control(cells_by_key: dict[tuple[str, str, float], dict[str, Any]]) -> dict[str, Any]:
    max_analytic_err = 0.0
    shape_ok = True
    bounds_ok = True
    cm_ok = True
    structural_only_edges = 0
    edge_counts = {t: int(topology_cm(t).sum()) for t in TOPOS}
    for (topo, rule, eps) in cells_by_key:
        tpm, cm = build_tpm_and_cm(topo, rule, eps)
        if tpm.shape != (16, 4) or cm.shape != (4, 4):
            shape_ok = False
        if float(tpm.min()) < 0.0 or float(tpm.max()) > 1.0:
            bounds_ok = False
        if eps < 0.50:
            for src in range(N_NODES):
                for dst in range(N_NODES):
                    depends = any(
                        abs(tpm[idx, dst] - tpm[idx ^ (1 << src), dst]) > 1e-12
                        for idx in range(16)
                    )
                    if depends and cm[src, dst] == 0:
                        cm_ok = False  # functional dependence outside structural CM
                    elif (not depends) and cm[src, dst] == 1:
                        # Structural edge that the rule renders functionally inert
                        # (e.g. THRESH_2/THRESH_3 on in-degree-1 nodes, constant output).
                        structural_only_edges += 1
        for idx, state in enumerate(STATES):
            for j in range(N_NODES):
                inputs = [state[i] for i in range(N_NODES) if cm[i, j] == 1]
                p = (1.0 - 2.0 * eps) * apply_rule(rule, inputs) + eps
                max_analytic_err = max(max_analytic_err, abs(tpm[idx, j] - p))

    eps05_cells = [v for (t, r, e), v in cells_by_key.items() if abs(e - 0.50) < 1e-12]
    max_phi_at_05 = max((c["mean_winner_phi"] for c in eps05_cells), default=0.0)
    max_subset_at_05 = max((c["max_subset_phi"] for c in eps05_cells), default=0.0)
    passed = (
        shape_ok and bounds_ok and cm_ok and max_analytic_err < 1e-12
        and len(eps05_cells) > 0 and max_phi_at_05 <= TOL and max_subset_at_05 <= TOL
    )
    return {
        "passed": passed,
        "shape_ok": shape_ok,
        "bounds_ok": bounds_ok,
        "cm_ok": cm_ok,
        "structural_only_edges_rule_inert": structural_only_edges,
        "max_analytic_err": max_analytic_err,
        "edge_counts": edge_counts,
        "eps05_cells_checked": len(eps05_cells),
        "max_winner_phi_at_eps05": max_phi_at_05,
        "max_subset_phi_at_eps05": max_subset_at_05,
    }


def _is_automorphism(topo: str, perm: tuple[int, ...]) -> bool:
    cm = topology_cm(topo)
    return bool(np.array_equal(cm[np.ix_(perm, perm)], cm))


def run_c2_control() -> dict[str, Any]:
    """Automorphism and reversal relabeling invariance on C4 and K4, all 5 rules."""
    total_checks = 0
    raw_asym = 0
    clamped_asym = 0
    max_raw_diff = 0.0
    max_clamped_diff = 0.0
    worst_raw_example = None
    worst_clamped_example = None
    automorphism_verified: dict[str, bool] = {}
    per_perm: dict[str, dict[str, int]] = {}
    sia_calls = 0

    for topo, perms in C2_PERMS.items():
        for rule in RULES:
            tpm, cm = build_tpm_and_cm(topo, rule, MAIN_EPS)
            net_orig = pyphi.Network(tpm, cm=cm, node_labels=NODE_LABELS)
            orig_vals: dict[tuple[tuple[int, ...], tuple[int, ...]], float] = {}
            for state in STATES:
                for s in SUBSETS:
                    try:
                        orig_vals[(state, s)] = float(new_big_phi.sia(pyphi.Subsystem(net_orig, state, s)).phi)
                    except StateUnreachableError:
                        orig_vals[(state, s)] = 0.0
                    sia_calls += 1

            for pname, perm in perms.items():
                pcm = topology_cm(topo)[np.ix_(perm, perm)]
                automorphism_verified[f"{topo}:{pname}"] = bool(
                    np.array_equal(pcm, topology_cm(topo))
                    or np.array_equal(pcm, topology_cm(topo).T)
                )
                inv_perm = [0] * N_NODES
                for new_k, old_k in enumerate(perm):
                    inv_perm[old_k] = new_k
                p_tpm, p_cm = permute_tpm_cm(tpm, cm, perm)
                net_p = pyphi.Network(p_tpm, cm=p_cm, node_labels=tuple(NODE_LABELS[k] for k in perm))
                key = f"{topo}:{pname}"
                per_perm.setdefault(key, {"checks": 0, "raw_asym": 0, "clamped_asym": 0})
                for state in STATES:
                    p_state = tuple(state[old_k] for old_k in perm)
                    for s in SUBSETS:
                        p_s = tuple(sorted(inv_perm[old_k] for old_k in s))
                        try:
                            v1 = float(new_big_phi.sia(pyphi.Subsystem(net_p, p_state, p_s)).phi)
                        except StateUnreachableError:
                            v1 = 0.0
                        sia_calls += 1
                        v0 = orig_vals[(state, s)]
                        c0, c1 = max(0.0, v0), max(0.0, v1)
                        total_checks += 1
                        per_perm[key]["checks"] += 1
                        rdiff = abs(v0 - v1)
                        cdiff = abs(c0 - c1)
                        if rdiff > TOL:
                            raw_asym += 1
                            per_perm[key]["raw_asym"] += 1
                            if rdiff > max_raw_diff:
                                max_raw_diff = rdiff
                                worst_raw_example = {
                                    "topo": topo, "perm": pname, "rule": rule,
                                    "subset": SUBSET_NAMES[s], "state": list(state),
                                    "raw_orig": v0, "raw_perm": v1, "diff": rdiff,
                                }
                        if cdiff > TOL:
                            clamped_asym += 1
                            per_perm[key]["clamped_asym"] += 1
                            if cdiff > max_clamped_diff:
                                max_clamped_diff = cdiff
                                worst_clamped_example = {
                                    "topo": topo, "perm": pname, "rule": rule,
                                    "subset": SUBSET_NAMES[s], "state": list(state),
                                    "clamped_orig": c0, "clamped_perm": c1, "diff": cdiff,
                                }
    return {
        "total_checks": total_checks,
        "sia_calls": sia_calls,
        "automorphism_verified": automorphism_verified,
        "per_perm": per_perm,
        "raw_asym_count": raw_asym,
        "max_raw_diff": max_raw_diff,
        "worst_raw_example": worst_raw_example,
        "clamped_asym_count": clamped_asym,
        "max_clamped_diff": max_clamped_diff,
        "worst_clamped_example": worst_clamped_example,
        "clamped_invariant": clamped_asym == 0,
    }


def run_pyphi_audit(
    all_cells: list[dict[str, Any]],
    c2_res: dict[str, Any],
    sha_before: tuple[int, str],
    sha_after: tuple[int, str],
) -> dict[str, Any]:
    """Run the 10-item PyPhi 4.0 upstream software-engineering audit."""
    defects: dict[str, dict[str, Any]] = {}

    total_sia = sum(c["sia_calls"] for c in all_cells)
    total_neg = sum(c["neg_raw_count"] for c in all_cells)
    min_raw = min((c["min_raw_phi"] for c in all_cells), default=0.0)
    min_ex = min(
        (c["min_raw_example"] for c in all_cells if c["min_raw_example"] is not None),
        key=lambda x: x["raw_phi"], default=None,
    )
    defects["1_negative_raw_sia_phi"] = {
        "reproduced": total_neg > 0,
        "source_ref": "pyphi/new_big_phi/__init__.py:297 (sia)",
        "neg_count": total_neg, "total_sia_calls": total_sia,
        "min_raw_phi": min_raw, "example": min_ex,
    }

    defects["2_relabeling_asymmetry"] = {
        "reproduced": (c2_res["raw_asym_count"] > 0) or (c2_res["clamped_asym_count"] > 0),
        "source_ref": "pyphi/new_big_phi/__init__.py:290-330 (sia_minimization_key / sia)",
        "total_checks": c2_res["total_checks"],
        "raw_asym_count": c2_res["raw_asym_count"],
        "max_raw_diff": c2_res["max_raw_diff"],
        "clamped_asym_count": c2_res["clamped_asym_count"],
        "max_clamped_diff": c2_res["max_clamped_diff"],
        "worst_raw_example": c2_res["worst_raw_example"],
        "worst_clamped_example": c2_res["worst_clamped_example"],
        "per_perm": c2_res["per_perm"],
    }

    mutated_nets = 0
    total_false_edges = 0
    total_missing_edges = 0
    main_count = 0
    mutated_list = []
    for topo in TOPOS:
        for rule in RULES:
            main_count += 1
            tpm, cm = build_tpm_and_cm(topo, rule, MAIN_EPS)
            inferred = ExplicitTPM(tpm).infer_cm().astype(int)
            if not np.array_equal(inferred, cm):
                mutated_nets += 1
                fe = int(np.sum((inferred == 1) & (cm == 0)))
                me = int(np.sum((inferred == 0) & (cm == 1)))
                total_false_edges += fe
                total_missing_edges += me
                mutated_list.append({"topo": topo, "rule": rule, "false_edges": fe, "missing_edges": me})
    defects["3_infer_cm_false_edges"] = {
        "reproduced": mutated_nets > 0,
        "source_ref": "pyphi/tpm.py:478 (ExplicitTPM.infer_cm)",
        "mutated_networks": mutated_nets,
        "total_networks_tested": main_count,
        "total_false_edges": total_false_edges,
        "total_missing_edges": total_missing_edges,
        "mutated": mutated_list,
    }

    tpm_k, cm_k = build_tpm_and_cm("K4", "XOR", MAIN_EPS)
    net_cm = pyphi.Network(tpm_k, cm=cm_k, node_labels=NODE_LABELS)
    net_none = pyphi.Network(tpm_k, cm=None, node_labels=NODE_LABELS)
    t0 = time.perf_counter()
    vals_cm = [float(new_big_phi.sia(pyphi.Subsystem(net_cm, st, (0, 1, 2, 3))).phi) for st in STATES]
    dt_cm = time.perf_counter() - t0
    t0 = time.perf_counter()
    vals_none = [float(new_big_phi.sia(pyphi.Subsystem(net_none, st, (0, 1, 2, 3))).phi) for st in STATES]
    dt_none = time.perf_counter() - t0
    slowdown_none = dt_none / max(dt_cm, 1e-9)
    max_drift_none = max(abs(a - b) for a, b in zip(vals_cm, vals_none))
    defects["4_cm_none_slowdown_and_drift"] = {
        "reproduced": (slowdown_none > 1.5) or (max_drift_none > TOL),
        "source_ref": "pyphi/network.py:98 (Network.__init__ cm is None)",
        "probe": "K4 XOR eps=0.05, full system, 16 states",
        "dt_explicit_cm_s": round(dt_cm, 6),
        "dt_cm_none_s": round(dt_none, 6),
        "slowdown_factor": round(slowdown_none, 3),
        "max_raw_phi_drift": max_drift_none,
    }

    # 5. 1e-9 ghost edge on B4 XOR (absent diagonal A -> C, index 0 -> 2)
    tpm_b, cm_b = build_tpm_and_cm("B4", "XOR", MAIN_EPS)
    tpm_ghost = tpm_b.copy()
    for idx, st in enumerate(STATES):
        if st[0] == 1:
            tpm_ghost[idx, 2] = min(1.0, tpm_ghost[idx, 2] + 1e-9)
    inferred_ghost = ExplicitTPM(tpm_ghost).infer_cm().astype(int)
    inferred_clean = ExplicitTPM(tpm_b).infer_cm().astype(int)
    ghost_extra_edges = int(np.sum((inferred_ghost == 1) & (cm_b == 0)))
    net_clean = pyphi.Network(tpm_b, cm=cm_b, node_labels=NODE_LABELS)
    net_ghost = pyphi.Network(tpm_ghost, cm=inferred_ghost, node_labels=NODE_LABELS)
    t0 = time.perf_counter()
    clean_vals = [float(new_big_phi.sia(pyphi.Subsystem(net_clean, st, (0, 1, 2, 3))).phi) for st in STATES]
    dt_clean = time.perf_counter() - t0
    t0 = time.perf_counter()
    ghost_vals = [float(new_big_phi.sia(pyphi.Subsystem(net_ghost, st, (0, 1, 2, 3))).phi) for st in STATES]
    dt_ghost = time.perf_counter() - t0
    defects["5_ghost_edge_1e9"] = {
        "reproduced": ghost_extra_edges > 0,
        "source_ref": "pyphi/tpm.py:478 (ExplicitTPM.infer_cm zero-tolerance equality)",
        "probe": "B4 XOR eps=0.05 + 1e-9 on absent A->C",
        "ghost_false_edges_vs_cm": ghost_extra_edges,
        "inferred_clean_edges": int(inferred_clean.sum()),
        "inferred_ghost_edges": int(inferred_ghost.sum()),
        "dt_explicit_cm_s": round(dt_clean, 6),
        "dt_ghost_s": round(dt_ghost, 6),
        "slowdown_factor": round(dt_ghost / max(dt_clean, 1e-9), 3),
        "max_raw_phi_drift": max(abs(a - b) for a, b in zip(clean_vals, ghost_vals)),
    }

    mc_tested = 0
    mc_singletons = 0
    mc_null_attr_err = 0
    mc_relabel_flips = 0
    perm_rev = (3, 2, 1, 0)
    for topo in ("C4", "B4", "K4", "K4P"):
        for rule in RULES:
            tpm, cm = build_tpm_and_cm(topo, rule, MAIN_EPS)
            net0 = pyphi.Network(tpm, cm=cm, node_labels=NODE_LABELS)
            p_tpm, p_cm = permute_tpm_cm(tpm, cm, perm_rev)
            net1 = pyphi.Network(p_tpm, cm=p_cm, node_labels=tuple(NODE_LABELS[k] for k in perm_rev))
            for st in STATES:
                mc_tested += 1
                mc0 = new_big_phi.maximal_complex(net0, st)
                p_st = tuple(st[k] for k in perm_rev)
                mc1 = new_big_phi.maximal_complex(net1, p_st)
                if type(mc0).__name__ == "NullPhiStructure":
                    try:
                        _ = mc0.node_indices
                    except AttributeError:
                        mc_null_attr_err += 1
                elif len(mc0.node_indices) == 1:
                    mc_singletons += 1
                n0 = type(mc0).__name__ == "NullPhiStructure"
                n1 = type(mc1).__name__ == "NullPhiStructure"
                if n0 != n1:
                    mc_relabel_flips += 1
                elif not n0:
                    s0 = set(NODE_LABELS[i] for i in mc0.node_indices)
                    s1 = set(NODE_LABELS[perm_rev[i]] for i in mc1.node_indices)
                    if s0 != s1:
                        mc_relabel_flips += 1
    defects["6_maximal_complex_and_null_phi_structure"] = {
        "reproduced": (mc_singletons > 0) or (mc_null_attr_err > 0) or (mc_relabel_flips > 0),
        "source_ref": "pyphi/new_big_phi/__init__.py:519 (NullPhiStructure) & :578 (maximal_complex)",
        "states_tested": mc_tested,
        "singleton_winners": mc_singletons,
        "null_phi_structure_attr_errors": mc_null_attr_err,
        "relabeling_flips": mc_relabel_flips,
    }

    live_unreachable = sum(c["unreachable_count"] for c in all_cells)
    err_orig = StateUnreachableError((1, 0, 1, 0))
    err_unpickled = pickle.loads(pickle.dumps(err_orig))
    pickle_doubled = len(str(err_unpickled)) > len(str(err_orig)) and "state" in str(err_unpickled).lower()
    pool_doubled = False
    pool_msg = ""
    with concurrent.futures.ProcessPoolExecutor(max_workers=1) as ex:
        fut = ex.submit(_worker_raise_unreachable, (1, 0, 1, 0))
        try:
            fut.result()
        except StateUnreachableError as e:
            pool_msg = str(e)
            pool_doubled = len(pool_msg) > len(str(err_orig))
    defects["7_state_unreachable_pickle_doubling"] = {
        "reproduced": (live_unreachable > 0) and (pickle_doubled or pool_doubled),
        "source_ref": "pyphi/exceptions.py:13-16 (StateUnreachableError.__init__)",
        "live_unreachable_count": live_unreachable,
        "orig_msg": str(err_orig),
        "unpickled_msg": str(err_unpickled),
        "pool_msg": pool_msg,
        "pickle_doubled": pickle_doubled,
        "pool_doubled": pool_doubled,
    }

    ci_reproduced = False
    try:
        res_ci = ExplicitTPM(tpm_k).conditionally_independent()
        ci_detail = f"returned {res_ci!r} on 2D state-by-node TPM"
        ci_reproduced = not bool(res_ci)
    except Exception as exc:
        ci_reproduced = True
        ci_detail = f"raised {type(exc).__name__}: {exc}"
    defects["8_conditionally_independent_2d_tpm"] = {
        "reproduced": ci_reproduced,
        "source_ref": "pyphi/tpm.py:329 (ExplicitTPM.conditionally_independent)",
        "detail": ci_detail,
    }

    mats = list(_cut_matrices(4, symmetric=True))
    asym_mats = sum(1 for m in mats if not np.array_equal(m, m.T))
    defects["9_cut_matrices_symmetric_asymmetry"] = {
        "reproduced": asym_mats > 0,
        "source_ref": "pyphi/partition.py:721 (_cut_matrices)",
        "total_matrices": len(mats),
        "asymmetric_matrices": asym_mats,
    }

    sia_sample = new_big_phi.sia(pyphi.Subsystem(net_cm, (0, 0, 0, 0), (0, 1, 2, 3)))
    with warnings.catch_warnings(record=True) as caught:
        warnings.simplefilter("always")
        jtxt = jsonify.dumps(sia_sample)
    warn_msgs = [f"{w.category.__name__}: {w.message}" for w in caught]
    has_ties_attr = hasattr(sia_sample, "ties")
    ties_in_json = '"ties"' in jtxt
    defects["10_jsonify_dumps_sia_warnings_or_ties"] = {
        "reproduced": (len(warn_msgs) > 0) or (has_ties_attr and not ties_in_json),
        "source_ref": "pyphi/jsonify.py:186 (dumps)",
        "warning_count": len(warn_msgs),
        "sample_warnings": warn_msgs[:5],
        "has_ties_attr": has_ties_attr,
        "ties_serialized": ties_in_json,
    }

    reproduced_count = sum(1 for dd in defects.values() if dd["reproduced"])
    return {
        "pyphi_version": importlib.metadata.version("pyphi"),
        "pyphi_files_count_before": sha_before[0],
        "pyphi_sha256_before": sha_before[1],
        "pyphi_files_count_after": sha_after[0],
        "pyphi_sha256_after": sha_after[1],
        "disk_unchanged": (sha_before == sha_after) and (sha_before[1] == EXPECTED_PYPHI_SHA256),
        "reproduced_count": reproduced_count,
        "total_probes": len(defects),
        "defects": defects,
    }


def score_hypotheses(
    cells: dict[tuple[str, str, float], dict[str, Any]],
    c2: dict[str, Any],
    audit: dict[str, Any],
) -> dict[str, Any]:
    # H1
    h1_detail: dict[str, Any] = {}
    h1_ok = True
    for rule in RULES:
        curve = {t: cells[(t, rule, MAIN_EPS)]["mean_phi_4"] for t in TOPOS}
        peak_val = max(curve.values())
        peaks = [t for t in DENSITY_ORDER if abs(curve[t] - peak_val) <= TOL]
        # peak topology = first in density order attaining the max
        peak_t = peaks[0]
        ok = (peak_t in SPARSE_SET) and (curve["K4"] < peak_val - TOL) and (curve["K4P"] < peak_val - TOL)
        h1_ok = h1_ok and ok
        h1_detail[rule] = {
            "curve_mean_phi_4": {t: round(curve[t], 6) for t in DENSITY_ORDER},
            "peak_topologies": peaks,
            "peak_phi_4": round(peak_val, 6),
            "ok": ok,
        }

    # H2
    h2_detail = {}
    h2_ok = True
    for rule in RULES:
        c = cells[("C4", rule, MAIN_EPS)]
        h2_detail[rule] = {
            "max_subset_phi": round(c["max_subset_phi"], 6),
            "mean_winner_phi": round(c["mean_winner_phi"], 6),
            "mean_phi_4": round(c["mean_phi_4"], 6),
            "pos_states": c["pos_states"],
        }
        if rule in ("THRESH_2", "THRESH_3"):
            h2_ok = h2_ok and c["max_subset_phi"] <= TOL
        else:
            h2_ok = h2_ok and c["mean_winner_phi"] > TOL

    # H3
    h3_detail = {}
    dense_ok = True
    for t in ("K4", "K4P"):
        v = {r: cells[(t, r, MAIN_EPS)]["mean_phi_4"] for r in RULES}
        ok = (
            v["XOR"] > v["THRESH_2"] + TOL and v["THRESH_2"] > v["AND"] + TOL
            and v["XOR"] > v["MAJ"] + TOL and v["THRESH_2"] > v["THRESH_3"] + TOL
        )
        dense_ok = dense_ok and ok
        h3_detail[t] = {"mean_phi_4": {r: round(x, 6) for r, x in v.items()}, "ok": ok}
    grand = {
        r: float(np.mean([cells[(t, r, MAIN_EPS)]["mean_phi_4"] for t in TOPOS])) for r in RULES
    }
    order = ("XOR", "THRESH_2", "AND", "MAJ", "THRESH_3")
    grand_ok = all(grand[order[i]] > grand[order[i + 1]] + TOL for i in range(len(order) - 1))
    h3_detail["main_grid_grand_mean_phi_4"] = {r: round(x, 6) for r, x in grand.items()}
    h3_detail["grand_order_ok"] = grand_ok
    h3_ok = dense_ok and grand_ok

    # H4
    w4k4 = {
        r: {
            "W4": round(cells[("W4", r, MAIN_EPS)]["mean_phi_4"], 9),
            "K4": round(cells[("K4", r, MAIN_EPS)]["mean_phi_4"], 9),
            "abs_diff": abs(cells[("W4", r, MAIN_EPS)]["mean_phi_4"] - cells[("K4", r, MAIN_EPS)]["mean_phi_4"]),
        }
        for r in RULES
    }
    w4k4_ok = all(v["abs_diff"] <= TOL for v in w4k4.values())
    h4_ok = c2["clamped_invariant"] and w4k4_ok and all(c2["automorphism_verified"].values())
    h4_detail = {
        "automorphism_verified": c2["automorphism_verified"],
        "clamped_asym_count": c2["clamped_asym_count"],
        "raw_asym_count": c2["raw_asym_count"],
        "total_checks": c2["total_checks"],
        "W4_vs_K4": w4k4,
        "W4_K4_agree": w4k4_ok,
    }

    # H5
    mono = 0
    non_mono = []
    curves = {}
    for t in NOISE_TOPOS:
        for r in NOISE_RULES:
            vals = [cells[(t, r, e)]["mean_winner_phi"] for e in NOISE_EPS]
            is_mono = all(vals[i] >= vals[i + 1] - TOL for i in range(len(vals) - 1)) and abs(vals[-1]) <= TOL
            key = f"{t},{r}"
            curves[key] = {"monotonic": is_mono, "values": [round(v, 6) for v in vals]}
            if is_mono:
                mono += 1
            else:
                non_mono.append(key)
    total_curves = len(NOISE_TOPOS) * len(NOISE_RULES)
    h5_ok = mono == total_curves
    h5_detail = {"monotonic_curves": mono, "total_curves": total_curves, "non_monotonic": non_mono, "curves": curves}

    h6_ok = (audit["reproduced_count"] >= 7) and audit["disk_unchanged"]
    h6_detail = {
        "reproduced_count": audit["reproduced_count"],
        "total_probes": audit["total_probes"],
        "disk_unchanged": audit["disk_unchanged"],
    }

    return {
        k: {"verdict": "SUPPORTED" if ok else "REFUTED", "detail": dt}
        for k, ok, dt in (
            ("H1", h1_ok, h1_detail), ("H2", h2_ok, h2_detail), ("H3", h3_ok, h3_detail),
            ("H4", h4_ok, h4_detail), ("H5", h5_ok, h5_detail), ("H6", h6_ok, h6_detail),
        )
    }


def _cell_line(c: dict[str, Any]) -> str:
    return (
        f"CELL topo={c['topo']} rule={c['rule']} eps={c['eps']:.2f} "
        f"phi4={c['mean_phi_4']:.6f} winner={c['mean_winner_phi']:.6f} "
        f"u4={c['unique_4_rate_pos']:.4f} pos={c['pos_states']}"
    )


QUICK_PARAMS: list[tuple[str, str, float]] = [
    ("C4", "XOR", MAIN_EPS),
    ("C4", "THRESH_2", MAIN_EPS),
    ("B4", "XOR", MAIN_EPS),
    ("B4", "AND", MAIN_EPS),
    ("CHORD", "XOR", MAIN_EPS),
    ("W4", "XOR", MAIN_EPS),
    ("K4E", "XOR", MAIN_EPS),
    ("K4", "XOR", MAIN_EPS),
    ("K4", "AND", MAIN_EPS),
    ("K4P", "XOR", MAIN_EPS),
    ("K4", "XOR", 0.50),
]


def run_quick(jobs: int) -> None:
    t_start = time.perf_counter()
    sha_before = compute_pyphi_disk_sha256()
    results = run_cells(QUICK_PARAMS, jobs)
    by_key = {(c["topo"], c["rule"], c["eps"]): c for c in results}
    c1 = run_c1_control(by_key)
    sha_after = compute_pyphi_disk_sha256()
    c3_ok = (sha_before == sha_after) and (sha_before[1] == EXPECTED_PYPHI_SHA256)
    elapsed = time.perf_counter() - t_start
    print(f"C1 analytical TPM/CM and eps=0.50 null control: {'PASS' if c1['passed'] else 'FAIL'}")
    print(f"C3 PyPhi disk SHA-256 unchanged ({sha_after[0]} files): {'PASS' if c3_ok else 'FAIL'}")
    for key in QUICK_PARAMS:
        print(_cell_line(by_key[key]))
    print(f"QUICK RUN COMPLETE ({len(QUICK_PARAMS)} cells in {elapsed:.2f}s)")


def all_params() -> list[tuple[str, str, float]]:
    params: list[tuple[str, str, float]] = []
    seen = set()
    for t in TOPOS:
        for r in RULES:
            params.append((t, r, MAIN_EPS))
            seen.add((t, r, MAIN_EPS))
    for t in NOISE_TOPOS:
        for r in NOISE_RULES:
            for e in NOISE_EPS:
                if (t, r, e) not in seen:
                    seen.add((t, r, e))
                    params.append((t, r, e))
    return params


def run_full(jobs: int) -> None:
    t_start = time.perf_counter()
    sha_before = compute_pyphi_disk_sha256()
    params = all_params()
    results = run_cells(params, jobs)
    cells = {(c["topo"], c["rule"], c["eps"]): c for c in results}
    c1 = run_c1_control(cells)
    c2 = run_c2_control()
    sha_after = compute_pyphi_disk_sha256()
    audit = run_pyphi_audit(results, c2, sha_before, sha_after)
    hypotheses = score_hypotheses(cells, c2, audit)
    elapsed = time.perf_counter() - t_start

    out_dir = pathlib.Path(__file__).resolve().parent / "results"
    out_dir.mkdir(parents=True, exist_ok=True)
    summary = {
        "study": "sparse_vs_dense_clique_n4",
        "pyphi_version": importlib.metadata.version("pyphi"),
        "runtime_s": round(elapsed, 2),
        "unique_networks": len(results),
        "total_sia_calls": sum(c["sia_calls"] for c in results),
        "c2_sia_calls": c2["sia_calls"],
        "controls": {
            "C1": c1,
            "C2": c2,
            "C3": {"passed": audit["disk_unchanged"], "pyphi_files": sha_after[0], "sha256": sha_after[1]},
        },
        "hypotheses": hypotheses,
        "cells": results,
    }
    (out_dir / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")
    (out_dir / "pyphi_audit.json").write_text(json.dumps(audit, indent=2) + "\n")

    print(f"DONE: {len(results)} unique networks, {summary['total_sia_calls']} sia() calls (+{c2['sia_calls']} C2) in {elapsed:.2f}s")
    print(f"C1={c1['passed']} C2_clamped_invariant={c2['clamped_invariant']} (raw_asym={c2['raw_asym_count']}, clamped_asym={c2['clamped_asym_count']}) C3={audit['disk_unchanged']}")
    for t in DENSITY_ORDER:
        row = " ".join(f"{r}={cells[(t, r, MAIN_EPS)]['mean_phi_4']:.6f}" for r in RULES)
        print(f"GRID {t} edges={int(topology_cm(t).sum())} {row}")
    for hk, hv in hypotheses.items():
        print(f"  {hk}: {hv['verdict']}")
    print(f"PyPhi audit: {audit['reproduced_count']}/{audit['total_probes']} reproduced")


def main() -> None:
    parser = argparse.ArgumentParser(description="Sparse vs dense clique topology spectrum (n=4)")
    parser.add_argument("--quick", action="store_true", help="Run fast CI subset (<30s)")
    parser.add_argument("--jobs", type=int, default=2, help="Worker processes (max 2)")
    args = parser.parse_args()
    jobs = max(1, min(2, args.jobs))
    if args.quick:
        run_quick(jobs)
    else:
        run_full(jobs)


if __name__ == "__main__":
    main()
