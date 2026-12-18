#!/usr/bin/env python3
"""Platform Enshittification Lifecycle & Extraction Phase Transition (n = 4).

Exact IIT 4.0 whole-system SIA across all 16 states x 11 subsets (|S| >= 2)
for the 4-node platform system (U, B, P, A), plus mandatory PyPhi 4.0 upstream audit.
"""

from __future__ import annotations

import argparse
import csv
import itertools
import json
import os
import sys
import time
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
from typing import Any

os.environ.setdefault("PYPHI_WELCOME_OFF", "yes")

import numpy as np
import pyphi
pyphi.config.PROGRESS_BARS = False

NODE_LABELS = ("U", "B", "P", "A")
N_NODES = 4
ALL_STATES = [tuple((i >> bit) & 1 for bit in range(N_NODES)) for i in range(1 << N_NODES)]
SUBSETS = [
    comb
    for r in range(2, N_NODES + 1)
    for comb in itertools.combinations(range(N_NODES), r)
]
SUBSET_NAMES = {
    s: ("WHOLE_4" if len(s) == 4 else "".join(NODE_LABELS[i] for i in s))
    for s in SUBSETS
}
RULES = ("AND", "MAJ", "XOR")
PHI_POS_TOL = 1e-9
TIE_TOL = 1e-9
NEG_PHI_TOL = -1e-12


def gate(rule: str, a: int, b: int) -> float:
    if rule == "AND":
        return 1.0 if (a == 1 and b == 1) else 0.0
    if rule == "MAJ":
        return 0.5 * (a + b)
    if rule == "XOR":
        return 1.0 if (a != b) else 0.0
    raise ValueError(f"Unknown rule: {rule}")


def noisy(q: float, eps: float) -> float:
    return (1.0 - 2.0 * eps) * q + eps


def build_tpm(
    u: float,
    x: float,
    e: float,
    rule: str,
    eps: float,
    exit_mode: str = "interop_only",
) -> np.ndarray:
    """Build 16x4 state-by-node TPM in PyPhi little-endian state order."""
    if exit_mode == "interop_only":
        u_eff = u
        x_eff = x
    elif exit_mode == "exit_disciplined":
        u_eff = u + e * (1.0 - u)
        x_eff = x * (1.0 - e)
    else:
        raise ValueError(f"Unknown exit_mode: {exit_mode}")

    w_ub = (1.0 - x_eff) * u_eff
    w_b = (1.0 - x_eff) * (1.0 - u_eff)
    w_pa = x_eff

    tpm = np.zeros((1 << N_NODES, N_NODES), dtype=np.float64)
    for idx, (s_u, s_b, s_p, s_a) in enumerate(ALL_STATES):
        g_ub = gate(rule, s_u, s_b)
        g_up = gate(rule, s_u, s_p)
        g_bp = gate(rule, s_b, s_p)
        g_pa = gate(rule, s_p, s_a)

        q_p = w_ub * g_ub + w_b * g_bp + w_pa * g_pa
        q_a = w_pa * g_pa + (1.0 - w_pa) * 0.5
        q_b = e * g_ub + (1.0 - e) * (w_ub * g_up + w_b * g_bp + w_pa * g_pa)
        q_u = e * g_ub + (1.0 - e) * (w_ub * g_bp + w_b * float(s_p) + w_pa * g_pa)

        tpm[idx, 0] = noisy(q_u, eps)
        tpm[idx, 1] = noisy(q_b, eps)
        tpm[idx, 2] = noisy(q_p, eps)
        tpm[idx, 3] = noisy(q_a, eps)
    return tpm


def infer_cm_atol(tpm: np.ndarray, atol: float = 1e-12) -> np.ndarray:
    """Exact connectivity matrix inference with floating-point tolerance."""
    cm = np.zeros((N_NODES, N_NODES), dtype=int)
    for src in range(N_NODES):
        bit = 1 << src
        for dst in range(N_NODES):
            max_diff = 0.0
            for idx in range(1 << N_NODES):
                if (idx & bit) == 0:
                    diff = abs(float(tpm[idx, dst]) - float(tpm[idx | bit, dst]))
                    if diff > max_diff:
                        max_diff = diff
            if max_diff > atol:
                cm[src, dst] = 1
    return cm


