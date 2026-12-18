#!/usr/bin/env python3
"""Multi-Agent Competing Algorithms & Human Tie-Break Arbitration (n = 4).

Exact IIT 4.0 pyphi.new_big_phi.sia() sweep over dual-algorithmic contention
(H, A1, A2, E) with inter-algorithm coupling c and human tie-break authority h,
plus pre-registered controls (C1-C3) and PyPhi 4.0 upstream software audit.
"""

from __future__ import annotations

import argparse
import hashlib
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
from pyphi import new_big_phi
from pyphi.exceptions import StateUnreachableError
from pyphi.partition import _cut_matrices

pyphi.config.PROGRESS_BARS = False
pyphi.config.PARALLEL = False

NODE_LABELS = ("H", "A1", "A2", "E")
N_NODES = 4
RULES = ("AND", "XOR", "MAJ")
C_GRID = (0.0, 0.25, 0.50, 0.75, 1.0)
H_GRID = (0.0, 0.50, 1.0)
NOISE_CORNERS = ((0.0, 0.0), (1.0, 0.0), (1.0, 0.50), (1.0, 1.0))
NOISE_GRID = (0.0, 0.01, 0.05, 0.15, 0.30, 0.50)
C2_CORNERS = ((1.0, 0.0), (1.0, 0.50), (1.0, 1.0))

ALL_STATES = tuple(
    tuple((idx >> bit) & 1 for bit in range(N_NODES)) for idx in range(1 << N_NODES)
)
MULTI_SUBSETS = tuple(
    subset
    for k in range(2, N_NODES + 1)
    for subset in itertools.combinations(range(N_NODES), k)
)
TOL = 1e-9


def subset_label(subset: tuple[int, ...]) -> str:
    return "".join(NODE_LABELS[i] for i in subset)


def pyphi_site_packages_sha256() -> tuple[str, int, str]:
    root = pathlib.Path(pyphi.__file__).resolve().parent
    files = sorted(root.rglob("*.py"))
    h = hashlib.sha256()
    for f in files:
        h.update(str(f.relative_to(root)).encode("utf-8"))
        h.update(f.read_bytes())
    return h.hexdigest(), len(files), str(root)


def f2(rule: str, x: int, y: int) -> float:
    if rule == "AND":
        return float(x & y)
    if rule == "XOR":
        return float((x + y) & 1)
    if rule == "MAJ":
        return 0.5 * (x + y)
    raise ValueError(f"Unknown rule: {rule}")


def f3(rule: str, x: int, y: int, z: int) -> float:
    if rule == "AND":
        return float(x & y & z)
    if rule == "XOR":
        return float((x + y + z) & 1)
    if rule == "MAJ":
        return float((x + y + z) >= 2)
    raise ValueError(f"Unknown rule: {rule}")


def build_tpm_and_cm(
    c: float, h: float, rule: str, eps: float
) -> tuple[np.ndarray, np.ndarray]:
    """Build (16, 4) state-by-node TPM in LOLI order and (4, 4) structural CM."""
    tpm = np.zeros((1 << N_NODES, N_NODES), dtype=float)
    for idx, (H, A1, A2, E) in enumerate(ALL_STATES):
        p_H = (1.0 - h) * E + h * f3(rule, A1, A2, E)
        p_A1 = (1.0 - h) * ((1.0 - c) * E + c * f2(rule, A2, E)) + h * (
            (1.0 - c) * f2(rule, H, E) + c * f3(rule, H, A2, E)
        )
        p_A2 = (1.0 - h) * ((1.0 - c) * E + c * f2(rule, A1, E)) + h * (
            (1.0 - c) * f2(rule, H, E) + c * f3(rule, H, A1, E)
        )
        p_E = (1.0 - h) * f2(rule, A1, A2) + h * f3(rule, H, A1, A2)

        for j, p in enumerate((p_H, p_A1, p_A2, p_E)):
            tpm[idx, j] = (1.0 - 2.0 * eps) * p + eps

    cm = np.array(
        [
            [0, int(h > 0.0), int(h > 0.0), int(h > 0.0)],
            [int(h > 0.0), 0, int(c > 0.0), 1],
            [int(h > 0.0), int(c > 0.0), 0, 1],
            [1, 1, 1, 0],
        ],
        dtype=int,
    )
    return tpm, cm


def empirical_causal_support(tpm: np.ndarray, tol: float = 1e-12) -> np.ndarray:
    """Exact empirical causal support CM[src, dst] = 1 iff flipping src alters dst."""
    cm = np.zeros((N_NODES, N_NODES), dtype=int)
    for src in range(N_NODES):
        mask = 1 << src
        for idx in range(1 << N_NODES):
            if idx & mask:
                continue
            diff = np.abs(tpm[idx ^ mask] - tpm[idx])
            for dst in range(N_NODES):
                if diff[dst] > tol:
                    cm[src, dst] = 1
    return cm


def permute_tpm_and_cm(
    tpm: np.ndarray, cm: np.ndarray, perm: tuple[int, ...]
) -> tuple[np.ndarray, np.ndarray]:
    """Relabel nodes so new node k corresponds to old node perm[k]."""
    new_tpm = np.zeros_like(tpm)
    for new_idx, new_state in enumerate(ALL_STATES):
        old_state = [0] * N_NODES
        for new_k, old_k in enumerate(perm):
            old_state[old_k] = new_state[new_k]
        old_idx = sum(bit << k for k, bit in enumerate(old_state))
        for new_k, old_k in enumerate(perm):
            new_tpm[new_idx, new_k] = tpm[old_idx, old_k]
    new_cm = cm[np.ix_(perm, perm)].copy()
    return new_tpm, new_cm


