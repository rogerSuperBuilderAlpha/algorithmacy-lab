"""Complete 4-Node Logic-Gate Synergy vs. Redundancy Atlas (n = 4).

Systematic exact IIT-4.0 census across:
- 4 canonical 4-node topologies (no self-loops):
    Star_Hub, Directed_Ring, Bidirectional_Ring, Dense_Clique
- 10 Boolean gate configurations (7 pure + 3 mixed hub-vs-leaf):
    Monotone: AND, OR, MAJ
    Affine: XOR, XNOR
    Non-monotone non-affine: NAND, NOR
    Mixed (node 0 vs nodes 1,2,3): MIX_H_AND_L_XOR, MIX_H_XOR_L_AND, MIX_H_MAJ_L_XOR
- 3 symmetric channel noise levels: eps in {0.0, 0.05, 0.15}

Evaluates exact PyPhi 4.0 sia() on all 11 non-trivial subsets (|S| >= 2)
across all 16 states for all 120 atlas networks + explicit controls (C1-C3),
computes local Boolean gate metrics (monotonicity, average sensitivity,
Walsh-Hadamard degree and Fourier weights), tests pre-registered hypotheses
H1-H6, and runs a structured PyPhi upstream pathology audit.
"""

from __future__ import annotations

import argparse
import csv
import itertools
import json
import math
import os
import time
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
from typing import Any

os.environ.setdefault("PYPHI_WELCOME_OFF", "yes")

import numpy as np
import pyphi
from pyphi import Direction
from pyphi.exceptions import StateUnreachableError

pyphi.config.PARALLEL = False
pyphi.config.PROGRESS_BARS = False

NODE_LABELS = ("A", "B", "C", "D")
N_NODES = 4
ALL_STATES = tuple(pyphi.utils.all_states(N_NODES))
SUBSETS_GE2 = tuple(
    comb for k in (2, 3, 4) for comb in itertools.combinations(range(N_NODES), k)
)
FULL_SUBSET = (0, 1, 2, 3)

TOPOLOGIES = (
    "Star_Hub",
    "Directed_Ring",
    "Bidirectional_Ring",
    "Dense_Clique",
)
MULTI_INPUT_TOPOLOGIES = (
    "Star_Hub",
    "Bidirectional_Ring",
    "Dense_Clique",
)

GATE_CONFIGS = (
    "AND",
    "OR",
    "MAJ",
    "XOR",
    "XNOR",
    "NAND",
    "NOR",
    "MIX_H_AND_L_XOR",
    "MIX_H_XOR_L_AND",
    "MIX_H_MAJ_L_XOR",
)

GATE_CLASS_MAP = {
    "AND": "monotone",
    "OR": "monotone",
    "MAJ": "monotone",
    "XOR": "affine",
    "XNOR": "affine",
    "NAND": "nonmon_nonaffine",
    "NOR": "nonmon_nonaffine",
    "MIX_H_AND_L_XOR": "mixed",
    "MIX_H_XOR_L_AND": "mixed",
    "MIX_H_MAJ_L_XOR": "mixed",
}

NOISE_LEVELS = (0.0, 0.05, 0.15)
TOL_PHI = 1e-9
TOL_DUAL = 1e-6


def build_cm(topology: str) -> np.ndarray:
    """Return 4x4 directed connectivity matrix cm[u, v] = 1 iff u -> v (no self-loops)."""
    cm = np.zeros((4, 4), dtype=int)
    if topology == "Star_Hub":
        # Node 0 is hub: leaves {1,2,3} -> 0, and 0 -> {1,2,3}
        for leaf in (1, 2, 3):
            cm[leaf, 0] = 1
            cm[0, leaf] = 1
    elif topology == "Directed_Ring":
        # 0 -> 1 -> 2 -> 3 -> 0
        for i in range(4):
            cm[i, (i + 1) % 4] = 1
    elif topology == "Bidirectional_Ring":
        # 0 <-> 1 <-> 2 <-> 3 <-> 0
        for i in range(4):
            cm[i, (i + 1) % 4] = 1
            cm[(i + 1) % 4, i] = 1
    elif topology == "Dense_Clique":
        for i in range(4):
            for j in range(4):
                if i != j:
                    cm[i, j] = 1
    else:
        raise ValueError(f"Unknown topology: {topology}")
    return cm


def eval_gate(gate: str, inputs: tuple[int, ...]) -> int:
    """Evaluate a pure Boolean gate on k >= 1 binary inputs."""
    k = len(inputs)
    if k == 0:
        return 0
    s = sum(inputs)
    if gate == "AND":
        return 1 if s == k else 0
    if gate == "OR":
        return 1 if s >= 1 else 0
    if gate == "MAJ":
        return 1 if s > (k / 2.0) else 0
    if gate == "XOR":
        return s % 2
    if gate == "XNOR":
        return 1 - (s % 2)
    if gate == "NAND":
        return 0 if s == k else 1
    if gate == "NOR":
        return 0 if s >= 1 else 1
    if gate == "CONST_0":
        return 0
    raise ValueError(f"Unknown gate: {gate}")


def node_gates_for_config(gate_config: str) -> tuple[str, str, str, str]:
    """Return the 4-tuple of per-node gates (node 0 = hub/coordinator, 1..3 = leaves/peers)."""
    if gate_config == "MIX_H_AND_L_XOR":
        return ("AND", "XOR", "XOR", "XOR")
    if gate_config == "MIX_H_XOR_L_AND":
        return ("XOR", "AND", "AND", "AND")
    if gate_config == "MIX_H_MAJ_L_XOR":
        return ("MAJ", "XOR", "XOR", "XOR")
    return (gate_config, gate_config, gate_config, gate_config)


def boolean_gate_metrics(gate: str, k: int) -> dict[str, Any]:
    """Compute exact Boolean function metrics on {0,1}^k."""
    if k == 0:
        return {
            "k": 0,
            "is_monotone": True,
            "is_anti_monotone": True,
            "is_affine": True,
            "avg_sensitivity": 0.0,
            "fourier_deg": 0,
            "w_deg0": 1.0,
            "w_deg1": 0.0,
            "w_high": 0.0,
            "parseval_sum": 1.0,
        }
    xs = list(itertools.product((0, 1), repeat=k))
    vals = {x: eval_gate(gate, x) for x in xs}

    # Monotonicity & anti-monotonicity
    is_mono = True
    is_anti = True
    for x in xs:
        fx = vals[x]
        for j in range(k):
            if x[j] == 0:
                y = x[:j] + (1,) + x[j + 1 :]
                fy = vals[y]
                if fx > fy:
                    is_mono = False
                if fx < fy:
                    is_anti = False

    # Average sensitivity (total influence)
    sens_sum = 0
    for x in xs:
        fx = vals[x]
        for j in range(k):
            y = x[:j] + (1 - x[j],) + x[j + 1 :]
            if vals[y] != fx:
                sens_sum += 1
    avg_sens = sens_sum / float(1 << k)

    # Walsh-Hadamard transform of f_pm(x) = (-1)^{f(x)} in {+1, -1}
    # hat{f}(S) = 2^{-k} sum_x (-1)^{f(x) + <S, x>}
    n_pts = 1 << k
    fourier_deg = 0
    w_deg0 = 0.0
    w_deg1 = 0.0
    w_high = 0.0
    parseval_sum = 0.0
    nz_coeffs = 0
    for mask in range(n_pts):
        total = 0.0
        for x in xs:
            dot = 0
            for j in range(k):
                if (mask >> j) & 1:
                    dot ^= x[j]
            sign = -1.0 if ((vals[x] ^ dot) == 1) else 1.0
            total += sign
        coeff = total / float(n_pts)
        sq = coeff * coeff
        parseval_sum += sq
        if abs(coeff) > 1e-12:
            nz_coeffs += 1
            deg = mask.bit_count()
            if deg > fourier_deg:
                fourier_deg = deg
            if deg == 0:
                w_deg0 += sq
            elif deg == 1:
                w_deg1 += sq
            else:
                w_high += sq

    # Affine over GF(2) iff f_pm is a single Walsh character (one nonzero coeff of |coeff| == 1)
    is_affine = nz_coeffs == 1

    return {
        "k": k,
        "is_monotone": is_mono,
        "is_anti_monotone": is_anti,
        "is_affine": is_affine,
        "avg_sensitivity": float(avg_sens),
        "fourier_deg": int(fourier_deg),
        "w_deg0": float(w_deg0),
        "w_deg1": float(w_deg1),
        "w_high": float(w_high),
        "parseval_sum": float(parseval_sum),
    }