def eval_single_system(spec: dict[str, Any]) -> dict[str, Any]:
    """Evaluate all 16 states x 11 subsets for one unique system spec."""
    u = float(spec["u"])
    x = float(spec["x"])
    e = float(spec["e"])
    rule = str(spec["rule"])
    eps = float(spec["eps"])
    exit_mode = str(spec["exit_mode"])

    t0 = time.perf_counter()
    tpm = build_tpm(u, x, e, rule, eps, exit_mode)
    cm_exact = infer_cm_atol(tpm, atol=1e-12)
    cm_raw = pyphi.tpm.ExplicitTPM(tpm).infer_cm()
    spurious_edges = int(np.sum((cm_raw == 1) & (cm_exact == 0)))
    missing_edges = int(np.sum((cm_raw == 0) & (cm_exact == 1)))

    net = pyphi.Network(tpm, cm=cm_exact, node_labels=NODE_LABELS)

    subset_phis: dict[str, list[float]] = {SUBSET_NAMES[s]: [] for s in SUBSETS}
    n_sia_calls = 0
    n_neg_phi = 0
    worst_neg_phi = 0.0
    worst_neg_example: dict[str, Any] | None = None
    n_unreachable = 0

    win_unique_counts: dict[str, int] = {SUBSET_NAMES[s]: 0 for s in SUBSETS}
    win_incl_ties_counts: dict[str, int] = {SUBSET_NAMES[s]: 0 for s in SUBSETS}
    n_pos_states = 0
    n_tied_pos_states = 0
    tied_examples: list[dict[str, Any]] = []
    max_phi_per_state: list[float] = []
    node_in_winner_counts = {lbl: 0 for lbl in NODE_LABELS}
    state_subset_phi: dict[str, dict[str, float]] = {}

    for state in ALL_STATES:
        s_key = "".join(str(b) for b in state)
        state_phis: dict[str, float] = {}
        best_phi = -1.0
        for subset in SUBSETS:
            sname = SUBSET_NAMES[subset]
            n_sia_calls += 1
            try:
                sub = pyphi.Subsystem(net, state, subset)
                sia = pyphi.new_big_phi.sia(sub)
                phi_val = float(sia.phi)
            except pyphi.exceptions.StateUnreachableError:
                n_unreachable += 1
                phi_val = 0.0
            subset_phis[sname].append(phi_val)
            state_phis[sname] = phi_val
            if phi_val < NEG_PHI_TOL:
                n_neg_phi += 1
                if phi_val < worst_neg_phi:
                    worst_neg_phi = phi_val
                    worst_neg_example = {
                        "state": state,
                        "subset": sname,
                        "phi": phi_val,
                    }
            if phi_val > best_phi:
                best_phi = phi_val

        state_subset_phi[s_key] = state_phis
        max_phi_per_state.append(max(best_phi, 0.0))

        if best_phi > PHI_POS_TOL:
            n_pos_states += 1
            winners = [
                SUBSET_NAMES[s]
                for s in SUBSETS
                if abs(state_phis[SUBSET_NAMES[s]] - best_phi) <= TIE_TOL
            ]
            if len(winners) == 1:
                win_unique_counts[winners[0]] += 1
            else:
                n_tied_pos_states += 1
                if len(tied_examples) < 4:
                    tied_examples.append({
                        "state": state,
                        "winners": winners,
                        "phi": best_phi,
                    })
            for w in winners:
                win_incl_ties_counts[w] += 1
            # Node inclusion: fraction of tied winners containing each node
            for lbl in NODE_LABELS:
                incl = sum(
                    1 for w in winners if (w == "WHOLE_4" or lbl in w)
                ) / len(winners)
                node_in_winner_counts[lbl] += incl

    elapsed = time.perf_counter() - t0

    mean_phi_pos = {
        k: float(np.mean([max(v, 0.0) for v in vals]))
        for k, vals in subset_phis.items()
    }
    max_phi_subset = {
        k: float(max(vals)) for k, vals in subset_phis.items()
    }
    pos_state_count_subset = {
        k: int(sum(1 for v in vals if v > PHI_POS_TOL))
        for k, vals in subset_phis.items()
    }

    denom = max(n_pos_states, 1)
    win_unique_share = {k: win_unique_counts[k] / denom for k in win_unique_counts}
    win_incl_ties_share = {k: win_incl_ties_counts[k] / denom for k in win_incl_ties_counts}
    node_inclusion_share = {lbl: node_in_winner_counts[lbl] / denom for lbl in NODE_LABELS}

    # Modal winning complex (by inclusive share, tie-broken alphabetically for determinism)
    if n_pos_states > 0:
        modal_complex = max(
            sorted(win_incl_ties_share.keys()),
            key=lambda k: (win_incl_ties_share[k], mean_phi_pos[k]),
        )
    else:
        modal_complex = "NONE"

    # Check exact U<->B TPM symmetry
    tpm_ub_err = 0.0
    for idx, (s_u, s_b, s_p, s_a) in enumerate(ALL_STATES):
        swapped = (s_b, s_u, s_p, s_a)
        idx2 = swapped[0] | (swapped[1] << 1) | (swapped[2] << 2) | (swapped[3] << 3)
        d0 = abs(tpm[idx, 0] - tpm[idx2, 1])
        d1 = abs(tpm[idx, 1] - tpm[idx2, 0])
        d2 = abs(tpm[idx, 2] - tpm[idx2, 2])
        d3 = abs(tpm[idx, 3] - tpm[idx2, 3])
        tpm_ub_err = max(tpm_ub_err, d0, d1, d2, d3)

    ub_sym_breaks_pos = 0
    ub_sym_breaks_nonpos = 0
    max_ub_sym_diff_pos = 0.0
    max_ub_sym_diff_nonpos = 0.0
    if tpm_ub_err == 0.0:
        swap_subset_map = {
            SUBSET_NAMES[s]: SUBSET_NAMES[
                tuple(sorted((1 if i == 0 else (0 if i == 1 else i)) for i in s))
            ]
            for s in SUBSETS
        }
        for state in ALL_STATES:
            s1 = "".join(str(b) for b in state)
            s2 = "".join(str(b) for b in (state[1], state[0], state[2], state[3]))
            if s1 > s2:
                continue
            for sname, sname2 in swap_subset_map.items():
                v1 = state_subset_phi[s1][sname]
                v2 = state_subset_phi[s2][sname2]
                diff = abs(v1 - v2)
                if max(v1, v2) > PHI_POS_TOL:
                    if diff > max_ub_sym_diff_pos:
                        max_ub_sym_diff_pos = diff
                    if diff > 1e-9:
                        ub_sym_breaks_pos += 1
                else:
                    if diff > max_ub_sym_diff_nonpos:
                        max_ub_sym_diff_nonpos = diff
                    if diff > 1e-9:
                        ub_sym_breaks_nonpos += 1


    return {
        "key": spec["key"],
        "u": u,
        "x": x,
        "e": e,
        "rule": rule,
        "eps": eps,
        "exit_mode": exit_mode,
        "elapsed_s": elapsed,
        "cm_edges": int(np.sum(cm_exact)),
        "cm_raw_spurious_edges": spurious_edges,
        "cm_raw_missing_edges": missing_edges,
        "n_sia_calls": n_sia_calls,
        "n_neg_phi": n_neg_phi,
        "worst_neg_phi": worst_neg_phi,
        "worst_neg_example": worst_neg_example,
        "n_unreachable": n_unreachable,
        "n_pos_states": n_pos_states,
        "n_tied_pos_states": n_tied_pos_states,
        "tied_examples": tied_examples,
        "mean_best_phi": float(np.mean(max_phi_per_state)),
        "modal_complex": modal_complex,
        "mean_phi_pos": mean_phi_pos,
        "max_phi_subset": max_phi_subset,
        "pos_state_count_subset": pos_state_count_subset,
        "win_unique_counts": win_unique_counts,
        "win_incl_ties_counts": win_incl_ties_counts,
        "win_unique_share": win_unique_share,
        "win_incl_ties_share": win_incl_ties_share,
        "node_inclusion_share": node_inclusion_share,
        "tpm_ub_sym_err": float(tpm_ub_err),
        "ub_sym_breaks_pos": ub_sym_breaks_pos,
        "ub_sym_breaks_nonpos": ub_sym_breaks_nonpos,
        "max_ub_sym_diff_pos": float(max_ub_sym_diff_pos),
        "max_ub_sym_diff_nonpos": float(max_ub_sym_diff_nonpos),
    }


def make_key(u: float, x: float, e: float, rule: str, eps: float, exit_mode: str) -> str:
    mode = "interop_only" if abs(e) < 1e-12 else exit_mode
    return f"u={u:.3f}|x={x:.3f}|e={e:.3f}|r={rule}|eps={eps:.3f}|m={mode}"