def _eval_network_cell(args: tuple[float, float, str, float]) -> dict[str, Any]:
    """Evaluate all 11 multi-node subsets x 16 states for one (c, h, rule, eps) cell."""
    c, h, rule, eps = args
    pyphi.config.PROGRESS_BARS = False
    pyphi.config.PARALLEL = False

    tpm, cm = build_tpm_and_cm(c, h, rule, eps)
    net = pyphi.Network(tpm, cm=cm, node_labels=NODE_LABELS)

    total_sia_calls = 0
    neg_raw_count = 0
    min_raw_phi = 0.0
    unreachable_states = 0
    state_records: list[dict[str, Any]] = []

    phi4_clamped: list[float] = []
    phi4_raw: list[float] = []

    winner_counts: dict[str, int] = {}
    unique_winner_counts: dict[str, int] = {}
    node_inclusion_pos = {lbl: 0 for lbl in NODE_LABELS}
    pos_states = 0
    unique_4node_wins = 0
    unique_a1a2e_wins = 0
    algo_only_wins = 0

    for state in ALL_STATES:
        subset_raw: dict[str, float] = {}
        subset_clamped: dict[str, float] = {}
        state_unreach = False

        for subset in MULTI_SUBSETS:
            try:
                sub = pyphi.Subsystem(net, state, subset)
            except StateUnreachableError:
                state_unreach = True
                break
            sia_res = new_big_phi.sia(sub)
            raw_phi = float(sia_res.phi)
            clamped_phi = max(0.0, raw_phi)
            total_sia_calls += 1
            if raw_phi < -TOL:
                neg_raw_count += 1
                if raw_phi < min_raw_phi:
                    min_raw_phi = raw_phi
            lbl = subset_label(subset)
            subset_raw[lbl] = raw_phi
            subset_clamped[lbl] = clamped_phi

        if state_unreach:
            unreachable_states += 1
            phi4_clamped.append(0.0)
            phi4_raw.append(0.0)
            state_records.append(
                {
                    "state": list(state),
                    "reachable": False,
                    "winners": [],
                    "max_phi": 0.0,
                }
            )
            continue

        phi4_clamped.append(subset_clamped["HA1A2E"])
        phi4_raw.append(subset_raw["HA1A2E"])

        max_phi = max(subset_clamped.values())
        if max_phi > TOL:
            pos_states += 1
            winners = sorted(
                lbl for lbl, val in subset_clamped.items() if abs(val - max_phi) <= TOL
            )
            for w in winners:
                winner_counts[w] = winner_counts.get(w, 0) + 1
            if len(winners) == 1:
                w0 = winners[0]
                unique_winner_counts[w0] = unique_winner_counts.get(w0, 0) + 1
                if w0 == "HA1A2E":
                    unique_4node_wins += 1
                if w0 == "A1A2E":
                    unique_a1a2e_wins += 1
            # A node is included on a positive-phi state if it appears in ANY winning complex
            for lbl in NODE_LABELS:
                if any(lbl in w for w in winners):
                    node_inclusion_pos[lbl] += 1
            if all("H" not in w for w in winners):
                algo_only_wins += 1
        else:
            winners = []

        state_records.append(
            {
                "state": list(state),
                "reachable": True,
                "winners": winners,
                "max_phi": max_phi,
                "phi4_clamped": subset_clamped["HA1A2E"],
                "phi4_raw": subset_raw["HA1A2E"],
                "phi_a1a2e_clamped": subset_clamped["A1A2E"],
                "phi_a1a2_clamped": subset_clamped["A1A2"],
            }
        )

    denom_pos = pos_states if pos_states > 0 else 1
    node_inc_pct = {
        lbl: (100.0 * node_inclusion_pos[lbl] / denom_pos if pos_states > 0 else 0.0)
        for lbl in NODE_LABELS
    }

    return {
        "c": c,
        "h": h,
        "rule": rule,
        "eps": eps,
        "cm_edges": int(cm.sum()),
        "total_sia_calls": total_sia_calls,
        "neg_raw_count": neg_raw_count,
        "min_raw_phi": min_raw_phi,
        "unreachable_states": unreachable_states,
        "reachable_states": 16 - unreachable_states,
        "pos_states": pos_states,
        "mean_phi4_clamped": float(np.mean(phi4_clamped)),
        "mean_phi4_raw": float(np.mean(phi4_raw)),
        "max_phi4_clamped": float(np.max(phi4_clamped)),
        "mean_phi_a1a2e_clamped": float(
            np.mean([r.get("phi_a1a2e_clamped", 0.0) for r in state_records])
        ),
        "mean_phi_a1a2_clamped": float(
            np.mean([r.get("phi_a1a2_clamped", 0.0) for r in state_records])
        ),
        "unique_4node_wins": unique_4node_wins,
        "unique_4node_pct_all": 100.0 * unique_4node_wins / 16.0,
        "unique_4node_pct_pos": (
            100.0 * unique_4node_wins / pos_states if pos_states > 0 else 0.0
        ),
        "unique_a1a2e_wins": unique_a1a2e_wins,
        "unique_a1a2e_pct_all": 100.0 * unique_a1a2e_wins / 16.0,
        "algo_only_wins": algo_only_wins,
        "algo_only_pct_pos": (
            100.0 * algo_only_wins / pos_states if pos_states > 0 else 0.0
        ),
        "node_inclusion_pos_pct": node_inc_pct,
        "winner_counts": winner_counts,
        "unique_winner_counts": unique_winner_counts,
        "max_any_phi": float(max(r["max_phi"] for r in state_records)),
    }