def network_boolean_summary(topology: str, gate_config: str) -> dict[str, Any]:
    """Aggregate local Boolean gate metrics across the 4 nodes of (topology, gate_config)."""
    cm = build_cm(topology)
    gates = node_gates_for_config(gate_config)
    per_node = []
    for i in range(N_NODES):
        k_i = int(cm[:, i].sum())
        m = boolean_gate_metrics(gates[i], k_i)
        m["node"] = NODE_LABELS[i]
        m["gate"] = gates[i]
        per_node.append(m)
    return {
        "all_monotone": all(m["is_monotone"] for m in per_node),
        "any_nonmonotone": any(not m["is_monotone"] for m in per_node),
        "all_affine": all(m["is_affine"] for m in per_node),
        "mean_in_degree": float(np.mean([m["k"] for m in per_node])),
        "mean_avg_sensitivity": float(np.mean([m["avg_sensitivity"] for m in per_node])),
        "max_fourier_deg": int(max(m["fourier_deg"] for m in per_node)),
        "mean_fourier_deg": float(np.mean([m["fourier_deg"] for m in per_node])),
        "mean_w_deg1": float(np.mean([m["w_deg1"] for m in per_node])),
        "mean_w_high": float(np.mean([m["w_high"] for m in per_node])),
        "per_node": per_node,
    }


def build_tpm(cm: np.ndarray, gates: tuple[str, ...], eps: float) -> np.ndarray:
    """Build 16x4 state-by-node TPM in PyPhi little-endian state order."""
    tpm = np.zeros((1 << N_NODES, N_NODES), dtype=float)
    parents = [tuple(int(u) for u in range(N_NODES) if cm[u, v] == 1) for v in range(N_NODES)]
    for s_idx, state in enumerate(ALL_STATES):
        for v in range(N_NODES):
            inp = tuple(int(state[u]) for u in parents[v])
            bit = eval_gate(gates[v], inp)
            tpm[s_idx, v] = (1.0 - eps) if bit == 1 else eps
    return tpm


def spearman_rho(xs: list[float], ys: list[float]) -> float:
    """Exact average-tie-rank Spearman correlation without external scipy dependency."""
    n = len(xs)
    if n < 2:
        return 0.0

    def rank_array(vals: list[float]) -> np.ndarray:
        order = sorted(range(n), key=lambda i: vals[i])
        ranks = np.zeros(n, dtype=float)
        i = 0
        while i < n:
            j = i
            while j + 1 < n and vals[order[j + 1]] == vals[order[i]]:
                j += 1
            avg_r = 0.5 * (i + j) + 1.0
            for k in range(i, j + 1):
                ranks[order[k]] = avg_r
            i = j + 1
        return ranks

    rx = rank_array(xs)
    ry = rank_array(ys)
    rx -= rx.mean()
    ry -= ry.mean()
    denom = float(np.sqrt(np.sum(rx * rx) * np.sum(ry * ry)))
    if denom == 0.0:
        return 0.0
    return float(np.sum(rx * ry) / denom)