def build_experiment_specs(quick: bool) -> tuple[dict[str, dict[str, Any]], dict[str, list[dict[str, Any]]]]:
    """Build deduplicated unique system specs and grid index tables."""
    unique: dict[str, dict[str, Any]] = {}
    grids: dict[str, list[dict[str, Any]]] = {
        "grid1_phase_2d": [],
        "grid2_trajectory_1d": [],
        "grid3_exit_interop": [],
        "grid4_noise_sweep": [],
    }

    def register(u: float, x: float, e: float, rule: str, eps: float, exit_mode: str) -> str:
        mode = "interop_only" if abs(e) < 1e-12 else exit_mode
        k = make_key(u, x, e, rule, eps, mode)
        if k not in unique:
            unique[k] = {
                "key": k,
                "u": round(u, 6),
                "x": round(x, 6),
                "e": round(e, 6),
                "rule": rule,
                "eps": round(eps, 6),
                "exit_mode": mode,
            }
        return k

    if quick:
        # Compact deterministic subset (< 45s) verifying all 4 controls + key lifecycle & exit points
        for rule in RULES:
            for (u, x) in [(1.0, 0.0), (0.0, 0.2), (0.0, 0.4), (0.0, 1.0)]:
                k = register(u, x, 0.0, rule, 0.05, "interop_only")
                grids["grid1_phase_2d"].append({"u": u, "x": x, "rule": rule, "key": k})
            # Exit endpoints at Stage3_Extract (u=0.0, x=0.9)
            for mode in ("interop_only", "exit_disciplined"):
                for e_val in (0.0, 0.8, 1.0):
                    k = register(0.0, 0.9, e_val, rule, 0.05, mode)
                    grids["grid3_exit_interop"].append({
                        "anchor": "Stage3_Extract",
                        "u": 0.0,
                        "x": 0.9,
                        "e": e_val,
                        "exit_mode": mode,
                        "rule": rule,
                        "key": k,
                    })
            # Control C4: eps = 0.50
            k = register(1.0, 0.0, 0.0, rule, 0.50, "interop_only")
            grids["grid4_noise_sweep"].append({
                "anchor": "Stage1",
                "u": 1.0,
                "x": 0.0,
                "eps": 0.50,
                "rule": rule,
                "key": k,
            })
        return unique, grids

    # Grid 1: Full 2D Lifecycle Phase Diagram (6 x 6 x 3 = 108)
    u_vals = [0.0, 0.2, 0.4, 0.6, 0.8, 1.0]
    x_vals = [0.0, 0.2, 0.4, 0.6, 0.8, 1.0]
    for rule in RULES:
        for u in u_vals:
            for x in x_vals:
                k = register(u, x, 0.0, rule, 0.05, "interop_only")
                grids["grid1_phase_2d"].append({"u": u, "x": x, "rule": rule, "key": k})

    # Grid 2: 1D High-Resolution Lifecycle Trajectory (21 x 3 = 63)
    tau_vals = [round(i * 0.05, 2) for i in range(21)]
    for rule in RULES:
        for tau in tau_vals:
            if tau <= 0.5:
                u = round(1.0 - 2.0 * tau, 6)
                x = round(0.4 * (2.0 * tau), 6)
            else:
                u = 0.0
                x = round(0.4 + 0.6 * (2.0 * tau - 1.0), 6)
            k = register(u, x, 0.0, rule, 0.05, "interop_only")
            grids["grid2_trajectory_1d"].append({
                "tau": tau,
                "u": u,
                "x": x,
                "rule": rule,
                "key": k,
            })

    # Grid 3: Interoperability & Exit Elasticity Sweep (3 x 6 x 2 x 3 = 108)
    exit_anchors = [
        ("Stage2_Capture", 0.0, 0.4),
        ("Stage25_Late", 0.1, 0.6),
        ("Stage3_Extract", 0.0, 0.9),
    ]
    e_vals = [0.0, 0.2, 0.4, 0.6, 0.8, 1.0]
    for anchor, u, x in exit_anchors:
        for mode in ("interop_only", "exit_disciplined"):
            for rule in RULES:
                for e_val in e_vals:
                    k = register(u, x, e_val, rule, 0.05, mode)
                    grids["grid3_exit_interop"].append({
                        "anchor": anchor,
                        "u": u,
                        "x": x,
                        "e": e_val,
                        "exit_mode": mode,
                        "rule": rule,
                        "key": k,
                    })

    # Grid 4: Noise Robustness Sweep (3 x 5 x 3 = 45)
    noise_anchors = [
        ("Stage1", 1.0, 0.0),
        ("Stage2", 0.0, 0.4),
        ("Stage3", 0.0, 1.0),
    ]
    eps_vals = [0.01, 0.05, 0.15, 0.30, 0.50]
    for anchor, u, x in noise_anchors:
        for rule in RULES:
            for eps in eps_vals:
                k = register(u, x, 0.0, rule, eps, "interop_only")
                grids["grid4_noise_sweep"].append({
                    "anchor": anchor,
                    "u": u,
                    "x": x,
                    "eps": eps,
                    "rule": rule,
                    "key": k,
                })

    return unique, grids


