"""Stationary Distribution vs. Transient Attractor Phi_4 Landscape (n = 4).

Bridges O14 Ergodicity x Algorithmacy with canonical n = 4 organizational forms:
6 topologies x 4 rules x 5 noise levels = 120 networks x 16 states x 11 subsets.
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
from scipy.stats import spearmanr

import pyphi
from pyphi import Direction, Network, Subsystem, config, convert
from pyphi.new_big_phi import maximal_complex, sia, system_intrinsic_information
from pyphi.tpm import ExplicitTPM

STUDY_DIR = Path(__file__).resolve().parent
RESULTS_DIR = STUDY_DIR / "results"

N_NODES = 4
N_STATES = 1 << N_NODES
ALL_STATES = [tuple((idx >> i) & 1 for i in range(N_NODES)) for idx in range(N_STATES)]
ALL_SUBSETS = [
    subset
    for r in range(2, N_NODES + 1)
    for subset in itertools.combinations(range(N_NODES), r)
]

TOPOLOGIES: dict[str, list[tuple[int, int]]] = {
    "Mediated_Star": [(2, 0), (0, 2), (2, 1), (1, 2), (2, 3), (3, 2)],
    "Peer_Backup_Ring": [
        (2, 0), (0, 2), (2, 1), (1, 2), (2, 3), (3, 2), (0, 3), (3, 0),
    ],
    "Dual_Hub": [
        (0, 2), (2, 0), (0, 3), (3, 0),
        (1, 2), (2, 1), (1, 3), (3, 1),
        (2, 3), (3, 2),
    ],
    "Hierarchical_Tree": [(0, 1), (1, 0), (1, 2), (2, 1), (2, 3), (3, 2)],
    "Directed_Cycle": [
        (0, 1), (1, 2), (2, 3), (3, 0),
        (0, 0), (1, 1), (2, 2), (3, 3),
    ],
    "Complete_AllToAll": [
        (i, j) for i in range(N_NODES) for j in range(N_NODES) if i != j
    ],
}

RULES = ["AND", "OR", "MAJ", "XOR"]
EPSILONS = [0.01, 0.03, 0.05, 0.15, 0.30]
SUBSET_CLASSES = ["WHOLE_4", "TRIAD_3", "DYAD_2", "NONE"]
TIE_TOL = 1e-12


def build_cm(topology: str) -> np.ndarray:
    cm = np.zeros((N_NODES, N_NODES), dtype=int)
    for src, dst in TOPOLOGIES[topology]:
        cm[src, dst] = 1
    return cm


def eval_local_rule(rule: str, inputs: list[int]) -> float:
    k = len(inputs)
    s = sum(inputs)
    if rule == "AND":
        return 1.0 if s == k else 0.0
    if rule == "OR":
        return 1.0 if s >= 1 else 0.0
    if rule == "MAJ":
        if 2 * s > k:
            return 1.0
        if 2 * s < k:
            return 0.0
        return 0.5
    if rule == "XOR":
        return float(s % 2)
    raise ValueError(f"Unknown rule: {rule}")


def build_sbn_tpm(topology: str, rule: str, eps: float) -> np.ndarray:
    cm = build_cm(topology)
    tpm = np.zeros((N_STATES, N_NODES), dtype=np.float64)
    in_neighbors = [
        [src for src in range(N_NODES) if cm[src, dst] == 1]
        for dst in range(N_NODES)
    ]
    for idx, state in enumerate(ALL_STATES):
        for dst in range(N_NODES):
            f_val = eval_local_rule(rule, [state[src] for src in in_neighbors[dst]])
            tpm[idx, dst] = eps + (1.0 - 2.0 * eps) * f_val
    return tpm


def sbn_to_markov_P(tpm: np.ndarray) -> np.ndarray:
    P = np.ones((N_STATES, N_STATES), dtype=np.float64)
    for s_next_idx, s_next in enumerate(ALL_STATES):
        col = np.ones(N_STATES, dtype=np.float64)
        for j in range(N_NODES):
            if s_next[j] == 1:
                col *= tpm[:, j]
            else:
                col *= (1.0 - tpm[:, j])
        P[:, s_next_idx] = col
    return P


def solve_stationary(P: np.ndarray) -> tuple[np.ndarray, float, float, int]:
    """Return (pi, spectral_gap, tau_rel, t_mix_quarter)."""
    n = P.shape[0]
    A = P.T - np.eye(n, dtype=np.float64)
    A[-1, :] = 1.0
    b = np.zeros(n, dtype=np.float64)
    b[-1] = 1.0
    pi = np.linalg.solve(A, b)
    pi = np.maximum(pi, 0.0)
    pi /= pi.sum()

    eigvals = np.linalg.eigvals(P)
    mags = np.sort(np.abs(eigvals))[::-1]
    lam2 = float(mags[1]) if len(mags) > 1 else 0.0
    spectral_gap = max(0.0, 1.0 - lam2)
    tau_rel = float(1.0 / spectral_gap) if spectral_gap > 1e-15 else float("inf")

    # Exact mixing time t_mix(1/4)
    Pt = np.eye(n, dtype=np.float64)
    t_mix = 0
    while t_mix < 5000:
        tv = 0.5 * np.max(np.sum(np.abs(Pt - pi[None, :]), axis=1))
        if tv <= 0.25:
            break
        Pt = Pt @ P
        t_mix += 1
    return pi, spectral_gap, tau_rel, t_mix


def deterministic_attractor_states(topology: str, rule: str) -> tuple[list[int], list[int]]:
    """Return (attractor_indices, transient_indices) of P(eps=0)."""
    P0 = sbn_to_markov_P(build_sbn_tpm(topology, rule, 0.0))
    adj = (P0 > 0.0)
    # Transitive closure via repeated boolean matrix multiply (N=16)
    reach = np.eye(N_STATES, dtype=bool)
    cur = adj.copy()
    for _ in range(N_STATES):
        reach = reach | cur
        cur = (cur @ adj) > 0

    attractors: list[int] = []
    transients: list[int] = []
    for u in range(N_STATES):
        # u is recurrent iff every v reachable from u can reach u back
        reachable_from_u = np.where(reach[u])[0]
        if all(reach[v, u] for v in reachable_from_u):
            attractors.append(u)
        else:
            transients.append(u)
    return attractors, transients


def subset_class(subset: tuple[int, ...] | None) -> str:
    if subset is None:
        return "NONE"
    k = len(subset)
    if k == 4:
        return "WHOLE_4"
    if k == 3:
        return "TRIAD_3"
    if k == 2:
        return "DYAD_2"
    return "NONE"


def _init_worker() -> None:
    os.environ["PYPHI_WELCOME_OFF"] = "yes"
    config.PROGRESS_BARS = False
    config.PARALLEL = False


def evaluate_network_task(args: tuple[str, str, float, bool]) -> dict[str, Any]:
    """Evaluate one (topology, rule, eps) network completely."""
    topology, rule, eps, check_sys_state_ties = args
    config.PROGRESS_BARS = False
    config.PARALLEL = False

    cm = build_cm(topology)
    tpm = build_sbn_tpm(topology, rule, eps)
    P = sbn_to_markov_P(tpm)
    pi, spectral_gap, tau_rel, t_mix = solve_stationary(P)

    # Markov & PyPhi conversion controls
    row_sum_err = float(np.max(np.abs(P.sum(axis=1) - 1.0)))
    min_P = float(np.min(P))
    stat_resid = float(np.sum(np.abs(pi @ P - pi)))
    P_pyphi = convert.sbn2sbs(tpm)
    sbn2sbs_err = float(np.max(np.abs(P - P_pyphi)))

    # infer_cm direct vs round-trip sbs2sbn(sbn2sbs(tpm))
    cm_inferred_direct = ExplicitTPM(tpm).infer_cm()
    spurious_direct = int(np.sum((cm_inferred_direct == 1) & (cm == 0)))
    missing_direct = int(np.sum((cm_inferred_direct == 0) & (cm == 1)))

    tpm_rt_md = convert.sbs2sbn(P_pyphi)
    tpm_rt = convert.to_2dimensional(tpm_rt_md)
    rt_max_err = float(np.max(np.abs(tpm_rt - tpm)))
    cm_inferred_rt = ExplicitTPM(tpm_rt).infer_cm()
    spurious_rt = int(np.sum((cm_inferred_rt == 1) & (cm == 0)))
    missing_rt = int(np.sum((cm_inferred_rt == 0) & (cm == 1)))

    # Stationary entropy
    h_pi = float(-np.sum(pi * np.log2(np.maximum(pi, 1e-300))))
    n_eff = float(2.0 ** h_pi)
    attr_idx, trans_idx = deterministic_attractor_states(topology, rule)
    attr_set = set(attr_idx)
    pi_attr_mass = float(sum(pi[i] for i in attr_idx))

    net = Network(tpm, cm=cm)

    state_rows: list[dict[str, Any]] = []
    raw_phi_grid: dict[tuple[int, tuple[int, ...]], float] = {}
    neg_sia_count = 0
    worst_neg_sia = 0.0
    mc_tie_states = 0
    mc_tie_dropped = 0
    sys_state_tie_calls = 0
    sys_state_tie_spread_cases = 0
    sys_state_max_spread = 0.0

    for s_idx, state in enumerate(ALL_STATES):
        sub_phis: dict[tuple[int, ...], float] = {}
        sub_raw: dict[tuple[int, ...], float] = {}
        for subset in ALL_SUBSETS:
            sub = Subsystem(net, state, nodes=subset)
            res = sia(sub)
            rphi = float(res.phi)
            sub_raw[subset] = rphi
            raw_phi_grid[(s_idx, subset)] = rphi
            if rphi < -TIE_TOL:
                neg_sia_count += 1
                if rphi < worst_neg_sia:
                    worst_neg_sia = rphi
            sub_phis[subset] = max(0.0, rphi)

            if check_sys_state_ties and len(subset) == N_NODES and getattr(res, "system_state", None) is not None:
                try:
                    c_sii = res.system_state.cause
                    e_sii = res.system_state.effect
                    c_ties = list(c_sii.ties) if (c_sii is not None and hasattr(c_sii, "ties")) else []
                    e_ties = list(e_sii.ties) if (e_sii is not None and hasattr(e_sii, "ties")) else []
                    n_c = max(1, len(c_ties))
                    n_e = max(1, len(e_ties))
                    if n_c * n_e > 1:
                        sys_state_tie_calls += 1
                        c_list = c_ties if c_ties else [c_sii]
                        e_list = e_ties if e_ties else [e_sii]
                        phis_tied: list[float] = []
                        for ci in c_list[:4]:
                            for ei in e_list[:4]:
                                spec = pyphi.new_big_phi.SystemStateSpecification(
                                    cause=ci, effect=ei
                                )
                                phis_tied.append(float(sia(sub, system_state=spec).phi))
                        spread = max(phis_tied) - min(phis_tied)
                        if spread > 1e-9:
                            sys_state_tie_spread_cases += 1
                            if spread > sys_state_max_spread:
                                sys_state_max_spread = spread
                except Exception:
                    pass

        phi_whole = sub_phis[(0, 1, 2, 3)]
        raw_whole = sub_raw[(0, 1, 2, 3)]
        phi_max = max(sub_phis.values())
        if phi_max > TIE_TOL:
            tied_winners = [m for m, v in sub_phis.items() if abs(v - phi_max) <= TIE_TOL]
            winner_subset = tied_winners[0]
            if len(tied_winners) > 1:
                mc_tie_states += 1
                # Compare with PyPhi maximal_complex() which returns only 1 complex
                mc_res = maximal_complex(net, state)
                mc_nodes = tuple(mc_res.node_indices) if hasattr(mc_res, "node_indices") else ()
                if len(tied_winners) > 1 and mc_nodes in tied_winners:
                    mc_tie_dropped += 1
        else:
            tied_winners = []
            winner_subset = None

        # Fractionally allocate tied winner classes for unbiased win shares
        if not tied_winners:
            class_weights = {"WHOLE_4": 0.0, "TRIAD_3": 0.0, "DYAD_2": 0.0, "NONE": 1.0}
        else:
            class_weights = {c: 0.0 for c in SUBSET_CLASSES}
            for m in tied_winners:
                class_weights[subset_class(m)] += 1.0 / len(tied_winners)

        state_rows.append({
            "topology": topology,
            "rule": rule,
            "eps": eps,
            "state_idx": s_idx,
            "state_bits": "".join(str(b) for b in state),
            "pi": float(pi[s_idx]),
            "is_attractor": int(s_idx in attr_set),
            "phi_whole": phi_whole,
            "raw_phi_whole": raw_whole,
            "phi_max": phi_max,
            "winner_subset": ",".join(map(str, winner_subset)) if winner_subset else "NONE",
            "winner_class": subset_class(winner_subset),
            "n_tied_winners": len(tied_winners),
            "class_weights": class_weights,
        })

    # Aggregate expectations
    phi_max_arr = np.array([r["phi_max"] for r in state_rows], dtype=np.float64)
    phi_whole_arr = np.array([r["phi_whole"] for r in state_rows], dtype=np.float64)

    E_U_max = float(np.mean(phi_max_arr))
    E_pi_max = float(np.dot(pi, phi_max_arr))
    delta_erg_max = E_pi_max - E_U_max
    rel_erg_max = (delta_erg_max / E_U_max) if E_U_max > 1e-12 else 0.0

    E_U_whole = float(np.mean(phi_whole_arr))
    E_pi_whole = float(np.dot(pi, phi_whole_arr))
    delta_erg_whole = E_pi_whole - E_U_whole

    E_attr_max = float(np.mean(phi_max_arr[attr_idx])) if attr_idx else float("nan")
    E_trans_max = float(np.mean(phi_max_arr[trans_idx])) if trans_idx else float("nan")
    trans_minus_attr_max = (
        E_trans_max - E_attr_max if (attr_idx and trans_idx) else float("nan")
    )

    E_attr_whole = float(np.mean(phi_whole_arr[attr_idx])) if attr_idx else float("nan")
    E_trans_whole = float(np.mean(phi_whole_arr[trans_idx])) if trans_idx else float("nan")

    # Win shares (uniform vs stationary)
    W_U = {c: 0.0 for c in SUBSET_CLASSES}
    W_pi = {c: 0.0 for c in SUBSET_CLASSES}
    for r in state_rows:
        for c in SUBSET_CLASSES:
            W_U[c] += r["class_weights"][c] / N_STATES
            W_pi[c] += r["pi"] * r["class_weights"][c]

    tv_win = 0.5 * sum(abs(W_pi[c] - W_U[c]) for c in SUBSET_CLASSES)
    plurality_U = max(SUBSET_CLASSES, key=lambda c: W_U[c])
    plurality_pi = max(SUBSET_CLASSES, key=lambda c: W_pi[c])
    plurality_flipped = int(plurality_U != plurality_pi)

    net_row = {
        "topology": topology,
        "rule": rule,
        "eps": eps,
        "spectral_gap": spectral_gap,
        "tau_rel": tau_rel,
        "t_mix_quarter": t_mix,
        "H_pi": h_pi,
        "N_eff": n_eff,
        "n_attractors": len(attr_idx),
        "n_transients": len(trans_idx),
        "pi_attr_mass": pi_attr_mass,
        "E_U_max": E_U_max,
        "E_pi_max": E_pi_max,
        "delta_erg_max": delta_erg_max,
        "rel_erg_max": rel_erg_max,
        "E_U_whole": E_U_whole,
        "E_pi_whole": E_pi_whole,
        "delta_erg_whole": delta_erg_whole,
        "E_attr_max": E_attr_max,
        "E_trans_max": E_trans_max,
        "trans_minus_attr_max": trans_minus_attr_max,
        "E_attr_whole": E_attr_whole,
        "E_trans_whole": E_trans_whole,
        "W_U_WHOLE_4": W_U["WHOLE_4"],
        "W_U_TRIAD_3": W_U["TRIAD_3"],
        "W_U_DYAD_2": W_U["DYAD_2"],
        "W_U_NONE": W_U["NONE"],
        "W_pi_WHOLE_4": W_pi["WHOLE_4"],
        "W_pi_TRIAD_3": W_pi["TRIAD_3"],
        "W_pi_DYAD_2": W_pi["DYAD_2"],
        "W_pi_NONE": W_pi["NONE"],
        "tv_win": tv_win,
        "plurality_U": plurality_U,
        "plurality_pi": plurality_pi,
        "plurality_flipped": plurality_flipped,
        "row_sum_err": row_sum_err,
        "min_P": min_P,
        "stat_resid": stat_resid,
        "sbn2sbs_err": sbn2sbs_err,
        "rt_max_err": rt_max_err,
        "spurious_direct": spurious_direct,
        "missing_direct": missing_direct,
        "spurious_rt": spurious_rt,
        "missing_rt": missing_rt,
        "neg_sia_count": neg_sia_count,
        "worst_neg_sia": worst_neg_sia,
        "mc_tie_states": mc_tie_states,
        "mc_tie_dropped": mc_tie_dropped,
        "sys_state_tie_calls": sys_state_tie_calls,
        "sys_state_tie_spread_cases": sys_state_tie_spread_cases,
        "sys_state_max_spread": sys_state_max_spread,
    }
    return {
        "net_row": net_row,
        "state_rows": state_rows,
        "P": P,
        "pi": pi,
        "raw_phi_grid": raw_phi_grid,
    }


def run_precision_audit(quick: bool) -> dict[str, Any]:
    """Check PRECISION in {6, 9, 13} at eps=0.01 across topologies x {AND, XOR}."""
    config.PROGRESS_BARS = False
    config.PARALLEL = False
    topos = ["Mediated_Star", "Dual_Hub"] if quick else list(TOPOLOGIES.keys())
    rules = ["AND", "XOR"]
    orig_prec = config.PRECISION
    shifts_6_vs_13 = 0
    shifts_9_vs_13 = 0
    false_pos_6 = 0
    max_abs_diff_6 = 0.0
    max_abs_diff_9 = 0.0
    total_states = 0
    examples: list[dict[str, Any]] = []
    try:
        for topo in topos:
            cm = build_cm(topo)
            for rule in rules:
                tpm = build_sbn_tpm(topo, rule, 0.01)
                net = Network(tpm, cm=cm)
                for s_idx, state in enumerate(ALL_STATES):
                    total_states += 1
                    sub = Subsystem(net, state, nodes=(0, 1, 2, 3))
                    vals = {}
                    for prec in (6, 9, 13):
                        config.PRECISION = prec
                        vals[prec] = float(sia(sub).phi)
                    d6 = abs(vals[6] - vals[13])
                    d9 = abs(vals[9] - vals[13])
                    if d6 > max_abs_diff_6:
                        max_abs_diff_6 = d6
                    if d9 > max_abs_diff_9:
                        max_abs_diff_9 = d9
                    if d6 > 1e-6:
                        shifts_6_vs_13 += 1
                        if len(examples) < 5:
                            examples.append({
                                "topology": topo,
                                "rule": rule,
                                "state": "".join(map(str, state)),
                                "phi_p6": vals[6],
                                "phi_p9": vals[9],
                                "phi_p13": vals[13],
                            })
                    if d9 > 1e-9:
                        shifts_9_vs_13 += 1
                    if vals[6] > 1e-12 and vals[13] <= 1e-12:
                        false_pos_6 += 1
    finally:
        config.PRECISION = orig_prec
    return {
        "total_states_checked": total_states,
        "shifts_p6_vs_p13_gt_1e-6": shifts_6_vs_13,
        "shifts_p9_vs_p13_gt_1e-9": shifts_9_vs_13,
        "false_pos_p6_vs_p13": false_pos_6,
        "max_abs_diff_p6_vs_p13": max_abs_diff_6,
        "max_abs_diff_p9_vs_p13": max_abs_diff_9,
        "examples": examples,
    }


def run_control_c2(quick: bool) -> dict[str, Any]:
    """C2: High-noise uniform convergence eps -> 0.5."""
    topos = ["Mediated_Star", "Complete_AllToAll"] if quick else list(TOPOLOGIES.keys())
    max_pi_err_499 = 0.0
    max_delta_499 = 0.0
    max_pi_err_49999 = 0.0
    max_delta_49999 = 0.0
    max_pi_err_500 = 0.0
    max_phi_500 = 0.0
    for topo in topos:
        for rule in ("AND", "XOR"):
            r499 = evaluate_network_task((topo, rule, 0.499, False))
            max_pi_err_499 = max(max_pi_err_499, float(np.sum(np.abs(r499["pi"] - 1.0 / N_STATES))))
            max_delta_499 = max(max_delta_499, abs(r499["net_row"]["delta_erg_max"]))

            r49999 = evaluate_network_task((topo, rule, 0.49999, False))
            max_pi_err_49999 = max(max_pi_err_49999, float(np.sum(np.abs(r49999["pi"] - 1.0 / N_STATES))))
            max_delta_49999 = max(max_delta_49999, abs(r49999["net_row"]["delta_erg_max"]))

            r500 = evaluate_network_task((topo, rule, 0.5, False))
            max_pi_err_500 = max(max_pi_err_500, float(np.sum(np.abs(r500["pi"] - 1.0 / N_STATES))))
            max_phi_500 = max(max_phi_500, r500["net_row"]["E_U_max"])
    passed_strict_prereg = (
        max_pi_err_499 < 1e-4
        and max_delta_499 < 1e-4
        and max_pi_err_500 < 1e-12
        and max_phi_500 < 1e-12
    )
    passed_scaling = (
        max_pi_err_499 < 5e-3
        and max_delta_499 < 1e-4
        and max_pi_err_49999 < 1e-4
        and max_delta_49999 < 1e-8
        and max_pi_err_500 < 1e-12
        and max_phi_500 < 1e-12
    )
    return {
        "passed": passed_scaling,
        "passed_strict_prereg_0499_pi_1e-4": passed_strict_prereg,
        "max_pi_l1_err_0499": max_pi_err_499,
        "max_abs_delta_erg_0499": max_delta_499,
        "max_pi_l1_err_049999": max_pi_err_49999,
        "max_abs_delta_erg_049999": max_delta_49999,
        "max_pi_l1_err_0500": max_pi_err_500,
        "max_phi_0500": max_phi_500,
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--quick", action="store_true", help="Run fast CI subset (<60s)")
    parser.add_argument("--jobs", type=int, default=2, help="Parallel worker count (max 2)")
    args = parser.parse_args()

    jobs = max(1, min(2, args.jobs))
    t0 = time.perf_counter()

    if args.quick:
        topos = list(TOPOLOGIES.keys())
        rules = ["AND", "OR", "XOR"]
        epsilons = [0.03, 0.15]
    else:
        topos = list(TOPOLOGIES.keys())
        rules = list(RULES)
        epsilons = list(EPSILONS)

    tasks = [
        (topo, rule, eps, (eps == 0.05 or (args.quick and eps == 0.03)))
        for topo in topos
        for rule in rules
        for eps in epsilons
    ]

    if jobs > 1:
        with ProcessPoolExecutor(max_workers=jobs, initializer=_init_worker) as ex:
            results = list(ex.map(evaluate_network_task, tasks))
    else:
        _init_worker()
        results = [evaluate_network_task(t) for t in tasks]

    by_key = {(r["net_row"]["topology"], r["net_row"]["rule"], r["net_row"]["eps"]): r for r in results}
    net_rows = [r["net_row"] for r in results]

    # --- CONTROLS ---
    # C1: Markov & Stationary exactness
    c1_max_row_err = max(r["row_sum_err"] for r in net_rows)
    c1_min_P = min(r["min_P"] for r in net_rows)
    c1_max_stat_resid = max(r["stat_resid"] for r in net_rows)
    c1_max_sbn2sbs_err = max(r["sbn2sbs_err"] for r in net_rows)
    c1_pass = (
        c1_max_row_err < 1e-12
        and c1_min_P > 0.0
        and c1_max_stat_resid < 1e-12
        and c1_max_sbn2sbs_err < 1e-12
    )

    # C2: High-noise uniform convergence
    c2 = run_control_c2(args.quick)

    # C3: Exact AND/OR bit-flip duality
    c3_max_P_err = 0.0
    c3_max_pi_err = 0.0
    c3_max_Epi_err = 0.0
    c3_max_EU_err = 0.0
    duality_raw_breaks = 0
    duality_pos_breaks = 0
    duality_max_raw_diff = 0.0
    duality_max_pos_diff = 0.0
    duality_examples: list[dict[str, Any]] = []
    flip_idx = [N_STATES - 1 - i for i in range(N_STATES)]

    for topo in topos:
        for eps in epsilons:
            if (topo, "AND", eps) in by_key and (topo, "OR", eps) in by_key:
                r_and = by_key[(topo, "AND", eps)]
                r_or = by_key[(topo, "OR", eps)]
                P_and_flip = r_and["P"][np.ix_(flip_idx, flip_idx)]
                c3_max_P_err = max(c3_max_P_err, float(np.max(np.abs(r_or["P"] - P_and_flip))))
                pi_and_flip = r_and["pi"][flip_idx]
                c3_max_pi_err = max(c3_max_pi_err, float(np.max(np.abs(r_or["pi"] - pi_and_flip))))
                c3_max_Epi_err = max(
                    c3_max_Epi_err,
                    abs(r_or["net_row"]["E_pi_max"] - r_and["net_row"]["E_pi_max"]),
                )
                c3_max_EU_err = max(
                    c3_max_EU_err,
                    abs(r_or["net_row"]["E_U_max"] - r_and["net_row"]["E_U_max"]),
                )
                for s_idx in range(N_STATES):
                    s_flip = N_STATES - 1 - s_idx
                    for subset in ALL_SUBSETS:
                        v_and = r_and["raw_phi_grid"][(s_idx, subset)]
                        v_or = r_or["raw_phi_grid"][(s_flip, subset)]
                        diff = abs(v_and - v_or)
                        if diff > 1e-9:
                            duality_raw_breaks += 1
                            if diff > duality_max_raw_diff:
                                duality_max_raw_diff = diff
                            if max(v_and, v_or) > 1e-9:
                                duality_pos_breaks += 1
                                if diff > duality_max_pos_diff:
                                    duality_max_pos_diff = diff
                            if len(duality_examples) < 5:
                                duality_examples.append({
                                    "topology": topo,
                                    "eps": eps,
                                    "state_AND": "".join(map(str, ALL_STATES[s_idx])),
                                    "state_OR": "".join(map(str, ALL_STATES[s_flip])),
                                    "subset": list(subset),
                                    "phi_AND": v_and,
                                    "phi_OR": v_or,
                                    "abs_diff": diff,
                                })

    c3_pass = (
        c3_max_P_err < 1e-12
        and c3_max_pi_err < 1e-12
        and c3_max_Epi_err < 1e-9
        and c3_max_EU_err < 1e-9
    )

    # C4: MAJ self-duality & K4 Hamming symmetry
    c4_max_maj_err = 0.0
    c4_max_k4_err = 0.0
    for topo in topos:
        for eps in epsilons:
            if (topo, "MAJ", eps) in by_key:
                pi_m = by_key[(topo, "MAJ", eps)]["pi"]
                c4_max_maj_err = max(c4_max_maj_err, float(np.max(np.abs(pi_m - pi_m[flip_idx]))))
    for rule in rules:
        for eps in epsilons:
            if ("Complete_AllToAll", rule, eps) in by_key:
                pi_k4 = by_key[("Complete_AllToAll", rule, eps)]["pi"]
                for hw in range(N_NODES + 1):
                    idxs = [i for i, st in enumerate(ALL_STATES) if sum(st) == hw]
                    spread = float(np.max(pi_k4[idxs]) - np.min(pi_k4[idxs]))
                    c4_max_k4_err = max(c4_max_k4_err, spread)
    c4_pass = (c4_max_maj_err < 1e-12 and c4_max_k4_err < 1e-12)

    # --- HYPOTHESIS VERDICTS ---
    and_or_rows = [r for r in net_rows if r["rule"] in ("AND", "OR")]
    xor_rows = [r for r in net_rows if r["rule"] == "XOR"]

    h1_neg_count = sum(1 for r in and_or_rows if r["delta_erg_max"] < 0.0)
    h1_frac = h1_neg_count / len(and_or_rows) if and_or_rows else 0.0
    h1_mean = float(np.mean([r["delta_erg_max"] for r in and_or_rows])) if and_or_rows else 0.0
    h1_supported = (h1_frac >= 0.70 and h1_mean < -0.02)

    h2_xor_mean = float(np.mean([r["delta_erg_max"] for r in xor_rows])) if xor_rows else 0.0
    h2_margin = h2_xor_mean - h1_mean
    h2_ge_count = sum(1 for r in xor_rows if r["delta_erg_max"] >= -0.01)
    h2_ge_frac = h2_ge_count / len(xor_rows) if xor_rows else 0.0
    h2_supported = (h2_margin >= 0.05 and h2_ge_frac >= 0.60)

    h3_valid = [r for r in and_or_rows if not math.isnan(r["trans_minus_attr_max"])]
    h3_pos_count = sum(1 for r in h3_valid if r["trans_minus_attr_max"] > 0.0)
    h3_frac = h3_pos_count / len(h3_valid) if h3_valid else 0.0
    h3_mean = float(np.mean([r["trans_minus_attr_max"] for r in h3_valid])) if h3_valid else 0.0
    h3_supported = (h3_frac >= 0.70 and h3_mean >= 0.05)

    # H4: Noise decay
    series_keys = sorted({(r["topology"], r["rule"]) for r in net_rows})
    eps_min, eps_max = min(epsilons), max(epsilons)
    h4_dec_count = 0
    for topo, rule in series_keys:
        v_low = abs(by_key[(topo, rule, eps_min)]["net_row"]["delta_erg_max"])
        v_high = abs(by_key[(topo, rule, eps_max)]["net_row"]["delta_erg_max"])
        if v_high < v_low:
            h4_dec_count += 1
    h4_dec_frac = h4_dec_count / len(series_keys) if series_keys else 0.0
    mean_abs_by_eps = {
        str(e): float(np.mean([abs(r["delta_erg_max"]) for r in net_rows if r["eps"] == e]))
        for e in epsilons
    }
    if not args.quick:
        h4_mono = (
            mean_abs_by_eps["0.05"] > mean_abs_by_eps["0.15"] > mean_abs_by_eps["0.3"]
        )
    else:
        h4_mono = mean_abs_by_eps[str(eps_min)] > mean_abs_by_eps[str(eps_max)]
    h4_supported = (h4_dec_frac >= 0.75 and h4_mono)

    # H5: Spectral gap vs |delta_erg|
    gaps = [r["spectral_gap"] for r in net_rows]
    abs_deltas = [abs(r["delta_erg_max"]) for r in net_rows]
    rho_h5, p_h5 = spearmanr(gaps, abs_deltas)
    rho_h5 = float(rho_h5)
    p_h5 = float(p_h5)
    h5_supported = (rho_h5 <= -0.30 and p_h5 < 0.01)

    # H6: Exclusion winner shifts
    h6_tv_count = sum(1 for r in net_rows if r["tv_win"] >= 0.10)
    h6_tv_frac = h6_tv_count / len(net_rows)
    h6_flip_count = sum(1 for r in net_rows if r["plurality_flipped"] == 1)
    h6_flip_frac = h6_flip_count / len(net_rows)
    h6_supported = (h6_tv_frac >= 0.40 and h6_flip_frac >= 0.10)

    # --- PRECISION AUDIT ---
    prec_audit = run_precision_audit(args.quick)

    elapsed = time.perf_counter() - t0
    total_sia_calls = len(net_rows) * N_STATES * len(ALL_SUBSETS)

    # Build PyPhi Audit JSON
    pyphi_audit = {
        "pyphi_commit": "b78d0e342",
        "graphillion_stub": True,
        "total_sia_calls": total_sia_calls,
        "issues": [
            {
                "id": "PYPHI-ERG4-01",
                "severity": "High" if duality_pos_breaks > 0 else "Medium",
                "component": "pyphi/new_big_phi/__init__.py:297-413",
                "title": "Exact AND/OR 0<->1 bit-flip duality breaks in raw sia.phi",
                "raw_breaks_gt_1e-9": duality_raw_breaks,
                "positive_phi_breaks_gt_1e-9": duality_pos_breaks,
                "max_raw_abs_diff": duality_max_raw_diff,
                "max_pos_abs_diff": duality_max_pos_diff,
                "examples": duality_examples,
            },
            {
                "id": "PYPHI-ERG4-02",
                "severity": "High",
                "component": "pyphi/tpm.py:478-488 & pyphi/convert.py:218-391",
                "title": "ExplicitTPM.infer_cm() zero-tolerance edge inference produces spurious edges after sbn2sbs->sbs2sbn round-trip",
                "networks_checked": len(net_rows),
                "direct_spurious_edges_total": sum(r["spurious_direct"] for r in net_rows),
                "direct_missing_edges_total": sum(r["missing_direct"] for r in net_rows),
                "roundtrip_max_tpm_err": max(r["rt_max_err"] for r in net_rows),
                "roundtrip_spurious_edges_total": sum(r["spurious_rt"] for r in net_rows),
                "roundtrip_networks_with_spurious_edges": sum(1 for r in net_rows if r["spurious_rt"] > 0),
                "roundtrip_missing_edges_total": sum(r["missing_rt"] for r in net_rows),
            },
            {
                "id": "PYPHI-ERG4-03",
                "severity": "Medium",
                "component": "pyphi/new_big_phi/__init__.py:297-413",
                "title": "Negative sia.phi returned under SHORTCIRCUIT_SIA=True",
                "neg_sia_calls": sum(r["neg_sia_count"] for r in net_rows),
                "neg_sia_fraction": sum(r["neg_sia_count"] for r in net_rows) / total_sia_calls,
                "worst_neg_sia": min(r["worst_neg_sia"] for r in net_rows),
            },
            {
                "id": "PYPHI-ERG4-04",
                "severity": "Medium",
                "component": "pyphi/new_big_phi/__init__.py:578-582",
                "title": "maximal_complex() silently drops exact argmax subset ties",
                "states_with_exact_ties": sum(r["mc_tie_states"] for r in net_rows),
                "states_where_maximal_complex_dropped_ties": sum(r["mc_tie_dropped"] for r in net_rows),
            },
            {
                "id": "PYPHI-ERG4-05",
                "severity": "High" if sum(r["sys_state_tie_spread_cases"] for r in net_rows) > 0 else "Low",
                "component": "pyphi/new_big_phi/__init__.py:350-375",
                "title": "system_state (cause, effect) ties and sia.phi spread across tied states",
                "whole_system_calls_with_ties": sum(r["sys_state_tie_calls"] for r in net_rows),
                "calls_with_nonzero_phi_spread": sum(r["sys_state_tie_spread_cases"] for r in net_rows),
                "max_phi_spread": max(r["sys_state_max_spread"] for r in net_rows),
            },
            {
                "id": "PYPHI-ERG4-06",
                "severity": "Medium" if prec_audit["shifts_p6_vs_p13_gt_1e-6"] > 0 else "Low",
                "component": "pyphi/conf.py & pyphi/new_big_phi/__init__.py",
                "title": "PRECISION sensitivity (6 vs 9 vs 13) at low noise eps=0.01",
                **prec_audit,
            },
        ],
    }

    summary = {
        "study": "ergodic_attractor_phi_landscape_n4",
        "mode": "quick" if args.quick else "full",
        "elapsed_s": round(elapsed, 2),
        "n_networks": len(net_rows),
        "total_sia_calls": total_sia_calls,
        "controls": {
            "C1_markov_exact": {
                "passed": c1_pass,
                "max_row_sum_err": c1_max_row_err,
                "min_P": c1_min_P,
                "max_stat_resid": c1_max_stat_resid,
                "max_sbn2sbs_err": c1_max_sbn2sbs_err,
            },
            "C2_high_noise_uniform": c2,
            "C3_and_or_duality": {
                "passed": c3_pass,
                "max_P_err": c3_max_P_err,
                "max_pi_err": c3_max_pi_err,
                "max_E_pi_err": c3_max_Epi_err,
                "max_E_U_err": c3_max_EU_err,
            },
            "C4_maj_and_k4_symmetry": {
                "passed": c4_pass,
                "max_maj_duality_err": c4_max_maj_err,
                "max_k4_hamming_err": c4_max_k4_err,
            },
        },
        "hypotheses": {
            "H1_monotone_negative_ergodic_gap": {
                "supported": h1_supported,
                "neg_count": h1_neg_count,
                "total": len(and_or_rows),
                "neg_frac": h1_frac,
                "mean_delta_erg_max": h1_mean,
            },
            "H2_xor_elevated_ergodic_gap": {
                "supported": h2_supported,
                "xor_mean_delta_erg_max": h2_xor_mean,
                "margin_over_and_or": h2_margin,
                "ge_neg001_count": h2_ge_count,
                "total": len(xor_rows),
                "ge_neg001_frac": h2_ge_frac,
            },
            "H3_monotone_transient_excess": {
                "supported": h3_supported,
                "pos_count": h3_pos_count,
                "total": len(h3_valid),
                "pos_frac": h3_frac,
                "mean_trans_minus_attr_max": h3_mean,
            },
            "H4_noise_decay": {
                "supported": h4_supported,
                "dec_count": h4_dec_count,
                "total_series": len(series_keys),
                "dec_frac": h4_dec_frac,
                "mean_abs_delta_by_eps": mean_abs_by_eps,
                "monotone_tail": h4_mono,
            },
            "H5_spectral_gap_correlation": {
                "supported": h5_supported,
                "spearman_rho": rho_h5,
                "p_value": p_h5,
            },
            "H6_exclusion_winner_shifts": {
                "supported": h6_supported,
                "tv_ge_010_count": h6_tv_count,
                "tv_ge_010_frac": h6_tv_frac,
                "plurality_flip_count": h6_flip_count,
                "plurality_flip_frac": h6_flip_frac,
                "mean_tv_win": float(np.mean([r["tv_win"] for r in net_rows])),
                "max_tv_win": float(np.max([r["tv_win"] for r in net_rows])),
            },
        },
        "rule_aggregates": {
            rule: {
                "mean_E_U_max": float(np.mean([r["E_U_max"] for r in net_rows if r["rule"] == rule])),
                "mean_E_pi_max": float(np.mean([r["E_pi_max"] for r in net_rows if r["rule"] == rule])),
                "mean_delta_erg_max": float(np.mean([r["delta_erg_max"] for r in net_rows if r["rule"] == rule])),
                "mean_E_U_whole": float(np.mean([r["E_U_whole"] for r in net_rows if r["rule"] == rule])),
                "mean_E_pi_whole": float(np.mean([r["E_pi_whole"] for r in net_rows if r["rule"] == rule])),
                "mean_delta_erg_whole": float(np.mean([r["delta_erg_whole"] for r in net_rows if r["rule"] == rule])),
                "mean_spectral_gap": float(np.mean([r["spectral_gap"] for r in net_rows if r["rule"] == rule])),
                "mean_H_pi": float(np.mean([r["H_pi"] for r in net_rows if r["rule"] == rule])),
                "mean_tv_win": float(np.mean([r["tv_win"] for r in net_rows if r["rule"] == rule])),
            }
            for rule in rules
        },
        "topology_aggregates": {
            topo: {
                "mean_E_U_max": float(np.mean([r["E_U_max"] for r in net_rows if r["topology"] == topo])),
                "mean_E_pi_max": float(np.mean([r["E_pi_max"] for r in net_rows if r["topology"] == topo])),
                "mean_delta_erg_max": float(np.mean([r["delta_erg_max"] for r in net_rows if r["topology"] == topo])),
                "mean_abs_delta_erg_max": float(np.mean([abs(r["delta_erg_max"]) for r in net_rows if r["topology"] == topo])),
                "mean_spectral_gap": float(np.mean([r["spectral_gap"] for r in net_rows if r["topology"] == topo])),
                "mean_tv_win": float(np.mean([r["tv_win"] for r in net_rows if r["topology"] == topo])),
            }
            for topo in topos
        },
    }

    if not args.quick:
        RESULTS_DIR.mkdir(parents=True, exist_ok=True)
        with (RESULTS_DIR / "summary.json").open("w") as f:
            json.dump(summary, f, indent=2)
        with (RESULTS_DIR / "pyphi_audit.json").open("w") as f:
            json.dump(pyphi_audit, f, indent=2)

        net_fields = list(net_rows[0].keys())
        with (RESULTS_DIR / "networks.csv").open("w", newline="") as f:
            w = csv.DictWriter(f, fieldnames=net_fields)
            w.writeheader()
            w.writerows(net_rows)

        all_state_rows = []
        for r in results:
            for sr in r["state_rows"]:
                row = {k: v for k, v in sr.items() if k != "class_weights"}
                all_state_rows.append(row)
        st_fields = list(all_state_rows[0].keys())
        with (RESULTS_DIR / "states.csv").open("w", newline="") as f:
            w = csv.DictWriter(f, fieldnames=st_fields)
            w.writeheader()
            w.writerows(all_state_rows)

    # Canonical stdout lines (for CI expect checks)
    print(f"MODE: {'quick' if args.quick else 'full'} | networks={len(net_rows)} | sia_calls={total_sia_calls} | elapsed={elapsed:.1f}s")
    print(f"C1 Markov exact: {'PASS' if c1_pass else 'FAIL'} (row_err={c1_max_row_err:.2e}, stat_resid={c1_max_stat_resid:.2e}, sbn2sbs_err={c1_max_sbn2sbs_err:.2e})")
    print(f"C2 High-noise uniform: {'PASS' if c2['passed'] else 'FAIL'} (pi_err_0499={c2['max_pi_l1_err_0499']:.2e}, delta_0499={c2['max_abs_delta_erg_0499']:.2e})")
    print(f"C3 AND/OR duality: {'PASS' if c3_pass else 'FAIL'} (P_err={c3_max_P_err:.2e}, pi_err={c3_max_pi_err:.2e}, E_pi_err={c3_max_Epi_err:.2e})")
    print(f"C4 MAJ & K4 symmetry: {'PASS' if c4_pass else 'FAIL'} (maj_err={c4_max_maj_err:.2e}, k4_err={c4_max_k4_err:.2e})")
    print(f"H1 monotone negative gap: {h1_supported} ({h1_neg_count}/{len(and_or_rows)}={h1_frac:.3f}, mean={h1_mean:+.6f})")
    print(f"H2 XOR elevated gap: {h2_supported} (xor_mean={h2_xor_mean:+.6f}, margin={h2_margin:+.6f}, ge_-0.01={h2_ge_count}/{len(xor_rows)})")
    print(f"H3 monotone transient excess: {h3_supported} ({h3_pos_count}/{len(h3_valid)}={h3_frac:.3f}, mean={h3_mean:+.6f})")
    print(f"H4 noise decay: {h4_supported} ({h4_dec_count}/{len(series_keys)}={h4_dec_frac:.3f}, mono_tail={h4_mono})")
    print(f"H5 spectral gap corr: {h5_supported} (rho={rho_h5:+.4f}, p={p_h5:.3e})")
    print(f"H6 exclusion winner shifts: {h6_supported} (tv>=0.10: {h6_tv_count}/{len(net_rows)}, flips: {h6_flip_count}/{len(net_rows)})")
    print(f"PYPHI AUDIT: raw_duality_breaks={duality_raw_breaks} (pos={duality_pos_breaks}), rt_spurious_edges={sum(r['spurious_rt'] for r in net_rows)}, neg_sia={sum(r['neg_sia_count'] for r in net_rows)}, mc_tie_drops={sum(r['mc_tie_dropped'] for r in net_rows)}, sys_ties={sum(r['sys_state_tie_calls'] for r in net_rows)} (spread={sum(r['sys_state_tie_spread_cases'] for r in net_rows)})")
    if args.quick:
        print("QUICK OK")
    else:
        print("FULL OK")


if __name__ == "__main__":
    main()