def _evaluate_one_network(task: tuple[str, str, float, bool]) -> dict[str, Any]:
    """Worker: evaluate all 16 states x 11 subsets for one (topology, gate_config, eps)."""
    topology, gate_config, eps, run_mc_api = task
    t0 = time.perf_counter()
    cm = build_cm(topology)
    gates = node_gates_for_config(gate_config)
    tpm = build_tpm(cm, gates, eps)
    net = pyphi.Network(tpm, cm=cm, node_labels=NODE_LABELS)

    # Store full 16 x 11 subset phi matrix for exact duality & audit checks
    # Keyed by (state_idx, subset_idx)
    subset_phis: list[list[float | None]] = []
    subset_ss_ties: list[list[bool]] = []
    subset_part_ties: list[list[int]] = []

    reachable_full_states = 0
    unreachable_full_states = 0
    total_sub_evals = 0
    reachable_sub_evals = 0
    unreachable_sub_evals = 0
    neg_sub_evals = 0
    pos_sub_evals = 0
    zero_sub_evals = 0
    ss_tie_evals_all = 0
    ss_tie_evals_nonzero_ii = 0
    part_tie_evals_pos = 0
    worst_neg_phi = 0.0
    worst_neg_example: dict[str, Any] | None = None

    whole_phis_raw: list[float] = []
    whole_phis_pos: list[float] = []
    whole_neg_states = 0
    whole_pos_states = 0

    pos_mc_states = 0
    unique_full_core_states = 0
    full_core_in_top_states = 0
    mc_tie_states = 0
    mc_max_sizes: list[int] = []
    mc_min_sizes: list[int] = []
    top_phis_pos: list[float] = []

    # Direct maximal_complex() API audit stats
    mc_api_checked = 0
    mc_api_null_phi_structure = 0
    mc_api_silent_tie_drops = 0
    mc_api_phi_mismatches = 0
    mc_api_examples: list[dict[str, Any]] = []

    for s_idx, state in enumerate(ALL_STATES):
        row_phis: list[float | None] = []
        row_ss_ties: list[bool] = []
        row_part_ties: list[int] = []

        pos_candidates: list[tuple[tuple[int, ...], float]] = []
        full_reachable = False
        full_phi_val: float | None = None

        for sub_idx, subset in enumerate(SUBSETS_GE2):
            total_sub_evals += 1
            try:
                sub = pyphi.Subsystem(net, state, subset)
            except StateUnreachableError:
                unreachable_sub_evals += 1
                row_phis.append(None)
                row_ss_ties.append(False)
                row_part_ties.append(0)
                continue

            reachable_sub_evals += 1
            s_res = pyphi.new_big_phi.sia(sub)
            phi_val = float(s_res.phi)
            row_phis.append(phi_val)

            # Inspect system_state ties
            ss = s_res.system_state
            has_ss_tie = False
            has_nontrivial_ss_tie = False
            if ss is not None:
                c_spec = ss[Direction.CAUSE]
                e_spec = ss[Direction.EFFECT]
                c_ties = len(getattr(c_spec, "ties", ()) or ())
                e_ties = len(getattr(e_spec, "ties", ()) or ())
                if c_ties > 1 or e_ties > 1:
                    has_ss_tie = True
                    ss_tie_evals_all += 1
                    c_ii = float(getattr(c_spec, "intrinsic_information", 0.0))
                    e_ii = float(getattr(e_spec, "intrinsic_information", 0.0))
                    if (c_ties > 1 and c_ii > TOL_PHI) or (e_ties > 1 and e_ii > TOL_PHI):
                        has_nontrivial_ss_tie = True
                        ss_tie_evals_nonzero_ii += 1
            row_ss_ties.append(has_nontrivial_ss_tie)

            n_part_ties = len(getattr(s_res, "ties", ()) or ())
            row_part_ties.append(n_part_ties)

            if phi_val < -TOL_PHI:
                neg_sub_evals += 1
                if phi_val < worst_neg_phi:
                    worst_neg_phi = phi_val
                    worst_neg_example = {
                        "topology": topology,
                        "gate_config": gate_config,
                        "eps": eps,
                        "state": list(state),
                        "subset": list(subset),
                        "phi": phi_val,
                    }
            elif phi_val > TOL_PHI:
                pos_sub_evals += 1
                pos_candidates.append((subset, phi_val))
                if n_part_ties > 1:
                    part_tie_evals_pos += 1
            else:
                zero_sub_evals += 1

            if subset == FULL_SUBSET:
                full_reachable = True
                full_phi_val = phi_val

        subset_phis.append(row_phis)
        subset_ss_ties.append(row_ss_ties)
        subset_part_ties.append(row_part_ties)

        if full_reachable:
            reachable_full_states += 1
            assert full_phi_val is not None
            whole_phis_raw.append(full_phi_val)
            whole_phis_pos.append(max(0.0, full_phi_val))
            if full_phi_val < -TOL_PHI:
                whole_neg_states += 1
            elif full_phi_val > TOL_PHI:
                whole_pos_states += 1

            if pos_candidates:
                pos_mc_states += 1
                top_phi = max(p for _, p in pos_candidates)
                top_phis_pos.append(top_phi)
                top_subs = [sub for sub, p in pos_candidates if abs(p - top_phi) <= TOL_PHI]
                if len(top_subs) > 1:
                    mc_tie_states += 1
                if FULL_SUBSET in top_subs:
                    full_core_in_top_states += 1
                if len(top_subs) == 1 and top_subs[0] == FULL_SUBSET:
                    unique_full_core_states += 1
                mc_max_sizes.append(max(len(sub) for sub in top_subs))
                mc_min_sizes.append(min(len(sub) for sub in top_subs))
            else:
                top_phis_pos.append(0.0)
                mc_max_sizes.append(0)
                mc_min_sizes.append(0)
                top_subs = []
                top_phi = 0.0

            if run_mc_api:
                mc_api_checked += 1
                mc = pyphi.new_big_phi.maximal_complex(net, state)
                if isinstance(mc, pyphi.new_big_phi.NullPhiStructure):
                    mc_api_null_phi_structure += 1
                    if pos_candidates:
                        mc_api_phi_mismatches += 1
                else:
                    mc_phi = float(mc.phi)
                    if abs(mc_phi - top_phi) > 1e-7:
                        mc_api_phi_mismatches += 1
                    if len(top_subs) > 1:
                        mc_api_silent_tie_drops += 1
                        if len(mc_api_examples) < 2:
                            mc_api_examples.append(
                                {
                                    "topology": topology,
                                    "gate_config": gate_config,
                                    "eps": eps,
                                    "state": list(state),
                                    "returned_nodes": list(mc.node_indices),
                                    "returned_phi": mc_phi,
                                    "all_tied_subsets": [list(s) for s in top_subs],
                                    "n_ties": len(top_subs),
                                }
                            )
        else:
            unreachable_full_states += 1

    elapsed = time.perf_counter() - t0
    bool_summary = network_boolean_summary(topology, gate_config)
    denom_full = max(1, reachable_full_states)
    denom_sub = max(1, reachable_sub_evals)

    return {
        "topology": topology,
        "gate_config": gate_config,
        "gate_class": GATE_CLASS_MAP[gate_config],
        "eps": eps,
        "elapsed_s": round(elapsed, 4),
        "boolean_metrics": {
            k: v for k, v in bool_summary.items() if k != "per_node"
        },
        "reachable_full_states": reachable_full_states,
        "unreachable_full_states": unreachable_full_states,
        "mean_whole_phi_raw": float(np.mean(whole_phis_raw)) if whole_phis_raw else 0.0,
        "mean_whole_phi_pos": float(np.mean(whole_phis_pos)) if whole_phis_pos else 0.0,
        "max_whole_phi": float(max(whole_phis_pos)) if whole_phis_pos else 0.0,
        "mean_top_phi": float(np.mean(top_phis_pos)) if top_phis_pos else 0.0,
        "whole_pos_rate": whole_pos_states / denom_full,
        "whole_neg_rate": whole_neg_states / denom_full,
        "pos_mc_rate": pos_mc_states / denom_full,
        "unique_full_core_rate": unique_full_core_states / denom_full,
        "full_core_in_top_rate": full_core_in_top_states / denom_full,
        "mc_tie_rate_over_pos": (mc_tie_states / pos_mc_states) if pos_mc_states > 0 else 0.0,
        "mc_tie_states": mc_tie_states,
        "pos_mc_states": pos_mc_states,
        "mean_mc_max_size_over_pos": (
            float(np.mean([sz for sz in mc_max_sizes if sz > 0]))
            if pos_mc_states > 0
            else 0.0
        ),
        "mean_mc_min_size_over_pos": (
            float(np.mean([sz for sz in mc_min_sizes if sz > 0]))
            if pos_mc_states > 0
            else 0.0
        ),
        "reachable_sub_evals": reachable_sub_evals,
        "unreachable_sub_evals": unreachable_sub_evals,
        "neg_sub_evals": neg_sub_evals,
        "pos_sub_evals": pos_sub_evals,
        "zero_sub_evals": zero_sub_evals,
        "neg_sub_rate": neg_sub_evals / denom_sub,
        "ss_tie_evals_all": ss_tie_evals_all,
        "ss_tie_evals_nonzero_ii": ss_tie_evals_nonzero_ii,
        "ss_tie_rate_nonzero_ii": ss_tie_evals_nonzero_ii / denom_sub,
        "part_tie_evals_pos": part_tie_evals_pos,
        "worst_neg_phi": worst_neg_phi,
        "worst_neg_example": worst_neg_example,
        "mc_api_checked": mc_api_checked,
        "mc_api_null_phi_structure": mc_api_null_phi_structure,
        "mc_api_silent_tie_drops": mc_api_silent_tie_drops,
        "mc_api_phi_mismatches": mc_api_phi_mismatches,
        "mc_api_examples": mc_api_examples,
        # Keep raw subset_phis for De Morgan duality audit in coordinator, dropped before saving summary.json
        "_subset_phis": subset_phis,
    }