def run_pyphi_upstream_audit(results_by_key: dict[str, dict[str, Any]]) -> dict[str, Any]:
    """Run targeted upstream PyPhi 4.0 diagnostics and aggregate audit stats."""
    total_sia_calls = sum(r["n_sia_calls"] for r in results_by_key.values())
    total_neg_phi = sum(r["n_neg_phi"] for r in results_by_key.values())
    total_unreachable = sum(r["n_unreachable"] for r in results_by_key.values())
    total_spurious_edges = sum(r["cm_raw_spurious_edges"] for r in results_by_key.values())
    systems_with_spurious = sum(1 for r in results_by_key.values() if r["cm_raw_spurious_edges"] > 0)
    total_tied_pos_states = sum(r["n_tied_pos_states"] for r in results_by_key.values())
    total_pos_states = sum(r["n_pos_states"] for r in results_by_key.values())

    worst_neg = min(results_by_key.values(), key=lambda r: r["worst_neg_phi"])
    sym_systems = [r for r in results_by_key.values() if r["tpm_ub_sym_err"] == 0.0]
    sym_breaks_pos = sum(r["ub_sym_breaks_pos"] for r in sym_systems)
    sym_breaks_nonpos = sum(r["ub_sym_breaks_nonpos"] for r in sym_systems)
    max_sym_diff_pos = max((r["max_ub_sym_diff_pos"] for r in sym_systems), default=0.0)
    max_sym_diff_nonpos = max((r["max_ub_sym_diff_nonpos"] for r in sym_systems), default=0.0)

    # 1. Benchmark default cm=None (all-ones CM) slowdown on decoupled Stage-1, Stage-3, Interop-exit
    cm_benchmarks = []
    for label, u, x, e, rule in [
        ("Stage1_XOR", 1.0, 0.0, 0.0, "XOR"),
        ("Stage3_XOR", 0.0, 1.0, 0.0, "XOR"),
        ("InteropExit_AND", 0.0, 0.9, 1.0, "AND"),
    ]:
        tpm = build_tpm(u, x, e, rule, 0.05, "interop_only")
        cm_sparse = infer_cm_atol(tpm, atol=1e-12)
        net_sparse = pyphi.Network(tpm, cm=cm_sparse, node_labels=NODE_LABELS)
        net_none = pyphi.Network(tpm, cm=None, node_labels=NODE_LABELS)
        test_states = [(0, 0, 0, 0), (1, 1, 1, 1), (1, 0, 1, 0), (0, 1, 0, 1)]
        t0 = time.perf_counter()
        for st in test_states:
            pyphi.new_big_phi.sia(pyphi.Subsystem(net_sparse, st, (0, 1, 2, 3)))
        t_sparse = (time.perf_counter() - t0) * 1000.0
        t0 = time.perf_counter()
        for st in test_states:
            pyphi.new_big_phi.sia(pyphi.Subsystem(net_none, st, (0, 1, 2, 3)))
        t_none = (time.perf_counter() - t0) * 1000.0
        cm_benchmarks.append({
            "case": label,
            "sparse_edges": int(np.sum(cm_sparse)),
            "sparse_ms": round(t_sparse, 3),
            "cm_none_ms": round(t_none, 3),
            "slowdown_x": round(t_none / max(t_sparse, 1e-9), 2),
        })

    # 2. Check silent maximal_complex() tie-drop & node-relabeling flip on disjoint {U,B} vs {P,A}
    tie_drop_cases = []
    for rule in RULES:
        tpm = build_tpm(0.0, 1.0, 1.0, rule, 0.05, "interop_only")
        cm_exact = infer_cm_atol(tpm, atol=1e-12)
        net_orig = pyphi.Network(tpm, cm=cm_exact, node_labels=NODE_LABELS)
        # Swap {U,B} <-> {P,A}: perm (2, 3, 0, 1)
        perm = (2, 3, 0, 1)
        tpm_perm = np.zeros_like(tpm)
        for idx, st in enumerate(ALL_STATES):
            st_p = tuple(st[p] for p in perm)
            idx_p = st_p[0] | (st_p[1] << 1) | (st_p[2] << 2) | (st_p[3] << 3)
            for j in range(N_NODES):
                tpm_perm[idx_p, j] = tpm[idx, perm[j]]
        cm_perm = infer_cm_atol(tpm_perm, atol=1e-12)
        net_perm = pyphi.Network(tpm_perm, cm=cm_perm, node_labels=("P", "A", "U", "B"))
        n_ties_checked = 0
        n_flips = 0
        sample_state = None
        for st in ALL_STATES:
            phi_ub = float(pyphi.new_big_phi.sia(pyphi.Subsystem(net_orig, st, (0, 1))).phi)
            phi_pa = float(pyphi.new_big_phi.sia(pyphi.Subsystem(net_orig, st, (2, 3))).phi)
            if phi_ub > PHI_POS_TOL and abs(phi_ub - phi_pa) <= TIE_TOL:
                n_ties_checked += 1
                mc_orig = pyphi.new_big_phi.maximal_complex(net_orig, st)
                st_p = tuple(st[p] for p in perm)
                mc_perm = pyphi.new_big_phi.maximal_complex(net_perm, st_p)
                orig_labels = tuple(sorted(NODE_LABELS[i] for i in mc_orig.node_indices))
                perm_labels = tuple(sorted(("P", "A", "U", "B")[i] for i in mc_perm.node_indices))
                if orig_labels != perm_labels:
                    n_flips += 1
                    if sample_state is None:
                        sample_state = {
                            "state": st,
                            "phi_UB": phi_ub,
                            "phi_PA": phi_pa,
                            "mc_orig_labels": orig_labels,
                            "mc_relabelled_labels": perm_labels,
                        }
        tie_drop_cases.append({
            "rule": rule,
            "exact_UB_PA_ties": n_ties_checked,
            "relabeling_winner_flips": n_flips,
            "sample": sample_state,
        })

    # 3. Check PRECISION sensitivity near phase boundary (x = 0.001 and x = 0.999)
    precision_checks = []
    orig_prec = pyphi.config.PRECISION
    try:
        for x_near in (0.001, 0.999):
            for rule in RULES:
                tpm = build_tpm(0.0, x_near, 0.0, rule, 0.05, "interop_only")
                cm_exact = infer_cm_atol(tpm, atol=1e-12)
                net = pyphi.Network(tpm, cm=cm_exact, node_labels=NODE_LABELS)
                vals_by_prec: dict[int, list[float]] = {}
                for prec in (6, 9, 13):
                    pyphi.config.PRECISION = prec
                    vals_by_prec[prec] = [
                        float(pyphi.new_big_phi.sia(pyphi.Subsystem(net, st, (0, 1, 2, 3))).phi)
                        for st in [(0, 0, 0, 0), (1, 1, 1, 1), (0, 1, 0, 1), (1, 0, 1, 0)]
                    ]
                max_diff_6_13 = max(abs(a - b) for a, b in zip(vals_by_prec[6], vals_by_prec[13]))
                false_pos_6 = sum(
                    1 for a, b in zip(vals_by_prec[6], vals_by_prec[13])
                    if a > 1e-9 and b <= 1e-9
                )
                precision_checks.append({
                    "x": x_near,
                    "rule": rule,
                    "max_abs_diff_prec6_vs_13": max_diff_6_13,
                    "false_positive_prec6": false_pos_6,
                })
    finally:
        pyphi.config.PRECISION = orig_prec

    # 4. Check pyphi.tpm.is_conditionally_independent on 2D SBN TPM
    ci_error = None
    try:
        tpm_sample = build_tpm(1.0, 0.0, 0.0, "XOR", 0.05, "interop_only")
        pyphi.tpm.ExplicitTPM(tpm_sample).conditionally_independent()
    except Exception as exc:
        ci_error = f"{type(exc).__name__}: {exc}"

    # 5. Check system_state ties and tie-induced sia.phi spread on representative lifecycle anchors
    sys_state_tie_checks = []
    for label, u_c, x_c, e_c, rule_c in [
        ("Stage1_AND", 1.0, 0.0, 0.0, "AND"),
        ("Stage1_MAJ", 1.0, 0.0, 0.0, "MAJ"),
        ("Stage1_XOR", 1.0, 0.0, 0.0, "XOR"),
        ("Stage2_AND", 0.0, 0.4, 0.0, "AND"),
        ("Stage2_XOR", 0.0, 0.4, 0.0, "XOR"),
        ("Stage3_AND", 0.0, 1.0, 0.0, "AND"),
        ("Stage3_XOR", 0.0, 1.0, 0.0, "XOR"),
    ]:
        tpm_c = build_tpm(u_c, x_c, e_c, rule_c, 0.05, "interop_only")
        cm_c = infer_cm_atol(tpm_c, atol=1e-12)
        net_c = pyphi.Network(tpm_c, cm=cm_c, node_labels=NODE_LABELS)
        n_tied_states = 0
        n_spread_gt_1e9 = 0
        max_spread = 0.0
        n_sign_flips = 0
        sample_spread = None
        for st in ALL_STATES:
            for sub_idx in ((0, 1, 2), (1, 2), (2, 3), (0, 1, 2, 3)):
                sub = pyphi.Subsystem(net_c, st, sub_idx)
                cause_ii = sub.intrinsic_information(pyphi.Direction.CAUSE, sub.node_indices, sub.node_indices)
                effect_ii = sub.intrinsic_information(pyphi.Direction.EFFECT, sub.node_indices, sub.node_indices)
                c_ties = list(getattr(cause_ii, "ties", (cause_ii,))) or [cause_ii]
                e_ties = list(getattr(effect_ii, "ties", (effect_ii,))) or [effect_ii]
                if len(c_ties) * len(e_ties) > 1:
                    n_tied_states += 1
                    phis = []
                    for ct in c_ties[:4]:
                        for et in e_ties[:4]:
                            ss = pyphi.new_big_phi.SystemStateSpecification(cause=ct, effect=et)
                            phis.append(float(pyphi.new_big_phi.sia(sub, system_state=ss).phi))
                    spread = max(phis) - min(phis)
                    if spread > 1e-9:
                        n_spread_gt_1e9 += 1
                        if spread > max_spread:
                            max_spread = spread
                            sample_spread = {
                                "state": st,
                                "subset": SUBSET_NAMES[sub_idx],
                                "n_cause_ties": len(c_ties),
                                "n_effect_ties": len(e_ties),
                                "min_phi": min(phis),
                                "max_phi": max(phis),
                                "spread": spread,
                            }
                    if max(phis) > PHI_POS_TOL and min(phis) <= PHI_POS_TOL:
                        n_sign_flips += 1
        sys_state_tie_checks.append({
            "case": label,
            "tied_sub_states": n_tied_states,
            "spread_gt_1e9": n_spread_gt_1e9,
            "max_spread": round(max_spread, 6),
            "irreducibility_sign_flips": n_sign_flips,
            "sample": sample_spread,
        })

    return {
        "pyphi_path": pyphi.__file__,
        "python_version": sys.version.split()[0],
        "graphillion_stub": True,
        "pyphi_config": {
            "PRECISION": int(pyphi.config.PRECISION),
            "SHORTCIRCUIT_SIA": bool(pyphi.config.SHORTCIRCUIT_SIA),
            "VALIDATE_SUBSYSTEM_STATES": bool(pyphi.config.VALIDATE_SUBSYSTEM_STATES),
            "PARALLEL": bool(pyphi.config.PARALLEL),
        },
        "aggregate_stats": {
            "n_unique_systems": len(results_by_key),
            "total_sia_calls": total_sia_calls,
            "total_neg_phi_calls": total_neg_phi,
            "neg_phi_rate": round(total_neg_phi / max(total_sia_calls, 1), 6),
            "worst_neg_phi": worst_neg["worst_neg_phi"],
            "worst_neg_system": worst_neg["key"],
            "worst_neg_example": worst_neg["worst_neg_example"],
            "total_unreachable_errors": total_unreachable,
            "total_raw_infer_cm_spurious_edges": total_spurious_edges,
            "systems_with_spurious_edges": systems_with_spurious,
            "total_pos_states": total_pos_states,
            "total_tied_pos_states": total_tied_pos_states,
            "ub_sym_systems_checked": len(sym_systems),
            "ub_sym_breaks_pos": sym_breaks_pos,
            "ub_sym_breaks_nonpos": sym_breaks_nonpos,
            "max_ub_sym_diff_pos": max_sym_diff_pos,
            "max_ub_sym_diff_nonpos": max_sym_diff_nonpos,
        },
        "issues": [
            {
                "id": "PYPHI-ENSH-01",
                "title": "maximal_complex() silently drops exact disjoint {U,B} vs {P,A} ties and flips winner under node relabeling",
                "file": "pyphi/new_big_phi/__init__.py",
                "lines": "578-582",
                "severity": "high",
                "evidence": tie_drop_cases,
                "total_tied_pos_states_across_study": total_tied_pos_states,
            },
            {
                "id": "PYPHI-ENSH-02",
                "title": "SHORTCIRCUIT_SIA emits negative sia.phi values and breaks exact U<->B permutation symmetry on Phi <= 0",
                "file": "pyphi/new_big_phi/__init__.py",
                "lines": "297-413",
                "severity": "medium",
                "evidence": {
                    "total_neg_phi_calls": total_neg_phi,
                    "neg_phi_rate": round(total_neg_phi / max(total_sia_calls, 1), 6),
                    "worst_neg_phi": worst_neg["worst_neg_phi"],
                    "worst_neg_system": worst_neg["key"],
                    "ub_sym_breaks_pos": sym_breaks_pos,
                    "ub_sym_breaks_nonpos": sym_breaks_nonpos,
                    "max_ub_sym_diff_pos": max_sym_diff_pos,
                    "max_ub_sym_diff_nonpos": max_sym_diff_nonpos,
                },
            },
            {
                "id": "PYPHI-ENSH-03",
                "title": "Default cm=None (all-ones CM) causes large wall-time slowdown on decoupled Stage-1/Stage-3/Interop-exit TPMs",
                "file": "pyphi/network.py",
                "lines": "93-105",
                "severity": "medium",
                "evidence": cm_benchmarks,
            },
            {
                "id": "PYPHI-ENSH-04",
                "title": "pyphi.tpm.infer_cm() exact-equality check emits spurious edges on floating-point convex-mixture TPMs",
                "file": "pyphi/tpm.py",
                "lines": "478-488",
                "severity": "medium",
                "evidence": {
                    "total_spurious_edges": total_spurious_edges,
                    "systems_with_spurious_edges": systems_with_spurious,
                    "n_unique_systems": len(results_by_key),
                },
            },
            {
                "id": "PYPHI-ENSH-05",
                "title": "ExplicitTPM.conditionally_independent() raises ValueError on valid 2D state-by-node TPMs",
                "file": "pyphi/tpm.py",
                "lines": "329-347",
                "severity": "low",
                "evidence": {"error": ci_error},
            },
            {
                "id": "PYPHI-ENSH-07",
                "title": "Arbitrary system_state tie-breaking causes sia.phi spread across tied (cause, effect) pairs",
                "file": "pyphi/new_big_phi/__init__.py",
                "lines": "35-65, 369-370",
                "severity": "high",
                "evidence": sys_state_tie_checks,
            },
            {
                "id": "PYPHI-ENSH-06",
                "title": "PRECISION=6 vs PRECISION=13 boundary sensitivity check near x=0.001 and x=0.999",
                "file": "pyphi/new_big_phi/__init__.py",
                "lines": "291-295, 345-395",
                "severity": "low",
                "evidence": precision_checks,
            },
        ],
    }