def _raise_unreachable_worker(args: tuple[float, float, str]) -> None:
    """Deliberately raise StateUnreachableError in a worker process to observe pickle doubling."""
    c, h, rule = args
    tpm, cm = build_tpm_and_cm(c, h, rule, 0.0)
    net = pyphi.Network(tpm, cm=cm, node_labels=NODE_LABELS)
    for state in ALL_STATES:
        pyphi.Subsystem(net, state, (0, 1, 2, 3))


def _eval_c2_pair(
    args: tuple[float, float, str, tuple[int, ...], str]
) -> dict[str, Any]:
    """Compare sia.phi before and after node relabeling perm across all 11 subsets x 16 states."""
    c, h, rule, perm, perm_name = args
    pyphi.config.PROGRESS_BARS = False
    pyphi.config.PARALLEL = False

    tpm, cm = build_tpm_and_cm(c, h, rule, 0.05)
    net_orig = pyphi.Network(tpm, cm=cm, node_labels=NODE_LABELS)

    p_tpm, p_cm = permute_tpm_and_cm(tpm, cm, perm)
    p_labels = tuple(NODE_LABELS[k] for k in perm)
    net_perm = pyphi.Network(p_tpm, cm=p_cm, node_labels=p_labels)

    inv_perm = [0] * N_NODES
    for new_k, old_k in enumerate(perm):
        inv_perm[old_k] = new_k

    raw_asym = 0
    clamped_asym = 0
    max_raw_diff = 0.0
    max_clamped_diff = 0.0
    examples: list[dict[str, Any]] = []
    comparisons = 0

    for orig_state in ALL_STATES:
        perm_state = tuple(orig_state[old_k] for old_k in perm)
        for orig_sub in MULTI_SUBSETS:
            perm_sub = tuple(sorted(inv_perm[old_k] for old_k in orig_sub))
            r1 = float(new_big_phi.sia(pyphi.Subsystem(net_orig, orig_state, orig_sub)).phi)
            r2 = float(new_big_phi.sia(pyphi.Subsystem(net_perm, perm_state, perm_sub)).phi)
            c1 = max(0.0, r1)
            c2 = max(0.0, r2)
            comparisons += 1
            dr = abs(r1 - r2)
            dc = abs(c1 - c2)
            if dr > TOL:
                raw_asym += 1
                if dr > max_raw_diff:
                    max_raw_diff = dr
            if dc > TOL:
                clamped_asym += 1
                if dc > max_clamped_diff:
                    max_clamped_diff = dc
                if len(examples) < 5:
                    examples.append(
                        {
                            "state": list(orig_state),
                            "subset": subset_label(orig_sub),
                            "orig_raw": r1,
                            "perm_raw": r2,
                            "orig_clamped": c1,
                            "perm_clamped": c2,
                            "delta_clamped": dc,
                        }
                    )

    return {
        "c": c,
        "h": h,
        "rule": rule,
        "perm_name": perm_name,
        "perm": list(perm),
        "comparisons": comparisons,
        "raw_asym": raw_asym,
        "clamped_asym": clamped_asym,
        "max_raw_diff": max_raw_diff,
        "max_clamped_diff": max_clamped_diff,
        "clamped_examples": examples,
    }


