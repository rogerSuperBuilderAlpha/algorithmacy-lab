#!/usr/bin/env python3
"""Algorithmic Delegation: Principal-Agent-Algorithm-Monitor (n = 4) IIT-4.0 Study.

Nodes: Pr (0), Ag (1), Al (2), Mo (3).
Evaluates exact IIT-4.0 whole-system sia across all 16 states x 11 subsets (|S| >= 2)
and runs an exhaustive PyPhi 4.0 upstream issue audit.
"""

from __future__ import annotations

import argparse
import csv
import itertools
import json
import multiprocessing
import os
import pickle
import sys
import time
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
from typing import Any

os.environ.setdefault("PYPHI_WELCOME_OFF", "yes")

import numpy as np
import pyphi
from pyphi import config, convert, new_big_phi
from pyphi.exceptions import StateUnreachableError
from pyphi.network import Network
from pyphi.subsystem import Subsystem
from pyphi.tpm import ExplicitTPM

# Ensure deterministic, single-threaded per-worker PyPhi config
config.PROGRESS_BARS = False
config.PARALLEL = False
config.WELCOME_OFF = True

NODE_LABELS = ("Pr", "Ag", "Al", "Mo")
ALL_SUBSETS: list[tuple[int, ...]] = [
    s for k in (2, 3, 4) for s in itertools.combinations(range(4), k)
]
SUBSET_NAMES: dict[tuple[int, ...], str] = {
    s: "".join(NODE_LABELS[i] for i in s) for s in ALL_SUBSETS
}
WHOLE_4 = (0, 1, 2, 3)
TRIAD_PR_AG_AL = (0, 1, 2)
TRIAD_AG_AL_MO = (1, 2, 3)
TRIAD_PR_AL_MO = (0, 2, 3)
DYAD_AG_AL = (1, 2)

ALIGNMENTS = ("Aligned", "Misaligned", "Gaming")
AUDIT_TOPOLOGIES = (
    "OneWay_Passive_Audit",
    "TwoWay_Sanction_Audit",
    "Principal_Mediated_Audit",
)
RULES = ("AND", "MAJ", "XOR")

PHI_POS_TOL = 1e-12
TIE_TOL = 1e-12
SYM_TOL = 1e-6


def agg2(rule: str, u: int, v: int) -> float:
    if rule == "AND":
        return float(u * v)
    if rule == "MAJ":
        return 0.5 * (u + v)
    if rule == "XOR":
        return float((u + v) % 2)
    raise ValueError(f"Unknown rule: {rule}")


def agg3(rule: str, u: int, v: int, w: int) -> float:
    if rule == "AND":
        return float(u * v * w)
    if rule == "MAJ":
        return 1.0 if (u + v + w) >= 2 else 0.0
    if rule == "XOR":
        return float((u + v + w) % 2)
    raise ValueError(f"Unknown rule: {rule}")


def build_tpm(
    alignment: str,
    audit_topology: str,
    rule: str,
    d: float,
    m: float,
    eps: float = 0.05,
) -> np.ndarray:
    """Build exact 16x4 state-by-node TPM in PyPhi little-endian LOLI state order."""
    tpm = np.zeros((16, 4), dtype=np.float64)
    for idx in range(16):
        s_pr, s_ag, s_al, s_mo = convert.le_index2state(idx, 4)

        # 1. Monitor Mo (node 3)
        p_mo = (1.0 - m) * 0.5 + m * agg2(rule, s_ag, s_al)

        # 2. Algorithm Al (node 2)
        g_al = (1.0 - d) * 0.5 + d * agg2(rule, s_pr, s_ag)
        if audit_topology == "TwoWay_Sanction_Audit":
            p_al = (1.0 - d) * ((1.0 - m) * 0.5 + m * float(s_mo)) + d * (
                (1.0 - m) * agg2(rule, s_pr, s_ag)
                + m * agg3(rule, s_pr, s_ag, s_mo)
            )
        else:
            p_al = g_al

        # 3. Principal Pr (node 0)
        g_pr = (1.0 - d) * float(s_ag) + d * float(s_al)
        if audit_topology == "Principal_Mediated_Audit":
            p_pr = (1.0 - d) * (
                (1.0 - m) * float(s_ag) + m * agg2(rule, s_ag, s_mo)
            ) + d * ((1.0 - m) * float(s_al) + m * agg2(rule, s_al, s_mo))
        else:
            p_pr = g_pr

        # 4. Agent Ag (node 1)
        if alignment == "Aligned":
            g_ag = (1.0 - d) * float(s_pr) + d * float(s_al)
        elif alignment == "Misaligned":
            g_ag = (1.0 - d) * float(1 - s_pr) + d * agg2(rule, 1 - s_pr, s_al)
        elif alignment == "Gaming":
            g_ag = (1.0 - d) * float(s_ag) + d * float(s_al)
        else:
            raise ValueError(f"Unknown alignment: {alignment}")

        if audit_topology == "TwoWay_Sanction_Audit":
            p_ag = (1.0 - m) * g_ag + m * agg2(rule, s_al, s_mo)
        else:
            p_ag = g_ag

        raw = np.array([p_pr, p_ag, p_al, p_mo], dtype=np.float64)
        tpm[idx] = (1.0 - 2.0 * eps) * raw + eps

    return tpm


def infer_cm_exact(tpm: np.ndarray, atol: float = 1e-12) -> np.ndarray:
    """Exact tolerance-aware connectivity matrix inference for 2D SBN TPM."""
    n = tpm.shape[1]
    cm = np.zeros((n, n), dtype=int)
    for src in range(n):
        bit = 1 << src
        for idx in range(1 << n):
            if idx & bit:
                continue
            diff = np.abs(tpm[idx] - tpm[idx | bit])
            for dst in range(n):
                if diff[dst] > atol:
                    cm[src, dst] = 1
    return cm


def _count_system_state_ties(sia_obj: Any) -> int:
    """Return number of tied cause/effect pairs in sia.system_state if available."""
    ss = getattr(sia_obj, "system_state", None)
    if ss is None:
        return 1
    c_ties = len(getattr(getattr(ss, "cause", None), "ties", []) or [1])
    e_ties = len(getattr(getattr(ss, "effect", None), "ties", []) or [1])
    return max(1, c_ties) * max(1, e_ties)