def run_controls() -> dict[str, Any]:
    """Run explicit pre-registered controls C1, C2, C3."""
    # C1: CONST_0 inert baseline across eps in {0.0, 0.05, 0.15} with empty CM and Dense_Clique CM
    c1_max_pos_phi = 0.0
    c1_unique_full = 0
    c1_checked = 0
    for cm_kind, cm in [
        ("empty", np.zeros((4, 4), dtype=int)),
        ("dense_clique", build_cm("Dense_Clique")),
    ]:
        for eps in NOISE_LEVELS:
            tpm = build_tpm(cm, ("CONST_0",) * 4, eps)
            net = pyphi.Network(tpm, cm=cm, node_labels=NODE_LABELS)
            for state in ALL_STATES:
                try:
                    sub = pyphi.Subsystem(net, state, FULL_SUBSET)
                except StateUnreachableError:
                    continue
                c1_checked += 1
                s = pyphi.new_big_phi.sia(sub)
                val = max(0.0, float(s.phi))
                if val > c1_max_pos_phi:
                    c1_max_pos_phi = val
                if val > TOL_PHI:
                    c1_unique_full += 1
    c1_pass = (c1_checked > 0) and (c1_max_pos_phi == 0.0) and (c1_unique_full == 0)

    # C2: Exact Boolean algebra De Morgan & Parseval check for all 7 pure gates across k in {1,2,3}
    c2_demorgan_ok = True
    c2_max_parseval_err = 0.0
    pure_gates = ("AND", "OR", "MAJ", "XOR", "XNOR", "NAND", "NOR")
    for k in (1, 2, 3):
        for x in itertools.product((0, 1), repeat=k):
            nx = tuple(1 - b for b in x)
            if eval_gate("OR", nx) != 1 - eval_gate("AND", x):
                c2_demorgan_ok = False
            if eval_gate("NOR", nx) != 1 - eval_gate("NAND", x):
                c2_demorgan_ok = False
        for g in pure_gates:
            m = boolean_gate_metrics(g, k)
            err = abs(m["parseval_sum"] - 1.0)
            if err > c2_max_parseval_err:
                c2_max_parseval_err = err
    c2_pass = c2_demorgan_ok and (c2_max_parseval_err <= 1e-12)

    # C3: Self-loop-free singleton check across all 4 topologies (XOR & AND at eps=0.05)
    c3_checked = 0
    c3_nonzero = 0
    for topo in TOPOLOGIES:
        cm = build_cm(topo)
        for gate in ("AND", "XOR"):
            tpm = build_tpm(cm, (gate,) * 4, 0.05)
            net = pyphi.Network(tpm, cm=cm, node_labels=NODE_LABELS)
            for state in ALL_STATES[:4]:
                for i in range(N_NODES):
                    sub = pyphi.Subsystem(net, state, (i,))
                    c3_checked += 1
                    if abs(float(pyphi.new_big_phi.sia(sub).phi)) > TOL_PHI:
                        c3_nonzero += 1
    c3_pass = (c3_checked == 128) and (c3_nonzero == 0)

    return {
        "C1_const0_inert": {
            "pass": c1_pass,
            "checked_states": c1_checked,
            "max_pos_phi": c1_max_pos_phi,
            "unique_full_count": c1_unique_full,
        },
        "C2_boolean_algebra": {
            "pass": c2_pass,
            "demorgan_exact": c2_demorgan_ok,
            "max_parseval_error": c2_max_parseval_err,
        },
        "C3_singleton_no_selfloop": {
            "pass": c3_pass,
            "checked_evals": c3_checked,
            "nonzero_count": c3_nonzero,
        },
    }


def run_cm_none_audit() -> dict[str, Any]:
    """Benchmark Network(tpm, cm=None) vs explicit cm on Star_Hub and Directed_Ring."""
    results = []
    for topo in ("Star_Hub", "Directed_Ring"):
        cm = build_cm(topo)
        tpm = build_tpm(cm, ("AND",) * 4, 0.05)
        net_explicit = pyphi.Network(tpm, cm=cm, node_labels=NODE_LABELS)
        net_none = pyphi.Network(tpm, cm=None, node_labels=NODE_LABELS)
        inferred = pyphi.tpm.ExplicitTPM(tpm).infer_cm()
        cm_matches_inferred = bool(np.array_equal(cm, inferred))
        cm_none_is_all_ones = bool(np.all(net_none.cm == 1))

        # Time 4 states x 11 subsets
        t0 = time.perf_counter()
        phis_exp = []
        for s in ALL_STATES[:4]:
            for sub in SUBSETS_GE2:
                phis_exp.append(float(pyphi.new_big_phi.sia(pyphi.Subsystem(net_explicit, s, sub)).phi))
        t_exp = time.perf_counter() - t0

        t1 = time.perf_counter()
        phis_none = []
        for s in ALL_STATES[:4]:
            for sub in SUBSETS_GE2:
                phis_none.append(float(pyphi.new_big_phi.sia(pyphi.Subsystem(net_none, s, sub)).phi))
        t_none = time.perf_counter() - t1

        max_diff = max(abs(a - b) for a, b in zip(phis_exp, phis_none))
        results.append(
            {
                "topology": topo,
                "gate": "AND",
                "eps": 0.05,
                "cm_matches_inferred": cm_matches_inferred,
                "cm_none_is_all_ones": cm_none_is_all_ones,
                "explicit_cm_s": round(t_exp, 4),
                "none_cm_s": round(t_none, 4),
                "slowdown_factor": round(t_none / max(1e-9, t_exp), 2),
                "max_phi_diff": float(max_diff),
            }
        )
    return {"cases": results}


def analyze_demorgan_duality(
    by_key: dict[tuple[str, str, float], dict[str, Any]]
) -> dict[str, Any]:
    """Check exact 0 <-> 1 De Morgan duality on AND vs OR and NAND vs NOR."""
    dual_pairs_spec = (("AND", "OR"), ("NAND", "NOR"))
    total_pairs = 0
    both_reachable = 0
    reach_mismatch = 0
    pos_pairs = 0
    pos_breaks = 0
    pos_max_diff = 0.0
    neg_pairs = 0
    neg_breaks = 0
    neg_max_diff = 0.0
    sign_flip_pairs = 0
    zero_pairs = 0

    by_pair_family: dict[str, dict[str, Any]] = {}
    reproducers: list[dict[str, Any]] = []

    for g_a, g_b in dual_pairs_spec:
        fam_key = f"{g_a}_vs_{g_b}"
        fam = {
            "total": 0,
            "pos_pairs": 0,
            "pos_breaks": 0,
            "neg_pairs": 0,
            "neg_breaks": 0,
            "neg_max_diff": 0.0,
        }
        for topo in TOPOLOGIES:
            for eps in NOISE_LEVELS:
                rec_a = by_key[(topo, g_a, eps)]
                rec_b = by_key[(topo, g_b, eps)]
                mat_a = rec_a["_subset_phis"]
                mat_b = rec_b["_subset_phis"]
                for s_idx, state in enumerate(ALL_STATES):
                    # Bit-flip state index: in little-endian, state s_idx maps to 15 - s_idx!
                    dual_idx = (1 << N_NODES) - 1 - s_idx
                    assert ALL_STATES[dual_idx] == tuple(1 - b for b in state)
                    for sub_idx, subset in enumerate(SUBSETS_GE2):
                        total_pairs += 1
                        fam["total"] += 1
                        va = mat_a[s_idx][sub_idx]
                        vb = mat_b[dual_idx][sub_idx]
                        if (va is None) != (vb is None):
                            reach_mismatch += 1
                            continue
                        if va is None and vb is None:
                            continue
                        assert va is not None and vb is not None
                        both_reachable += 1
                        diff = abs(va - vb)

                        if va > TOL_PHI and vb > TOL_PHI:
                            pos_pairs += 1
                            fam["pos_pairs"] += 1
                            if diff > pos_max_diff:
                                pos_max_diff = diff
                            if diff > TOL_PHI:
                                pos_breaks += 1
                                fam["pos_breaks"] += 1
                        elif min(va, vb) < -TOL_PHI:
                            neg_pairs += 1
                            fam["neg_pairs"] += 1
                            if max(va, vb) > TOL_PHI:
                                sign_flip_pairs += 1
                            if diff > neg_max_diff:
                                neg_max_diff = diff
                            if diff > fam["neg_max_diff"]:
                                fam["neg_max_diff"] = diff
                            if diff > TOL_DUAL:
                                neg_breaks += 1
                                fam["neg_breaks"] += 1
                                if len(reproducers) < 6:
                                    reproducers.append(
                                        {
                                            "pair": fam_key,
                                            "topology": topo,
                                            "eps": eps,
                                            "state_a": list(state),
                                            "state_b": list(ALL_STATES[dual_idx]),
                                            "subset": list(subset),
                                            "phi_a": va,
                                            "phi_b": vb,
                                            "abs_diff": diff,
                                        }
                                    )
                        else:
                            zero_pairs += 1
        by_pair_family[fam_key] = fam

    return {
        "total_pairs": total_pairs,
        "both_reachable": both_reachable,
        "reach_mismatch": reach_mismatch,
        "pos_pairs": pos_pairs,
        "pos_breaks_gt_1e9": pos_breaks,
        "pos_max_diff": pos_max_diff,
        "neg_pairs": neg_pairs,
        "neg_breaks_gt_1e6": neg_breaks,
        "neg_break_rate": (neg_breaks / neg_pairs) if neg_pairs > 0 else 0.0,
        "neg_max_diff": neg_max_diff,
        "sign_flip_pairs": sign_flip_pairs,
        "zero_pairs": zero_pairs,
        "by_pair_family": by_pair_family,
        "reproducers": reproducers,
    }