def run_pyphi_audit(
    cells_by_key: dict[tuple[float, float, str, float], dict[str, Any]],
    c2_results: list[dict[str, Any]],
    jobs: int,
    quick: bool = False,
) -> dict[str, Any]:
    """Run the 9-defect PyPhi 4.0 upstream software audit."""
    defects: dict[str, dict[str, Any]] = {}

    # Defect 1: Negative raw sia.phi
    total_calls = sum(v["total_sia_calls"] for v in cells_by_key.values())
    total_neg = sum(v["neg_raw_count"] for v in cells_by_key.values())
    min_raw = min((v["min_raw_phi"] for v in cells_by_key.values()), default=0.0)
    defects["D1_negative_raw_sia_phi"] = {
        "reproduced": total_neg > 0,
        "file_line": "pyphi/new_big_phi/__init__.py:297",
        "neg_raw_calls": total_neg,
        "total_sia_calls": total_calls,
        "min_raw_phi": min_raw,
    }

    # Defect 2: Node-relabeling asymmetry
    c2_total = sum(r["comparisons"] for r in c2_results)
    c2_raw_asym = sum(r["raw_asym"] for r in c2_results)
    c2_clamped_asym = sum(r["clamped_asym"] for r in c2_results)
    c2_max_raw = max((r["max_raw_diff"] for r in c2_results), default=0.0)
    c2_max_clamped = max((r["max_clamped_diff"] for r in c2_results), default=0.0)
    defects["D2_relabeling_asymmetry"] = {
        "reproduced": (c2_raw_asym > 0 or c2_clamped_asym > 0),
        "file_line": "pyphi/new_big_phi/__init__.py:297",
        "comparisons": c2_total,
        "raw_asym_count": c2_raw_asym,
        "clamped_asym_count": c2_clamped_asym,
        "max_raw_diff": c2_max_raw,
        "max_clamped_diff": c2_max_clamped,
    }

    # Defect 3: infer_cm() round-trip mutation on sparse CMs (h=0 or c=0)
    sparse_specs = [
        (c, h, rule)
        for c in C_GRID
        for h in H_GRID
        for rule in RULES
        if (c == 0.0 or h == 0.0)
    ]
    if quick:
        sparse_specs = sparse_specs[:6]
    infer_tested = 0
    infer_mutated = 0
    infer_false_edges = 0
    infer_missing_edges = 0
    for c, h, rule in sparse_specs:
        tpm, cm = build_tpm_and_cm(c, h, rule, 0.05)
        net = pyphi.Network(tpm, cm=cm, node_labels=NODE_LABELS)
        inferred = net.tpm.infer_cm()
        infer_tested += 1
        if not np.array_equal(inferred, cm):
            infer_mutated += 1
            infer_false_edges += int(np.sum((inferred == 1) & (cm == 0)))
            infer_missing_edges += int(np.sum((inferred == 0) & (cm == 1)))
    # Also test infer_cm on all-ones-minus-self-loop vs sparse (1.0, 0.0, XOR)
    # Note: infer_cm uses exact equality on state-by-node TPM, so check if 1e-16 float rounding mutates it.
    defects["D3_infer_cm_roundtrip_mutation"] = {
        "reproduced": infer_mutated > 0,
        "file_line": "pyphi/tpm.py:478",
        "networks_tested": infer_tested,
        "mutated_count": infer_mutated,
        "false_edges_added": infer_false_edges,
        "missing_edges": infer_missing_edges,
    }

    # Defect 4: Network(tpm, cm=None) slowdown and/or drift vs explicit CM
    tpm_sp, cm_sp = build_tpm_and_cm(1.0, 0.0, "XOR", 0.05)
    net_explicit = pyphi.Network(tpm_sp, cm=cm_sp, node_labels=NODE_LABELS)
    net_none = pyphi.Network(tpm_sp, cm=None, node_labels=NODE_LABELS)
    probe_states = ALL_STATES[:4] if quick else ALL_STATES
    t0 = time.perf_counter()
    vals_exp = [
        float(new_big_phi.sia(pyphi.Subsystem(net_explicit, st, (0, 1, 2, 3))).phi)
        for st in probe_states
    ]
    dt_exp = time.perf_counter() - t0
    t0 = time.perf_counter()
    vals_none = [
        float(new_big_phi.sia(pyphi.Subsystem(net_none, st, (0, 1, 2, 3))).phi)
        for st in probe_states
    ]
    dt_none = time.perf_counter() - t0
    slowdown_cm_none = dt_none / max(dt_exp, 1e-9)
    max_drift_cm_none = max(abs(a - b) for a, b in zip(vals_exp, vals_none))
    defects["D4_cm_none_slowdown_and_drift"] = {
        "reproduced": (slowdown_cm_none > 1.5 or max_drift_cm_none > TOL),
        "file_line": "pyphi/network.py:98",
        "explicit_cm_edges": int(cm_sp.sum()),
        "cm_none_edges": int(net_none.cm.sum()),
        "dt_explicit_s": dt_exp,
        "dt_cm_none_s": dt_none,
        "slowdown_x": slowdown_cm_none,
        "max_phi_drift": max_drift_cm_none,
    }

    # Defect 5: 1e-9 ghost edge in TPM -> infer_cm() false edges & sia() slowdown
    tpm_ghost = tpm_sp.copy()
    # Perturb H->A1, H->A2, H->E by 1e-9 when H=1 (bit 0)
    for idx, st in enumerate(ALL_STATES):
        if st[0] == 1:
            tpm_ghost[idx, 1] = min(1.0, tpm_ghost[idx, 1] + 1e-9)
            tpm_ghost[idx, 2] = min(1.0, tpm_ghost[idx, 2] + 1e-9)
            tpm_ghost[idx, 3] = min(1.0, tpm_ghost[idx, 3] + 1e-9)
    net_ghost_inferred_cm = pyphi.Network(tpm_ghost, cm=None).tpm.infer_cm()
    ghost_false_edges = int(np.sum((net_ghost_inferred_cm == 1) & (cm_sp == 0)))
    net_ghost = pyphi.Network(tpm_ghost, cm=net_ghost_inferred_cm, node_labels=NODE_LABELS)
    t0 = time.perf_counter()
    vals_ghost = [
        float(new_big_phi.sia(pyphi.Subsystem(net_ghost, st, (0, 1, 2, 3))).phi)
        for st in probe_states
    ]
    dt_ghost = time.perf_counter() - t0
    ghost_slowdown = dt_ghost / max(dt_exp, 1e-9)
    ghost_drift = max(abs(a - b) for a, b in zip(vals_exp, vals_ghost))
    defects["D5_ghost_edge_1e9"] = {
        "reproduced": ghost_false_edges > 0,
        "file_line": "pyphi/tpm.py:478",
        "false_edges_added": ghost_false_edges,
        "dt_explicit_s": dt_exp,
        "dt_ghost_s": dt_ghost,
        "slowdown_x": ghost_slowdown,
        "max_phi_drift": ghost_drift,
    }

    # Defect 6 & 7: maximal_complex() singletons / NullPhiStructure / relabeling flips
    mc_singletons = 0
    mc_nulls = 0
    mc_flips = 0
    mc_tested = 0
    null_attr_error_msg = None
    mc_specs = (
        [(1.0, 1.0, "MAJ")]
        if quick
        else [(1.0, 0.50, "AND"), (1.0, 0.50, "MAJ"), (1.0, 1.0, "AND"), (1.0, 1.0, "MAJ")]
    )
    rev_perm = (3, 2, 1, 0)
    for c, h, rule in mc_specs:
        tpm_m, cm_m = build_tpm_and_cm(c, h, rule, 0.05)
        net_m = pyphi.Network(tpm_m, cm=cm_m, node_labels=NODE_LABELS)
        ptpm_m, pcm_m = permute_tpm_and_cm(tpm_m, cm_m, rev_perm)
        net_mp = pyphi.Network(
            ptpm_m, cm=pcm_m, node_labels=tuple(NODE_LABELS[k] for k in rev_perm)
        )
        states_m = ALL_STATES[:4] if quick else ALL_STATES
        for st in states_m:
            mc_tested += 1
            mc1 = new_big_phi.maximal_complex(net_m, st)
            pst = tuple(st[k] for k in rev_perm)
            mc2 = new_big_phi.maximal_complex(net_mp, pst)
            if isinstance(mc1, new_big_phi.NullPhiStructure):
                mc_nulls += 1
                if null_attr_error_msg is None:
                    try:
                        _ = mc1.node_indices
                    except AttributeError as exc:
                        null_attr_error_msg = str(exc)
            else:
                if len(mc1.node_indices) == 1:
                    mc_singletons += 1
            # Compare winning node sets (mapped back to original labels)
            if isinstance(mc1, new_big_phi.NullPhiStructure) != isinstance(
                mc2, new_big_phi.NullPhiStructure
            ):
                mc_flips += 1
            elif not isinstance(mc1, new_big_phi.NullPhiStructure):
                s1 = tuple(sorted(NODE_LABELS[i] for i in mc1.node_indices))
                s2 = tuple(sorted(NODE_LABELS[rev_perm[i]] for i in mc2.node_indices))
                if s1 != s2:
                    mc_flips += 1

    # Also explicitly test NullPhiStructure attribute access if not triggered in quick subset
    if null_attr_error_msg is None:
        null_obj = new_big_phi.NullPhiStructure()
        try:
            _ = null_obj.node_indices
        except AttributeError as exc:
            null_attr_error_msg = str(exc)

    defects["D6_maximal_complex_anomalies"] = {
        "reproduced": (mc_singletons > 0 or mc_nulls > 0 or mc_flips > 0),
        "file_line": "pyphi/new_big_phi/__init__.py:578",
        "states_tested": mc_tested,
        "singleton_count": mc_singletons,
        "null_phi_structure_count": mc_nulls,
        "relabeling_flip_count": mc_flips,
    }
    defects["D7_null_phi_structure_attribute_error"] = {
        "reproduced": null_attr_error_msg is not None,
        "file_line": "pyphi/new_big_phi/__init__.py:519",
        "attribute_error": null_attr_error_msg,
    }

    # Defect 8: StateUnreachableError on eps=0.0 & pickle doubling across ProcessPoolExecutor
    unreach_total = sum(v["unreachable_states"] for v in cells_by_key.values())
    direct_err = StateUnreachableError((0, 0, 0, 0))
    pickled_err = pickle.loads(pickle.dumps(direct_err))
    pickle_doubled = str(pickled_err).count("cannot be reached") == 2
    pool_doubled = False
    pool_msg = ""
    try:
        with ProcessPoolExecutor(max_workers=1) as ex:
            fut = ex.submit(_raise_unreachable_worker, (1.0, 0.0, "AND"))
            fut.result()
    except StateUnreachableError as exc:
        pool_msg = str(exc)
        pool_doubled = pool_msg.count("cannot be reached") >= 2

    defects["D8_state_unreachable_pickle_doubling"] = {
        "reproduced": bool(pickle_doubled and pool_doubled),
        "file_line": "pyphi/exceptions.py:13",
        "live_unreachable_states_in_sweep": unreach_total,
        "direct_pickle_doubled": pickle_doubled,
        "process_pool_doubled": pool_doubled,
        "sample_pool_message": pool_msg,
    }

    # Defect 9: _cut_matrices(4, symmetric=True) asymmetry
    mats = list(_cut_matrices(4, symmetric=True))
    asym_mats = sum(1 for m in mats if not np.array_equal(m, m.T))
    defects["D9_cut_matrices_symmetric_asymmetry"] = {
        "reproduced": asym_mats > 0,
        "file_line": "pyphi/partition.py:721",
        "total_matrices": len(mats),
        "asymmetric_count": asym_mats,
    }

    reproduced_count = sum(1 for d in defects.values() if d["reproduced"])
    return {
        "reproduced_count": reproduced_count,
        "total_defects": len(defects),
        "defects": defects,
    }