def evaluate_controls_and_hypotheses(
    results_by_key: dict[str, dict[str, Any]],
    grids: dict[str, list[dict[str, Any]]],
    quick: bool,
) -> tuple[dict[str, Any], dict[str, Any]]:
    """Evaluate C1-C4 and (in full mode) H1-H6."""
    # Control C1: Stage-1 A-decoupling at (u=1, x=0, e=0, eps=0.05)
    c1_max_a_pos = 0
    for rule in RULES:
        r = results_by_key[make_key(1.0, 0.0, 0.0, rule, 0.05, "interop_only")]
        for sname, cnt in r["pos_state_count_subset"].items():
            if sname == "WHOLE_4" or "A" in sname:
                c1_max_a_pos = max(c1_max_a_pos, cnt)
    c1_pass = c1_max_a_pos == 0

    # Control C2: Exact U<->B permutation symmetry on Phi > 0 at (1,0) and (0,1)
    c2_max_tpm_err = 0.0
    c2_pos_breaks = 0
    c2_max_pos_diff = 0.0
    for rule in RULES:
        for (u, x) in [(1.0, 0.0), (0.0, 1.0)]:
            r = results_by_key[make_key(u, x, 0.0, rule, 0.05, "interop_only")]
            c2_max_tpm_err = max(c2_max_tpm_err, r["tpm_ub_sym_err"])
            c2_pos_breaks += r["ub_sym_breaks_pos"]
            c2_max_pos_diff = max(c2_max_pos_diff, r["max_ub_sym_diff_pos"])
    c2_pass = (c2_max_tpm_err == 0.0) and (c2_pos_breaks == 0)

    # Control C3: Stage-3 Extractive Closure at (u=0, x=1, e=0, eps=0.05)
    c3_forbidden_pos = 0
    c3_min_pa_share = 1.0
    for rule in RULES:
        r = results_by_key[make_key(0.0, 1.0, 0.0, rule, 0.05, "interop_only")]
        for sname in ("WHOLE_4", "UBP", "UPA", "BPA"):
            c3_forbidden_pos += r["pos_state_count_subset"][sname]
        c3_min_pa_share = min(c3_min_pa_share, r["win_incl_ties_share"]["PA"])
    c3_pass = (c3_forbidden_pos == 0) and (c3_min_pa_share >= 1.0 - 1e-9)

    # Control C4: High-noise collapse at eps=0.50
    c4_pos_states = 0
    for row in grids["grid4_noise_sweep"]:
        if abs(row["eps"] - 0.50) < 1e-9:
            c4_pos_states += results_by_key[row["key"]]["n_pos_states"]
    c4_pass = c4_pos_states == 0

    controls = {
        "C1_stage1_A_decoupling": {"pass": c1_pass, "max_A_subset_pos_states": c1_max_a_pos},
        "C2_exact_UB_symmetry_pos": {
            "pass": c2_pass,
            "max_tpm_err": c2_max_tpm_err,
            "pos_breaks": c2_pos_breaks,
            "max_pos_diff": c2_max_pos_diff,
        },
        "C3_stage3_extractive_closure": {
            "pass": c3_pass,
            "forbidden_subset_pos_states": c3_forbidden_pos,
            "min_PA_win_share": c3_min_pa_share,
        },
        "C4_high_noise_collapse": {"pass": c4_pass, "total_pos_states_at_eps_0_50": c4_pos_states},
    }

    if quick:
        return controls, {}

    # H1: Sharp Stage-1 -> Stage-3 Core Flip
    h1_tau0_ubp = {}
    h1_tau1_pa = {}
    h1_tau_pa_star: dict[str, float | None] = {}
    for rule in RULES:
        rows = [r for r in grids["grid2_trajectory_1d"] if r["rule"] == rule]
        rows.sort(key=lambda r: r["tau"])
        r0 = results_by_key[rows[0]["key"]]
        r1 = results_by_key[rows[-1]["key"]]
        h1_tau0_ubp[rule] = r0["win_incl_ties_share"]["UBP"]
        h1_tau1_pa[rule] = r1["win_incl_ties_share"]["PA"]
        tau_star = None
        for row in rows:
            res = results_by_key[row["key"]]
            if res["win_incl_ties_share"]["PA"] > 0.50:
                tau_star = row["tau"]
                break
        h1_tau_pa_star[rule] = tau_star
    h1_supported = (
        all(v >= 0.75 for v in h1_tau0_ubp.values())
        and all(v >= 1.0 - 1e-9 for v in h1_tau1_pa.values())
        and all(t is not None and 0.50 <= t <= 0.85 for t in h1_tau_pa_star.values())
    )

    # H2: Stage-2 Business-Capture Regime {B, P}
    h2_bp_share_x02 = {}
    h2_u_incl_x02 = {}
    for rule in RULES:
        res = results_by_key[make_key(0.0, 0.2, 0.0, rule, 0.05, "interop_only")]
        h2_bp_share_x02[rule] = res["win_incl_ties_share"]["BP"]
        h2_u_incl_x02[rule] = res["node_inclusion_share"]["U"]
    h2_rules_bp_gt50 = sum(1 for v in h2_bp_share_x02.values() if v > 0.50)
    h2_rules_u_lt25 = sum(1 for v in h2_u_incl_x02.values() if v < 0.25)
    h2_supported = (h2_rules_bp_gt50 >= 2) and (h2_rules_u_lt25 >= 2)

    # H3: Rule-Family Extraction Resistance (XOR > AND, MAJ on tau in [0, 0.4])
    h3_mean_ubp_early = {}
    for rule in RULES:
        rows = [r for r in grids["grid2_trajectory_1d"] if r["rule"] == rule and r["tau"] <= 0.40 + 1e-9]
        h3_mean_ubp_early[rule] = float(np.mean([
            results_by_key[row["key"]]["mean_phi_pos"]["UBP"] for row in rows
        ]))
    h3_margin_and = h3_mean_ubp_early["XOR"] - h3_mean_ubp_early["AND"]
    h3_margin_maj = h3_mean_ubp_early["XOR"] - h3_mean_ubp_early["MAJ"]
    t_xor = h1_tau_pa_star["XOR"]
    t_and = h1_tau_pa_star["AND"]
    t_maj = h1_tau_pa_star["MAJ"]
    h3_later_ok = (
        t_xor is not None and t_and is not None and t_maj is not None
        and t_xor >= t_and and t_xor >= t_maj
    )
    h3_supported = (h3_margin_and >= 0.10) and (h3_margin_maj >= 0.10) and h3_later_ok

    # H4: Structural Interoperability Escapes Rather Than Re-Integrates (interop_only at Stage3_Extract)
    h4_ub_at_e0 = {}
    h4_ub_at_e1 = {}
    h4_max_whole_or_ubp = 0.0
    for rule in RULES:
        r0 = results_by_key[make_key(0.0, 0.9, 0.0, rule, 0.05, "interop_only")]
        r1 = results_by_key[make_key(0.0, 0.9, 1.0, rule, 0.05, "interop_only")]
        h4_ub_at_e0[rule] = r0["win_incl_ties_share"]["UB"]
        h4_ub_at_e1[rule] = r1["win_incl_ties_share"]["UB"]
        for e_val in [0.0, 0.2, 0.4, 0.6, 0.8, 1.0]:
            re = results_by_key[make_key(0.0, 0.9, e_val, rule, 0.05, "interop_only")]
            h4_max_whole_or_ubp = max(
                h4_max_whole_or_ubp,
                re["win_incl_ties_share"]["WHOLE_4"],
                re["win_incl_ties_share"]["UBP"],
            )
    h4_supported = (
        all(v == 0.0 for v in h4_ub_at_e0.values())
        and all(v >= 0.50 for v in h4_ub_at_e1.values())
        and (h4_max_whole_or_ubp < 0.10)
    )

    # H5: Competitive Exit Discipline Restores Multi-Sided Integration (exit_disciplined at Stage3_Extract)
    h5_pa_at_e0 = {}
    h5_pa_at_e1 = {}
    h5_multi_at_e06_08 = {}
    for rule in RULES:
        r0 = results_by_key[make_key(0.0, 0.9, 0.0, rule, 0.05, "exit_disciplined")]
        r1 = results_by_key[make_key(0.0, 0.9, 1.0, rule, 0.05, "exit_disciplined")]
        r06 = results_by_key[make_key(0.0, 0.9, 0.6, rule, 0.05, "exit_disciplined")]
        r08 = results_by_key[make_key(0.0, 0.9, 0.8, rule, 0.05, "exit_disciplined")]
        h5_pa_at_e0[rule] = r0["win_incl_ties_share"]["PA"]
        h5_pa_at_e1[rule] = r1["win_incl_ties_share"]["PA"]
        m06 = r06["win_incl_ties_share"]["UBP"] + r06["win_incl_ties_share"]["WHOLE_4"]
        m08 = r08["win_incl_ties_share"]["UBP"] + r08["win_incl_ties_share"]["WHOLE_4"]
        h5_multi_at_e06_08[rule] = {"e0.6": m06, "e0.8": m08, "max": max(m06, m08)}
    h5_rules_restored = sum(1 for v in h5_multi_at_e06_08.values() if v["max"] >= 0.50)
    h5_supported = (
        all(v > 0.80 for v in h5_pa_at_e0.values())
        and all(v < 0.10 for v in h5_pa_at_e1.values())
        and (h5_rules_restored >= 2)
    )

    # H6: Monotonic Noise Decay Without Phase-Order Reversal
    h6_mono_pass = 0
    h6_series = {}
    h6_modal_invariant = True
    for anchor, u, x in [("Stage1", 1.0, 0.0), ("Stage2", 0.0, 0.4), ("Stage3", 0.0, 1.0)]:
        for rule in RULES:
            vals = [
                results_by_key[make_key(u, x, 0.0, rule, eps, "interop_only")]["mean_best_phi"]
                for eps in (0.01, 0.05, 0.15, 0.30)
            ]
            is_strictly_dec = all(vals[i] > vals[i + 1] for i in range(len(vals) - 1))
            if is_strictly_dec:
                h6_mono_pass += 1
            modals = [
                results_by_key[make_key(u, x, 0.0, rule, eps, "interop_only")]["modal_complex"]
                for eps in (0.01, 0.05, 0.15)
            ]
            if anchor == "Stage1" and not all(m == "UBP" for m in modals):
                h6_modal_invariant = False
            if anchor == "Stage3" and not all(m == "PA" for m in modals):
                h6_modal_invariant = False
            h6_series[f"{anchor}_{rule}"] = {
                "mean_best_phi": vals,
                "strictly_decreasing": is_strictly_dec,
                "modals_001_005_015": modals,
            }
    h6_supported = (h6_mono_pass == 9) and h6_modal_invariant

    hypotheses = {
        "H1_sharp_stage1_to_stage3_flip": {
            "verdict": "SUPPORTED" if h1_supported else "REFUTED",
            "tau0_UBP_share": h1_tau0_ubp,
            "tau1_PA_share": h1_tau1_pa,
            "tau_PA_star": h1_tau_pa_star,
        },
        "H2_stage2_BP_business_capture": {
            "verdict": "SUPPORTED" if h2_supported else "REFUTED",
            "BP_share_at_u0_x02": h2_bp_share_x02,
            "U_inclusion_at_u0_x02": h2_u_incl_x02,
            "rules_BP_gt_50pct": h2_rules_bp_gt50,
            "rules_U_lt_25pct": h2_rules_u_lt25,
        },
        "H3_XOR_extraction_resistance": {
            "verdict": "SUPPORTED" if h3_supported else "REFUTED",
            "mean_UBP_phi_tau_0_to_04": h3_mean_ubp_early,
            "margin_XOR_minus_AND": h3_margin_and,
            "margin_XOR_minus_MAJ": h3_margin_maj,
            "tau_PA_star": h1_tau_pa_star,
            "later_or_equal_ok": h3_later_ok,
        },
        "H4_interop_only_escapes_not_reintegrates": {
            "verdict": "SUPPORTED" if h4_supported else "REFUTED",
            "UB_share_e0": h4_ub_at_e0,
            "UB_share_e1": h4_ub_at_e1,
            "max_WHOLE4_or_UBP_share": h4_max_whole_or_ubp,
        },
        "H5_exit_discipline_restores_multisided": {
            "verdict": "SUPPORTED" if h5_supported else "REFUTED",
            "PA_share_e0": h5_pa_at_e0,
            "PA_share_e1": h5_pa_at_e1,
            "multisided_share_e06_e08": h5_multi_at_e06_08,
            "rules_restored_ge_50pct": h5_rules_restored,
        },
        "H6_monotonic_noise_decay_invariant_phase": {
            "verdict": "SUPPORTED" if h6_supported else "REFUTED",
            "strictly_decreasing_series": f"{h6_mono_pass}/9",
            "modal_invariant_stage1_stage3": h6_modal_invariant,
            "series": h6_series,
        },
    }
    return controls, hypotheses