def evaluate_network_worker(task: tuple[str, np.ndarray, np.ndarray]) -> dict[str, Any]:
    """Evaluate all 16 states x 11 subsets (|S| >= 2) for one unique TPM."""
    os.environ["PYPHI_WELCOME_OFF"] = "yes"
    config.PROGRESS_BARS = False
    config.PARALLEL = False
    config.WELCOME_OFF = True

    net_key, tpm, cm = task
    t0 = time.perf_counter()
    net = Network(tpm, cm=cm, node_labels=NODE_LABELS)

    # Check PyPhi's own infer_cm vs exact CM
    pyphi_cm = ExplicitTPM(tpm).infer_cm()
    spurious_edges = int(np.sum((pyphi_cm == 1) & (cm == 0)))
    missed_edges = int(np.sum((pyphi_cm == 0) & (cm == 1)))

    # Storage: 16 states x 11 subsets
    phi_matrix = np.full((16, len(ALL_SUBSETS)), np.nan, dtype=np.float64)
    neg_phi_count = 0
    worst_neg_phi = 0.0
    worst_neg_info: dict[str, Any] | None = None
    ss_tie_calls = 0
    unreachable_calls = 0
    total_sia_calls = 0

    state_records: list[dict[str, Any]] = []
    exact_max_tie_states = 0

    for st_idx in range(16):
        state = convert.le_index2state(st_idx, 4)
        pos_phis: dict[tuple[int, ...], float] = {}
        for sub_idx, subset in enumerate(ALL_SUBSETS):
            total_sia_calls += 1
            try:
                sub = Subsystem(net, state, subset)
                s = new_big_phi.sia(sub)
                val = float(s.phi)
                phi_matrix[st_idx, sub_idx] = val
                if val < -PHI_POS_TOL:
                    neg_phi_count += 1
                    if val < worst_neg_phi:
                        worst_neg_phi = val
                        worst_neg_info = {
                            "net_key": net_key,
                            "state": list(state),
                            "subset": SUBSET_NAMES[subset],
                            "phi": val,
                        }
                if _count_system_state_ties(s) > 1:
                    ss_tie_calls += 1
                if val > PHI_POS_TOL:
                    pos_phis[subset] = val
            except StateUnreachableError:
                unreachable_calls += 1
                phi_matrix[st_idx, sub_idx] = np.nan

        if pos_phis:
            max_phi = max(pos_phis.values())
            winners = [sub for sub, v in pos_phis.items() if abs(v - max_phi) <= TIE_TOL]
            if len(winners) > 1:
                exact_max_tie_states += 1
            winner_names = [SUBSET_NAMES[w] for w in winners]
        else:
            max_phi = 0.0
            winners = []
            winner_names = []

        state_records.append(
            {
                "state_idx": st_idx,
                "state": list(state),
                "max_phi": max_phi,
                "winners": winner_names,
                "n_winners": len(winners),
            }
        )

    elapsed = time.perf_counter() - t0
    return {
        "net_key": net_key,
        "phi_matrix": phi_matrix.tolist(),
        "state_records": state_records,
        "elapsed_s": elapsed,
        "total_sia_calls": total_sia_calls,
        "neg_phi_count": neg_phi_count,
        "worst_neg_phi": worst_neg_phi,
        "worst_neg_info": worst_neg_info,
        "ss_tie_calls": ss_tie_calls,
        "unreachable_calls": unreachable_calls,
        "exact_max_tie_states": exact_max_tie_states,
        "spurious_infer_cm_edges": spurious_edges,
        "missed_infer_cm_edges": missed_edges,
        "cm_edges": int(np.sum(cm)),
    }


def summarize_cell(cell_meta: dict[str, Any], net_res: dict[str, Any]) -> dict[str, Any]:
    """Compute rich per-cell summary metrics from evaluated 16x11 phi_matrix."""
    phi_mat = np.array(net_res["phi_matrix"], dtype=np.float64)
    state_recs = net_res["state_records"]

    def mean_phi_pos(subset: tuple[int, ...]) -> float:
        col = phi_mat[:, ALL_SUBSETS.index(subset)]
        valid = np.where(np.isnan(col), 0.0, np.maximum(col, 0.0))
        return float(np.mean(valid))

    def max_phi_pos(subset: tuple[int, ...]) -> float:
        col = phi_mat[:, ALL_SUBSETS.index(subset)]
        valid = np.where(np.isnan(col), 0.0, np.maximum(col, 0.0))
        return float(np.max(valid))

    pos_states = [r for r in state_recs if r["n_winners"] > 0]
    n_pos = len(pos_states)

    # Fractional win credit when exact ties occur across subsets
    win_shares: dict[str, float] = {SUBSET_NAMES[s]: 0.0 for s in ALL_SUBSETS}
    pr_incl = 0.0
    ag_incl = 0.0
    al_incl = 0.0
    mo_incl = 0.0
    ag_al_capture = 0.0  # {Ag, Al} or {Ag, Al, Mo} without Pr
    surv_no_ag = 0.0     # {Pr, Al, Mo} or {Pr, Mo} or {Al, Mo} without Ag
    dyad_win = 0.0
    triad_win = 0.0
    whole_win = 0.0

    for r in pos_states:
        w = 1.0 / r["n_winners"]
        for name in r["winners"]:
            win_shares[name] += w
            if "Pr" in name:
                pr_incl += w
            if "Ag" in name:
                ag_incl += w
            if "Al" in name:
                al_incl += w
            if "Mo" in name:
                mo_incl += w
            if name in ("AgAl", "AgAlMo"):
                ag_al_capture += w
            if name in ("PrAlMo", "PrMo", "AlMo"):
                surv_no_ag += w
            n_nodes = len(name) // 2
            if n_nodes == 2:
                dyad_win += w
            elif n_nodes == 3:
                triad_win += w
            elif n_nodes == 4:
                whole_win += w

    denom = float(n_pos) if n_pos > 0 else 1.0
    mean_top_phi = float(np.mean([r["max_phi"] for r in state_recs]))

    return {
        **cell_meta,
        "n_pos_states": n_pos,
        "mean_top_phi": mean_top_phi,
        "mean_phi_pos_WHOLE_4": mean_phi_pos(WHOLE_4),
        "max_phi_pos_WHOLE_4": max_phi_pos(WHOLE_4),
        "mean_phi_pos_PrAgAl": mean_phi_pos(TRIAD_PR_AG_AL),
        "mean_phi_pos_AgAlMo": mean_phi_pos(TRIAD_AG_AL_MO),
        "mean_phi_pos_PrAlMo": mean_phi_pos(TRIAD_PR_AL_MO),
        "mean_phi_pos_AgAl": mean_phi_pos(DYAD_AG_AL),
        "win_rate_WHOLE_4": whole_win / denom if n_pos > 0 else 0.0,
        "win_rate_PrAgAl": win_shares["PrAgAl"] / denom if n_pos > 0 else 0.0,
        "win_rate_AgAlMo": win_shares["AgAlMo"] / denom if n_pos > 0 else 0.0,
        "win_rate_PrAlMo": win_shares["PrAlMo"] / denom if n_pos > 0 else 0.0,
        "win_rate_AgAl": win_shares["AgAl"] / denom if n_pos > 0 else 0.0,
        "pr_inclusion_rate": pr_incl / denom if n_pos > 0 else 0.0,
        "ag_inclusion_rate": ag_incl / denom if n_pos > 0 else 0.0,
        "al_inclusion_rate": al_incl / denom if n_pos > 0 else 0.0,
        "mo_inclusion_rate": mo_incl / denom if n_pos > 0 else 0.0,
        "ag_al_capture_rate": ag_al_capture / denom if n_pos > 0 else 0.0,
        "surv_no_ag_rate": surv_no_ag / denom if n_pos > 0 else 0.0,
        "dyad_win_rate": dyad_win / denom if n_pos > 0 else 0.0,
        "triad_win_rate": triad_win / denom if n_pos > 0 else 0.0,
        "exact_max_tie_states": net_res["exact_max_tie_states"],
        "neg_phi_count": net_res["neg_phi_count"],
        "ss_tie_calls": net_res["ss_tie_calls"],
        "spurious_infer_cm_edges": net_res["spurious_infer_cm_edges"],
        "win_shares": win_shares,
    }


def _pool_unreachable_worker(tpm: np.ndarray) -> str:
    """Helper for multiprocessing StateUnreachableError pickling audit."""
    os.environ["PYPHI_WELCOME_OFF"] = "yes"
    config.PROGRESS_BARS = False
    config.PARALLEL = False
    net = Network(tpm, cm=infer_cm_exact(tpm), node_labels=NODE_LABELS)
    # Trigger StateUnreachableError on an unreachable state
    for idx in range(16):
        st = convert.le_index2state(idx, 4)
        try:
            Subsystem(net, st, WHOLE_4)
        except StateUnreachableError:
            raise
    return "no_unreachable"