def evaluate_hypotheses(
    records: list[dict[str, Any]],
    demorgan: dict[str, Any],
) -> dict[str, Any]:
    """Evaluate all 6 pre-registered hypotheses H1-H6."""
    multi_recs = [r for r in records if r["topology"] in MULTI_INPUT_TOPOLOGIES]
    pure_nonmon = [r for r in multi_recs if r["gate_config"] in ("XOR", "XNOR", "NAND", "NOR")]
    pure_mono = [r for r in multi_recs if r["gate_config"] in ("AND", "OR", "MAJ")]

    # H1: non-monotone vs monotone on unique_full_core_rate
    h1_nonmon_mean = float(np.mean([r["unique_full_core_rate"] for r in pure_nonmon]))
    h1_mono_mean = float(np.mean([r["unique_full_core_rate"] for r in pure_mono]))
    h1_diff = h1_nonmon_mean - h1_mono_mean
    h1_per_topo = {}
    h1_topo_wins = 0
    for topo in MULTI_INPUT_TOPOLOGIES:
        nm = float(np.mean([r["unique_full_core_rate"] for r in pure_nonmon if r["topology"] == topo]))
        mn = float(np.mean([r["unique_full_core_rate"] for r in pure_mono if r["topology"] == topo]))
        h1_per_topo[topo] = {"nonmon": nm, "mono": mn, "diff": nm - mn}
        if nm > mn:
            h1_topo_wins += 1
    h1_supported = (h1_diff >= 0.15) and (h1_topo_wins >= 2)

    # H2: Three-way separation & sensitivity scaling
    affine_recs = [r for r in multi_recs if r["gate_class"] == "affine"]
    nmna_recs = [r for r in multi_recs if r["gate_class"] == "nonmon_nonaffine"]
    mono_recs = [r for r in multi_recs if r["gate_class"] == "monotone"]
    mean_aff = float(np.mean([r["mean_whole_phi_pos"] for r in affine_recs]))
    mean_nmna = float(np.mean([r["mean_whole_phi_pos"] for r in nmna_recs]))
    mean_mono = float(np.mean([r["mean_whole_phi_pos"] for r in mono_recs]))
    aff_mono_ratio = (mean_aff / mean_mono) if mean_mono > 0 else float("inf")
    rho_sens = spearman_rho(
        [r["boolean_metrics"]["mean_avg_sensitivity"] for r in records],
        [r["mean_whole_phi_pos"] for r in records],
    )
    h2_order = (mean_aff > mean_nmna) and (mean_nmna >= mean_mono)
    h2_supported = h2_order and (aff_mono_ratio >= 2.0) and (rho_sens >= 0.50)

    # H3: Noise narrows affine/monotone ratio by >= 20% from eps=0.0 to eps=0.15
    ratio_by_eps: dict[str, dict[str, float]] = {}
    for eps in NOISE_LEVELS:
        a_val = float(np.mean([r["mean_whole_phi_pos"] for r in affine_recs if r["eps"] == eps]))
        m_val = float(np.mean([r["mean_whole_phi_pos"] for r in mono_recs if r["eps"] == eps]))
        ratio_by_eps[str(eps)] = {
            "affine": a_val,
            "monotone": m_val,
            "ratio": (a_val / m_val) if m_val > 0 else float("inf"),
            "diff": a_val - m_val,
        }
    r0 = ratio_by_eps["0.0"]["ratio"]
    r15 = ratio_by_eps["0.15"]["ratio"]
    rel_narrowing = (r0 - r15) / r0 if (r0 > 0 and math.isfinite(r0) and math.isfinite(r15)) else 0.0
    h3_supported = (rel_narrowing >= 0.20) and (ratio_by_eps["0.15"]["affine"] > ratio_by_eps["0.15"]["monotone"])

    # H4: Mixed hub-vs-leaf asymmetry
    h4_per_topo = {}
    h4_wins = 0
    for topo in MULTI_INPUT_TOPOLOGIES:
        x_hub = [r for r in multi_recs if r["topology"] == topo and r["gate_config"] == "MIX_H_XOR_L_AND"]
        a_hub = [r for r in multi_recs if r["topology"] == topo and r["gate_config"] == "MIX_H_AND_L_XOR"]
        x_phi = float(np.mean([r["mean_whole_phi_pos"] for r in x_hub]))
        a_phi = float(np.mean([r["mean_whole_phi_pos"] for r in a_hub]))
        x_ufc = float(np.mean([r["unique_full_core_rate"] for r in x_hub]))
        a_ufc = float(np.mean([r["unique_full_core_rate"] for r in a_hub]))
        both_higher = (x_phi > a_phi) and (x_ufc > a_ufc)
        if both_higher:
            h4_wins += 1
        h4_per_topo[topo] = {
            "MIX_H_XOR_L_AND_phi": x_phi,
            "MIX_H_AND_L_XOR_phi": a_phi,
            "MIX_H_XOR_L_AND_ufc": x_ufc,
            "MIX_H_AND_L_XOR_ufc": a_ufc,
            "both_higher": both_higher,
        }
    h4_supported = h4_wins >= 2

    # H5: Gate-class stratification of negative-Phi and tie pathologies
    non_aff_pure = [r for r in records if r["gate_class"] in ("monotone", "nonmon_nonaffine")]
    aff_all = [r for r in records if r["gate_class"] == "affine"]
    neg_rate_non_aff = sum(r["neg_sub_evals"] for r in non_aff_pure) / max(
        1, sum(r["reachable_sub_evals"] for r in non_aff_pure)
    )
    neg_rate_aff = sum(r["neg_sub_evals"] for r in aff_all) / max(
        1, sum(r["reachable_sub_evals"] for r in aff_all)
    )
    neg_diff = neg_rate_non_aff - neg_rate_aff

    tie_by_topo = {}
    aff_tie_topo_wins = 0
    for topo in TOPOLOGIES:
        a_t = [r for r in aff_all if r["topology"] == topo]
        na_t = [r for r in non_aff_pure if r["topology"] == topo]
        a_pos = sum(r["pos_mc_states"] for r in a_t)
        a_ties = sum(r["mc_tie_states"] for r in a_t)
        na_pos = sum(r["pos_mc_states"] for r in na_t)
        na_ties = sum(r["mc_tie_states"] for r in na_t)
        a_rate = (a_ties / a_pos) if a_pos > 0 else 0.0
        na_rate = (na_ties / na_pos) if na_pos > 0 else 0.0
        if a_rate > na_rate:
            aff_tie_topo_wins += 1
        tie_by_topo[topo] = {"affine_tie_rate": a_rate, "non_affine_tie_rate": na_rate}
    h5_supported = (neg_diff >= 0.05) and (aff_tie_topo_wins >= 2)

    # H6: De Morgan 0 <-> 1 duality holds on Phi > 0 and breaks on >= 10% of negative Phi
    h6_supported = (
        (demorgan["pos_pairs"] > 0)
        and (demorgan["pos_breaks_gt_1e9"] == 0)
        and (demorgan["neg_pairs"] > 0)
        and (demorgan["neg_break_rate"] >= 0.10)
    )

    return {
        "H1": {
            "verdict": "S" if h1_supported else "R",
            "nonmon_unique_full_core": h1_nonmon_mean,
            "mono_unique_full_core": h1_mono_mean,
            "diff": h1_diff,
            "topo_wins": h1_topo_wins,
            "per_topo": h1_per_topo,
        },
        "H2": {
            "verdict": "S" if h2_supported else "R",
            "affine_mean_phi": mean_aff,
            "nonmon_nonaffine_mean_phi": mean_nmna,
            "monotone_mean_phi": mean_mono,
            "affine_to_monotone_ratio": aff_mono_ratio,
            "spearman_sensitivity_phi": rho_sens,
            "ordering_holds": h2_order,
        },
        "H3": {
            "verdict": "S" if h3_supported else "R",
            "by_eps": ratio_by_eps,
            "relative_narrowing_0_to_015": rel_narrowing,
        },
        "H4": {
            "verdict": "S" if h4_supported else "R",
            "topo_wins": h4_wins,
            "per_topo": h4_per_topo,
        },
        "H5": {
            "verdict": "S" if h5_supported else "R",
            "non_affine_neg_sub_rate": neg_rate_non_aff,
            "affine_neg_sub_rate": neg_rate_aff,
            "neg_rate_diff": neg_diff,
            "affine_tie_topo_wins": aff_tie_topo_wins,
            "tie_by_topo": tie_by_topo,
        },
        "H6": {
            "verdict": "S" if h6_supported else "R",
            "pos_pairs": demorgan["pos_pairs"],
            "pos_breaks_gt_1e9": demorgan["pos_breaks_gt_1e9"],
            "pos_max_diff": demorgan["pos_max_diff"],
            "neg_pairs": demorgan["neg_pairs"],
            "neg_breaks_gt_1e6": demorgan["neg_breaks_gt_1e6"],
            "neg_break_rate": demorgan["neg_break_rate"],
            "neg_max_diff": demorgan["neg_max_diff"],
        },
    }


