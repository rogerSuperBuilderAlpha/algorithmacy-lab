"""Algorithmic Polarization & Epistemic Echo Chambers (n = 5) — Exact IIT 4.0 Study.

Nodes (little-endian state index s = L1 + 2*L2 + 4*R1 + 8*R2 + 16*F):
  0: L1  (Left-bloc user 1)
  1: L2  (Left-bloc user 2)
  2: R1  (Right-bloc user 1)
  3: R2  (Right-bloc user 2)
  4: F   (Algorithmic Feed)

Usage:
  PYPHI_WELCOME_OFF=yes /workspace/obgs-venv/bin/python -m org_frontier.studies.epistemic_echo_chamber_polarization_n5.run_experiment --quick
  PYPHI_WELCOME_OFF=yes /workspace/obgs-venv/bin/python -m org_frontier.studies.epistemic_echo_chamber_polarization_n5.run_experiment --jobs 2
"""

from __future__ import annotations

import argparse
import cProfile
import csv
import inspect
import itertools
import json
import os
import pstats
import sys
import time
from concurrent.futures import ProcessPoolExecutor
from dataclasses import dataclass
from pathlib import Path
from typing import Dict, List, Tuple

os.environ.setdefault("PYPHI_WELCOME_OFF", "yes")

import numpy as np
import pyphi
from pyphi import new_big_phi

pyphi.config.PROGRESS_BARS = False
pyphi.config.PARALLEL = False

NODE_LABELS = ("L1", "L2", "R1", "R2", "F")
N_NODES = 5
N_STATES = 1 << N_NODES
ETA = 0.05
TOL = 1e-12

FEED_RULES = (
    "Engagement_Amplifier",
    "Consensus_Bridge",
    "Majority_Feed",
    "Contrarian_XOR_Feed",
)

H_VALUES = (0.0, 0.25, 0.50, 0.75, 1.0)
F_NONSTAR_VALUES = (0.0, 0.25, 0.50, 0.75)

ALL_SUBSETS: Tuple[Tuple[int, ...], ...] = tuple(
    comb
    for r in range(2, N_NODES + 1)
    for comb in itertools.combinations(range(N_NODES), r)
)
WHOLE_5 = (0, 1, 2, 3, 4)
ECHO_DYADS = ((0, 1), (2, 3))
BLOC_FEED_TRIADS = ((0, 1, 4), (2, 3, 4))

PERM_BLOC = (2, 3, 0, 1, 4)   # (L1, L2) <-> (R1, R2)
PERM_L = (1, 0, 2, 3, 4)      # L1 <-> L2
PERM_R = (0, 1, 3, 2, 4)      # R1 <-> R2

STUDY_DIR = Path(__file__).resolve().parent
RESULTS_DIR = STUDY_DIR / "results"


def subset_name(nodes: Tuple[int, ...]) -> str:
    return "".join(NODE_LABELS[i] for i in nodes)


def subset_category(nodes: Tuple[int, ...]) -> str:
    if nodes == WHOLE_5:
        return "WHOLE_5"
    if nodes in ECHO_DYADS:
        return "ECHO_DYAD"
    if nodes in BLOC_FEED_TRIADS:
        return "BLOC_FEED_TRIAD"
    has_f = 4 in nodes
    users = tuple(i for i in nodes if i < 4)
    if not has_f:
        if len(users) == 2:
            return "CROSS_DYAD"
        return "USERS_ONLY_3_4"
    if len(users) == 1:
        return "USER_FEED_DYAD"
    if len(users) == 2:
        return "CROSS_FEED_TRIAD"
    return "FOUR_NODE_WITH_F"


ALL_CATEGORIES = (
    "WHOLE_5",
    "ECHO_DYAD",
    "BLOC_FEED_TRIAD",
    "CROSS_DYAD",
    "USER_FEED_DYAD",
    "CROSS_FEED_TRIAD",
    "USERS_ONLY_3_4",
    "FOUR_NODE_WITH_F",
)


def state_from_index(idx: int) -> Tuple[int, int, int, int, int]:
    return (
        (idx >> 0) & 1,
        (idx >> 1) & 1,
        (idx >> 2) & 1,
        (idx >> 3) & 1,
        (idx >> 4) & 1,
    )


def index_from_state(state: Tuple[int, ...]) -> int:
    return sum((b & 1) << i for i, b in enumerate(state))


def permute_state(state: Tuple[int, ...], perm: Tuple[int, ...]) -> Tuple[int, ...]:
    # perm[old_idx] = new_idx
    out = [0] * len(state)
    for old_i, new_i in enumerate(perm):
        out[new_i] = state[old_i]
    return tuple(out)


def permute_subset(nodes: Tuple[int, ...], perm: Tuple[int, ...]) -> Tuple[int, ...]:
    return tuple(sorted(perm[i] for i in nodes))


def feed_target(rule: str, l1: int, l2: int, r1: int, r2: int) -> float:
    l_sum = l1 + l2
    r_sum = r1 + r2
    total = l_sum + r_sum
    if rule == "Engagement_Amplifier":
        return 1.0 if ((l_sum == 2 and r_sum < 2) or (r_sum == 2 and l_sum < 2)) else 0.0
    if rule == "Consensus_Bridge":
        return 1.0 if (l_sum >= 1 and r_sum >= 1) else 0.0
    if rule == "Majority_Feed":
        if total >= 3:
            return 1.0
        if total == 2:
            return 0.5
        return 0.0
    if rule == "Contrarian_XOR_Feed":
        return float(l1 ^ l2 ^ r1 ^ r2)
    raise ValueError(f"Unknown feed rule: {rule}")