def write_csvs(out_dir: Path, grids: dict[str, list[dict[str, Any]]], results_by_key: dict[str, dict[str, Any]]) -> None:
    key_subsets = ("UBP", "BP", "PA", "UB", "WHOLE_4")

    def row_metrics(res: dict[str, Any]) -> dict[str, Any]:
        d: dict[str, Any] = {
            "n_pos_states": res["n_pos_states"],
            "n_tied_pos_states": res["n_tied_pos_states"],
            "modal_complex": res["modal_complex"],
            "mean_best_phi": f"{res['mean_best_phi']:.6f}",
            "U_incl": f"{res['node_inclusion_share']['U']:.4f}",
            "B_incl": f"{res['node_inclusion_share']['B']:.4f}",
            "P_incl": f"{res['node_inclusion_share']['P']:.4f}",
            "A_incl": f"{res['node_inclusion_share']['A']:.4f}",
        }
        for s in key_subsets:
            d[f"phi_{s}"] = f"{res['mean_phi_pos'][s]:.6f}"
            d[f"win_{s}"] = f"{res['win_incl_ties_share'][s]:.4f}"
        return d

    for gname, rows in grids.items():
        if not rows:
            continue
        csv_path = out_dir / f"{gname}.csv"
        merged_rows = []
        for row in rows:
            base = {k: v for k, v in row.items() if k != "key"}
            base.update(row_metrics(results_by_key[row["key"]]))
            merged_rows.append(base)
        with csv_path.open("w", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=list(merged_rows[0].keys()))
            writer.writeheader()
            writer.writerows(merged_rows)