def build_pyphi_audit(
    records: list[dict[str, Any]],
    demorgan: dict[str, Any],
    cm_none_audit: dict[str, Any],
) -> dict[str, Any]:
    """Assemble structured PyPhi upstream issue audit broken down by gate class."""
    by_class: dict[str, dict[str, Any]] = {}
    for cls in ("monotone", "affine", "nonmon_nonaffine", "mixed"):
        sub = [r for r in records if r["gate_class"] == cls]
        reach_sub = sum(r["reachable_sub_evals"] for r in sub)
        neg_sub = sum(r["neg_sub_evals"] for r in sub)
        pos_sub = sum(r["pos_sub_evals"] for r in sub)
        ss_ties_nz = sum(r["ss_tie_evals_nonzero_ii"] for r in sub)
        ss_ties_all = sum(r["ss_tie_evals_all"] for r in sub)
        pos_mc = sum(r["pos_mc_states"] for r in sub)
        mc_ties = sum(r["mc_tie_states"] for r in sub)
        part_ties = sum(r["part_tie_evals_pos"] for r in sub)
        worst = min((r["worst_neg_phi"] for r in sub), default=0.0)
        by_class[cls] = {
            "n_networks": len(sub),
            "reachable_sub_evals": reach_sub,
            "neg_sub_evals": neg_sub,
            "neg_sub_rate": neg_sub / max(1, reach_sub),
            "pos_sub_evals": pos_sub,
            "ss_tie_evals_nonzero_ii": ss_ties_nz,
            "ss_tie_rate_nonzero_ii": ss_ties_nz / max(1, reach_sub),
            "ss_tie_evals_all": ss_ties_all,
            "pos_mc_states": pos_mc,
            "mc_tie_states": mc_ties,
            "mc_tie_rate_over_pos": (mc_ties / pos_mc) if pos_mc > 0 else 0.0,
            "part_tie_evals_pos": part_ties,
            "worst_neg_phi": worst,
        }

    by_gate: dict[str, dict[str, Any]] = {}
    for g in GATE_CONFIGS:
        sub = [r for r in records if r["gate_config"] == g]
        reach_sub = sum(r["reachable_sub_evals"] for r in sub)
        neg_sub = sum(r["neg_sub_evals"] for r in sub)
        ss_ties_nz = sum(r["ss_tie_evals_nonzero_ii"] for r in sub)
        pos_mc = sum(r["pos_mc_states"] for r in sub)
        mc_ties = sum(r["mc_tie_states"] for r in sub)
        by_gate[g] = {
            "gate_class": GATE_CLASS_MAP[g],
            "reachable_sub_evals": reach_sub,
            "neg_sub_evals": neg_sub,
            "neg_sub_rate": neg_sub / max(1, reach_sub),
            "ss_tie_rate_nonzero_ii": ss_ties_nz / max(1, reach_sub),
            "mc_tie_rate_over_pos": (mc_ties / pos_mc) if pos_mc > 0 else 0.0,
            "worst_neg_phi": min((r["worst_neg_phi"] for r in sub), default=0.0),
        }

    total_reach_sub = sum(r["reachable_sub_evals"] for r in records)
    total_neg_sub = sum(r["neg_sub_evals"] for r in records)
    total_ss_nz = sum(r["ss_tie_evals_nonzero_ii"] for r in records)
    total_pos_mc = sum(r["pos_mc_states"] for r in records)
    total_mc_ties = sum(r["mc_tie_states"] for r in records)
    total_mc_api_checked = sum(r["mc_api_checked"] for r in records)
    total_mc_api_null = sum(r["mc_api_null_phi_structure"] for r in records)
    total_mc_api_drops = sum(r["mc_api_silent_tie_drops"] for r in records)

    worst_neg_rec = min(records, key=lambda r: r["worst_neg_phi"])
    mc_examples = []
    for r in records:
        mc_examples.extend(r["mc_api_examples"])
        if len(mc_examples) >= 4:
            break

    issues = [
        {
            "id": "PYPHI-ATLAS-01",
            "severity": "High",
            "title": "Negative sia.phi short-circuit breaks exact 0 <-> 1 De Morgan duality on AND/OR and NAND/NOR",
            "location": "pyphi/new_big_phi/__init__.py:385-396 (sia MapReduce shortcircuit_func=utils.is_falsy)",
            "counts": {
                "total_neg_sub_evals": total_neg_sub,
                "total_reachable_sub_evals": total_reach_sub,
                "neg_rate": total_neg_sub / max(1, total_reach_sub),
                "demorgan_pos_breaks": demorgan["pos_breaks_gt_1e9"],
                "demorgan_neg_pairs": demorgan["neg_pairs"],
                "demorgan_neg_breaks": demorgan["neg_breaks_gt_1e6"],
                "demorgan_neg_break_rate": demorgan["neg_break_rate"],
                "demorgan_neg_max_diff": demorgan["neg_max_diff"],
            },
            "worst_neg_reproducer": worst_neg_rec["worst_neg_example"],
            "demorgan_reproducers": demorgan["reproducers"][:4],
        },
        {
            "id": "PYPHI-ATLAS-02",
            "severity": "High",
            "title": "maximal_complex() silently drops tied maximal complexes and returns NullPhiStructure lacking .node_indices on empty complexes",
            "location": "pyphi/new_big_phi/__init__.py:578-582 (maximal_complex max(..., default=NullPhiStructure()))",
            "counts": {
                "atlas_pos_mc_states": total_pos_mc,
                "atlas_mc_tie_states": total_mc_ties,
                "atlas_mc_tie_rate": total_mc_ties / max(1, total_pos_mc),
                "api_checked_states": total_mc_api_checked,
                "api_silent_tie_drops": total_mc_api_drops,
                "api_null_phi_structure_returns": total_mc_api_null,
            },
            "reproducers": mc_examples[:4],
        },
        {
            "id": "PYPHI-ATLAS-03",
            "severity": "Medium",
            "title": "High-frequency system_state ties inside sia() resolved silently without exposing tie sensitivity",
            "location": "pyphi/new_big_phi/__init__.py:32-115 and :370 (system_intrinsic_information)",
            "counts": {
                "nonzero_ii_ss_tie_evals": total_ss_nz,
                "total_reachable_sub_evals": total_reach_sub,
                "nonzero_ii_ss_tie_rate": total_ss_nz / max(1, total_reach_sub),
            },
        },
        {
            "id": "PYPHI-ATLAS-04",
            "severity": "Medium",
            "title": "Network(tpm, cm=None) defaults to all-ones CM, bypassing connectivity.is_strong() on sparse topologies",
            "location": "pyphi/network.py:93-105 (Network.__init__ default cm=np.ones)",
            "benchmark": cm_none_audit,
        },
    ]

    return {
        "pyphi_pin": "b78d0e342",
        "precision": int(pyphi.config.PRECISION),
        "system_partition_type": str(pyphi.config.SYSTEM_PARTITION_TYPE),
        "graphillion_stub": True,
        "by_gate_class": by_class,
        "by_gate_config": by_gate,
        "demorgan_duality": demorgan,
        "cm_none_benchmark": cm_none_audit,
        "issues": issues,
    }