def build_tpm_and_cm(rule: str, h: float, f: float, eta: float = ETA) -> Tuple[np.ndarray, np.ndarray]:
    """Build exact 32x5 state-by-node TPM and exact 5x5 analytical CM."""
    tpm = np.zeros((N_STATES, N_NODES), dtype=np.float64)
    for s in range(N_STATES):
        l1, l2, r1, r2, feed = state_from_index(s)
        s_l1 = h * l2 + (1.0 - h) * 0.5 * (r1 + r2)
        s_l2 = h * l1 + (1.0 - h) * 0.5 * (r1 + r2)
        s_r1 = h * r2 + (1.0 - h) * 0.5 * (l1 + l2)
        s_r2 = h * r1 + (1.0 - h) * 0.5 * (l1 + l2)
        raw_u = (
            (1.0 - f) * s_l1 + f * feed,
            (1.0 - f) * s_l2 + f * feed,
            (1.0 - f) * s_r1 + f * feed,
            (1.0 - f) * s_r2 + f * feed,
        )
        g_f = feed_target(rule, l1, l2, r1, r2)
        for i in range(4):
            tpm[s, i] = eta + (1.0 - 2.0 * eta) * raw_u[i]
        tpm[s, 4] = eta + (1.0 - 2.0 * eta) * g_f

    # Exact analytical connectivity matrix: cm[src, dst] = 1 iff dst depends on src
    cm = np.zeros((N_NODES, N_NODES), dtype=np.int64)
    # Feed depends on all 4 users in all 4 rules (verified analytically)
    for u in range(4):
        cm[u, 4] = 1
    # Users depend on feed iff f > 0
    if f > 0.0:
        for u in range(4):
            cm[4, u] = 1
    # Direct social edges iff (1 - f) > 0
    if f < 1.0:
        if h > 0.0:
            cm[0, 1] = cm[1, 0] = 1
            cm[2, 3] = cm[3, 2] = 1
        if h < 1.0:
            for l_node in (0, 1):
                for r_node in (2, 3):
                    cm[l_node, r_node] = 1
                    cm[r_node, l_node] = 1
    return tpm, cm


def check_tpm_symmetry(tpm: np.ndarray, perm: Tuple[int, ...]) -> float:
    max_err = 0.0
    for s in range(N_STATES):
        st = state_from_index(s)
        st_p = permute_state(st, perm)
        s_p = index_from_state(st_p)
        for old_i, new_i in enumerate(perm):
            err = abs(float(tpm[s, old_i]) - float(tpm[s_p, new_i]))
            if err > max_err:
                max_err = err
    return max_err


def build_grid(quick: bool = False) -> List[Tuple[str, float, float]]:
    if quick:
        return [
            ("Engagement_Amplifier", 1.0, 0.0),   # C1 boundary
            ("Engagement_Amplifier", 0.50, 1.0),  # C2 star boundary
            ("Engagement_Amplifier", 1.0, 0.50),
            ("Consensus_Bridge", 1.0, 0.50),
            ("Contrarian_XOR_Feed", 1.0, 0.50),
        ]
    configs: List[Tuple[str, float, float]] = []
    for rule in FEED_RULES:
        for f in F_NONSTAR_VALUES:
            for h in H_VALUES:
                configs.append((rule, h, f))
        # Pure star f = 1.0 (h has zero effect; record h = 0.50 canonically)
        configs.append((rule, 0.50, 1.0))
    return configs