def main() -> None:
    parser = argparse.ArgumentParser(description="Platform Enshittification Lifecycle (n=4) IIT-4.0 Study")
    parser.add_argument("--jobs", type=int, default=2, help="Parallel workers (capped at 2)")
    parser.add_argument("--quick", action="store_true", help="Run fast deterministic verification subset (<60s)")
    args = parser.parse_args()
    jobs = max(1, min(args.jobs, 2))

    study_dir = Path(__file__).resolve().parent
    out_dir = study_dir / "results"
    out_dir.mkdir(parents=True, exist_ok=True)

    t_start = time.perf_counter()
    unique_specs, grids = build_experiment_specs(quick=args.quick)
    spec_list = list(unique_specs.values())

    results_by_key: dict[str, dict[str, Any]] = {}
    if jobs == 1:
        for sp in spec_list:
            res = eval_single_system(sp)
            results_by_key[res["key"]] = res
    else:
        with ProcessPoolExecutor(max_workers=jobs) as pool:
            for res in pool.map(eval_single_system, spec_list):
                results_by_key[res["key"]] = res

    controls, hypotheses = evaluate_controls_and_hypotheses(results_by_key, grids, quick=args.quick)
    elapsed_total = time.perf_counter() - t_start

    if args.quick:
        summary = {
            "mode": "quick",
            "n_unique_systems": len(spec_list),
            "elapsed_s": round(elapsed_total, 2),
            "controls": controls,
        }
        (out_dir / "quick_summary.json").write_text(json.dumps(summary, indent=2) + "\n")
        print(f"QUICK_SYSTEMS={len(spec_list)}")
        print(f"C1_PASS={controls['C1_stage1_A_decoupling']['pass']}")
        print(f"C2_PASS={controls['C2_exact_UB_symmetry_pos']['pass']}")
        print(f"C3_PASS={controls['C3_stage3_extractive_closure']['pass']}")
        print(f"C4_PASS={controls['C4_high_noise_collapse']['pass']}")
        for rule in RULES:
            r1 = results_by_key[make_key(1.0, 0.0, 0.0, rule, 0.05, "interop_only")]
            r2 = results_by_key[make_key(0.0, 0.2, 0.0, rule, 0.05, "interop_only")]
            r3 = results_by_key[make_key(0.0, 1.0, 0.0, rule, 0.05, "interop_only")]
            print(
                f"ANCHOR_{rule}: Stage1_UBP_phi={r1['mean_phi_pos']['UBP']:.6f} "
                f"Stage2_BP_win={r2['win_incl_ties_share']['BP']:.4f} "
                f"Stage3_PA_phi={r3['mean_phi_pos']['PA']:.6f}"
            )
        print(f"ELAPSED_S={elapsed_total:.2f}")
        return

    audit = run_pyphi_upstream_audit(results_by_key)
    write_csvs(out_dir, grids, results_by_key)

    summary = {
        "mode": "full",
        "study": "platform_enshittification_phase_transition_n4",
        "date": "2026-12-18",
        "n_unique_systems": len(spec_list),
        "total_sia_calls": audit["aggregate_stats"]["total_sia_calls"],
        "elapsed_s": round(elapsed_total, 2),
        "controls": controls,
        "hypotheses": hypotheses,
    }
    (out_dir / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")
    (out_dir / "pyphi_audit.json").write_text(json.dumps(audit, indent=2) + "\n")

    print(f"FULL_SYSTEMS={len(spec_list)} SIA_CALLS={summary['total_sia_calls']} ELAPSED_S={elapsed_total:.2f}")
    for ck, cv in controls.items():
        print(f"CONTROL {ck}: pass={cv['pass']}")
    for hk, hv in hypotheses.items():
        print(f"HYPOTHESIS {hk}: {hv['verdict']}")


if __name__ == "__main__":
    main()