def evaluate_hypotheses(
    cells_by_key: dict[tuple[float, float, str, float], dict[str, Any]],
    audit: dict[str, Any],
) -> dict[str, dict[str, Any]]:
    """Evaluate pre-registered H1-H6 strictly against hypotheses.md."""
    verdicts: dict[str, dict[str, Any]] = {}

    # H1: At (c=1.0, h=0.0, eps=0.05), H inclusion == 0% across all rules, algo_only == 100% of pos states,
    # and XOR unique {A1,A2,E} == 16/16.
    h1_rows = {r: cells_by_key[(1.0, 0.0, r, 0.05)] for r in RULES}
    h1_ok = (
        all(h1_rows[r]["node_inclusion_pos_pct"]["H"] == 0.0 for r in RULES)
        and all(h1_rows[r]["algo_only_pct_pos"] == 100.0 for r in RULES)
        and h1_rows["XOR"]["unique_a1a2e_wins"] == 16
    )
    verdicts["H1"] = {
        "verdict": "SUPPORTED" if h1_ok else "REFUTED",
        "H_inclusion_pct": {r: h1_rows[r]["node_inclusion_pos_pct"]["H"] for r in RULES},
        "algo_only_pct_pos": {r: h1_rows[r]["algo_only_pct_pos"] for r in RULES},
        "unique_a1a2e_wins": {r: h1_rows[r]["unique_a1a2e_wins"] for r in RULES},
        "pos_states": {r: h1_rows[r]["pos_states"] for r in RULES},
    }

    # H2: At (c=1.0, h=0.50, eps=0.05), H inclusion < 50% on at least 2 of 3 rules.
    h2_rows = {r: cells_by_key[(1.0, 0.50, r, 0.05)] for r in RULES}
    h2_below50 = sum(
        1 for r in RULES if h2_rows[r]["node_inclusion_pos_pct"]["H"] < 50.0
    )
    verdicts["H2"] = {
        "verdict": "SUPPORTED" if h2_below50 >= 2 else "REFUTED",
        "rules_below_50pct": h2_below50,
        "H_inclusion_pct": {r: h2_rows[r]["node_inclusion_pos_pct"]["H"] for r in RULES},
        "algo_only_pct_pos": {r: h2_rows[r]["algo_only_pct_pos"] for r in RULES},
        "mean_phi4_clamped": {r: h2_rows[r]["mean_phi4_clamped"] for r in RULES},
        "mean_phi_a1a2e_clamped": {r: h2_rows[r]["mean_phi_a1a2e_clamped"] for r in RULES},
    }

    # H3: At (c=1.0, h=1.0, eps=0.05), XOR unique 4-node >= 80% & H==100% & phi4 > AND,MAJ; AND,MAJ < 50% unique 4-node.
    h3_rows = {r: cells_by_key[(1.0, 1.0, r, 0.05)] for r in RULES}
    h3_ok = (
        h3_rows["XOR"]["unique_4node_pct_all"] >= 80.0
        and h3_rows["XOR"]["node_inclusion_pos_pct"]["H"] == 100.0
        and h3_rows["XOR"]["mean_phi4_clamped"] > h3_rows["AND"]["mean_phi4_clamped"]
        and h3_rows["XOR"]["mean_phi4_clamped"] > h3_rows["MAJ"]["mean_phi4_clamped"]
        and h3_rows["AND"]["unique_4node_pct_all"] < 50.0
        and h3_rows["MAJ"]["unique_4node_pct_all"] < 50.0
    )
    verdicts["H3"] = {
        "verdict": "SUPPORTED" if h3_ok else "REFUTED",
        "unique_4node_pct_all": {r: h3_rows[r]["unique_4node_pct_all"] for r in RULES},
        "unique_4node_pct_pos": {r: h3_rows[r]["unique_4node_pct_pos"] for r in RULES},
        "H_inclusion_pct": {r: h3_rows[r]["node_inclusion_pos_pct"]["H"] for r in RULES},
        "mean_phi4_clamped": {r: h3_rows[r]["mean_phi4_clamped"] for r in RULES},
    }

    # H4: Main grid grand mean clamped phi4 orders XOR > AND > MAJ, and at (h=1.0, XOR) phi4(c=1.0) > phi4(c=0.0).
    main_means = {}
    for r in RULES:
        vals = [
            cells_by_key[(c, h, r, 0.05)]["mean_phi4_clamped"]
            for c in C_GRID
            for h in H_GRID
        ]
        main_means[r] = float(np.mean(vals))
    xor_c0 = cells_by_key[(0.0, 1.0, "XOR", 0.05)]["mean_phi4_clamped"]
    xor_c1 = cells_by_key[(1.0, 1.0, "XOR", 0.05)]["mean_phi4_clamped"]
    h4_ok = (
        main_means["XOR"] > main_means["AND"] > main_means["MAJ"]
        and xor_c1 > xor_c0
    )
    verdicts["H4"] = {
        "verdict": "SUPPORTED" if h4_ok else "REFUTED",
        "main_grid_mean_phi4": main_means,
        "xor_h1_c0_phi4": xor_c0,
        "xor_h1_c1_phi4": xor_c1,
    }

    # H5: All 12 noise curves monotonically non-increasing and reach 0.0 at eps=0.50.
    monotonic_curves = 0
    non_monotonic: list[dict[str, Any]] = []
    for c, h in NOISE_CORNERS:
        for r in RULES:
            curve = [cells_by_key[(c, h, r, e)]["mean_phi4_clamped"] for e in NOISE_GRID]
            is_mono = all(
                curve[i + 1] <= curve[i] + TOL for i in range(len(curve) - 1)
            ) and abs(curve[-1]) <= TOL
            if is_mono:
                monotonic_curves += 1
            else:
                non_monotonic.append({"c": c, "h": h, "rule": r, "curve": curve})
    verdicts["H5"] = {
        "verdict": "SUPPORTED" if monotonic_curves == 12 else "REFUTED",
        "monotonic_curves": monotonic_curves,
        "total_curves": 12,
        "non_monotonic_details": non_monotonic,
    }

    # H6: >= 7 of 9 PyPhi 4.0 defects reproduced
    h6_ok = audit["reproduced_count"] >= 7
    verdicts["H6"] = {
        "verdict": "SUPPORTED" if h6_ok else "REFUTED",
        "reproduced_count": audit["reproduced_count"],
        "total_defects": audit["total_defects"],
    }

    return verdicts