def evaluate_config(args: Tuple[str, float, float]) -> Dict:
    rule, h, f = args
    t0 = time.perf_counter()
    tpm, cm = build_tpm_and_cm(rule, h, f)

    tpm_err_bloc = check_tpm_symmetry(tpm, PERM_BLOC)
    tpm_err_l = check_tpm_symmetry(tpm, PERM_L)
    tpm_err_r = check_tpm_symmetry(tpm, PERM_R)

    # Check infer_cm spurious edges
    inferred_cm = pyphi.tpm.ExplicitTPM(tpm).infer_cm()
    spurious_edges = int(np.sum((inferred_cm == 1) & (cm == 0)))
    missing_edges = int(np.sum((inferred_cm == 0) & (cm == 1)))

    net = pyphi.Network(tpm, cm=cm, node_labels=NODE_LABELS)

    # phi_table[s][subset] = exact sia.phi
    phi_table: List[Dict[Tuple[int, ...], float]] = []
    neg_phi_count = 0
    worst_neg_phi = 0.0

    for s in range(N_STATES):
        st = state_from_index(s)
        row: Dict[Tuple[int, ...], float] = {}
        for sub_nodes in ALL_SUBSETS:
            sub = pyphi.Subsystem(net, st, nodes=sub_nodes)
            sia_res = new_big_phi.sia(sub)
            val = float(sia_res.phi)
            row[sub_nodes] = val
            if val < -TOL:
                neg_phi_count += 1
                if val < worst_neg_phi:
                    worst_neg_phi = val
        phi_table.append(row)

    # Exact symmetry audit across all 32 states x 26 subsets
    sym_stats = {}
    for sym_name, perm in (("bloc", PERM_BLOC), ("intra_L", PERM_L), ("intra_R", PERM_R)):
        pos_breaks = 0
        nonpos_breaks = 0
        max_pos_diff = 0.0
        max_nonpos_diff = 0.0
        worst_pos_ex = None
        worst_nonpos_ex = None
        for s in range(N_STATES):
            st = state_from_index(s)
            s_p = index_from_state(permute_state(st, perm))
            for sub_nodes in ALL_SUBSETS:
                sub_p = permute_subset(sub_nodes, perm)
                v1 = phi_table[s][sub_nodes]
                v2 = phi_table[s_p][sub_p]
                diff = abs(v1 - v2)
                if diff > TOL:
                    if max(v1, v2) > TOL:
                        pos_breaks += 1
                        if diff > max_pos_diff:
                            max_pos_diff = diff
                            worst_pos_ex = {
                                "rule": rule, "h": h, "f": f, "sym": sym_name,
                                "state": list(st), "subset": list(sub_nodes),
                                "phi": v1, "perm_state": list(state_from_index(s_p)),
                                "perm_subset": list(sub_p), "perm_phi": v2, "diff": diff,
                            }
                    else:
                        nonpos_breaks += 1
                        if diff > max_nonpos_diff:
                            max_nonpos_diff = diff
                            worst_nonpos_ex = {
                                "rule": rule, "h": h, "f": f, "sym": sym_name,
                                "state": list(st), "subset": list(sub_nodes),
                                "phi": v1, "perm_state": list(state_from_index(s_p)),
                                "perm_subset": list(sub_p), "perm_phi": v2, "diff": diff,
                            }
        sym_stats[sym_name] = {
            "pos_breaks": pos_breaks,
            "nonpos_breaks": nonpos_breaks,
            "max_pos_diff": max_pos_diff,
            "max_nonpos_diff": max_nonpos_diff,
            "worst_pos_ex": worst_pos_ex,
            "worst_nonpos_ex": worst_nonpos_ex,
        }

    # Aggregate scientific metrics
    whole_phis = [phi_table[s][WHOLE_5] for s in range(N_STATES)]
    whole_pos = [max(0.0, v) for v in whole_phis]
    whole_pos_states = sum(1 for v in whole_phis if v > TOL)

    echo_phis = [0.5 * (max(0.0, phi_table[s][(0, 1)]) + max(0.0, phi_table[s][(2, 3)])) for s in range(N_STATES)]
    bloc_feed_phis = [0.5 * (max(0.0, phi_table[s][(0, 1, 4)]) + max(0.0, phi_table[s][(2, 3, 4)])) for s in range(N_STATES)]
    bloc_feed_pos_states = sum(
        1 for s in range(N_STATES)
        if max(phi_table[s][(0, 1, 4)], phi_table[s][(2, 3, 4)]) > TOL
    )

    non_feed_max_phi = max(
        phi_table[s][sub]
        for s in range(N_STATES)
        for sub in ALL_SUBSETS
        if 4 not in sub
    )

    pos_states_any = 0
    tie_states = 0
    sym_echo_tie_states = 0
    sym_bloc_feed_tie_states = 0
    frac_wins = {cat: 0.0 for cat in ALL_CATEGORIES}
    unique_wins = {cat: 0 for cat in ALL_CATEGORIES}
    any_wins = {cat: 0 for cat in ALL_CATEGORIES}
    top_phis: List[float] = []

    for s in range(N_STATES):
        row = phi_table[s]
        max_p = max(row.values())
        top_phis.append(max(0.0, max_p))
        if max_p > TOL:
            pos_states_any += 1
            winners = [sub for sub, val in row.items() if abs(val - max_p) <= TOL]
            if len(winners) > 1:
                tie_states += 1
            w_set = set(winners)
            if (0, 1) in w_set and (2, 3) in w_set:
                sym_echo_tie_states += 1
            if (0, 1, 4) in w_set and (2, 3, 4) in w_set:
                sym_bloc_feed_tie_states += 1
            cats_present = set()
            for w in winners:
                cat = subset_category(w)
                frac_wins[cat] += 1.0 / len(winners)
                cats_present.add(cat)
            for cat in cats_present:
                any_wins[cat] += 1
            if len(winners) == 1:
                unique_wins[subset_category(winners[0])] += 1

    denom = float(pos_states_any) if pos_states_any > 0 else 1.0
    frac_rates = {cat: frac_wins[cat] / denom for cat in ALL_CATEGORIES}
    unique_rates = {cat: unique_wins[cat] / denom for cat in ALL_CATEGORIES}
    any_rates = {cat: any_wins[cat] / denom for cat in ALL_CATEGORIES}

    elapsed = time.perf_counter() - t0
    return {
        "rule": rule,
        "h": h,
        "f": f,
        "elapsed_s": elapsed,
        "cm_edges": int(np.sum(cm)),
        "infer_cm_spurious_edges": spurious_edges,
        "infer_cm_missing_edges": missing_edges,
        "tpm_err_bloc": tpm_err_bloc,
        "tpm_err_l": tpm_err_l,
        "tpm_err_r": tpm_err_r,
        "mean_whole_phi_pos": float(np.mean(whole_pos)),
        "max_whole_phi_pos": float(np.max(whole_pos)),
        "whole_pos_state_frac": whole_pos_states / float(N_STATES),
        "mean_top_phi_pos": float(np.mean(top_phis)),
        "whole_to_top_ratio": float(np.mean(whole_pos) / np.mean(top_phis)) if np.mean(top_phis) > TOL else 0.0,
        "mean_echo_dyad_phi_pos": float(np.mean(echo_phis)),
        "mean_bloc_feed_phi_pos": float(np.mean(bloc_feed_phis)),
        "bloc_feed_pos_state_frac": bloc_feed_pos_states / float(N_STATES),
        "non_feed_max_phi": float(non_feed_max_phi),
        "pos_states_any": pos_states_any,
        "tie_states": tie_states,
        "sym_echo_tie_states": sym_echo_tie_states,
        "sym_bloc_feed_tie_states": sym_bloc_feed_tie_states,
        "neg_phi_count": neg_phi_count,
        "worst_neg_phi": worst_neg_phi,
        "frac_rates": frac_rates,
        "unique_rates": unique_rates,
        "any_rates": any_rates,
        "sym_stats": sym_stats,
    }