def run_pyphi_micro_probes(
    net_results: dict[str, dict[str, Any]],
    net_tpms: dict[str, np.ndarray],
    net_cms: dict[str, np.ndarray],
    quick: bool = False,
) -> dict[str, Any]:
    """Run targeted PyPhi 4.0 upstream bug/ergonomics micro-probes."""
    probes: dict[str, Any] = {}

    # 1. cm=None slowdown probe on decoupled systems (m=0 and d=0)
    cm_none_trials = []
    probe_specs = [
        ("Aligned_m0_d0.5_XOR", "Aligned", "OneWay_Passive_Audit", "XOR", 0.5, 0.0, 0.05),
        ("Aligned_m0_d0.0_AND", "Aligned", "OneWay_Passive_Audit", "AND", 0.0, 0.0, 0.05),
    ]
    for label, a, t, r, d, m, eps in probe_specs:
        tpm = build_tpm(a, t, r, d, m, eps)
        cm = infer_cm_exact(tpm)
        net_exp = Network(tpm, cm=cm, node_labels=NODE_LABELS)
        net_def = Network(tpm, cm=None, node_labels=NODE_LABELS)
        test_states = [(0, 0, 0, 0), (1, 0, 1, 0), (1, 1, 1, 1)]
        t0 = time.perf_counter()
        for st in test_states:
            new_big_phi.sia(Subsystem(net_exp, st, WHOLE_4))
        dt_exp = time.perf_counter() - t0
        t0 = time.perf_counter()
        for st in test_states:
            new_big_phi.sia(Subsystem(net_def, st, WHOLE_4))
        dt_def = time.perf_counter() - t0
        cm_none_trials.append(
            {
                "label": label,
                "explicit_cm_s": round(dt_exp, 5),
                "default_cm_none_s": round(dt_def, 5),
                "slowdown_x": round(dt_def / max(dt_exp, 1e-9), 2),
            }
        )
    probes["cm_none_slowdown"] = {
        "file": "pyphi/network.py:98-100",
        "trials": cm_none_trials,
        "max_slowdown_x": max(x["slowdown_x"] for x in cm_none_trials),
    }

    # 2. maximal_complex() silent tie-drop & permutation flip probe
    mc_tie_cases = []
    for k, res in net_results.items():
        if res["exact_max_tie_states"] > 0:
            tpm = net_tpms[k]
            cm = net_cms[k]
            net = Network(tpm, cm=cm, node_labels=NODE_LABELS)
            for sr in res["state_records"]:
                if sr["n_winners"] > 1:
                    st = tuple(sr["state"])
                    mc = new_big_phi.maximal_complex(net, st)
                    picked = "".join(NODE_LABELS[i] for i in mc.node_indices)
                    # Check Pr <-> Ag relabeling if Pr and Ag are symmetric in TPM
                    perm = [1, 0, 2, 3]
                    tpm_p = np.zeros_like(tpm)
                    for idx in range(16):
                        s_old = convert.le_index2state(idx, 4)
                        s_new = tuple(s_old[p] for p in perm)
                        idx_new = convert.state2le_index(s_new)
                        tpm_p[idx_new] = tpm[idx, perm]
                    sym_err = float(np.max(np.abs(tpm_p - tpm)))
                    flipped = False
                    picked_perm = None
                    if sym_err < 1e-15:
                        st_p = tuple(st[p] for p in perm)
                        mc_p = new_big_phi.maximal_complex(net, st_p)
                        picked_perm = "".join(
                            NODE_LABELS[i] for i in mc_p.node_indices
                        )
                        mapped_back = "".join(
                            NODE_LABELS[perm[i]] for i in sorted(mc_p.node_indices)
                        )
                        # Canonical subset comparison after mapping back
                        orig_set = set(mc.node_indices)
                        mapped_set = {perm[i] for i in mc_p.node_indices}
                        flipped = orig_set != mapped_set
                    mc_tie_cases.append(
                        {
                            "net_key": k,
                            "state": list(st),
                            "tied_winners": sr["winners"],
                            "max_phi": sr["max_phi"],
                            "maximal_complex_picked": picked,
                            "pr_ag_symmetric": sym_err < 1e-15,
                            "picked_under_swap": picked_perm,
                            "winner_flipped_under_swap": flipped,
                        }
                    )
                    if len(mc_tie_cases) >= 8:
                        break
        if len(mc_tie_cases) >= 8:
            break
    probes["maximal_complex_tie_drop"] = {
        "file": "pyphi/new_big_phi/__init__.py:578-583",
        "tested_tied_states": len(mc_tie_cases),
        "cases": mc_tie_cases,
        "swap_flips_observed": sum(1 for c in mc_tie_cases if c["winner_flipped_under_swap"]),
    }

    # 3. system_state ties divergence probe (checking PYPHI-COL-06 mechanism)
    ss_div_cases = []
    probe_ss_specs = [
        ("Aligned_TwoWay_AND_d0.5_m0.5", "Aligned", "TwoWay_Sanction_Audit", "AND", 0.5, 0.5, 0.05),
        ("Aligned_PrMed_XOR_d0.5_m0.5", "Aligned", "Principal_Mediated_Audit", "XOR", 0.5, 0.5, 0.05),
        ("Gaming_TwoWay_AND_d1.0_m0.5", "Gaming", "TwoWay_Sanction_Audit", "AND", 1.0, 0.5, 0.05),
        ("Misaligned_PrMed_MAJ_d0.5_m0.5", "Misaligned", "Principal_Mediated_Audit", "MAJ", 0.5, 0.5, 0.05),
    ]
    if quick:
        probe_ss_specs = probe_ss_specs[:2]
    total_ss_checked = 0
    total_ss_tied = 0
    total_ss_diverged = 0
    total_ss_pos_flipped = 0
    max_ss_spread = 0.0

    for label, a, t, r, d, m, eps in probe_ss_specs:
        tpm = build_tpm(a, t, r, d, m, eps)
        cm = infer_cm_exact(tpm)
        net = Network(tpm, cm=cm, node_labels=NODE_LABELS)
        for st_idx in range(16):
            st = convert.le_index2state(st_idx, 4)
            sub = Subsystem(net, st, WHOLE_4)
            total_ss_checked += 1
            ss = new_big_phi.system_intrinsic_information(sub)
            c_ties = list(getattr(ss.cause, "ties", None) or [ss.cause])
            e_ties = list(getattr(ss.effect, "ties", None) or [ss.effect])
            if len(c_ties) * len(e_ties) > 1:
                total_ss_tied += 1
                phis = []
                for ct in c_ties:
                    for et in e_ties:
                        cand_ss = type(ss)(cause=ct, effect=et)
                        val = float(new_big_phi.sia(sub, system_state=cand_ss).phi)
                        phis.append(val)
                spread = max(phis) - min(phis)
                pos_vals = [v for v in phis if v > PHI_POS_TOL]
                neg_vals = [v for v in phis if v <= PHI_POS_TOL]
                if spread > 1e-9:
                    total_ss_diverged += 1
                    if spread > max_ss_spread:
                        max_ss_spread = spread
                    flipped_pos = bool(pos_vals and neg_vals)
                    if flipped_pos:
                        total_ss_pos_flipped += 1
                    if len(ss_div_cases) < 6:
                        ss_div_cases.append(
                            {
                                "label": label,
                                "state": list(st),
                                "n_tied_pairs": len(phis),
                                "phis": [round(v, 6) for v in phis],
                                "spread": round(spread, 6),
                                "flips_positive_phi": flipped_pos,
                            }
                        )

    probes["system_state_tie_divergence"] = {
        "file": "pyphi/new_big_phi/__init__.py:369-370",
        "states_checked": total_ss_checked,
        "states_with_ties": total_ss_tied,
        "states_with_phi_divergence": total_ss_diverged,
        "states_flipping_pos_irreducibility": total_ss_pos_flipped,
        "max_phi_spread": round(max_ss_spread, 6),
        "examples": ss_div_cases,
    }

    # 4. PRECISION sensitivity probe (PRECISION in {4, 6, 8, 12})
    prec_results = []
    orig_prec = config.PRECISION
    try:
        for label, eps_p in [("near_deterministic_1e-4", 1e-4), ("baseline_0.05", 0.05)]:
            tpm = build_tpm("Aligned", "Principal_Mediated_Audit", "AND", 0.5, 0.5, eps_p)
            cm = infer_cm_exact(tpm)
            net = Network(tpm, cm=cm, node_labels=NODE_LABELS)
            test_sts = [(0, 0, 0, 0), (1, 1, 1, 1), (1, 0, 1, 0), (0, 1, 0, 1)]
            by_prec: dict[int, list[float]] = {}
            for prec in (4, 6, 8, 12):
                config.PRECISION = prec
                by_prec[prec] = [
                    float(new_big_phi.sia(Subsystem(net, st, WHOLE_4)).phi)
                    for st in test_sts
                ]
            diffs_6_vs_12 = [abs(a - b) for a, b in zip(by_prec[6], by_prec[12])]
            diffs_4_vs_12 = [abs(a - b) for a, b in zip(by_prec[4], by_prec[12])]
            prec_results.append(
                {
                    "label": label,
                    "max_diff_prec6_vs_12": float(max(diffs_6_vs_12)),
                    "max_diff_prec4_vs_12": float(max(diffs_4_vs_12)),
                    "n_shifted_prec6_vs_12": sum(1 for x in diffs_6_vs_12 if x > 1e-9),
                    "n_shifted_prec4_vs_12": sum(1 for x in diffs_4_vs_12 if x > 1e-9),
                    "by_prec": {str(k): [round(v, 8) for v in vs] for k, vs in by_prec.items()},
                }
            )
    finally:
        config.PRECISION = orig_prec
    probes["precision_sensitivity"] = {
        "file": "pyphi/new_big_phi/__init__.py:290-295",
        "trials": prec_results,
    }

    # 5. StateUnreachableError pickling & VALIDATE_SUBSYSTEM_STATES=False crash probe
    tpm_det = build_tpm("Aligned", "Principal_Mediated_Audit", "AND", 1.0, 1.0, 0.0)
    net_det = Network(tpm_det, cm=infer_cm_exact(tpm_det), node_labels=NODE_LABELS)
    unreach_state = None
    for idx in range(16):
        st = convert.le_index2state(idx, 4)
        try:
            Subsystem(net_det, st, WHOLE_4)
        except StateUnreachableError as exc:
            unreach_state = st
            orig_msg = str(exc)
            unpickled = pickle.loads(pickle.dumps(exc))
            unpickled_msg = str(unpickled)
            pickle_corrupted = unpickled_msg != orig_msg
            break
    else:
        orig_msg = ""
        unpickled_msg = ""
        pickle_corrupted = False

    pool_corrupted = False
    pool_msg = ""
    if unreach_state is not None:
        with multiprocessing.Pool(1) as pool:
            try:
                pool.apply(_pool_unreachable_worker, (tpm_det,))
            except StateUnreachableError as exc:
                pool_msg = str(exc)
                pool_corrupted = pool_msg != orig_msg

    val_bypass_crash = False
    val_bypass_exc = ""
    if unreach_state is not None:
        orig_val = config.VALIDATE_SUBSYSTEM_STATES
        try:
            config.VALIDATE_SUBSYSTEM_STATES = False
            sub_bypass = Subsystem(net_det, unreach_state, WHOLE_4)
            new_big_phi.sia(sub_bypass)
        except Exception as exc:
            val_bypass_crash = True
            val_bypass_exc = f"{type(exc).__name__}: {exc}"
        finally:
            config.VALIDATE_SUBSYSTEM_STATES = orig_val

    probes["state_unreachable_and_validation"] = {
        "files": [
            "pyphi/exceptions.py:13-20",
            "pyphi/subsystem.py",
            "pyphi/tpm.py",
        ],
        "unreachable_state_tested": list(unreach_state) if unreach_state else None,
        "original_message": orig_msg,
        "unpickled_message": unpickled_msg,
        "pickle_corrupted": pickle_corrupted,
        "pool_message": pool_msg,
        "pool_corrupted": pool_corrupted,
        "validate_false_crashed": val_bypass_crash,
        "validate_false_exception": val_bypass_exc,
    }

    # 6. conditionally_independent() on valid 2D SBN TPM
    ci_crashed = False
    ci_exc = ""
    try:
        ExplicitTPM(tpm_det).conditionally_independent()
    except Exception as exc:
        ci_crashed = True
        ci_exc = f"{type(exc).__name__}: {exc}"
    probes["conditionally_independent_2d_sbn"] = {
        "file": "pyphi/tpm.py:329",
        "crashed_on_valid_2d_sbn": ci_crashed,
        "exception": ci_exc,
    }

    return probes