def run_quick(jobs: int) -> None:
    t_start = time.perf_counter()
    sha_before, n_files, _ = pyphi_site_packages_sha256()

    quick_specs = [
        (c, h, rule, 0.05)
        for (c, h) in ((1.0, 0.0), (1.0, 0.50), (1.0, 1.0), (0.0, 1.0))
        for rule in RULES
    ] + [(1.0, 1.0, "XOR", 0.50)]

    # C1 causal support check on all 45 main-grid cells (fast numpy, no PyPhi)
    c1_mismatches = 0
    for c in C_GRID:
        for h in H_GRID:
            for rule in RULES:
                tpm, cm = build_tpm_and_cm(c, h, rule, 0.05)
                if tpm.shape != (16, 4) or tpm.min() < 0.0 or tpm.max() > 1.0:
                    c1_mismatches += 1
                if not np.array_equal(empirical_causal_support(tpm), cm):
                    c1_mismatches += 1

    with ProcessPoolExecutor(max_workers=jobs) as ex:
        results = list(ex.map(_eval_network_cell, quick_specs))

    cells_by_key = {(r["c"], r["h"], r["rule"], r["eps"]): r for r in results}
    max_noise_phi = cells_by_key[(1.0, 1.0, "XOR", 0.50)]["max_any_phi"]
    c1_pass = (c1_mismatches == 0) and (max_noise_phi <= TOL)

    # Fast C2 check on (1.0, 1.0, MAJ) reversal
    c2_sample = [_eval_c2_pair((1.0, 1.0, "MAJ", (3, 2, 1, 0), "reverse"))]
    audit = run_pyphi_audit(cells_by_key, c2_sample, jobs=jobs, quick=True)

    sha_after, _, _ = pyphi_site_packages_sha256()
    c3_pass = sha_before == sha_after

    h1_xor = cells_by_key[(1.0, 0.0, "XOR", 0.05)]
    h2_and = cells_by_key[(1.0, 0.50, "AND", 0.05)]
    h2_xor = cells_by_key[(1.0, 0.50, "XOR", 0.05)]
    h2_maj = cells_by_key[(1.0, 0.50, "MAJ", 0.05)]
    h3_xor = cells_by_key[(1.0, 1.0, "XOR", 0.05)]
    h3_and = cells_by_key[(1.0, 1.0, "AND", 0.05)]
    h3_maj = cells_by_key[(1.0, 1.0, "MAJ", 0.05)]

    elapsed = time.perf_counter() - t_start
    print(f"C1 TPM/CM causal support (45/45) & max-noise bound: {'PASS' if c1_pass else 'FAIL'}")
    print(f"C3 PyPhi site-packages SHA-256 ({n_files} files) immutable: {'PASS' if c3_pass else 'FAIL'}")
    print(
        f"H1 (1.0,0.0) XOR unique A1A2E={h1_xor['unique_a1a2e_wins']}/16 "
        f"H_inc={h1_xor['node_inclusion_pos_pct']['H']:.2f}%"
    )
    print(
        f"H2 (1.0,0.50) H_inc: AND={h2_and['node_inclusion_pos_pct']['H']:.2f}% "
        f"XOR={h2_xor['node_inclusion_pos_pct']['H']:.2f}% "
        f"MAJ={h2_maj['node_inclusion_pos_pct']['H']:.2f}%"
    )
    print(
        f"H3 (1.0,1.0) mean_phi4: XOR={h3_xor['mean_phi4_clamped']:.6f} "
        f"AND={h3_and['mean_phi4_clamped']:.6f} "
        f"MAJ={h3_maj['mean_phi4_clamped']:.6f} "
        f"XOR_u4={h3_xor['unique_4node_pct_all']:.2f}%"
    )
    print(
        f"PyPhi audit (quick): {audit['reproduced_count']}/{audit['total_defects']} defects reproduced; "
        f"_cut_matrices(4, symmetric=True) asymmetric={audit['defects']['D9_cut_matrices_symmetric_asymmetry']['asymmetric_count']}/63"
    )
    print(f"QUICK OK ({elapsed:.2f}s)")