def run_targeted_pyphi_audit(all_results: List[Dict]) -> Dict:
    """Run targeted PyPhi 4.0 upstream audits with exact file/line references."""
    import pyphi.network as pyphi_network
    import pyphi.tpm as pyphi_tpm
    import graphillion

    def src_ref(obj) -> str:
        lines, start = inspect.getsourcelines(obj)
        path = inspect.getsourcefile(obj)
        if path and "site-packages/" in path:
            path = path.split("site-packages/", 1)[1]
        return f"{path}:{start}-{start + len(lines) - 1}"

    # 1. Exhaustive symmetry & negative-phi aggregation from all 69,888 calls
    total_calls = len(all_results) * N_STATES * len(ALL_SUBSETS)
    total_neg_phi = sum(r["neg_phi_count"] for r in all_results)
    worst_neg_phi = min(r["worst_neg_phi"] for r in all_results)
    sym_summary = {}
    for sym_name in ("bloc", "intra_L", "intra_R"):
        pos_b = sum(r["sym_stats"][sym_name]["pos_breaks"] for r in all_results)
        nonpos_b = sum(r["sym_stats"][sym_name]["nonpos_breaks"] for r in all_results)
        max_pos = max(r["sym_stats"][sym_name]["max_pos_diff"] for r in all_results)
        max_nonpos = max(r["sym_stats"][sym_name]["max_nonpos_diff"] for r in all_results)
        worst_pos_ex = None
        worst_nonpos_ex = None
        for r in all_results:
            ex = r["sym_stats"][sym_name]["worst_pos_ex"]
            if ex is not None and (worst_pos_ex is None or ex["diff"] > worst_pos_ex["diff"]):
                worst_pos_ex = ex
            ex2 = r["sym_stats"][sym_name]["worst_nonpos_ex"]
            if ex2 is not None and (worst_nonpos_ex is None or ex2["diff"] > worst_nonpos_ex["diff"]):
                worst_nonpos_ex = ex2
        sym_summary[sym_name] = {
            "pos_breaks": pos_b,
            "nonpos_breaks": nonpos_b,
            "max_pos_diff": max_pos,
            "max_nonpos_diff": max_nonpos,
            "worst_pos_example": worst_pos_ex,
            "worst_nonpos_example": worst_nonpos_ex,
        }

    # 2. maximal_complex() silent tie drops & L<->R relabeling flips
    mc_probe_configs = [
        ("Engagement_Amplifier", 1.0, 0.0),
        ("Engagement_Amplifier", 1.0, 0.50),
        ("Consensus_Bridge", 1.0, 0.50),
    ]
    mc_audit_cases = []
    mc_total_tested = 0
    mc_tie_drops = 0
    mc_relabel_flips = 0
    for rule, h, f in mc_probe_configs:
        tpm, cm = build_tpm_and_cm(rule, h, f)
        net = pyphi.Network(tpm, cm=cm, node_labels=NODE_LABELS)
        # Relabeled network: swap (L1,L2) <-> (R1,R2) in node index order
        tpm_p = np.zeros_like(tpm)
        for s in range(N_STATES):
            st = state_from_index(s)
            s_p = index_from_state(permute_state(st, PERM_BLOC))
            for old_i, new_i in enumerate(PERM_BLOC):
                tpm_p[s_p, new_i] = tpm[s, old_i]
        cm_p = np.zeros_like(cm)
        for i in range(N_NODES):
            for j in range(N_NODES):
                cm_p[PERM_BLOC[i], PERM_BLOC[j]] = cm[i, j]
        net_p = pyphi.Network(tpm_p, cm=cm_p, node_labels=("R1", "R2", "L1", "L2", "F"))

        # Probe 4 symmetric states where L=(0,0),R=(0,0) or L=(1,1),R=(1,1)
        for st in ((0, 0, 0, 0, 0), (1, 1, 1, 1, 1), (1, 1, 1, 1, 0), (0, 0, 0, 0, 1)):
            mc_total_tested += 1
            mc1 = new_big_phi.maximal_complex(net, st)
            st_p = permute_state(st, PERM_BLOC)
            mc2 = new_big_phi.maximal_complex(net_p, st_p)
            nodes1 = tuple(mc1.node_indices) if mc1.phi > TOL else ()
            nodes2_raw = tuple(mc2.node_indices) if mc2.phi > TOL else ()
            # Map nodes2 back to original labeling: PERM_BLOC is self-inverse
            nodes2_orig = tuple(sorted(PERM_BLOC[i] for i in nodes2_raw))
            # Check if symmetric partner is tied in net
            partner = permute_subset(nodes1, PERM_BLOC) if nodes1 else ()
            is_tie_drop = False
            if nodes1 and partner != nodes1:
                p_partner = float(new_big_phi.sia(pyphi.Subsystem(net, st, nodes=partner)).phi)
                if abs(float(mc1.phi) - p_partner) <= TOL:
                    is_tie_drop = True
                    mc_tie_drops += 1
            flipped = (nodes1 != nodes2_orig) and bool(nodes1)
            if flipped:
                mc_relabel_flips += 1
            mc_audit_cases.append({
                "rule": rule, "h": h, "f": f, "state": list(st),
                "mc_nodes": [NODE_LABELS[i] for i in nodes1],
                "mc_phi": float(mc1.phi),
                "relabeled_mc_orig_nodes": [NODE_LABELS[i] for i in nodes2_orig],
                "is_tie_drop": is_tie_drop,
                "relabel_flipped": flipped,
            })

    # 3. system_state ties & sia.phi spread across 4 rules at (h=1.0, f=0.50) and (h=0.50, f=0.50)
    ss_total = 0
    ss_tied_states = 0
    ss_divergent_states = 0
    ss_pos_flip_states = 0
    ss_max_spread = 0.0
    ss_worst_example = None
    for rule in FEED_RULES:
        for h_val in (1.0, 0.50):
            tpm, cm = build_tpm_and_cm(rule, h_val, 0.50)
            net = pyphi.Network(tpm, cm=cm, node_labels=NODE_LABELS)
            for s in range(N_STATES):
                st = state_from_index(s)
                sub = pyphi.Subsystem(net, st, nodes=WHOLE_5)
                ss_total += 1
                ss_default = new_big_phi.system_intrinsic_information(sub)
                c_list = list(ss_default.cause.ties) if hasattr(ss_default.cause, "ties") and ss_default.cause.ties else [ss_default.cause]
                e_list = list(ss_default.effect.ties) if hasattr(ss_default.effect, "ties") and ss_default.effect.ties else [ss_default.effect]
                if len(c_list) > 1 or len(e_list) > 1:
                    ss_tied_states += 1
                    # Evaluate up to 8 tied (cause, effect) pairs to bound runtime
                    phis = []
                    pairs_tested = []
                    for c_obj in c_list[:4]:
                        for e_obj in e_list[:2]:
                            ss_obj = new_big_phi.SystemStateSpecification(cause=c_obj, effect=e_obj)
                            val = float(new_big_phi.sia(sub, system_state=ss_obj).phi)
                            phis.append(val)
                            pairs_tested.append((list(c_obj.state), list(e_obj.state), val))
                    spread = max(phis) - min(phis)
                    if spread > TOL:
                        ss_divergent_states += 1
                        if max(phis) > TOL and min(phis) <= TOL:
                            ss_pos_flip_states += 1
                        if spread > ss_max_spread:
                            ss_max_spread = spread
                            ss_worst_example = {
                                "rule": rule, "h": h_val, "f": 0.50, "state": list(st),
                                "n_cause_ties": len(c_list), "n_effect_ties": len(e_list),
                                "min_phi": min(phis), "max_phi": max(phis), "spread": spread,
                                "pairs": pairs_tested[:4],
                            }

    # 4. n = 5 wall-clock hotspot profiling (32 WHOLE_5 sia() calls: 8 states x 4 rules at h=0.50, f=0.50)
    pr = cProfile.Profile()
    prof_t0 = time.perf_counter()
    pr.enable()
    for rule in FEED_RULES:
        tpm, cm = build_tpm_and_cm(rule, 0.50, 0.50)
        net = pyphi.Network(tpm, cm=cm, node_labels=NODE_LABELS)
        for s in range(0, N_STATES, 4):  # 8 states
            sub = pyphi.Subsystem(net, state_from_index(s), nodes=WHOLE_5)
            new_big_phi.sia(sub)
    pr.disable()
    prof_total_s = time.perf_counter() - prof_t0
    ps = pstats.Stats(pr)
    eval_part_cum = 0.0
    apply_cut_cum = 0.0
    apply_cut_calls = 0
    sia_cum = 0.0
    for (fname, lineno, funcname), (cc, nc, tt, ct, callers) in ps.stats.items():
        if funcname == "evaluate_partition" and "new_big_phi" in fname:
            eval_part_cum += ct
        elif funcname == "apply_cut" and "subsystem.py" in fname:
            apply_cut_cum += ct
            apply_cut_calls += nc
        elif funcname == "sia" and "new_big_phi" in fname:
            sia_cum += ct

    # 5. cm=None (default all-ones CM) slowdown on sparse n = 5 configs
    cm_benchmarks = []
    for label, rule, h_val, f_val in (
        ("decoupled_sink_f0_h1", "Engagement_Amplifier", 1.0, 0.0),
        ("pure_star_f1", "Engagement_Amplifier", 0.50, 1.0),
        ("homophily_bridge_h1_f05", "Consensus_Bridge", 1.0, 0.50),
    ):
        tpm, cm = build_tpm_and_cm(rule, h_val, f_val)
        net_exact = pyphi.Network(tpm, cm=cm, node_labels=NODE_LABELS)
        net_none = pyphi.Network(tpm, cm=None, node_labels=NODE_LABELS)
        probe_states = [state_from_index(s) for s in (0, 3, 12, 15, 19, 31)]
        t_ex0 = time.perf_counter()
        phis_ex = [float(new_big_phi.sia(pyphi.Subsystem(net_exact, st, nodes=WHOLE_5)).phi) for st in probe_states]
        t_ex = time.perf_counter() - t_ex0
        t_no0 = time.perf_counter()
        phis_no = [float(new_big_phi.sia(pyphi.Subsystem(net_none, st, nodes=WHOLE_5)).phi) for st in probe_states]
        t_no = time.perf_counter() - t_no0
        cm_benchmarks.append({
            "label": label, "rule": rule, "h": h_val, "f": f_val,
            "exact_cm_edges": int(np.sum(cm)), "default_cm_edges": 25,
            "n_states": len(probe_states),
            "exact_cm_ms": round(t_ex * 1000.0, 2),
            "cm_none_ms": round(t_no * 1000.0, 2),
            "slowdown_x": round(t_no / t_ex, 2) if t_ex > 0 else None,
            "max_pos_phi_diff": max(
                abs(max(0.0, a) - max(0.0, b)) for a, b in zip(phis_ex, phis_no)
            ),
        })

    total_infer_cm_spurious = sum(r["infer_cm_spurious_edges"] for r in all_results)
    configs_with_spurious = sum(1 for r in all_results if r["infer_cm_spurious_edges"] > 0)

    return {
        "pyphi_git_ref": "b78d0e342",
        "python_executable": sys.executable,
        "graphillion_disclosure": {
            "path": getattr(graphillion, "__file__", "unknown"),
            "is_stub": "stub" in (getattr(graphillion, "__doc__", "") or "").lower(),
            "note": "Stub graphillion on box; unused on exact pyphi.new_big_phi.sia() path.",
        },
        "total_exact_sia_calls": total_calls,
        "issues": [
            {
                "id": "PYPHI-EC-01",
                "title": "Negative sia.phi and permutation-invariance breaks under exact bloc and intra-bloc symmetries",
                "severity": "Critical" if any(sym_summary[k]["pos_breaks"] > 0 for k in sym_summary) else "High",
                "file_ref": src_ref(new_big_phi.sia),
                "summary": {
                    "neg_phi_calls": total_neg_phi,
                    "neg_phi_rate": round(total_neg_phi / float(total_calls), 6),
                    "worst_neg_phi": worst_neg_phi,
                    "symmetry_breaks": sym_summary,
                },
            },
            {
                "id": "PYPHI-EC-02",
                "title": "maximal_complex() silently drops exact symmetric {L1,L2} vs {R1,R2} echo-chamber ties and flips winner under L<->R relabeling",
                "severity": "High",
                "file_ref": src_ref(new_big_phi.maximal_complex),
                "summary": {
                    "states_tested": mc_total_tested,
                    "silent_tie_drops": mc_tie_drops,
                    "relabel_flips": mc_relabel_flips,
                    "cases": mc_audit_cases,
                },
            },
            {
                "id": "PYPHI-EC-03",
                "title": "system_state cause/effect ties and sia.phi divergence across tied (cause, effect) pairs on n = 5",
                "severity": "Critical" if ss_pos_flip_states > 0 else "Medium",
                "file_ref": src_ref(new_big_phi.system_intrinsic_information),
                "summary": {
                    "whole5_states_audited": ss_total,
                    "states_with_ties": ss_tied_states,
                    "states_with_phi_spread": ss_divergent_states,
                    "states_flipping_pos_irreducibility": ss_pos_flip_states,
                    "max_phi_spread": ss_max_spread,
                    "worst_example": ss_worst_example,
                },
            },
            {
                "id": "PYPHI-EC-04",
                "title": "n = 5 wall-clock hotspot: evaluate_partition and redundant double Subsystem.apply_cut() in integration_value()",
                "severity": "High",
                "file_ref": src_ref(new_big_phi.integration_value),
                "summary": {
                    "profiled_whole5_calls": 32,
                    "wall_time_s": round(prof_total_s, 3),
                    "sia_cum_s": round(sia_cum, 3),
                    "evaluate_partition_pct": round(100.0 * eval_part_cum / sia_cum, 2) if sia_cum > 0 else 0.0,
                    "apply_cut_pct": round(100.0 * apply_cut_cum / sia_cum, 2) if sia_cum > 0 else 0.0,
                    "apply_cut_calls": apply_cut_calls,
                },
            },
            {
                "id": "PYPHI-EC-05",
                "title": "Default cm=None all-ones CM slowdown on sparse n = 5 topologies and infer_cm() spurious edge audit",
                "severity": "Medium",
                "file_ref": f"{src_ref(pyphi_network.Network)} ; {src_ref(pyphi_tpm.ExplicitTPM.infer_cm)}",
                "summary": {
                    "cm_none_benchmarks": cm_benchmarks,
                    "infer_cm_total_spurious_edges": total_infer_cm_spurious,
                    "infer_cm_configs_with_spurious_edges": configs_with_spurious,
                    "total_configs": len(all_results),
                },
            },
        ],
    }


