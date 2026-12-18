"""Peer-to-Peer Ring vs. Centralized Algorithmic Hub Topology (n = 4).

Exact IIT 4.0 pyphi.new_big_phi.sia() study interpolating a 3-human peer-to-peer
ring (H1, H2, H3) into a centralized hub-and-spoke star around an algorithmic
platform hub A, crossed with hub reciprocity r in {0.0, 0.50, 1.0} and
coordination/aggregation rule in {AND, XOR, MAJ}.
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

# Silence progress bars and inner parallelism before importing pyphi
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

NODE_LABELS = ("H1", "H2", "H3", "A")
N_NODES = 4
RULES = ("AND", "XOR", "MAJ")
W_GRID = (0.0, 0.25, 0.50, 0.75, 1.0)
R_GRID = (0.0, 0.50, 1.0)
MAIN_EPS = 0.05
NOISE_EPS = (0.0, 0.01, 0.05, 0.15, 0.30, 0.50)
NOISE_CORNERS = (
    (0.0, 0.0),   # pure peer-to-peer ring
    (0.0, 1.0),   # peer ring + passive algorithmic observer
    (0.50, 1.0),  # hybrid ring + bidirectional hub
    (1.0, 1.0),   # pure centralized bidirectional star
)
C2_CORNERS = ((0.0, 0.0), (0.50, 1.0), (1.0, 1.0))
# Relative-path digest of the 77 pinned PyPhi sources (b78d0e342). The
# absolute-path digest from the original run is path-bound and lives in
# results/summary.json; it is not a portable pin.
EXPECTED_PYPHI_SHA256 = "2366fbc64a4ed27670a01ca3a1162c1446c55062acec2ba27c6baa3f25ce8ae3"

SUBSETS: tuple[tuple[int, ...], ...] = tuple(
    s
    for k in (2, 3, 4)
    for s in itertools.combinations(range(N_NODES), k)
)
SUBSET_NAMES = {s: "".join(NODE_LABELS[i] for i in s) for s in SUBSETS}
STATES: tuple[tuple[int, ...], ...] = tuple(
    tuple((idx >> i) & 1 for i in range(N_NODES)) for idx in range(1 << N_NODES)
)
TOL = 1e-9


def compute_pyphi_disk_sha256() -> tuple[int, str]:
    pyphi_dir = pathlib.Path(pyphi.__file__).resolve().parent
    py_files = sorted(pyphi_dir.rglob("*.py"))
    lines = []
    for p in py_files:
        h = hashlib.sha256(p.read_bytes()).hexdigest()
        rel = p.relative_to(pyphi_dir).as_posix()
        lines.append(f"{h}  {rel}\n")
    combined = hashlib.sha256("".join(lines).encode("utf-8")).hexdigest()
    return len(py_files), combined


def g_ring(rule: str, x: int, y: int) -> float:
    if rule == "AND":
        return float(x & y)
    if rule == "XOR":
        return float(x ^ y)
    if rule == "MAJ":
        return 0.5 * (x + y)
    raise ValueError(f"Unknown rule: {rule}")


def f_hub(rule: str, h1: int, h2: int, h3: int) -> float:
    if rule == "AND":
        return float(h1 & h2 & h3)
    if rule == "XOR":
        return float(h1 ^ h2 ^ h3)
    if rule == "MAJ":
        return 1.0 if (h1 + h2 + h3) >= 2 else 0.0
    raise ValueError(f"Unknown rule: {rule}")


def build_tpm_and_cm(
    w: float, r: float, rule: str, eps: float
) -> tuple[np.ndarray, np.ndarray]:
    """Build exact state-by-node TPM (16 x 4, LOLI order) and analytical CM (4 x 4)."""
    tpm = np.zeros((1 << N_NODES, N_NODES), dtype=float)
    for idx, (h1, h2, h3, a) in enumerate(STATES):
        peers = (h1, h2, h3)
        for i in range(3):
            prev_h = peers[(i - 1) % 3]
            next_h = peers[(i + 1) % 3]
            p_det = (1.0 - w) * g_ring(rule, prev_h, next_h) + w * float(a)
            tpm[idx, i] = (1.0 - 2.0 * eps) * p_det + eps
        p_a_det = (1.0 - r) * float(a) + r * f_hub(rule, h1, h2, h3)
        tpm[idx, 3] = (1.0 - 2.0 * eps) * p_a_det + eps

    cm = np.zeros((N_NODES, N_NODES), dtype=int)
    for i in range(3):
        if w < 1.0:
            for j in range(3):
                if j != i:
                    cm[j, i] = 1
        if w > 0.0:
            cm[3, i] = 1
    if r > 0.0:
        for j in range(3):
            cm[j, 3] = 1
    if r < 1.0:
        cm[3, 3] = 1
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


def evaluate_cell(params: tuple[float, float, str, float]) -> dict[str, Any]:
    """Evaluate all 11 multi-node subsets x 16 states for one (w, r, rule, eps) cell."""
    pyphi.config.PROGRESS_BARS = False
    pyphi.config.PARALLEL = False
    w, r, rule, eps = params
    tpm, cm = build_tpm_and_cm(w, r, rule, eps)
    net = pyphi.Network(tpm, cm=cm, node_labels=NODE_LABELS)

    subset_raw: dict[tuple[int, ...], list[float | None]] = {s: [] for s in SUBSETS}
    subset_clamped: dict[tuple[int, ...], list[float]] = {s: [] for s in SUBSETS}
    neg_count = 0
    min_raw = 0.0
    min_raw_example: dict[str, Any] | None = None
    unreachable_count = 0
    sia_calls = 0

    for state_idx, state in enumerate(STATES):
        for s in SUBSETS:
            sia_calls += 1
            try:
                sub = pyphi.Subsystem(net, state, s)
                res = new_big_phi.sia(sub)
                raw = float(res.phi)
                clamped = max(0.0, raw)
                subset_raw[s].append(raw)
                subset_clamped[s].append(clamped)
                if raw < -TOL:
                    neg_count += 1
                    if raw < min_raw:
                        min_raw = raw
                        min_raw_example = {
                            "w": w,
                            "r": r,
                            "rule": rule,
                            "eps": eps,
                            "subset": SUBSET_NAMES[s],
                            "state": list(state),
                            "raw_phi": raw,
                        }
            except StateUnreachableError:
                unreachable_count += 1
                subset_raw[s].append(None)
                subset_clamped[s].append(0.0)

    # Winning complex per state
    pos_states = 0
    unique_4_wins = 0
    unique_ring_wins = 0
    unique_wins_by_subset: dict[str, int] = {SUBSET_NAMES[s]: 0 for s in SUBSETS}
    tie_states = 0
    winner_phis: list[float] = []
    node_inc_pos = [0, 0, 0, 0]
    node_inc_unique = [0, 0, 0, 0]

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
            if win_s == (0, 1, 2):
                unique_ring_wins += 1
            for k in win_s:
                node_inc_unique[k] += 1
        else:
            tie_states += 1

    subset_means = {
        SUBSET_NAMES[s]: float(np.mean(subset_clamped[s])) for s in SUBSETS
    }
    subset_maxes = {
        SUBSET_NAMES[s]: float(np.max(subset_clamped[s])) for s in SUBSETS
    }

    return {
        "w": w,
        "r": r,
        "rule": rule,
        "eps": eps,
        "sia_calls": sia_calls,
        "unreachable_count": unreachable_count,
        "neg_raw_count": neg_count,
        "min_raw_phi": min_raw,
        "min_raw_example": min_raw_example,
        "mean_phi_4": subset_means["H1H2H3A"],
        "max_phi_4": subset_maxes["H1H2H3A"],
        "mean_phi_ring": subset_means["H1H2H3"],
        "mean_winner_phi": float(np.mean(winner_phis)),
        "pos_states": pos_states,
        "tie_states": tie_states,
        "unique_4_wins": unique_4_wins,
        "unique_4_rate_pos": (unique_4_wins / pos_states) if pos_states > 0 else 0.0,
        "unique_4_rate_all": unique_4_wins / len(STATES),
        "unique_ring_wins": unique_ring_wins,
        "unique_ring_rate_pos": (unique_ring_wins / pos_states) if pos_states > 0 else 0.0,
        "unique_ring_rate_all": unique_ring_wins / len(STATES),
        "node_inclusion_pos": {
            NODE_LABELS[k]: (node_inc_pos[k] / pos_states) if pos_states > 0 else 0.0
            for k in range(N_NODES)
        },
        "node_inclusion_unique": {
            NODE_LABELS[k]: (node_inc_unique[k] / pos_states) if pos_states > 0 else 0.0
            for k in range(N_NODES)
        },
        "unique_wins_by_subset": {
            k: v for k, v in unique_wins_by_subset.items() if v > 0
        },
        "subset_means": subset_means,
    }


def _worker_raise_unreachable(state: tuple[int, ...]) -> None:
    raise StateUnreachableError(state)


def run_c1_control(cells_by_key: dict[tuple[float, float, str, float], dict[str, Any]]) -> dict[str, Any]:
    max_analytic_err = 0.0
    shape_ok = True
    bounds_ok = True
    cm_ok = True
    for (w, r, rule, eps) in cells_by_key:
        tpm, cm = build_tpm_and_cm(w, r, rule, eps)
        if tpm.shape != (16, 4) or cm.shape != (4, 4):
            shape_ok = False
        if float(tpm.min()) < 0.0 or float(tpm.max()) > 1.0:
            bounds_ok = False
        # Verify analytical CM against functional dependence at eps=0.05
        if eps < 0.50:
            for src in range(N_NODES):
                for dst in range(N_NODES):
                    depends = False
                    for idx in range(16):
                        flipped = idx ^ (1 << src)
                        if abs(tpm[idx, dst] - tpm[flipped, dst]) > 1e-12:
                            depends = True
                            break
                    if int(depends) != int(cm[src, dst]):
                        cm_ok = False
        # Spot-check analytical formula
        for idx, (h1, h2, h3, a) in enumerate(STATES):
            p0 = (1.0 - 2.0 * eps) * ((1.0 - w) * g_ring(rule, h3, h2) + w * a) + eps
            p3 = (1.0 - 2.0 * eps) * ((1.0 - r) * a + r * f_hub(rule, h1, h2, h3)) + eps
            max_analytic_err = max(max_analytic_err, abs(tpm[idx, 0] - p0), abs(tpm[idx, 3] - p3))

    eps05_cells = [v for (w, r, rule, eps), v in cells_by_key.items() if abs(eps - 0.50) < 1e-12]
    max_phi_at_05 = max((c["mean_winner_phi"] for c in eps05_cells), default=0.0)
    max_subset_at_05 = max(
        (max(c["subset_means"].values()) for c in eps05_cells), default=0.0
    )
    passed = (
        shape_ok
        and bounds_ok
        and cm_ok
        and max_analytic_err < 1e-12
        and len(eps05_cells) > 0
        and max_phi_at_05 <= TOL
        and max_subset_at_05 <= TOL
    )
    return {
        "passed": passed,
        "shape_ok": shape_ok,
        "bounds_ok": bounds_ok,
        "cm_ok": cm_ok,
        "max_analytic_err": max_analytic_err,
        "eps05_cells_checked": len(eps05_cells),
        "max_phi_at_eps05": max_phi_at_05,
    }


def run_c2_control() -> dict[str, Any]:
    """Node-relabeling invariance under reversal (3,2,1,0) and peer swap (1,0,2,3)."""
    perms = {
        "reversal": (3, 2, 1, 0),
        "peer_swap": (1, 0, 2, 3),
    }
    total_checks = 0
    raw_asym = 0
    clamped_asym = 0
    max_raw_diff = 0.0
    max_clamped_diff = 0.0
    worst_raw_example: dict[str, Any] | None = None
    worst_clamped_example: dict[str, Any] | None = None

    for w, r in C2_CORNERS:
        for rule in RULES:
            tpm, cm = build_tpm_and_cm(w, r, rule, MAIN_EPS)
            net_orig = pyphi.Network(tpm, cm=cm, node_labels=NODE_LABELS)
            # Compute orig values once per (w, r, rule)
            orig_vals: dict[tuple[tuple[int, ...], tuple[int, ...]], float] = {}
            for state in STATES:
                for s in SUBSETS:
                    res = new_big_phi.sia(pyphi.Subsystem(net_orig, state, s))
                    orig_vals[(state, s)] = float(res.phi)

            for pname, perm in perms.items():
                inv_perm = [0] * N_NODES
                for new_k, old_k in enumerate(perm):
                    inv_perm[old_k] = new_k
                p_tpm, p_cm = permute_tpm_cm(tpm, cm, perm)
                p_labels = tuple(NODE_LABELS[old_k] for old_k in perm)
                net_p = pyphi.Network(p_tpm, cm=p_cm, node_labels=p_labels)

                for state in STATES:
                    p_state = tuple(state[old_k] for old_k in perm)
                    for s in SUBSETS:
                        p_s = tuple(sorted(inv_perm[old_k] for old_k in s))
                        res_p = new_big_phi.sia(pyphi.Subsystem(net_p, p_state, p_s))
                        v0 = orig_vals[(state, s)]
                        v1 = float(res_p.phi)
                        c0, c1 = max(0.0, v0), max(0.0, v1)
                        total_checks += 1
                        rdiff = abs(v0 - v1)
                        cdiff = abs(c0 - c1)
                        if rdiff > TOL:
                            raw_asym += 1
                            if rdiff > max_raw_diff:
                                max_raw_diff = rdiff
                                worst_raw_example = {
                                    "perm": pname,
                                    "w": w,
                                    "r": r,
                                    "rule": rule,
                                    "subset": SUBSET_NAMES[s],
                                    "state": list(state),
                                    "raw_orig": v0,
                                    "raw_perm": v1,
                                    "diff": rdiff,
                                }
                        if cdiff > TOL:
                            clamped_asym += 1
                            if cdiff > max_clamped_diff:
                                max_clamped_diff = cdiff
                                worst_clamped_example = {
                                    "perm": pname,
                                    "w": w,
                                    "r": r,
                                    "rule": rule,
                                    "subset": SUBSET_NAMES[s],
                                    "state": list(state),
                                    "clamped_orig": c0,
                                    "clamped_perm": c1,
                                    "diff": cdiff,
                                }

    return {
        "total_checks": total_checks,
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

    # 1. Negative raw sia.phi
    total_sia = sum(c["sia_calls"] for c in all_cells)
    total_neg = sum(c["neg_raw_count"] for c in all_cells)
    min_raw = min((c["min_raw_phi"] for c in all_cells), default=0.0)
    min_ex = min(
        (c["min_raw_example"] for c in all_cells if c["min_raw_example"] is not None),
        key=lambda x: x["raw_phi"],
        default=None,
    )
    defects["1_negative_raw_sia_phi"] = {
        "reproduced": total_neg > 0,
        "source_ref": "pyphi/new_big_phi/__init__.py:297 (sia)",
        "neg_count": total_neg,
        "total_sia_calls": total_sia,
        "min_raw_phi": min_raw,
        "example": min_ex,
    }

    # 2. C2 node-relabeling asymmetry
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
    }

    # 3. infer_cm() round-trip false edges across all 45 main-grid networks
    mutated_nets = 0
    total_false_edges = 0
    total_missing_edges = 0
    main_count = 0
    for w in W_GRID:
        for r in R_GRID:
            for rule in RULES:
                main_count += 1
                tpm, cm = build_tpm_and_cm(w, r, rule, MAIN_EPS)
                inferred = ExplicitTPM(tpm).infer_cm().astype(int)
                if not np.array_equal(inferred, cm):
                    mutated_nets += 1
                    total_false_edges += int(np.sum((inferred == 1) & (cm == 0)))
                    total_missing_edges += int(np.sum((inferred == 0) & (cm == 1)))
    defects["3_infer_cm_false_edges"] = {
        "reproduced": mutated_nets > 0,
        "source_ref": "pyphi/tpm.py:478 (ExplicitTPM.infer_cm)",
        "mutated_networks": mutated_nets,
        "total_networks_tested": main_count,
        "total_false_edges": total_false_edges,
        "total_missing_edges": total_missing_edges,
    }

    # 4. Network(tpm, cm=None) slowdown & drift on (1.0, 1.0, XOR, 0.05)
    tpm_star, cm_star = build_tpm_and_cm(1.0, 1.0, "XOR", MAIN_EPS)
    net_cm = pyphi.Network(tpm_star, cm=cm_star, node_labels=NODE_LABELS)
    net_none = pyphi.Network(tpm_star, cm=None, node_labels=NODE_LABELS)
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
        "dt_explicit_cm_s": round(dt_cm, 6),
        "dt_cm_none_s": round(dt_none, 6),
        "slowdown_factor": round(slowdown_none, 3),
        "max_raw_phi_drift": max_drift_none,
    }

    # 5. 1e-9 ghost edge injection on (1.0, 1.0, XOR, 0.05)
    tpm_ghost = tpm_star.copy()
    # Perturb H1 -> H2 (absent in pure star) by 1e-9 on states where H1=1
    for idx, (h1, h2, h3, a) in enumerate(STATES):
        if h1 == 1:
            tpm_ghost[idx, 1] = min(1.0, tpm_ghost[idx, 1] + 1e-9)
    inferred_ghost = ExplicitTPM(tpm_ghost).infer_cm().astype(int)
    inferred_clean = ExplicitTPM(tpm_star).infer_cm().astype(int)
    ghost_extra_edges = int(np.sum((inferred_ghost == 1) & (cm_star == 0)))
    net_ghost = pyphi.Network(tpm_ghost, cm=inferred_ghost, node_labels=NODE_LABELS)
    t0 = time.perf_counter()
    for st in STATES:
        new_big_phi.sia(pyphi.Subsystem(net_ghost, st, (0, 1, 2, 3)))
    dt_ghost = time.perf_counter() - t0
    defects["5_ghost_edge_1e9"] = {
        "reproduced": ghost_extra_edges > 0,
        "source_ref": "pyphi/tpm.py:478 (ExplicitTPM.infer_cm zero-tolerance equality)",
        "ghost_false_edges_vs_cm": ghost_extra_edges,
        "inferred_clean_edges": int(inferred_clean.sum()),
        "inferred_ghost_edges": int(inferred_ghost.sum()),
        "dt_explicit_cm_s": round(dt_cm, 6),
        "dt_ghost_s": round(dt_ghost, 6),
        "slowdown_factor": round(dt_ghost / max(dt_cm, 1e-9), 3),
    }

    # 6. maximal_complex() singletons, relabeling flips, and NullPhiStructure AttributeError
    mc_tested = 0
    mc_singletons = 0
    mc_null_attr_err = 0
    mc_relabel_flips = 0
    perm_rev = (3, 2, 1, 0)
    for w, r in ((1.0, 0.0), (0.50, 1.0), (1.0, 1.0)):
        for rule in RULES:
            tpm, cm = build_tpm_and_cm(w, r, rule, MAIN_EPS)
            net0 = pyphi.Network(tpm, cm=cm, node_labels=NODE_LABELS)
            p_tpm, p_cm = permute_tpm_cm(tpm, cm, perm_rev)
            net1 = pyphi.Network(
                p_tpm, cm=p_cm, node_labels=tuple(NODE_LABELS[k] for k in perm_rev)
            )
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
                else:
                    if len(mc0.node_indices) == 1:
                        mc_singletons += 1
                    # Compare winner node sets under reversal
                    if type(mc1).__name__ != "NullPhiStructure":
                        s0 = set(NODE_LABELS[i] for i in mc0.node_indices)
                        s1 = set(NODE_LABELS[perm_rev[i]] for i in mc1.node_indices)
                        if s0 != s1:
                            mc_relabel_flips += 1
                    else:
                        mc_relabel_flips += 1
    defects["6_maximal_complex_and_null_phi_structure"] = {
        "reproduced": (mc_singletons > 0) or (mc_null_attr_err > 0) or (mc_relabel_flips > 0),
        "source_ref": "pyphi/new_big_phi/__init__.py:519 (NullPhiStructure) & :578 (maximal_complex)",
        "states_tested": mc_tested,
        "singleton_winners": mc_singletons,
        "null_phi_structure_attr_errors": mc_null_attr_err,
        "relabeling_flips": mc_relabel_flips,
    }

    # 7. StateUnreachableError live count + ProcessPoolExecutor pickle doubling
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

    # 8. ExplicitTPM.conditionally_independent() on 2D state-by-node TPM
    ci_reproduced = False
    ci_detail = ""
    try:
        res_ci = ExplicitTPM(tpm_star).conditionally_independent()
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

    # 9. _cut_matrices(4, symmetric=True) asymmetry
    mats = list(_cut_matrices(4, symmetric=True))
    asym_mats = sum(1 for m in mats if not np.array_equal(m, m.T))
    defects["9_cut_matrices_symmetric_asymmetry"] = {
        "reproduced": asym_mats > 0,
        "source_ref": "pyphi/partition.py:721 (_cut_matrices)",
        "total_matrices": len(mats),
        "asymmetric_matrices": asym_mats,
    }

    # 10. jsonify.dumps(sia) warnings / tie drops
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

    reproduced_count = sum(1 for d in defects.values() if d["reproduced"])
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
    cells_by_key: dict[tuple[float, float, str, float], dict[str, Any]],
    audit: dict[str, Any],
) -> dict[str, Any]:
    # H1: Pure peer-to-peer ring (w=0.0, eps=0.05) across all r in {0, 0.5, 1} and all rules
    h1_cells = [
        cells_by_key[(0.0, r, rule, MAIN_EPS)]
        for r in R_GRID
        for rule in RULES
    ]
    h1_ok = all(
        c["pos_states"] > 0
        and abs(c["unique_ring_rate_pos"] - 1.0) <= TOL
        and abs(c["node_inclusion_pos"]["A"]) <= TOL
        and abs(c["mean_phi_4"]) <= TOL
        for c in h1_cells
    )
    h1_detail = {
        f"r={c['r']},{c['rule']}": {
            "pos_states": c["pos_states"],
            "unique_ring_rate_pos": round(c["unique_ring_rate_pos"], 6),
            "A_inclusion": round(c["node_inclusion_pos"]["A"], 6),
            "mean_phi_4": round(c["mean_phi_4"], 6),
            "mean_phi_ring": round(c["mean_phi_ring"], 6),
        }
        for c in h1_cells
    }

    # H2: Top-down broadcast hub (w=1.0, r=0.0, eps=0.05) -> Phi=0 for all subsets & states
    h2_cells = [cells_by_key[(1.0, 0.0, rule, MAIN_EPS)] for rule in RULES]
    h2_ok = all(
        c["pos_states"] == 0
        and abs(c["mean_phi_4"]) <= TOL
        and abs(c["mean_winner_phi"]) <= TOL
        for c in h2_cells
    )
    h2_detail = {
        c["rule"]: {
            "pos_states": c["pos_states"],
            "mean_phi_4": round(c["mean_phi_4"], 6),
            "mean_winner_phi": round(c["mean_winner_phi"], 6),
        }
        for c in h2_cells
    }

    # H3: Pure bidirectional star (1.0, 1.0, 0.05) under XOR vs AND/MAJ and vs pure ring (0.0, 0.0, 0.05)
    star_xor = cells_by_key[(1.0, 1.0, "XOR", MAIN_EPS)]
    star_and = cells_by_key[(1.0, 1.0, "AND", MAIN_EPS)]
    star_maj = cells_by_key[(1.0, 1.0, "MAJ", MAIN_EPS)]
    ring_xor = cells_by_key[(0.0, 0.0, "XOR", MAIN_EPS)]
    h3_ok = (
        star_xor["unique_4_rate_pos"] >= 0.80 - TOL
        and star_xor["mean_phi_4"] > star_and["mean_phi_4"] + TOL
        and star_xor["mean_phi_4"] > star_maj["mean_phi_4"] + TOL
        and star_xor["mean_phi_4"] > ring_xor["mean_phi_ring"] + TOL
    )
    h3_detail = {
        "star_XOR_unique_4_rate_pos": round(star_xor["unique_4_rate_pos"], 6),
        "star_XOR_mean_phi_4": round(star_xor["mean_phi_4"], 6),
        "star_AND_unique_4_rate_pos": round(star_and["unique_4_rate_pos"], 6),
        "star_AND_mean_phi_4": round(star_and["mean_phi_4"], 6),
        "star_MAJ_unique_4_rate_pos": round(star_maj["unique_4_rate_pos"], 6),
        "star_MAJ_mean_phi_4": round(star_maj["mean_phi_4"], 6),
        "ring_XOR_mean_phi_ring": round(ring_xor["mean_phi_ring"], 6),
        "star_XOR_gt_ring_XOR": star_xor["mean_phi_4"] > ring_xor["mean_phi_ring"] + TOL,
    }

    # H4: Main-grid mean_phi_4 orders XOR > AND > MAJ AND peak at r=1.0 occurs at w=1.0 for every rule
    main_by_rule = {
        rule: float(
            np.mean(
                [
                    cells_by_key[(w, r, rule, MAIN_EPS)]["mean_phi_4"]
                    for w in W_GRID
                    for r in R_GRID
                ]
            )
        )
        for rule in RULES
    }
    order_ok = (
        main_by_rule["XOR"] > main_by_rule["AND"] + TOL
        and main_by_rule["AND"] > main_by_rule["MAJ"] + TOL
    )
    peak_w_by_rule: dict[str, dict[str, Any]] = {}
    all_peaks_at_1 = True
    for rule in RULES:
        curve = {w: cells_by_key[(w, 1.0, rule, MAIN_EPS)]["mean_phi_4"] for w in W_GRID}
        best_w = max(W_GRID, key=lambda w: curve[w])
        if abs(best_w - 1.0) > TOL:
            all_peaks_at_1 = False
        peak_w_by_rule[rule] = {
            "peak_w": best_w,
            "peak_phi_4": round(curve[best_w], 6),
            "curve": {str(w): round(v, 6) for w, v in curve.items()},
        }
    h4_ok = order_ok and all_peaks_at_1
    h4_detail = {
        "main_grid_mean_phi_4": {k: round(v, 6) for k, v in main_by_rule.items()},
        "order_XOR_gt_AND_gt_MAJ": order_ok,
        "all_peaks_at_w1": all_peaks_at_1,
        "r1_curves": peak_w_by_rule,
    }

    # H5: Monotonic noise decay across all 12 corner x rule curves
    monotonic_curves = 0
    non_monotonic_list = []
    curves_summary = {}
    for w, r in NOISE_CORNERS:
        for rule in RULES:
            vals = [cells_by_key[(w, r, rule, e)]["mean_winner_phi"] for e in NOISE_EPS]
            is_mono = all(vals[i] >= vals[i + 1] - TOL for i in range(len(vals) - 1)) and abs(vals[-1]) <= TOL
            key = f"w={w},r={r},{rule}"
            curves_summary[key] = {
                "monotonic": is_mono,
                "values": [round(v, 6) for v in vals],
            }
            if is_mono:
                monotonic_curves += 1
            else:
                non_monotonic_list.append(key)
    h5_ok = monotonic_curves == len(NOISE_CORNERS) * len(RULES)
    h5_detail = {
        "monotonic_curves": monotonic_curves,
        "total_curves": len(NOISE_CORNERS) * len(RULES),
        "non_monotonic": non_monotonic_list,
        "curves": curves_summary,
    }

    # H6: PyPhi audit >= 7/10 reproduced and disk untouched
    h6_ok = (audit["reproduced_count"] >= 7) and audit["disk_unchanged"]
    h6_detail = {
        "reproduced_count": audit["reproduced_count"],
        "total_probes": audit["total_probes"],
        "disk_unchanged": audit["disk_unchanged"],
    }

    return {
        "H1": {"verdict": "SUPPORTED" if h1_ok else "REFUTED", "detail": h1_detail},
        "H2": {"verdict": "SUPPORTED" if h2_ok else "REFUTED", "detail": h2_detail},
        "H3": {"verdict": "SUPPORTED" if h3_ok else "REFUTED", "detail": h3_detail},
        "H4": {"verdict": "SUPPORTED" if h4_ok else "REFUTED", "detail": h4_detail},
        "H5": {"verdict": "SUPPORTED" if h5_ok else "REFUTED", "detail": h5_detail},
        "H6": {"verdict": "SUPPORTED" if h6_ok else "REFUTED", "detail": h6_detail},
    }


def run_quick(jobs: int) -> None:
    t_start = time.perf_counter()
    sha_before = compute_pyphi_disk_sha256()
    quick_params = [
        (0.0, 0.0, "AND", MAIN_EPS),
        (0.0, 0.0, "XOR", MAIN_EPS),
        (0.0, 0.0, "MAJ", MAIN_EPS),
        (1.0, 0.0, "XOR", MAIN_EPS),
        (0.50, 1.0, "AND", MAIN_EPS),
        (0.50, 1.0, "XOR", MAIN_EPS),
        (0.50, 1.0, "MAJ", MAIN_EPS),
        (1.0, 1.0, "AND", MAIN_EPS),
        (1.0, 1.0, "XOR", MAIN_EPS),
        (1.0, 1.0, "MAJ", MAIN_EPS),
        (1.0, 1.0, "XOR", 0.50),
    ]
    with concurrent.futures.ProcessPoolExecutor(max_workers=jobs) as ex:
        results = list(ex.map(evaluate_cell, quick_params))
    by_key = {(c["w"], c["r"], c["rule"], c["eps"]): c for c in results}
    c1 = run_c1_control(by_key)
    sha_after = compute_pyphi_disk_sha256()
    c3_ok = (sha_before == sha_after) and (sha_before[1] == EXPECTED_PYPHI_SHA256)
    elapsed = time.perf_counter() - t_start

    print(f"C1 analytical TPM/CM and eps=0.50 null control: {'PASS' if c1['passed'] else 'FAIL'}")
    print(f"C3 PyPhi disk SHA-256 unchanged ({sha_after[0]} files): {'PASS' if c3_ok else 'FAIL'}")
    for key in quick_params:
        c = by_key[key]
        print(
            f"CELL w={c['w']:.2f} r={c['r']:.2f} rule={c['rule']} eps={c['eps']:.2f} "
            f"phi4={c['mean_phi_4']:.6f} ring={c['mean_phi_ring']:.6f} "
            f"u4={c['unique_4_rate_pos']:.4f} uring={c['unique_ring_rate_pos']:.4f} "
            f"A_inc={c['node_inclusion_pos']['A']:.4f}"
        )
    print(f"QUICK RUN COMPLETE ({len(quick_params)} cells in {elapsed:.2f}s)")


def run_full(jobs: int) -> None:
    t_start = time.perf_counter()
    sha_before = compute_pyphi_disk_sha256()

    # Build deduplicated list of 105 unique (w, r, rule, eps) cells
    param_set: list[tuple[float, float, str, float]] = []
    seen = set()
    for w in W_GRID:
        for r in R_GRID:
            for rule in RULES:
                k = (w, r, rule, MAIN_EPS)
                if k not in seen:
                    seen.add(k)
                    param_set.append(k)
    for w, r in NOISE_CORNERS:
        for rule in RULES:
            for eps in NOISE_EPS:
                k = (w, r, rule, eps)
                if k not in seen:
                    seen.add(k)
                    param_set.append(k)

    print(f"Running {len(param_set)} unique 4-node networks with --jobs {jobs} ...")
    with concurrent.futures.ProcessPoolExecutor(max_workers=jobs) as ex:
        all_cells = list(ex.map(evaluate_cell, param_set))
    cells_by_key = {(c["w"], c["r"], c["rule"], c["eps"]): c for c in all_cells}

    c1 = run_c1_control(cells_by_key)
    c2 = run_c2_control()
    sha_after = compute_pyphi_disk_sha256()
    audit = run_pyphi_audit(all_cells, c2, sha_before, sha_after)
    hypotheses = score_hypotheses(cells_by_key, audit)
    elapsed = time.perf_counter() - t_start

    out_dir = pathlib.Path(__file__).resolve().parent / "results"
    out_dir.mkdir(parents=True, exist_ok=True)

    summary = {
        "study": "ring_vs_hub_algorithmic_topology_n4",
        "pyphi_version": importlib.metadata.version("pyphi"),
        "runtime_s": round(elapsed, 2),
        "unique_networks": len(all_cells),
        "total_sia_calls": sum(c["sia_calls"] for c in all_cells),
        "controls": {
            "C1": c1,
            "C2": c2,
            "C3": {
                "passed": audit["disk_unchanged"],
                "pyphi_files": sha_after[0],
                "sha256": sha_after[1],
            },
        },
        "hypotheses": hypotheses,
        "cells": all_cells,
    }
    (out_dir / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")
    (out_dir / "pyphi_audit.json").write_text(json.dumps(audit, indent=2) + "\n")

    print(f"DONE: {len(all_cells)} unique networks, {summary['total_sia_calls']} sia() calls in {elapsed:.2f}s")
    print(f"C1={c1['passed']} C2_clamped_invariant={c2['clamped_invariant']} (raw_asym={c2['raw_asym_count']}, clamped_asym={c2['clamped_asym_count']}) C3={audit['disk_unchanged']}")
    for hk, hv in hypotheses.items():
        print(f"  {hk}: {hv['verdict']}")
    print(f"PyPhi audit: {audit['reproduced_count']}/{audit['total_probes']} reproduced")


def main() -> None:
    parser = argparse.ArgumentParser(description="Ring vs. Algorithmic Hub Topology (n=4)")
    parser.add_argument("--quick", action="store_true", help="Run fast CI subset (<25s)")
    parser.add_argument("--jobs", type=int, default=2, help="Worker processes (max 2)")
    args = parser.parse_args()
    jobs = max(1, min(2, args.jobs))
    if args.quick:
        run_quick(jobs)
    else:
        run_full(jobs)


if __name__ == "__main__":
    main()