def run_quick(jobs: int) -> None:
    """Fast deterministic CI reproduction slice (~10-15s)."""
    t0 = time.perf_counter()
    controls = run_controls()
    print(
        f"C1 CONST_0 inert baseline (checked={controls['C1_const0_inert']['checked_states']}, "
        f"max_pos_phi={controls['C1_const0_inert']['max_pos_phi']:.6f}): "
        f"{'PASS' if controls['C1_const0_inert']['pass'] else 'FAIL'}"
    )
    print(
        f"C2 Boolean algebra & De Morgan exact (max_parseval_err={controls['C2_boolean_algebra']['max_parseval_error']:.2e}): "
        f"{'PASS' if controls['C2_boolean_algebra']['pass'] else 'FAIL'}"
    )
    print(
        f"C3 Singleton no-self-loop check (checked={controls['C3_singleton_no_selfloop']['checked_evals']}, "
        f"nonzero={controls['C3_singleton_no_selfloop']['nonzero_count']}): "
        f"{'PASS' if controls['C3_singleton_no_selfloop']['pass'] else 'FAIL'}"
    )

    quick_tasks = [
        ("Star_Hub", "AND", 0.05, True),
        ("Star_Hub", "OR", 0.05, False),
        ("Star_Hub", "XOR", 0.05, True),
        ("Bidirectional_Ring", "AND", 0.05, False),
        ("Bidirectional_Ring", "XOR", 0.05, True),
        ("Dense_Clique", "AND", 0.05, False),
        ("Dense_Clique", "OR", 0.05, False),
        ("Dense_Clique", "MAJ", 0.05, False),
        ("Dense_Clique", "XOR", 0.05, True),
        ("Dense_Clique", "NAND", 0.05, False),
        ("Dense_Clique", "NOR", 0.05, False),
        ("Directed_Ring", "XOR", 0.05, False),
    ]
    with ProcessPoolExecutor(max_workers=jobs) as ex:
        recs = list(ex.map(_evaluate_one_network, quick_tasks))

    by_k = {(r["topology"], r["gate_config"], r["eps"]): r for r in recs}
    dc_xor = by_k[("Dense_Clique", "XOR", 0.05)]
    dc_and = by_k[("Dense_Clique", "AND", 0.05)]
    dc_or = by_k[("Dense_Clique", "OR", 0.05)]
    sh_xor = by_k[("Star_Hub", "XOR", 0.05)]
    sh_and = by_k[("Star_Hub", "AND", 0.05)]

    # Verify De Morgan on Dense_Clique AND vs OR at eps=0.05
    pos_max_d = 0.0
    neg_breaks = 0
    for s_idx in range(16):
        d_idx = 15 - s_idx
        for sub_idx in range(len(SUBSETS_GE2)):
            va = dc_and["_subset_phis"][s_idx][sub_idx]
            vb = dc_or["_subset_phis"][d_idx][sub_idx]
            if va is not None and vb is not None:
                diff = abs(va - vb)
                if va > TOL_PHI and vb > TOL_PHI:
                    pos_max_d = max(pos_max_d, diff)
                elif min(va, vb) < -TOL_PHI and diff > TOL_DUAL:
                    neg_breaks += 1

    print(
        f"QUICK Dense_Clique eps=0.05: XOR mean_phi={dc_xor['mean_whole_phi_pos']:.6f} "
        f"(unique_4core={dc_xor['unique_full_core_rate']:.4f}) vs "
        f"AND mean_phi={dc_and['mean_whole_phi_pos']:.6f} "
        f"(unique_4core={dc_and['unique_full_core_rate']:.4f})"
    )
    print(
        f"QUICK Star_Hub eps=0.05: XOR mean_phi={sh_xor['mean_whole_phi_pos']:.6f} "
        f"(unique_4core={sh_xor['unique_full_core_rate']:.4f}) vs "
        f"AND mean_phi={sh_and['mean_whole_phi_pos']:.6f} "
        f"(unique_4core={sh_and['unique_full_core_rate']:.4f})"
    )
    print(
        f"QUICK De Morgan Dense_Clique AND/OR eps=0.05: pos_max_diff={pos_max_d:.2e}, "
        f"neg_breaks_gt_1e6={neg_breaks}"
    )
    elapsed = time.perf_counter() - t0
    assert controls["C1_const0_inert"]["pass"]
    assert controls["C2_boolean_algebra"]["pass"]
    assert controls["C3_singleton_no_selfloop"]["pass"]
    assert pos_max_d <= 1e-9
    print(f"QUICK OK ({elapsed:.2f}s)")