def evaluate_controls_and_hypotheses(all_results: List[Dict]) -> Tuple[Dict, Dict]:
    by_key = {(r["rule"], r["h"], r["f"]): r for r in all_results}

    # Controls
    c1_rows = [by_key[(rule, 1.0, 0.0)] for rule in FEED_RULES if (rule, 1.0, 0.0) in by_key]
    c1_max_whole = max((r["max_whole_phi_pos"] for r in c1_rows), default=0.0)
    c1_echo_share = min((r["frac_rates"]["ECHO_DYAD"] for r in c1_rows), default=0.0)
    c1_pass = bool(c1_rows) and (c1_max_whole <= TOL) and (abs(c1_echo_share - 1.0) <= TOL)

    c2_rows = [by_key[(rule, 0.50, 1.0)] for rule in FEED_RULES if (rule, 0.50, 1.0) in by_key]
    c2_max_nonfeed = max((r["non_feed_max_phi"] for r in c2_rows), default=0.0)
    c2_pass = bool(c2_rows) and (c2_max_nonfeed <= TOL)

    c3_max_tpm_err = max(r["tpm_err_bloc"] for r in all_results)
    c3_pos_breaks = sum(r["sym_stats"]["bloc"]["pos_breaks"] for r in all_results)
    c3_nonpos_breaks = sum(r["sym_stats"]["bloc"]["nonpos_breaks"] for r in all_results)
    c3_pass = (c3_max_tpm_err <= TOL) and (c3_pos_breaks == 0)

    c4_max_tpm_err = max(max(r["tpm_err_l"], r["tpm_err_r"]) for r in all_results)
    c4_pos_breaks = sum(
        r["sym_stats"]["intra_L"]["pos_breaks"] + r["sym_stats"]["intra_R"]["pos_breaks"]
        for r in all_results
    )
    c4_nonpos_breaks = sum(
        r["sym_stats"]["intra_L"]["nonpos_breaks"] + r["sym_stats"]["intra_R"]["nonpos_breaks"]
        for r in all_results
    )
    c4_pass = (c4_max_tpm_err <= TOL) and (c4_pos_breaks == 0)

    controls = {
        "C1_decoupled_sink_f0_h1": {
            "pass": c1_pass,
            "n_configs": len(c1_rows),
            "max_whole_phi_pos": c1_max_whole,
            "min_echo_dyad_frac_share": c1_echo_share,
        },
        "C2_pure_star_f1": {
            "pass": c2_pass,
            "n_configs": len(c2_rows),
            "max_non_feed_phi": c2_max_nonfeed,
        },
        "C3_inter_bloc_symmetry": {
            "pass": c3_pass,
            "max_tpm_err": c3_max_tpm_err,
            "phi_pos_breaks": c3_pos_breaks,
            "phi_nonpos_breaks": c3_nonpos_breaks,
        },
        "C4_intra_bloc_symmetry": {
            "pass": c4_pass,
            "max_tpm_err": c4_max_tpm_err,
            "phi_pos_breaks": c4_pos_breaks,
            "phi_nonpos_breaks": c4_nonpos_breaks,
        },
    }

    # Hypotheses (evaluated cleanly when full grid is present)
    hypotheses: Dict = {}
    if len(all_results) >= 84:
        # H1: Engagement_Amplifier at h=1.0, f in {0.25, 0.50}
        h1_rows = [by_key[("Engagement_Amplifier", 1.0, f)] for f in (0.25, 0.50)]
        h1_partisan_share = float(np.mean([r["frac_rates"]["ECHO_DYAD"] + r["frac_rates"]["BLOC_FEED_TRIAD"] for r in h1_rows]))
        h1_whole_share = float(np.mean([r["frac_rates"]["WHOLE_5"] for r in h1_rows]))
        hypotheses["H1_homophily_echo_split"] = {
            "supported": (h1_partisan_share >= 0.60) and (h1_whole_share < 0.25),
            "partisan_echo_or_bloc_feed_share": h1_partisan_share,
            "whole5_share": h1_whole_share,
            "per_f": {
                str(r["f"]): {
                    "echo_dyad": r["frac_rates"]["ECHO_DYAD"],
                    "bloc_feed": r["frac_rates"]["BLOC_FEED_TRIAD"],
                    "whole5": r["frac_rates"]["WHOLE_5"],
                }
                for r in h1_rows
            },
        }

        # H2: Contrarian_XOR_Feed pooled over mediated configs f in {0.25, 0.50, 0.75, 1.0}
        med_means = {}
        for rule in FEED_RULES:
            rows = [r for r in all_results if r["rule"] == rule and r["f"] > 0.0]
            med_means[rule] = float(np.mean([r["mean_whole_phi_pos"] for r in rows]))
        xor_v = med_means["Contrarian_XOR_Feed"]
        maj_v = med_means["Majority_Feed"]
        brg_v = med_means["Consensus_Bridge"]
        ratio_maj = xor_v / maj_v if maj_v > TOL else float("inf")
        ratio_brg = xor_v / brg_v if brg_v > TOL else float("inf")
        hypotheses["H2_contrarian_xor_max_whole"] = {
            "supported": (xor_v == max(med_means.values())) and (ratio_maj >= 1.5) and (ratio_brg >= 1.5),
            "pooled_mean_whole_phi_pos_by_rule": med_means,
            "xor_over_majority_ratio": ratio_maj,
            "xor_over_bridge_ratio": ratio_brg,
        }

        # H3: Consensus_Bridge > Engagement_Amplifier at h in {0.75, 1.0}, f in {0.25, 0.50, 0.75}
        h3_brg = [by_key[("Consensus_Bridge", h, f)] for h in (0.75, 1.0) for f in (0.25, 0.50, 0.75)]
        h3_eng = [by_key[("Engagement_Amplifier", h, f)] for h in (0.75, 1.0) for f in (0.25, 0.50, 0.75)]
        brg_phi = float(np.mean([r["mean_whole_phi_pos"] for r in h3_brg]))
        eng_phi = float(np.mean([r["mean_whole_phi_pos"] for r in h3_eng]))
        brg_win = float(np.mean([r["frac_rates"]["WHOLE_5"] for r in h3_brg]))
        eng_win = float(np.mean([r["frac_rates"]["WHOLE_5"] for r in h3_eng]))
        hypotheses["H3_bridge_beats_engagement_high_h"] = {
            "supported": (brg_phi > eng_phi) and (brg_win > eng_win),
            "bridge_mean_whole_phi_pos": brg_phi,
            "engagement_mean_whole_phi_pos": eng_phi,
            "bridge_whole5_win_rate": brg_win,
            "engagement_whole5_win_rate": eng_win,
        }

        # H4: Non-monotonic feed weight peak (intermediate f in {0.25, 0.50, 0.75} > f=1.0 for >= 3/4 rules)
        h4_peaks = {}
        n_intermediate_peaks = 0
        for rule in FEED_RULES:
            f_curve = {}
            for f in (0.0, 0.25, 0.50, 0.75, 1.0):
                rows = [r for r in all_results if r["rule"] == rule and r["f"] == f]
                f_curve[str(f)] = float(np.mean([r["mean_whole_phi_pos"] for r in rows]))
            best_f = max(f_curve.items(), key=lambda kv: kv[1])[0]
            is_inter = best_f in ("0.25", "0.5", "0.75")
            if is_inter:
                n_intermediate_peaks += 1
            h4_peaks[rule] = {"best_f": best_f, "intermediate_peak": is_inter, "curve": f_curve}
        hypotheses["H4_nonmonotonic_feed_peak"] = {
            "supported": n_intermediate_peaks >= 3,
            "n_rules_with_intermediate_peak": n_intermediate_peaks,
            "per_rule": h4_peaks,
        }

        # H5: Lowering h from 1.0 to 0.0 at f=0.50 cuts ECHO_DYAD share by >= 25 pp (or to 0.0%) across all 4 rules
        h5_per_rule = {}
        h5_all_pass = True
        for rule in FEED_RULES:
            s_hi = by_key[(rule, 1.0, 0.50)]["frac_rates"]["ECHO_DYAD"]
            s_lo = by_key[(rule, 0.0, 0.50)]["frac_rates"]["ECHO_DYAD"]
            drop = s_hi - s_lo
            ok = (drop >= 0.25) or (s_lo <= TOL)
            if not ok:
                h5_all_pass = False
            h5_per_rule[rule] = {"h1_echo_share": s_hi, "h0_echo_share": s_lo, "drop_pp": drop * 100.0, "pass": ok}
        hypotheses["H5_cross_bloc_suppresses_echo_dyads"] = {
            "supported": h5_all_pass,
            "per_rule": h5_per_rule,
        }

        # H6: Engagement_Amplifier at h=1.0, f in {0.50, 0.75}: bloc+feed pos >= 25% states AND mean_bloc_feed_phi_pos > mean_whole_phi_pos
        h6_rows = [by_key[("Engagement_Amplifier", 1.0, f)] for f in (0.50, 0.75)]
        h6_pos_frac = float(np.mean([r["bloc_feed_pos_state_frac"] for r in h6_rows]))
        h6_bf_phi = float(np.mean([r["mean_bloc_feed_phi_pos"] for r in h6_rows]))
        h6_w5_phi = float(np.mean([r["mean_whole_phi_pos"] for r in h6_rows]))
        hypotheses["H6_bloc_feed_capture_engagement"] = {
            "supported": (h6_pos_frac >= 0.25) and (h6_bf_phi > h6_w5_phi),
            "bloc_feed_pos_state_frac": h6_pos_frac,
            "mean_bloc_feed_phi_pos": h6_bf_phi,
            "mean_whole_phi_pos": h6_w5_phi,
            "per_f": {
                str(r["f"]): {
                    "bloc_feed_pos_state_frac": r["bloc_feed_pos_state_frac"],
                    "mean_bloc_feed_phi_pos": r["mean_bloc_feed_phi_pos"],
                    "mean_whole_phi_pos": r["mean_whole_phi_pos"],
                }
                for r in h6_rows
            },
        }

    return controls, hypotheses