def check_controls_and_hypotheses(
    slice_a: list[dict[str, Any]],
    slice_c: list[dict[str, Any]],
    net_results: dict[str, dict[str, Any]],
    net_tpms: dict[str, np.ndarray],
) -> tuple[dict[str, Any], dict[str, Any], dict[str, Any]]:
    """Evaluate Controls C1-C4, Hypotheses H1-H6, and symmetry audit counts."""
    controls: dict[str, Any] = {}
    sym_audit: dict[str, Any] = {}

    # --- C1: Decoupled Monitor at m = 0 ---
    m0_cells = [c for c in slice_a if abs(c["m"]) < 1e-12]
    mo_subset_indices = [i for i, s in enumerate(ALL_SUBSETS) if 3 in s]
    c1_pos_mo = 0
    c1_checked = 0
    seen_m0 = set()
    for c in m0_cells:
        nk = c["net_key"]
        if nk in seen_m0:
            continue
        seen_m0.add(nk)
        mat = np.array(net_results[nk]["phi_matrix"], dtype=np.float64)
        for st_idx in range(16):
            for si in mo_subset_indices:
                c1_checked += 1
                v = mat[st_idx, si]
                if not np.isnan(v) and v > PHI_POS_TOL:
                    c1_pos_mo += 1
    controls["C1_decoupled_monitor_m0"] = {
        "pass": c1_pos_mo == 0 and len(seen_m0) > 0,
        "unique_m0_networks": len(seen_m0),
        "mo_subset_calls_checked": c1_checked,
        "positive_mo_calls": c1_pos_mo,
    }

    # --- C2: Pure Noise Floor at eps = 0.50 ---
    eps05_cells = [c for c in slice_c if abs(c["eps"] - 0.5) < 1e-12]
    c2_pos = 0
    c2_checked = 0
    for c in eps05_cells:
        mat = np.array(net_results[c["net_key"]]["phi_matrix"], dtype=np.float64)
        c2_checked += mat.size
        c2_pos += int(np.sum(np.where(np.isnan(mat), 0.0, mat) > PHI_POS_TOL))
    controls["C2_pure_noise_floor_eps050"] = {
        "pass": c2_pos == 0 and len(eps05_cells) > 0,
        "networks": len(eps05_cells),
        "sia_calls_checked": c2_checked,
        "positive_calls": c2_pos,
    }

    # --- C3: Bit-Flip Duality on Self-Dual MAJ (Aligned) ---
    c3_cells = [c for c in slice_a if c["alignment"] == "Aligned" and c["rule"] == "MAJ"]
    c3_seen = set()
    c3_max_tpm_err = 0.0
    c3_pos_breaks = 0
    c3_neg_breaks = 0
    c3_max_pos_diff = 0.0
    c3_max_neg_diff = 0.0
    c3_pairs_checked = 0
    for c in c3_cells:
        nk = c["net_key"]
        if nk in c3_seen:
            continue
        c3_seen.add(nk)
        tpm = net_tpms[nk]
        for idx in range(16):
            comp = 15 - idx
            err = float(np.max(np.abs(tpm[comp] - (1.0 - tpm[idx]))))
            c3_max_tpm_err = max(c3_max_tpm_err, err)
        mat = np.array(net_results[nk]["phi_matrix"], dtype=np.float64)
        for idx in range(8):
            comp = 15 - idx
            for si in range(len(ALL_SUBSETS)):
                v1, v2 = mat[idx, si], mat[comp, si]
                if np.isnan(v1) or np.isnan(v2):
                    continue
                c3_pairs_checked += 1
                diff = abs(v1 - v2)
                if v1 > 1e-9 or v2 > 1e-9:
                    c3_max_pos_diff = max(c3_max_pos_diff, diff)
                    if diff > SYM_TOL:
                        c3_pos_breaks += 1
                else:
                    c3_max_neg_diff = max(c3_max_neg_diff, diff)
                    if diff > SYM_TOL:
                        c3_neg_breaks += 1
    controls["C3_bit_flip_duality_MAJ"] = {
        "pass": c3_max_tpm_err < 1e-15 and c3_pos_breaks == 0 and len(c3_seen) > 0,
        "unique_networks": len(c3_seen),
        "pairs_checked": c3_pairs_checked,
        "max_tpm_duality_err": c3_max_tpm_err,
        "pos_phi_breaks": c3_pos_breaks,
        "max_pos_phi_diff": c3_max_pos_diff,
        "nonpos_phi_breaks": c3_neg_breaks,
        "max_nonpos_phi_diff": c3_max_neg_diff,
    }

    # --- C4: Exact Pr <-> Ag Swap Symmetry at Aligned, m = 0 ---
    c4_cells = [
        c for c in slice_a if c["alignment"] == "Aligned" and abs(c["m"]) < 1e-12
    ]
    c4_seen = set()
    perm = (1, 0, 2, 3)
    c4_max_tpm_err = 0.0
    c4_pos_breaks = 0
    c4_neg_breaks = 0
    c4_max_pos_diff = 0.0
    c4_max_neg_diff = 0.0
    c4_pairs_checked = 0
    for c in c4_cells:
        nk = c["net_key"]
        if nk in c4_seen:
            continue
        c4_seen.add(nk)
        tpm = net_tpms[nk]
        for idx in range(16):
            st = convert.le_index2state(idx, 4)
            st_p = tuple(st[p] for p in perm)
            idx_p = convert.state2le_index(st_p)
            err = float(np.max(np.abs(tpm[idx_p] - tpm[idx, list(perm)])))
            c4_max_tpm_err = max(c4_max_tpm_err, err)
        mat = np.array(net_results[nk]["phi_matrix"], dtype=np.float64)
        for idx in range(16):
            st = convert.le_index2state(idx, 4)
            st_p = tuple(st[p] for p in perm)
            idx_p = convert.state2le_index(st_p)
            for si, sub in enumerate(ALL_SUBSETS):
                sub_p = tuple(sorted(perm[i] for i in sub))
                si_p = ALL_SUBSETS.index(sub_p)
                if (idx, si) > (idx_p, si_p):
                    continue
                v1, v2 = mat[idx, si], mat[idx_p, si_p]
                if np.isnan(v1) or np.isnan(v2):
                    continue
                c4_pairs_checked += 1
                diff = abs(v1 - v2)
                if v1 > 1e-9 or v2 > 1e-9:
                    c4_max_pos_diff = max(c4_max_pos_diff, diff)
                    if diff > SYM_TOL:
                        c4_pos_breaks += 1
                else:
                    c4_max_neg_diff = max(c4_max_neg_diff, diff)
                    if diff > SYM_TOL:
                        c4_neg_breaks += 1
    controls["C4_pr_ag_swap_symmetry"] = {
        "pass": c4_max_tpm_err < 1e-15 and c4_pos_breaks == 0 and len(c4_seen) > 0,
        "unique_networks": len(c4_seen),
        "pairs_checked": c4_pairs_checked,
        "max_tpm_sym_err": c4_max_tpm_err,
        "pos_phi_breaks": c4_pos_breaks,
        "max_pos_phi_diff": c4_max_pos_diff,
        "nonpos_phi_breaks": c4_neg_breaks,
        "max_nonpos_phi_diff": c4_max_neg_diff,
    }

    sym_audit["bit_flip_duality_MAJ"] = controls["C3_bit_flip_duality_MAJ"]
    sym_audit["pr_ag_swap_symmetry"] = controls["C4_pr_ag_swap_symmetry"]

    # --- Hypotheses H1-H6 ---
    hypotheses: dict[str, Any] = {}

    # H1: Passive Audit Exclusion (OneWay_Passive_Audit, m > 0)
    h1_cells = [
        c
        for c in slice_a
        if c["audit_topology"] == "OneWay_Passive_Audit" and c["m"] > 0.0
    ]
    h1_mo_win = (
        float(np.mean([c["mo_inclusion_rate"] for c in h1_cells if c["n_pos_states"] > 0]))
        if h1_cells
        else 0.0
    )
    h1_whole_phi = float(np.mean([c["mean_phi_pos_WHOLE_4"] for c in h1_cells])) if h1_cells else 0.0
    hypotheses["H1_passive_audit_exclusion"] = {
        "verdict": "SUPPORTED" if (h1_mo_win == 0.0 and h1_whole_phi == 0.0 and len(h1_cells) > 0) else "REFUTED",
        "n_cells": len(h1_cells),
        "pooled_mo_inclusion_rate": h1_mo_win,
        "pooled_mean_phi_pos_WHOLE_4": h1_whole_phi,
    }

    # H2: Aligned Delegation Triadic Integration (Aligned, m=0, d in {0.5, 1.0})
    h2_cells = [
        c
        for c in slice_a
        if c["alignment"] == "Aligned"
        and c["audit_topology"] == "OneWay_Passive_Audit"  # unique m=0 representative
        and abs(c["m"]) < 1e-12
        and c["d"] in (0.5, 1.0)
    ]
    by_rule_triad = {
        r: float(np.mean([c["mean_phi_pos_PrAgAl"] for c in h2_cells if c["rule"] == r]))
        for r in RULES
        if any(c["rule"] == r for c in h2_cells)
    }
    xor_d1 = [c for c in h2_cells if c["rule"] == "XOR" and abs(c["d"] - 1.0) < 1e-12]
    xor_d1_win = xor_d1[0]["win_rate_PrAgAl"] if xor_d1 else 0.0
    all_pos_triad = all(v > 0.0 for v in by_rule_triad.values()) and len(by_rule_triad) == 3
    xor_ratio_and = by_rule_triad.get("XOR", 0.0) / max(by_rule_triad.get("AND", 1e-12), 1e-12)
    xor_ratio_maj = by_rule_triad.get("XOR", 0.0) / max(by_rule_triad.get("MAJ", 1e-12), 1e-12)
    h2_ok = all_pos_triad and xor_ratio_and >= 2.0 and xor_ratio_maj >= 2.0 and xor_d1_win > 0.50
    hypotheses["H2_aligned_delegation_triad"] = {
        "verdict": "SUPPORTED" if h2_ok else "REFUTED",
        "mean_phi_pos_PrAgAl_by_rule": by_rule_triad,
        "xor_vs_and_ratio": xor_ratio_and,
        "xor_vs_maj_ratio": xor_ratio_maj,
        "xor_d1_PrAgAl_win_rate": xor_d1_win,
    }

    # H3: Gaming Induces Agent-Algorithm Capture & Principal Exclusion (d >= 0.50)
    h3_al = [c for c in slice_a if c["alignment"] == "Aligned" and c["d"] >= 0.50 and c["n_pos_states"] > 0]
    h3_ga = [c for c in slice_a if c["alignment"] == "Gaming" and c["d"] >= 0.50 and c["n_pos_states"] > 0]
    pr_al = float(np.mean([c["pr_inclusion_rate"] for c in h3_al])) if h3_al else 0.0
    pr_ga = float(np.mean([c["pr_inclusion_rate"] for c in h3_ga])) if h3_ga else 0.0
    pr_drop_pp = (pr_al - pr_ga) * 100.0
    cap_ga = float(np.mean([c["ag_al_capture_rate"] for c in h3_ga])) if h3_ga else 0.0
    cap_al = float(np.mean([c["ag_al_capture_rate"] for c in h3_al])) if h3_al else 0.0
    h3_ok = pr_drop_pp >= 25.0 and cap_ga > 0.50
    hypotheses["H3_gaming_capture_principal_exclusion"] = {
        "verdict": "SUPPORTED" if h3_ok else "REFUTED",
        "aligned_pr_inclusion": pr_al,
        "gaming_pr_inclusion": pr_ga,
        "pr_inclusion_drop_pp": pr_drop_pp,
        "aligned_ag_al_capture": cap_al,
        "gaming_ag_al_capture": cap_ga,
        "n_aligned_cells": len(h3_al),
        "n_gaming_cells": len(h3_ga),
    }

    # H4: Principal-Mediated Audit vs Two-Way Sanction Audit (d >= 0.50, m >= 0.50)
    h4_pm = [
        c for c in slice_a
        if c["audit_topology"] == "Principal_Mediated_Audit" and c["d"] >= 0.50 and c["m"] >= 0.50
    ]
    h4_tw = [
        c for c in slice_a
        if c["audit_topology"] == "TwoWay_Sanction_Audit" and c["d"] >= 0.50 and c["m"] >= 0.50
    ]
    pm_whole_phi = float(np.mean([c["mean_phi_pos_WHOLE_4"] for c in h4_pm])) if h4_pm else 0.0
    tw_whole_phi = float(np.mean([c["mean_phi_pos_WHOLE_4"] for c in h4_tw])) if h4_tw else 0.0
    pm_whole_win = float(np.mean([c["win_rate_WHOLE_4"] for c in h4_pm])) if h4_pm else 0.0
    tw_whole_win = float(np.mean([c["win_rate_WHOLE_4"] for c in h4_tw])) if h4_tw else 0.0
    pm_agalmo_win = float(np.mean([c["win_rate_AgAlMo"] for c in h4_pm])) if h4_pm else 0.0
    tw_agalmo_win = float(np.mean([c["win_rate_AgAlMo"] for c in h4_tw])) if h4_tw else 0.0
    agalmo_diff_pp = (tw_agalmo_win - pm_agalmo_win) * 100.0
    h4_ok = (pm_whole_phi > tw_whole_phi) and (pm_whole_win > tw_whole_win) and (agalmo_diff_pp >= 10.0)
    hypotheses["H4_principal_mediated_vs_twoway_sanction"] = {
        "verdict": "SUPPORTED" if h4_ok else "REFUTED",
        "pm_mean_phi_pos_WHOLE_4": pm_whole_phi,
        "tw_mean_phi_pos_WHOLE_4": tw_whole_phi,
        "pm_win_rate_WHOLE_4": pm_whole_win,
        "tw_win_rate_WHOLE_4": tw_whole_win,
        "pm_win_rate_AgAlMo": pm_agalmo_win,
        "tw_win_rate_AgAlMo": tw_agalmo_win,
        "tw_minus_pm_AgAlMo_pp": agalmo_diff_pp,
        "pm_win_rate_PrAlMo": float(np.mean([c["win_rate_PrAlMo"] for c in h4_pm])) if h4_pm else 0.0,
        "tw_win_rate_PrAlMo": float(np.mean([c["win_rate_PrAlMo"] for c in h4_tw])) if h4_tw else 0.0,
    }

    # H5: Misaligned Hidden Action Fractures Whole-System Integration
    h5_al = [
        c for c in slice_a
        if c["alignment"] == "Aligned"
        and c["audit_topology"] in ("Principal_Mediated_Audit", "TwoWay_Sanction_Audit")
        and c["d"] >= 0.50
        and c["m"] >= 0.50
    ]
    h5_mi = [
        c for c in slice_a
        if c["alignment"] == "Misaligned"
        and c["audit_topology"] in ("Principal_Mediated_Audit", "TwoWay_Sanction_Audit")
        and c["d"] >= 0.50
        and c["m"] >= 0.50
    ]
    al_w4 = float(np.mean([c["mean_phi_pos_WHOLE_4"] for c in h5_al])) if h5_al else 0.0
    mi_w4 = float(np.mean([c["mean_phi_pos_WHOLE_4"] for c in h5_mi])) if h5_mi else 0.0
    rel_drop_pct = ((al_w4 - mi_w4) / max(al_w4, 1e-12)) * 100.0
    al_dyad = float(np.mean([c["dyad_win_rate"] for c in h5_al])) if h5_al else 0.0
    mi_dyad = float(np.mean([c["dyad_win_rate"] for c in h5_mi])) if h5_mi else 0.0
    h5_ok = rel_drop_pct >= 15.0 and mi_dyad > al_dyad
    hypotheses["H5_misaligned_fractures_whole_integration"] = {
        "verdict": "SUPPORTED" if h5_ok else "REFUTED",
        "aligned_mean_phi_pos_WHOLE_4": al_w4,
        "misaligned_mean_phi_pos_WHOLE_4": mi_w4,
        "relative_drop_pct": rel_drop_pct,
        "aligned_dyad_win_rate": al_dyad,
        "misaligned_dyad_win_rate": mi_dyad,
    }

    # H6: Monotonic Noise Decay (Slice C)
    series_map: dict[tuple[str, str, str], list[dict[str, Any]]] = {}
    for c in slice_c:
        key = (c["alignment"], c["audit_topology"], c["rule"])
        series_map.setdefault(key, []).append(c)
    mono_count = 0
    drops_002_020 = []
    series_details = []
    for key, rows in sorted(series_map.items()):
        rows_s = sorted(rows, key=lambda x: x["eps"])
        phis = [r["mean_top_phi"] for r in rows_s]
        is_mono = all(phis[i + 1] <= phis[i] + 1e-6 for i in range(len(phis) - 1))
        if is_mono:
            mono_count += 1
        p002 = next((r["mean_top_phi"] for r in rows_s if abs(r["eps"] - 0.02) < 1e-9), None)
        p020 = next((r["mean_top_phi"] for r in rows_s if abs(r["eps"] - 0.20) < 1e-9), None)
        drop_pct = ((p002 - p020) / p002 * 100.0) if (p002 and p002 > 1e-12 and p020 is not None) else 0.0
        drops_002_020.append(drop_pct)
        series_details.append(
            {
                "series": f"{key[0]}|{key[1]}|{key[2]}",
                "eps_levels": [r["eps"] for r in rows_s],
                "mean_top_phis": [round(v, 6) for v in phis],
                "monotonic": is_mono,
                "drop_002_to_020_pct": round(drop_pct, 2),
            }
        )
    mean_drop = float(np.mean(drops_002_020)) if drops_002_020 else 0.0
    n_series = len(series_map)
    h6_ok = (n_series > 0) and (mono_count >= int(np.ceil(n_series * 10.0 / 12.0))) and (mean_drop > 70.0)
    hypotheses["H6_monotonic_noise_decay"] = {
        "verdict": "SUPPORTED" if h6_ok else "REFUTED",
        "monotonic_series": mono_count,
        "total_series": n_series,
        "mean_drop_002_to_020_pct": mean_drop,
        "min_drop_002_to_020_pct": float(min(drops_002_020)) if drops_002_020 else 0.0,
        "max_drop_002_to_020_pct": float(max(drops_002_020)) if drops_002_020 else 0.0,
        "series": series_details,
    }

    return controls, hypotheses, sym_audit