def run_full(jobs: int) -> None:
    """Run complete 120-network atlas + controls + PyPhi upstream audit."""
    t0 = time.perf_counter()
    study_dir = Path(__file__).resolve().parent
    results_dir = study_dir / "results"
    results_dir.mkdir(parents=True, exist_ok=True)

    print("Running controls C1-C3...")
    controls = run_controls()
    print(
        f"Controls: C1={'PASS' if controls['C1_const0_inert']['pass'] else 'FAIL'}, "
        f"C2={'PASS' if controls['C2_boolean_algebra']['pass'] else 'FAIL'}, "
        f"C3={'PASS' if controls['C3_singleton_no_selfloop']['pass'] else 'FAIL'}"
    )

    # Stratified 24-network slice for direct maximal_complex() API audit
    mc_api_gates = {"AND", "MAJ", "XOR", "NAND", "MIX_H_XOR_L_AND", "MIX_H_AND_L_XOR"}
    tasks: list[tuple[str, str, float, bool]] = []
    for topo in TOPOLOGIES:
        for gate_cfg in GATE_CONFIGS:
            for eps in NOISE_LEVELS:
                run_mc = (eps == 0.05) and (gate_cfg in mc_api_gates)
                tasks.append((topo, gate_cfg, eps, run_mc))

    print(f"Evaluating {len(tasks)} networks ({len(tasks) * 16 * len(SUBSETS_GE2)} sia calls) with --jobs {jobs}...")
    with ProcessPoolExecutor(max_workers=jobs) as ex:
        records = list(ex.map(_evaluate_one_network, tasks))

    by_key = {(r["topology"], r["gate_config"], r["eps"]): r for r in records}
    demorgan = analyze_demorgan_duality(by_key)
    cm_none_audit = run_cm_none_audit()
    hypotheses = evaluate_hypotheses(records, demorgan)
    pyphi_audit = build_pyphi_audit(records, demorgan, cm_none_audit)

    # Clean records for JSON/CSV output (drop internal _subset_phis matrix)
    clean_records = [{k: v for k, v in r.items() if not k.startswith("_")} for r in records]

    # Aggregates by topology x gate_class
    agg_topo_class: dict[str, dict[str, dict[str, float]]] = {}
    for topo in TOPOLOGIES:
        agg_topo_class[topo] = {}
        for cls in ("monotone", "affine", "nonmon_nonaffine", "mixed"):
            sub = [r for r in clean_records if r["topology"] == topo and r["gate_class"] == cls]
            agg_topo_class[topo][cls] = {
                "mean_whole_phi_pos": float(np.mean([r["mean_whole_phi_pos"] for r in sub])),
                "max_whole_phi": float(max(r["max_whole_phi"] for r in sub)),
                "unique_full_core_rate": float(np.mean([r["unique_full_core_rate"] for r in sub])),
                "full_core_in_top_rate": float(np.mean([r["full_core_in_top_rate"] for r in sub])),
                "mean_mc_max_size_over_pos": float(np.mean([r["mean_mc_max_size_over_pos"] for r in sub])),
                "neg_sub_rate": float(np.mean([r["neg_sub_rate"] for r in sub])),
                "mc_tie_rate_over_pos": float(np.mean([r["mc_tie_rate_over_pos"] for r in sub])),
            }

    # Aggregates by gate_config across multi-input topologies
    agg_gate_multi: dict[str, dict[str, float]] = {}
    for g in GATE_CONFIGS:
        sub = [
            r
            for r in clean_records
            if r["topology"] in MULTI_INPUT_TOPOLOGIES and r["gate_config"] == g
        ]
        agg_gate_multi[g] = {
            "gate_class": GATE_CLASS_MAP[g],
            "mean_whole_phi_pos": float(np.mean([r["mean_whole_phi_pos"] for r in sub])),
            "max_whole_phi": float(max(r["max_whole_phi"] for r in sub)),
            "unique_full_core_rate": float(np.mean([r["unique_full_core_rate"] for r in sub])),
            "full_core_in_top_rate": float(np.mean([r["full_core_in_top_rate"] for r in sub])),
            "mean_mc_max_size_over_pos": float(np.mean([r["mean_mc_max_size_over_pos"] for r in sub])),
            "neg_sub_rate": float(np.mean([r["neg_sub_rate"] for r in sub])),
            "mc_tie_rate_over_pos": float(np.mean([r["mc_tie_rate_over_pos"] for r in sub])),
            "mean_avg_sensitivity": float(np.mean([r["boolean_metrics"]["mean_avg_sensitivity"] for r in sub])),
            "mean_w_high": float(np.mean([r["boolean_metrics"]["mean_w_high"] for r in sub])),
        }

    # Correlations across all 120 networks
    correlations = {
        "spearman_sensitivity_vs_whole_phi_pos": spearman_rho(
            [r["boolean_metrics"]["mean_avg_sensitivity"] for r in clean_records],
            [r["mean_whole_phi_pos"] for r in clean_records],
        ),
        "spearman_w_high_vs_whole_phi_pos": spearman_rho(
            [r["boolean_metrics"]["mean_w_high"] for r in clean_records],
            [r["mean_whole_phi_pos"] for r in clean_records],
        ),
        "spearman_fourier_deg_vs_whole_phi_pos": spearman_rho(
            [r["boolean_metrics"]["mean_fourier_deg"] for r in clean_records],
            [r["mean_whole_phi_pos"] for r in clean_records],
        ),
        "spearman_sensitivity_vs_unique_4core": spearman_rho(
            [r["boolean_metrics"]["mean_avg_sensitivity"] for r in clean_records],
            [r["unique_full_core_rate"] for r in clean_records],
        ),
    }

    elapsed_total = time.perf_counter() - t0
    summary = {
        "study": "synergy_redundancy_logic_atlas_n4",
        "pyphi_pin": "b78d0e342",
        "precision": int(pyphi.config.PRECISION),
        "graphillion_stub": True,
        "n_networks": len(clean_records),
        "total_sia_calls_attempted": len(clean_records) * 16 * len(SUBSETS_GE2),
        "total_reachable_sub_evals": sum(r["reachable_sub_evals"] for r in clean_records),
        "elapsed_s": round(elapsed_total, 2),
        "controls": controls,
        "hypotheses": hypotheses,
        "correlations": correlations,
        "agg_topo_class": agg_topo_class,
        "agg_gate_multi": agg_gate_multi,
        "networks": clean_records,
    }

    (results_dir / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")
    (results_dir / "pyphi_audit.json").write_text(json.dumps(pyphi_audit, indent=2) + "\n")

    # Write flat CSV table
    csv_fields = [
        "topology",
        "gate_config",
        "gate_class",
        "eps",
        "all_monotone",
        "all_affine",
        "mean_avg_sensitivity",
        "mean_fourier_deg",
        "mean_w_deg1",
        "mean_w_high",
        "reachable_full_states",
        "mean_whole_phi_raw",
        "mean_whole_phi_pos",
        "max_whole_phi",
        "mean_top_phi",
        "unique_full_core_rate",
        "full_core_in_top_rate",
        "mean_mc_max_size_over_pos",
        "mc_tie_rate_over_pos",
        "neg_sub_rate",
        "ss_tie_rate_nonzero_ii",
        "worst_neg_phi",
    ]
    with (results_dir / "networks.csv").open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=csv_fields)
        w.writeheader()
        for r in clean_records:
            bm = r["boolean_metrics"]
            w.writerow(
                {
                    "topology": r["topology"],
                    "gate_config": r["gate_config"],
                    "gate_class": r["gate_class"],
                    "eps": r["eps"],
                    "all_monotone": bm["all_monotone"],
                    "all_affine": bm["all_affine"],
                    "mean_avg_sensitivity": round(bm["mean_avg_sensitivity"], 6),
                    "mean_fourier_deg": round(bm["mean_fourier_deg"], 6),
                    "mean_w_deg1": round(bm["mean_w_deg1"], 6),
                    "mean_w_high": round(bm["mean_w_high"], 6),
                    "reachable_full_states": r["reachable_full_states"],
                    "mean_whole_phi_raw": round(r["mean_whole_phi_raw"], 6),
                    "mean_whole_phi_pos": round(r["mean_whole_phi_pos"], 6),
                    "max_whole_phi": round(r["max_whole_phi"], 6),
                    "mean_top_phi": round(r["mean_top_phi"], 6),
                    "unique_full_core_rate": round(r["unique_full_core_rate"], 6),
                    "full_core_in_top_rate": round(r["full_core_in_top_rate"], 6),
                    "mean_mc_max_size_over_pos": round(r["mean_mc_max_size_over_pos"], 6),
                    "mc_tie_rate_over_pos": round(r["mc_tie_rate_over_pos"], 6),
                    "neg_sub_rate": round(r["neg_sub_rate"], 6),
                    "ss_tie_rate_nonzero_ii": round(r["ss_tie_rate_nonzero_ii"], 6),
                    "worst_neg_phi": round(r["worst_neg_phi"], 6),
                }
            )

    tally = ", ".join(f"{k} {v['verdict']}" for k, v in hypotheses.items())
    print(f"FULL RUN COMPLETE in {elapsed_total:.2f}s | tally: {tally}")


def main() -> None:
    parser = argparse.ArgumentParser(description="4-node logic-gate synergy vs. redundancy IIT-4.0 atlas")
    parser.add_argument("--jobs", type=int, default=2, help="Worker processes (max 2)")
    parser.add_argument("--quick", action="store_true", help="Run fast deterministic CI reproduction slice")
    args = parser.parse_args()
    jobs = max(1, min(2, args.jobs))
    if args.quick:
        run_quick(jobs)
    else:
        run_full(jobs)


if __name__ == "__main__":
    main()