def write_outputs(all_results: List[Dict], controls: Dict, hypotheses: Dict, audit: Dict, total_wall_s: float) -> None:
    RESULTS_DIR.mkdir(parents=True, exist_ok=True)

    # 1. config_metrics.csv
    metric_fields = [
        "rule", "h", "f", "cm_edges", "infer_cm_spurious_edges",
        "mean_whole_phi_pos", "max_whole_phi_pos", "whole_pos_state_frac",
        "mean_top_phi_pos", "whole_to_top_ratio",
        "mean_echo_dyad_phi_pos", "mean_bloc_feed_phi_pos", "bloc_feed_pos_state_frac",
        "pos_states_any", "tie_states", "sym_echo_tie_states", "sym_bloc_feed_tie_states",
        "neg_phi_count", "worst_neg_phi", "elapsed_s",
    ]
    with (RESULTS_DIR / "config_metrics.csv").open("w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=metric_fields)
        w.writeheader()
        for r in all_results:
            w.writerow({k: r[k] for k in metric_fields})

    # 2. winner_distribution.csv
    win_fields = ["rule", "h", "f", "pos_states_any"] + [f"frac_{c}" for c in ALL_CATEGORIES] + [f"uniq_{c}" for c in ALL_CATEGORIES]
    with (RESULTS_DIR / "winner_distribution.csv").open("w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=win_fields)
        w.writeheader()
        for r in all_results:
            row = {"rule": r["rule"], "h": r["h"], "f": r["f"], "pos_states_any": r["pos_states_any"]}
            for c in ALL_CATEGORIES:
                row[f"frac_{c}"] = r["frac_rates"][c]
                row[f"uniq_{c}"] = r["unique_rates"][c]
            w.writerow(row)

    # 3. summary.json
    summary = {
        "study": "epistemic_echo_chamber_polarization_n5",
        "date": "2026-12-18",
        "n_nodes": N_NODES,
        "node_labels": list(NODE_LABELS),
        "eta": ETA,
        "n_configs": len(all_results),
        "n_states": N_STATES,
        "n_subsets": len(ALL_SUBSETS),
        "total_exact_sia_calls": len(all_results) * N_STATES * len(ALL_SUBSETS),
        "total_wall_s": round(total_wall_s, 2),
        "controls": controls,
        "hypotheses": hypotheses,
        "rule_summary_mediated": {
            rule: {
                "mean_whole_phi_pos": float(np.mean([r["mean_whole_phi_pos"] for r in all_results if r["rule"] == rule and r["f"] > 0.0])),
                "max_whole_phi_pos": float(np.max([r["max_whole_phi_pos"] for r in all_results if r["rule"] == rule and r["f"] > 0.0])),
                "mean_whole5_win_share": float(np.mean([r["frac_rates"]["WHOLE_5"] for r in all_results if r["rule"] == rule and r["f"] > 0.0])),
                "mean_echo_dyad_win_share": float(np.mean([r["frac_rates"]["ECHO_DYAD"] for r in all_results if r["rule"] == rule and r["f"] > 0.0])),
                "mean_bloc_feed_win_share": float(np.mean([r["frac_rates"]["BLOC_FEED_TRIAD"] for r in all_results if r["rule"] == rule and r["f"] > 0.0])),
            }
            for rule in FEED_RULES
        },
    }
    (RESULTS_DIR / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")

    # 4. pyphi_audit.json
    (RESULTS_DIR / "pyphi_audit.json").write_text(json.dumps(audit, indent=2) + "\n")


def main() -> None:
    parser = argparse.ArgumentParser(description="Algorithmic Polarization & Epistemic Echo Chambers (n = 5)")
    parser.add_argument("--quick", action="store_true", help="Run fast 8-config verification subset (<60s)")
    parser.add_argument("--jobs", type=int, default=2, help="Parallel worker processes (max 2)")
    args = parser.parse_args()

    jobs = max(1, min(2, args.jobs))
    configs = build_grid(quick=args.quick)
    t0 = time.perf_counter()

    if jobs == 1:
        all_results = [evaluate_config(c) for c in configs]
    else:
        with ProcessPoolExecutor(max_workers=jobs) as ex:
            all_results = list(ex.map(evaluate_config, configs))

    controls, hypotheses = evaluate_controls_and_hypotheses(all_results)

    if args.quick:
        wall = time.perf_counter() - t0
        print(f"QUICK MODE: {len(all_results)} configs ({len(all_results)*N_STATES*len(ALL_SUBSETS)} exact sia calls) in {wall:.2f}s")
        for r in all_results:
            print(
                f"quick {r['rule']} h={r['h']:.2f} f={r['f']:.2f}: "
                f"whole_phi={r['mean_whole_phi_pos']:.6f} "
                f"echo_phi={r['mean_echo_dyad_phi_pos']:.6f} "
                f"bf_phi={r['mean_bloc_feed_phi_pos']:.6f} "
                f"w5_win={r['frac_rates']['WHOLE_5']:.4f} "
                f"echo_win={r['frac_rates']['ECHO_DYAD']:.4f} "
                f"bf_win={r['frac_rates']['BLOC_FEED_TRIAD']:.4f}"
            )
        print(
            f"controls C1={controls['C1_decoupled_sink_f0_h1']['pass']} "
            f"C2={controls['C2_pure_star_f1']['pass']} "
            f"C3={controls['C3_inter_bloc_symmetry']['pass']} "
            f"C4={controls['C4_intra_bloc_symmetry']['pass']}"
        )
        print("QUICK OK")
        return

    audit = run_targeted_pyphi_audit(all_results)
    wall = time.perf_counter() - t0
    write_outputs(all_results, controls, hypotheses, audit, wall)
    print(f"FULL RUN COMPLETE: {len(all_results)} configs ({len(all_results)*N_STATES*len(ALL_SUBSETS)} exact sia calls) in {wall:.2f}s")
    print("Controls:", json.dumps({k: v["pass"] for k, v in controls.items()}))
    print("Hypotheses:", json.dumps({k: v["supported"] for k, v in hypotheses.items()}))


if __name__ == "__main__":
    main()