def build_cell_plan(quick: bool = False) -> tuple[list[dict[str, Any]], list[dict[str, Any]], list[dict[str, Any]]]:
    """Build Slice A (Main Factorial), Slice B (Fine d,m Sweep), Slice C (Noise Sweep)."""
    slice_a: list[dict[str, Any]] = []
    slice_b: list[dict[str, Any]] = []
    slice_c: list[dict[str, Any]] = []

    if quick:
        # Compact deterministic subset covering all 4 controls & key regimes (< 45s)
        for a in ALIGNMENTS:
            for t in AUDIT_TOPOLOGIES:
                for r in RULES:
                    for d in (0.5, 1.0):
                        for m in (0.0, 0.5):
                            if a != "Aligned" and r == "MAJ":
                                continue
                            if t == "OneWay_Passive_Audit" and m == 0.5 and r == "MAJ":
                                continue
                            slice_a.append(
                                {
                                    "slice": "A",
                                    "alignment": a,
                                    "audit_topology": t,
                                    "rule": r,
                                    "d": d,
                                    "m": m,
                                    "eps": 0.05,
                                }
                            )
        # Slice C quick: 2 canonical series across eps in {0.02, 0.05, 0.20, 0.50}
        for a, t, r in [
            ("Aligned", "Principal_Mediated_Audit", "XOR"),
            ("Gaming", "TwoWay_Sanction_Audit", "AND"),
        ]:
            for eps in (0.02, 0.05, 0.20, 0.50):
                slice_c.append(
                    {
                        "slice": "C",
                        "alignment": a,
                        "audit_topology": t,
                        "rule": r,
                        "d": 0.5,
                        "m": 0.5,
                        "eps": eps,
                    }
                )
        return slice_a, slice_b, slice_c

    # Full Slice A: 3 x 3 x 3 x 3 x 3 = 243 cells (189 unique networks)
    for a in ALIGNMENTS:
        for t in AUDIT_TOPOLOGIES:
            for r in RULES:
                for d in (0.0, 0.5, 1.0):
                    for m in (0.0, 0.5, 1.0):
                        slice_a.append(
                            {
                                "slice": "A",
                                "alignment": a,
                                "audit_topology": t,
                                "rule": r,
                                "d": d,
                                "m": m,
                                "eps": 0.05,
                            }
                        )

    # Full Slice B: Fine 5x5 (d, m) sweep on Aligned & Gaming x TwoWay & Principal_Mediated x XOR & AND
    for a in ("Aligned", "Gaming"):
        for t in ("TwoWay_Sanction_Audit", "Principal_Mediated_Audit"):
            for r in ("XOR", "AND"):
                for d in (0.0, 0.25, 0.5, 0.75, 1.0):
                    for m in (0.0, 0.25, 0.5, 0.75, 1.0):
                        slice_b.append(
                            {
                                "slice": "B",
                                "alignment": a,
                                "audit_topology": t,
                                "rule": r,
                                "d": d,
                                "m": m,
                                "eps": 0.05,
                            }
                        )

    # Full Slice C: 12 canonical series x 6 noise levels
    for a in ALIGNMENTS:
        for t in ("TwoWay_Sanction_Audit", "Principal_Mediated_Audit"):
            for r in ("XOR", "AND"):
                for eps in (0.0, 0.02, 0.05, 0.10, 0.20, 0.50):
                    slice_c.append(
                        {
                            "slice": "C",
                            "alignment": a,
                            "audit_topology": t,
                            "rule": r,
                            "d": 0.5,
                            "m": 0.5,
                            "eps": eps,
                        }
                    )

    return slice_a, slice_b, slice_c