def run_full(jobs: int) -> None:
    t_start = time.perf_counter()
    sha_before, n_files, pyphi_root = pyphi_site_packages_sha256()

    # Build unique network specs: 45 main grid + 60 extra noise cells = 105 unique cells
    spec_set: list[tuple[float, float, str, float]] = []
    seen = set()
    for c in C_GRID:
        for h in H_GRID:
            for rule in RULES:
                key = (c, h, rule, 0.05)
                if key not in seen:
                    seen.add(key)
                    spec_set.append(key)
    for c, h in NOISE_CORNERS:
        for rule in RULES:
            for eps in NOISE_GRID:
                key = (c, h, rule, eps)
                if key not in seen:
                    seen.add(key)
                    spec_set.append(key)

    # C1: TPM/CM causal support on all 45 main-grid cells
    c1_mismatches = 0
    for c in C_GRID:
        for h in H_GRID:
            for rule in RULES:
                tpm, cm = build_tpm_and_cm(c, h, rule, 0.05)
                if tpm.shape != (16, 4) or tpm.min() < 0.0 or tpm.max() > 1.0:
                    c1_mismatches += 1
                if not np.array_equal(empirical_causal_support(tpm), cm):
                    c1_mismatches += 1

    # Evaluate all 105 unique networks
    with ProcessPoolExecutor(max_workers=jobs) as ex:
        cell_results = list(ex.map(_eval_network_cell, spec_set))
    cells_by_key = {(r["c"], r["h"], r["rule"], r["eps"]): r for r in cell_results}

    # C1 max-noise check across all 12 eps=0.50 networks
    max_noise_phi = max(
        cells_by_key[(c, h, rule, 0.50)]["max_any_phi"]
        for c, h in NOISE_CORNERS
        for rule in RULES
    )
    c1_pass = (c1_mismatches == 0) and (max_noise_phi <= TOL)

    # C2: Node-relabeling invariance (reverse + A1<->A2 swap) on 9 corners
    c2_specs = []
    for c, h in C2_CORNERS:
        for rule in RULES:
            c2_specs.append((c, h, rule, (3, 2, 1, 0), "reverse"))
            c2_specs.append((c, h, rule, (0, 2, 1, 3), "swap_A1_A2"))
    with ProcessPoolExecutor(max_workers=jobs) as ex:
        c2_results = list(ex.map(_eval_c2_pair, c2_specs))

    c2_total_pairs = sum(r["comparisons"] for r in c2_results)
    c2_raw_asym = sum(r["raw_asym"] for r in c2_results)
    c2_clamped_asym = sum(r["clamped_asym"] for r in c2_results)
    c2_max_raw = max(r["max_raw_diff"] for r in c2_results)
    c2_max_clamped = max(r["max_clamped_diff"] for r in c2_results)

    # PyPhi 4.0 upstream audit
    audit = run_pyphi_audit(cells_by_key, c2_results, jobs=jobs, quick=False)

    # C3: PyPhi site-packages SHA-256 immutability
    sha_after, n_files_after, _ = pyphi_site_packages_sha256()
    c3_pass = (sha_before == sha_after) and (n_files == n_files_after)

    # Evaluate H1-H6
    verdicts = evaluate_hypotheses(cells_by_key, audit)

    elapsed = time.perf_counter() - t_start
    total_sia_calls = sum(r["total_sia_calls"] for r in cell_results) + 2 * c2_total_pairs

    summary = {
        "study_id": "multi_agent_competing_algorithms_n4",
        "runtime_s": elapsed,
        "unique_networks": len(cell_results),
        "sweep_sia_calls": sum(r["total_sia_calls"] for r in cell_results),
        "c2_sia_calls": 2 * c2_total_pairs,
        "total_sia_calls": total_sia_calls,
        "controls": {
            "C1_tpm_cm_and_max_noise": {
                "pass": c1_pass,
                "main_grid_mismatches": c1_mismatches,
                "max_noise_phi": max_noise_phi,
            },
            "C2_relabeling_invariance": {
                "pass": (c2_clamped_asym == 0),
                "total_pairs": c2_total_pairs,
                "raw_asym_count": c2_raw_asym,
                "clamped_asym_count": c2_clamped_asym,
                "max_raw_diff": c2_max_raw,
                "max_clamped_diff": c2_max_clamped,
                "details": c2_results,
            },
            "C3_pyphi_immutability": {
                "pass": c3_pass,
                "file_count": n_files,
                "sha256_before": sha_before,
                "sha256_after": sha_after,
                "pyphi_root": pyphi_root,
            },
        },
        "verdicts": verdicts,
        "main_grid": [
            cells_by_key[(c, h, r, 0.05)]
            for c in C_GRID
            for h in H_GRID
            for r in RULES
        ],
        "noise_sweep": [
            cells_by_key[(c, h, r, e)]
            for c, h in NOISE_CORNERS
            for r in RULES
            for e in NOISE_GRID
        ],
    }

    out_dir = pathlib.Path(__file__).resolve().parent / "results"
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")
    (out_dir / "pyphi_audit.json").write_text(json.dumps(audit, indent=2) + "\n")

    print(f"=== FULL RUN COMPLETE ({elapsed:.2f}s) ===")
    print(f"Unique networks: {len(cell_results)}, total sia() calls: {total_sia_calls}")
    print(f"C1: {'PASS' if c1_pass else 'FAIL'} | C2 clamped asym: {c2_clamped_asym}/{c2_total_pairs} (raw: {c2_raw_asym}) | C3: {'PASS' if c3_pass else 'FAIL'}")
    for hk, hv in verdicts.items():
        print(f"  {hk}: {hv['verdict']}")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--jobs", type=int, default=2, help="Max worker processes (<=2)")
    parser.add_argument("--quick", action="store_true", help="Run fast CI verification mode")
    args = parser.parse_args()
    jobs = max(1, min(args.jobs, 2))
    if args.quick:
        run_quick(jobs=jobs)
    else:
        run_full(jobs=jobs)


if __name__ == "__main__":
    main()