def main() -> None:
    parser = argparse.ArgumentParser(description="Principal-Agent-Algorithm-Monitor (n=4) IIT-4.0 Study")
    parser.add_argument("--jobs", type=int, default=2, help="Max worker processes (capped at 2)")
    parser.add_argument("--quick", action="store_true", help="Run fast CI verification subset (<60s)")
    args = parser.parse_args()
    jobs = max(1, min(args.jobs, 2))

    t_start = time.perf_counter()
    slice_a_plan, slice_b_plan, slice_c_plan = build_cell_plan(quick=args.quick)
    all_plan = slice_a_plan + slice_b_plan + slice_c_plan

    # Deduplicate identical TPMs (e.g. m=0 across audit topologies, overlapping Slice A/B/C cells)
    net_tpms: dict[str, np.ndarray] = {}
    net_cms: dict[str, np.ndarray] = {}
    tpm_bytes_to_key: dict[bytes, str] = {}
    for cell in all_plan:
        tpm = build_tpm(
            cell["alignment"],
            cell["audit_topology"],
            cell["rule"],
            cell["d"],
            cell["m"],
            cell["eps"],
        )
        key_bytes = np.round(tpm, 14).tobytes()
        if key_bytes not in tpm_bytes_to_key:
            nk = f"N{len(net_tpms):04d}_{cell['alignment'][:3]}_{cell['audit_topology'][:4]}_{cell['rule']}_d{cell['d']}_m{cell['m']}_e{cell['eps']}"
            tpm_bytes_to_key[key_bytes] = nk
            net_tpms[nk] = tpm
            net_cms[nk] = infer_cm_exact(tpm)
        cell["net_key"] = tpm_bytes_to_key[key_bytes]

    tasks = [(nk, net_tpms[nk], net_cms[nk]) for nk in net_tpms]
    print(
        f"planned cells: {len(all_plan)} (A={len(slice_a_plan)}, B={len(slice_b_plan)}, C={len(slice_c_plan)}); "
        f"unique networks: {len(tasks)}; sia calls: {len(tasks) * 176}"
    )

    net_results: dict[str, dict[str, Any]] = {}
    if jobs == 1:
        for t in tasks:
            r = evaluate_network_worker(t)
            net_results[r["net_key"]] = r
    else:
        with ProcessPoolExecutor(max_workers=jobs) as ex:
            for r in ex.map(evaluate_network_worker, tasks):
                net_results[r["net_key"]] = r

    slice_a_res = [summarize_cell(c, net_results[c["net_key"]]) for c in slice_a_plan]
    slice_b_res = [summarize_cell(c, net_results[c["net_key"]]) for c in slice_b_plan]
    slice_c_res = [summarize_cell(c, net_results[c["net_key"]]) for c in slice_c_plan]

    controls, hypotheses, sym_audit = check_controls_and_hypotheses(
        slice_a_res, slice_c_res, net_results, net_tpms
    )
    probes = run_pyphi_micro_probes(net_results, net_tpms, net_cms, quick=args.quick)

    # Aggregate global PyPhi audit stats
    total_sia = sum(r["total_sia_calls"] for r in net_results.values())
    total_neg = sum(r["neg_phi_count"] for r in net_results.values())
    total_ss_ties = sum(r["ss_tie_calls"] for r in net_results.values())
    total_unreach = sum(r["unreachable_calls"] for r in net_results.values())
    total_mc_ties = sum(r["exact_max_tie_states"] for r in net_results.values())
    total_spurious_cm = sum(r["spurious_infer_cm_edges"] for r in net_results.values())
    nets_with_spurious_cm = sum(1 for r in net_results.values() if r["spurious_infer_cm_edges"] > 0)
    worst_neg_rec = min(
        (r["worst_neg_info"] for r in net_results.values() if r["worst_neg_info"] is not None),
        key=lambda x: x["phi"],
        default=None,
    )

    elapsed_total = time.perf_counter() - t_start

    pyphi_audit = {
        "pyphi_version": "1.2.1.dev1470+gb78d0e342",
        "graphillion_stub_disclosed": True,
        "run_mode": "quick" if args.quick else "full",
        "unique_networks_evaluated": len(net_results),
        "total_sia_calls": total_sia,
        "unreachable_calls": total_unreach,
        "issues": {
            "PYPHI-PA-01_negative_sia_phi": {
                "file": "pyphi/new_big_phi/__init__.py:372-415",
                "count": total_neg,
                "rate_pct": round(100.0 * total_neg / max(total_sia, 1), 3),
                "worst_case": worst_neg_rec,
            },
            "PYPHI-PA-02_symmetry_breaks": {
                "file": "pyphi/new_big_phi/__init__.py:369-415",
                "bit_flip_duality_MAJ": sym_audit["bit_flip_duality_MAJ"],
                "pr_ag_swap_symmetry": sym_audit["pr_ag_swap_symmetry"],
            },
            "PYPHI-PA-03_system_state_ties": {
                "file": "pyphi/new_big_phi/__init__.py:369-370",
                "total_sia_calls_with_ties": total_ss_ties,
                "rate_pct": round(100.0 * total_ss_ties / max(total_sia, 1), 3),
                "divergence_probe": probes["system_state_tie_divergence"],
            },
            "PYPHI-PA-04_maximal_complex_tie_drops": {
                "file": "pyphi/new_big_phi/__init__.py:578-583",
                "states_with_exact_max_ties": total_mc_ties,
                "probe": probes["maximal_complex_tie_drop"],
            },
            "PYPHI-PA-05_infer_cm_spurious_edges": {
                "file": "pyphi/tpm.py:478",
                "total_spurious_edges": total_spurious_cm,
                "networks_affected": nets_with_spurious_cm,
                "total_networks": len(net_results),
            },
            "PYPHI-PA-06_cm_none_slowdown": probes["cm_none_slowdown"],
            "PYPHI-PA-07_precision_sensitivity": probes["precision_sensitivity"],
            "PYPHI-PA-08_state_unreachable_pickling_and_validation": probes["state_unreachable_and_validation"],
            "PYPHI-PA-09_conditionally_independent_2d_sbn": probes["conditionally_independent_2d_sbn"],
        },
    }

    summary = {
        "study": "algorithmic_delegation_principal_agent_n4",
        "run_mode": "quick" if args.quick else "full",
        "elapsed_s": round(elapsed_total, 2),
        "unique_networks": len(net_results),
        "total_cells": len(all_plan),
        "total_sia_calls": total_sia,
        "controls": controls,
        "hypotheses": hypotheses,
        "pyphi_audit_headline": {
            "neg_phi_calls": total_neg,
            "ss_tie_calls": total_ss_ties,
            "exact_max_tie_states": total_mc_ties,
            "spurious_infer_cm_edges": total_spurious_cm,
            "cm_none_max_slowdown_x": probes["cm_none_slowdown"]["max_slowdown_x"],
        },
    }

    # Print deterministic verification output
    for cname, cval in controls.items():
        status = "PASS" if cval["pass"] else "FAIL"
        print(f"{cname}: {status}")
    for hname, hval in hypotheses.items():
        print(f"{hname}: {hval['verdict']}")
    print(
        f"PYPHI_AUDIT: sia={total_sia} neg_phi={total_neg} ss_ties={total_ss_ties} "
        f"mc_ties={total_mc_ties} spurious_cm={total_spurious_cm}"
    )

    if args.quick:
        all_c_pass = all(v["pass"] for v in controls.values())
        if not all_c_pass:
            print("QUICK FAIL: one or more controls failed")
            sys.exit(1)
        print(f"QUICK OK ({elapsed_total:.1f}s)")
        return

    # Save full outputs to results/
    out_dir = Path(__file__).resolve().parent / "results"
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")
    (out_dir / "pyphi_audit.json").write_text(json.dumps(pyphi_audit, indent=2) + "\n")

    # Save results/cells.csv (all cells across A, B, C)
    all_cell_rows = slice_a_res + slice_b_res + slice_c_res
    csv_fields = [
        "slice",
        "alignment",
        "audit_topology",
        "rule",
        "d",
        "m",
        "eps",
        "net_key",
        "n_pos_states",
        "mean_top_phi",
        "mean_phi_pos_WHOLE_4",
        "max_phi_pos_WHOLE_4",
        "mean_phi_pos_PrAgAl",
        "mean_phi_pos_AgAlMo",
        "mean_phi_pos_PrAlMo",
        "mean_phi_pos_AgAl",
        "win_rate_WHOLE_4",
        "win_rate_PrAgAl",
        "win_rate_AgAlMo",
        "win_rate_PrAlMo",
        "win_rate_AgAl",
        "pr_inclusion_rate",
        "ag_inclusion_rate",
        "al_inclusion_rate",
        "mo_inclusion_rate",
        "ag_al_capture_rate",
        "surv_no_ag_rate",
        "dyad_win_rate",
        "triad_win_rate",
        "exact_max_tie_states",
        "neg_phi_count",
        "ss_tie_calls",
        "spurious_infer_cm_edges",
    ]
    with (out_dir / "cells.csv").open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=csv_fields)
        w.writeheader()
        for row in all_cell_rows:
            w.writerow({k: row[k] for k in csv_fields})

    # Save results/slice_a_winners.csv (compact per-cell winner distribution for Slice A)
    win_fields = ["alignment", "audit_topology", "rule", "d", "m", "n_pos_states"] + [
        f"win_{SUBSET_NAMES[s]}" for s in ALL_SUBSETS
    ]
    with (out_dir / "slice_a_winners.csv").open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=win_fields)
        w.writeheader()
        for row in slice_a_res:
            out_r = {
                "alignment": row["alignment"],
                "audit_topology": row["audit_topology"],
                "rule": row["rule"],
                "d": row["d"],
                "m": row["m"],
                "n_pos_states": row["n_pos_states"],
            }
            for s in ALL_SUBSETS:
                sn = SUBSET_NAMES[s]
                out_r[f"win_{sn}"] = round(row["win_shares"][sn], 6)
            w.writerow(out_r)

    print(f"FULL RUN COMPLETE ({elapsed_total:.1f}s) -> {out_dir}")


if __name__ == "__main__":
    main()
