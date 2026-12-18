"""Gatekeeper Attention Bottleneck & Algorithmic Feed Curation (n = 5).

Exact IIT-4.0 study of a 5-node creator-feed-user ecosystem (C1, C2, C3, F, U)
under four curation regimes:
  1. WinnerTakeAll_Top1 (concentration alpha in [1/3, 1.0])
  2. Trending_Majority  (2-of-3 consensus MAJ(C1, C2, C3))
  3. Diversity_Parity   (novelty/contrast XOR(C1, C2, C3))
  4. Softmax_Exploration (temperature T sweep with baseline scores (1.0, 0.5, 0.0))

Usage:
  python -m org_frontier.studies.gatekeeper_attention_bottleneck_n5.study --jobs 2
  python -m org_frontier.studies.gatekeeper_attention_bottleneck_n5.study --quick
"""

from __future__ import annotations

import argparse
import csv
import inspect
import itertools
import json
import math
import os
import time
from collections import Counter
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
from typing import Any

os.environ.setdefault("PYPHI_WELCOME_OFF", "yes")

import numpy as np
from scipy.stats import spearmanr
import pyphi
from pyphi import new_big_phi, network as pyphi_network, exceptions as pyphi_exc
from pyphi.new_big_phi import sia, maximal_complex, system_intrinsic_information
from pyphi.models.subsystem import SystemStateSpecification
from pyphi.tpm import ExplicitTPM

pyphi.config.PROGRESS_BARS = False
pyphi.config.PARALLEL = False

NODE_LABELS = ("C1", "C2", "C3", "F", "U")
N_NODES = 5
ALL_SUBSETS = [
    comb for k in range(2, N_NODES + 1) for comb in itertools.combinations(range(N_NODES), k)
]
SOFTMAX_SCORES = np.array([1.0, 0.5, 0.0], dtype=float)
STUDY_DIR = Path(__file__).resolve().parent
RESULTS_DIR = STUDY_DIR / "results"


def subset_label(nodes: tuple[int, ...]) -> str:
    return "".join(NODE_LABELS[i] for i in nodes)


def softmax_weights(temp: float) -> np.ndarray:
    scaled = SOFTMAX_SCORES / float(temp)
    scaled = scaled - np.max(scaled)
    ex = np.exp(scaled)
    return ex / np.sum(ex)


def build_tpm(
    regime: str,
    param: float | None = None,
    feedback_mode: str = "user_only",
    eps: float = 0.05,
    decoupled_user: bool = False,
) -> tuple[np.ndarray, np.ndarray, dict[str, Any]]:
    """Construct exact state-by-node TPM (32 x 5, little-endian) and inferred CM."""
    tpm = np.zeros((1 << N_NODES, N_NODES), dtype=float)
    weights = None
    if regime == "Softmax_Exploration":
        assert param is not None
        weights = softmax_weights(param)

    for idx in range(1 << N_NODES):
        c1 = (idx >> 0) & 1
        c2 = (idx >> 1) & 1
        c3 = (idx >> 2) & 1
        f = (idx >> 3) & 1
        u = (idx >> 4) & 1

        if regime == "WinnerTakeAll_Top1":
            assert param is not None
            alpha = float(param)
            q_f = alpha * c1 + 0.5 * (1.0 - alpha) * (c2 + c3)
        elif regime == "Trending_Majority":
            q_f = 1.0 if (c1 + c2 + c3) >= 2 else 0.0
        elif regime == "Diversity_Parity":
            q_f = float((c1 + c2 + c3) % 2)
        elif regime == "Softmax_Exploration":
            assert weights is not None
            q_f = float(weights[0] * c1 + weights[1] * c2 + weights[2] * c3)
        else:
            raise ValueError(f"Unknown regime: {regime}")

        if feedback_mode == "user_only":
            q_c = float(u)
        elif feedback_mode == "user_and_feed":
            q_c = 0.5 * u + 0.5 * f
        else:
            raise ValueError(f"Unknown feedback_mode: {feedback_mode}")

        p_c = (1.0 - 2.0 * eps) * q_c + eps
        p_f = (1.0 - 2.0 * eps) * q_f + eps
        p_u = 0.5 if decoupled_user else ((1.0 - 2.0 * eps) * float(f) + eps)

        tpm[idx] = [p_c, p_c, p_c, p_f, p_u]

    cm = ExplicitTPM(tpm).infer_cm()
    meta: dict[str, Any] = {
        "regime": regime,
        "param": param,
        "feedback_mode": feedback_mode,
        "eps": eps,
        "decoupled_user": decoupled_user,
        "cm_edges": int(cm.sum()),
    }
    if weights is not None:
        meta["softmax_weights"] = [round(float(w), 8) for w in weights]
    return tpm, cm, meta


def permute_tpm(tpm: np.ndarray, perm: tuple[int, ...]) -> np.ndarray:
    """Relabel nodes so new node i corresponds to old node perm[i]."""
    n = tpm.shape[1]
    out = np.zeros_like(tpm)
    for new_idx in range(1 << n):
        old_idx = 0
        for new_i in range(n):
            bit = (new_idx >> new_i) & 1
            old_idx |= bit << perm[new_i]
        for new_i in range(n):
            out[new_idx, new_i] = tpm[old_idx, perm[new_i]]
    return out


def reachable_state_indices(tpm: np.ndarray, tol: float = 1e-12) -> list[int]:
    """Return all state indices s' that have P(s' | s) > tol for some s."""
    n = tpm.shape[1]
    reach = []
    for next_idx in range(1 << n):
        bits = np.array([(next_idx >> i) & 1 for i in range(n)], dtype=float)
        probs = np.prod(np.where(bits == 1, tpm, 1.0 - tpm), axis=1)
        if np.any(probs > tol):
            reach.append(next_idx)
    return reach


def check_system_state_ties(sub: pyphi.Subsystem) -> tuple[int, int]:
    """Return (n_cause_ties, n_effect_ties) for system_intrinsic_information."""
    si = system_intrinsic_information(sub)
    c_ties = len(si.cause.ties) if hasattr(si.cause, "ties") else 1
    e_ties = len(si.effect.ties) if hasattr(si.effect, "ties") else 1
    return int(c_ties), int(e_ties)


def evaluate_config(task: dict[str, Any]) -> dict[str, Any]:
    """Evaluate exact IIT-4.0 Phi_4 on all 26 non-trivial subsets across target states."""
    pyphi.config.PROGRESS_BARS = False
    pyphi.config.PARALLEL = False

    t0 = time.perf_counter()
    cfg_id = task["config_id"]
    tpm, cm, meta = build_tpm(
        regime=task["regime"],
        param=task.get("param"),
        feedback_mode=task.get("feedback_mode", "user_only"),
        eps=task.get("eps", 0.05),
        decoupled_user=task.get("decoupled_user", False),
    )
    net = pyphi.Network(tpm, cm=cm, node_labels=NODE_LABELS)

    state_indices: list[int] = task.get("state_indices") or reachable_state_indices(tpm)
    state_rows: list[dict[str, Any]] = []

    winner_counter: Counter[str] = Counter()
    neg_full_count = 0
    neg_any_count = 0
    worst_neg_phi = 0.0
    tie_state_count = 0
    subset_unreachable_count = 0
    sys_state_tie_states = 0
    full_pos_phis: list[float] = []
    full_raw_phis: list[float] = []

    c1fu_unique = 0
    fu_unique = 0
    full_unique = 0
    full_in_ties = 0
    subcore_le3 = 0
    c2_or_c3_in_any_mc = 0
    u_in_any_mc = 0
    pos_any_states = 0

    for s_idx in state_indices:
        st = tuple((s_idx >> i) & 1 for i in range(N_NODES))
        ts0 = time.perf_counter()

        sub_phis: dict[tuple[int, ...], float] = {}
        state_neg_subs = 0
        state_worst_neg = 0.0

        for sub_nodes in ALL_SUBSETS:
            try:
                sub = pyphi.Subsystem(net, st, nodes=sub_nodes)
                r = sia(sub)
                val = float(r.phi)
            except pyphi_exc.StateUnreachableError:
                subset_unreachable_count += 1
                val = 0.0
            sub_phis[sub_nodes] = val
            if val < -1e-12:
                state_neg_subs += 1
                if val < state_worst_neg:
                    state_worst_neg = val

        full_phi = sub_phis[(0, 1, 2, 3, 4)]
        full_phi_pos = max(0.0, full_phi)
        full_raw_phis.append(full_phi)
        full_pos_phis.append(full_phi_pos)

        if full_phi < -1e-12:
            neg_full_count += 1
        if state_neg_subs > 0:
            neg_any_count += state_neg_subs
            if state_worst_neg < worst_neg_phi:
                worst_neg_phi = state_worst_neg

        full_sub = pyphi.Subsystem(net, st, nodes=(0, 1, 2, 3, 4))
        c_ties, e_ties = check_system_state_ties(full_sub)
        if c_ties > 1 or e_ties > 1:
            sys_state_tie_states += 1

        max_pos_phi = max(max(0.0, v) for v in sub_phis.values())
        if max_pos_phi > 1e-9:
            pos_any_states += 1
            winners = [k for k, v in sub_phis.items() if abs(v - max_pos_phi) <= 1e-9]
            winner_labels = [subset_label(k) for k in winners]
            if len(winners) > 1:
                tie_state_count += 1
                unique_winner = "TIE"
                winner_counter["TIE:" + "|".join(sorted(winner_labels))] += 1
            else:
                unique_winner = winner_labels[0]
                winner_counter[unique_winner] += 1
                if winners[0] == (0, 3, 4):
                    c1fu_unique += 1
                if winners[0] == (3, 4):
                    fu_unique += 1
                if winners[0] == (0, 1, 2, 3, 4):
                    full_unique += 1
            if (0, 1, 2, 3, 4) in winners:
                full_in_ties += 1
            if all(len(w) <= 3 for w in winners):
                subcore_le3 += 1
            if any((1 in w or 2 in w) for w in winners):
                c2_or_c3_in_any_mc += 1
            if any((4 in w) for w in winners):
                u_in_any_mc += 1
        else:
            winners = []
            winner_labels = []
            unique_winner = "NONE"
            winner_counter["NONE"] += 1

        state_rows.append(
            {
                "config_id": cfg_id,
                "state_idx": s_idx,
                "state": "".join(str(b) for b in st),
                "full_phi": round(full_phi, 9),
                "full_phi_pos": round(full_phi_pos, 9),
                "max_pos_phi": round(max_pos_phi, 9),
                "unique_winner": unique_winner,
                "winners": "|".join(winner_labels),
                "n_winners": len(winners),
                "phi_C1FU": round(sub_phis[(0, 3, 4)], 9),
                "phi_C2FU": round(sub_phis[(1, 3, 4)], 9),
                "phi_C3FU": round(sub_phis[(2, 3, 4)], 9),
                "phi_FU": round(sub_phis[(3, 4)], 9),
                "phi_C1F": round(sub_phis[(0, 3)], 9),
                "n_neg_subs": state_neg_subs,
                "worst_neg_phi": round(state_worst_neg, 9),
                "c_ties": c_ties,
                "e_ties": e_ties,
                "wall_s": round(time.perf_counter() - ts0, 4),
            }
        )

    n_st = len(state_indices)
    wall_s = time.perf_counter() - t0
    summary = {
        "config_id": cfg_id,
        "block": task["block"],
        **meta,
        "n_states": n_st,
        "mean_full_phi_pos": float(np.mean(full_pos_phis)) if n_st else 0.0,
        "max_full_phi_pos": float(np.max(full_pos_phis)) if n_st else 0.0,
        "mean_full_phi_raw": float(np.mean(full_raw_phis)) if n_st else 0.0,
        "frac_full_pos": float(sum(v > 1e-9 for v in full_pos_phis) / n_st) if n_st else 0.0,
        "frac_full_unique_mc": float(full_unique / n_st) if n_st else 0.0,
        "frac_full_in_mc_ties": float(full_in_ties / n_st) if n_st else 0.0,
        "frac_C1FU_unique_mc": float(c1fu_unique / n_st) if n_st else 0.0,
        "frac_FU_unique_mc": float(fu_unique / n_st) if n_st else 0.0,
        "frac_subcore_le3_of_pos": float(subcore_le3 / pos_any_states) if pos_any_states else 0.0,
        "frac_C2_or_C3_in_any_mc": float(c2_or_c3_in_any_mc / n_st) if n_st else 0.0,
        "frac_U_in_any_mc": float(u_in_any_mc / n_st) if n_st else 0.0,
        "pos_any_states": pos_any_states,
        "tie_state_count": tie_state_count,
        "neg_full_count": neg_full_count,
        "neg_any_count": neg_any_count,
        "worst_neg_phi": float(worst_neg_phi),
        "sys_state_tie_states": sys_state_tie_states,
        "subset_unreachable_count": subset_unreachable_count,
        "winner_counts": dict(winner_counter),
        "wall_s": round(wall_s, 3),
    }
    return {"summary": summary, "state_rows": state_rows}


def run_permutation_control(state_indices: list[int], mc_state_indices: list[int]) -> dict[str, Any]:
    """Control C2: Test C1/C2/C3 permutation invariance on symmetric regimes."""
    pyphi.config.PROGRESS_BARS = False
    pyphi.config.PARALLEL = False

    regimes = [
        ("Trending_Majority", None),
        ("Diversity_Parity", None),
        ("WinnerTakeAll_Top1", 1.0 / 3.0),
    ]
    perms = {
        "cyclic_120": (1, 2, 0, 3, 4),
        "swap_102": (1, 0, 2, 3, 4),
    }

    max_pos_diff = 0.0
    pos_checked = 0
    neg_breaks: list[dict[str, Any]] = []
    mc_breaks: list[dict[str, Any]] = []
    mc_checked = 0

    for regime, param in regimes:
        tpm, cm, _ = build_tpm(regime, param, feedback_mode="user_only", eps=0.05)
        net_base = pyphi.Network(tpm, cm=cm, node_labels=NODE_LABELS)

        # Cache base evaluations once per (regime, state)
        base_phi: dict[int, float] = {}
        base_mc: dict[int, tuple[set[int], float]] = {}
        for s_idx in state_indices:
            st = tuple((s_idx >> i) & 1 for i in range(N_NODES))
            base_phi[s_idx] = float(sia(pyphi.Subsystem(net_base, st, nodes=(0, 1, 2, 3, 4))).phi)
            if s_idx in mc_state_indices:
                mc0 = maximal_complex(net_base, st)
                try:
                    base_mc[s_idx] = (set(mc0.node_indices), float(mc0.phi))
                except AttributeError:
                    base_mc[s_idx] = (set(), 0.0)

        for perm_name, perm in perms.items():
            tpm_p = permute_tpm(tpm, perm)
            cm_p = ExplicitTPM(tpm_p).infer_cm()
            net_p = pyphi.Network(tpm_p, cm=cm_p, node_labels=NODE_LABELS)

            for s_idx in state_indices:
                st = tuple((s_idx >> i) & 1 for i in range(N_NODES))
                st_p = tuple(st[perm[i]] for i in range(N_NODES))

                phi0 = base_phi[s_idx]
                phip = float(sia(pyphi.Subsystem(net_p, st_p, nodes=(0, 1, 2, 3, 4))).phi)
                diff = abs(phi0 - phip)

                if phi0 > 1e-9 or phip > 1e-9:
                    pos_checked += 1
                    if diff > max_pos_diff:
                        max_pos_diff = diff
                elif diff > 1e-9:
                    neg_breaks.append(
                        {
                            "regime": regime,
                            "param": param,
                            "perm": perm_name,
                            "state": "".join(str(b) for b in st),
                            "phi_base": round(phi0, 9),
                            "phi_perm": round(phip, 9),
                            "abs_diff": round(diff, 9),
                        }
                    )

                if s_idx in mc_state_indices:
                    mc_checked += 1
                    n0, p0 = base_mc[s_idx]
                    mcp = maximal_complex(net_p, st_p)
                    try:
                        np_mapped = {perm[i] for i in mcp.node_indices}
                        pp = float(mcp.phi)
                    except AttributeError:
                        np_mapped, pp = set(), 0.0

                    if n0 != np_mapped:
                        mc_breaks.append(
                            {
                                "regime": regime,
                                "param": param,
                                "perm": perm_name,
                                "state": "".join(str(b) for b in st),
                                "mc_base": subset_label(tuple(sorted(n0))) if n0 else "NONE",
                                "mc_perm_mapped": subset_label(tuple(sorted(np_mapped))) if np_mapped else "NONE",
                                "phi_base": round(p0, 9),
                                "phi_perm": round(pp, 9),
                            }
                        )

    return {
        "pos_checked": pos_checked,
        "max_pos_diff": max_pos_diff,
        "pass_positive_invariance": max_pos_diff < 1e-12,
        "n_neg_sia_breaks": len(neg_breaks),
        "worst_neg_sia_break": max((b["abs_diff"] for b in neg_breaks), default=0.0),
        "neg_breaks_sample": neg_breaks[:10],
        "mc_checked": mc_checked,
        "n_mc_tie_breaks": len(mc_breaks),
        "mc_breaks_sample": mc_breaks[:10],
    }


def run_pyphi_upstream_audit(
    perm_result: dict[str, Any],
    all_summaries: list[dict[str, Any]],
    quick: bool = False,
) -> dict[str, Any]:
    """Run targeted PyPhi 4.0 upstream issue probes and record file/line references."""
    pyphi.config.PROGRESS_BARS = False
    pyphi.config.PARALLEL = False

    def loc(obj: Any) -> str:
        src, start = inspect.getsourcelines(obj)
        path = inspect.getsourcefile(obj) or ""
        if "site-packages/" in path:
            path = path.split("site-packages/", 1)[1]
        return f"{path}:{start}-{start + len(src) - 1}"

    # 1. cm=None vs infer_cm() slowdown on starved WTA(1.0) & low-T Softmax
    probe_states = [0] if quick else [0, 7, 24, 31]
    cm_cost_probes = []
    cases = (
        [("WTA_alpha_1.0", "WinnerTakeAll_Top1", 1.0)]
        if quick
        else [
            ("WTA_alpha_1.0", "WinnerTakeAll_Top1", 1.0),
            ("Softmax_T_0.05", "Softmax_Exploration", 0.05),
            ("Softmax_T_0.01", "Softmax_Exploration", 0.01),
        ]
    )
    for label, regime, param in cases:
        tpm, cm_inf, _ = build_tpm(regime, param, feedback_mode="user_only", eps=0.05)
        net_inf = pyphi.Network(tpm, cm=cm_inf, node_labels=NODE_LABELS)
        net_none = pyphi.Network(tpm, cm=None, node_labels=NODE_LABELS)

        t0 = time.perf_counter()
        phis_inf = []
        for s_idx in probe_states:
            st = tuple((s_idx >> i) & 1 for i in range(N_NODES))
            phis_inf.append(float(sia(pyphi.Subsystem(net_inf, st)).phi))
        t_inf = time.perf_counter() - t0

        t1 = time.perf_counter()
        phis_none = []
        for s_idx in probe_states:
            st = tuple((s_idx >> i) & 1 for i in range(N_NODES))
            phis_none.append(float(sia(pyphi.Subsystem(net_none, st)).phi))
        t_none = time.perf_counter() - t1

        cm_cost_probes.append(
            {
                "case": label,
                "n_states": len(probe_states),
                "cm_inferred_edges": int(cm_inf.sum()),
                "cm_none_edges": int(net_none.cm.sum()),
                "wall_s_infer_cm": round(t_inf, 5),
                "wall_s_cm_none": round(t_none, 5),
                "slowdown_factor": round(t_none / max(t_inf, 1e-9), 2),
                "max_phi_infer_cm": round(max(phis_inf), 12),
                "max_phi_cm_none": round(max(phis_none), 12),
                "min_phi_infer_cm": round(min(phis_inf), 12),
                "min_phi_cm_none": round(min(phis_none), 12),
            }
        )

    # 2. Partition-order dependence of negative sia.phi (minimal reproducer)
    tpm_maj, cm_maj, _ = build_tpm("Trending_Majority", None, "user_only", eps=0.05)
    net_maj = pyphi.Network(tpm_maj, cm=cm_maj, node_labels=NODE_LABELS)
    neg_order_repro = None
    for s_idx in ([0, 1, 7] if quick else range(32)):
        st = tuple((s_idx >> i) & 1 for i in range(N_NODES))
        sub = pyphi.Subsystem(net_maj, st)
        r_def = sia(sub)
        if float(r_def.phi) < -1e-9:
            parts = list(pyphi.partition.system_partitions(sub.cut_indices, node_labels=sub.node_labels))
            r_rev = sia(sub, partitions=list(reversed(parts)))
            if abs(float(r_def.phi) - float(r_rev.phi)) > 1e-9:
                neg_order_repro = {
                    "regime": "Trending_Majority",
                    "state": "".join(str(b) for b in st),
                    "n_partitions": len(parts),
                    "phi_default_order": round(float(r_def.phi), 9),
                    "phi_reversed_order": round(float(r_rev.phi), 9),
                    "abs_diff": round(abs(float(r_def.phi) - float(r_rev.phi)), 9),
                }
                break

    # 3. system_state ties divergence probe (capped to 2x2=4 evals per state)
    sys_tie_diffs: list[dict[str, Any]] = []
    probe_tie_states = [0] if quick else [0, 1, 7, 24]
    tie_regimes = (
        [("Trending_Majority", None)]
        if quick
        else [("Trending_Majority", None), ("WinnerTakeAll_Top1", 1.0 / 3.0), ("Diversity_Parity", None)]
    )
    for reg, p in tie_regimes:
        tpm_r, cm_r, _ = build_tpm(reg, p, "user_only", eps=0.05)
        net_r = pyphi.Network(tpm_r, cm=cm_r, node_labels=NODE_LABELS)
        for s_idx in probe_tie_states:
            st = tuple((s_idx >> i) & 1 for i in range(N_NODES))
            sub = pyphi.Subsystem(net_r, st)
            si = system_intrinsic_information(sub)
            c_ties = list(si.cause.ties) if hasattr(si.cause, "ties") else [si.cause]
            e_ties = list(si.effect.ties) if hasattr(si.effect, "ties") else [si.effect]
            if len(c_ties) > 1 or len(e_ties) > 1:
                phis = []
                for ct in c_ties[:2]:
                    for et in e_ties[:2]:
                        spec = SystemStateSpecification(cause=ct, effect=et)
                        phis.append(float(sia(sub, system_state=spec).phi))
                spread = max(phis) - min(phis)
                if spread > 1e-9:
                    sys_tie_diffs.append(
                        {
                            "regime": reg,
                            "state": "".join(str(b) for b in st),
                            "n_cause_ties": len(c_ties),
                            "n_effect_ties": len(e_ties),
                            "phi_min": round(min(phis), 9),
                            "phi_max": round(max(phis), 9),
                            "spread": round(spread, 9),
                        }
                    )

    # 4. NullPhiStructure AttributeError on decoupled user states
    tpm_c1, cm_c1, _ = build_tpm("Trending_Majority", None, "user_only", eps=0.05, decoupled_user=True)
    net_c1 = pyphi.Network(tpm_c1, cm=cm_c1, node_labels=NODE_LABELS)
    null_mc_tested = 2 if quick else 8
    null_mc_errors = 0
    for s_idx in range(null_mc_tested):
        st = tuple((s_idx >> i) & 1 for i in range(N_NODES))
        mc = maximal_complex(net_c1, st)
        try:
            _ = mc.node_indices
        except AttributeError:
            null_mc_errors += 1

    total_neg_full = sum(s["neg_full_count"] for s in all_summaries)
    total_neg_any = sum(s["neg_any_count"] for s in all_summaries)
    worst_neg = min((s["worst_neg_phi"] for s in all_summaries), default=0.0)
    total_ties = sum(s["tie_state_count"] for s in all_summaries)
    total_sys_state_ties = sum(s["sys_state_tie_states"] for s in all_summaries)
    total_sub_unreachable = sum(s["subset_unreachable_count"] for s in all_summaries)

    issues = [
        {
            "id": "PYPHI-BOTTLENECK-01",
            "severity": "High",
            "title": "Network(tpm, cm=None) defaults to all-ones CM, defeating connectivity.is_strong() on starved WinnerTakeAll TPMs",
            "location": loc(pyphi_network.Network._build_cm) + "; " + loc(new_big_phi.sia),
            "evidence": cm_cost_probes[0],
        },
        {
            "id": "PYPHI-BOTTLENECK-02",
            "severity": "High",
            "title": "Negative sia.phi short-circuiting breaks C1/C2/C3 node-permutation invariance and partition-order invariance",
            "location": loc(new_big_phi.sia),
            "evidence": {
                "total_neg_full_evals": total_neg_full,
                "total_neg_subset_evals": total_neg_any,
                "worst_neg_phi": round(worst_neg, 9),
                "n_permutation_breaks": perm_result["n_neg_sia_breaks"],
                "worst_permutation_break": round(perm_result["worst_neg_sia_break"], 9),
                "partition_order_repro": neg_order_repro,
            },
        },
        {
            "id": "PYPHI-BOTTLENECK-03",
            "severity": "Medium",
            "title": "maximal_complex() silently drops tied maximal complexes and breaks symmetric C1/C2/C3 permutation invariance",
            "location": loc(new_big_phi.maximal_complex),
            "evidence": {
                "total_tied_states": total_ties,
                "mc_checked": perm_result["mc_checked"],
                "n_mc_permutation_breaks": perm_result["n_mc_tie_breaks"],
                "sample_breaks": perm_result["mc_breaks_sample"][:5],
            },
        },
        {
            "id": "PYPHI-BOTTLENECK-04",
            "severity": "Medium",
            "title": "maximal_complex() returns NullPhiStructure lacking .node_indices/.phi on decoupled zero-Phi states",
            "location": loc(new_big_phi.maximal_complex),
            "evidence": {
                "tested_states": null_mc_tested,
                "attr_error_count": null_mc_errors,
            },
        },
        {
            "id": "PYPHI-BOTTLENECK-05",
            "severity": "Medium",
            "title": "system_intrinsic_information() ties on symmetric n=5 bottleneck states and sia.phi sensitivity",
            "location": loc(new_big_phi.system_intrinsic_information),
            "evidence": {
                "total_sys_state_tie_states": total_sys_state_ties,
                "n_divergent_tie_states_probed": len(sys_tie_diffs),
                "sample_divergences": sys_tie_diffs[:5],
            },
        },
    ]

    return {
        "pyphi_version": "1.2.1.dev1470+gb78d0e342",
        "cm_cost_probes": cm_cost_probes,
        "permutation_control": perm_result,
        "partition_order_repro": neg_order_repro,
        "sys_state_tie_divergences": sys_tie_diffs,
        "null_mc_probe": {"tested": null_mc_tested, "attr_errors": null_mc_errors},
        "totals": {
            "total_neg_full_evals": total_neg_full,
            "total_neg_subset_evals": total_neg_any,
            "worst_neg_phi": round(worst_neg, 9),
            "total_tied_states": total_ties,
            "total_sys_state_tie_states": total_sys_state_ties,
            "total_subset_unreachable_evals": total_sub_unreachable,
        },
        "issues": issues,
    }


def build_task_list(quick: bool = False) -> list[dict[str, Any]]:
    tasks: list[dict[str, Any]] = []
    q_states = [0] if quick else list(range(32))

    # Block 1: WinnerTakeAll_Top1 (user_only, eps=0.05)
    wta_alphas = [1.0 / 3.0, 0.75, 1.0] if quick else [1.0 / 3.0, 0.45, 0.55, 0.65, 0.75, 0.85, 0.95, 1.0]
    for a in wta_alphas:
        tasks.append(
            {
                "config_id": f"wta_uonly_a{a:.4f}",
                "block": "wta_user_only",
                "regime": "WinnerTakeAll_Top1",
                "param": a,
                "feedback_mode": "user_only",
                "eps": 0.05,
                "state_indices": q_states,
            }
        )

    # Block 2: WinnerTakeAll_Top1 (user_and_feed, eps=0.05)
    wta_uf_alphas = [1.0 / 3.0, 1.0] if quick else [1.0 / 3.0, 0.65, 0.85, 1.0]
    for a in wta_uf_alphas:
        tasks.append(
            {
                "config_id": f"wta_ufeed_a{a:.4f}",
                "block": "wta_user_and_feed",
                "regime": "WinnerTakeAll_Top1",
                "param": a,
                "feedback_mode": "user_and_feed",
                "eps": 0.05,
                "state_indices": q_states,
            }
        )

    # Block 3: Trending_Majority & Diversity_Parity (both feedback modes, eps=0.05)
    for regime in ("Trending_Majority", "Diversity_Parity"):
        for fb in ("user_only", "user_and_feed"):
            tasks.append(
                {
                    "config_id": f"{regime.lower()}_{fb}",
                    "block": "core_regimes",
                    "regime": regime,
                    "param": None,
                    "feedback_mode": fb,
                    "eps": 0.05,
                    "state_indices": q_states,
                }
            )

    # Block 4: Softmax_Exploration (user_only, eps=0.05)
    temps = [0.05, 0.50, 10.0] if quick else [0.05, 0.15, 0.30, 0.50, 0.80, 1.50, 3.00, 10.0]
    for t in temps:
        tasks.append(
            {
                "config_id": f"softmax_uonly_T{t:.2f}",
                "block": "softmax_user_only",
                "regime": "Softmax_Exploration",
                "param": t,
                "feedback_mode": "user_only",
                "eps": 0.05,
                "state_indices": q_states,
            }
        )

    # Block 5: Deterministic anchor (eps=0.0, user_only, reachable states)
    for label, regime, param in [
        ("det_wta_a1.0", "WinnerTakeAll_Top1", 1.0),
        ("det_trending_maj", "Trending_Majority", None),
        ("det_diversity_parity", "Diversity_Parity", None),
        ("det_uniform", "WinnerTakeAll_Top1", 1.0 / 3.0),
    ]:
        tasks.append(
            {
                "config_id": label,
                "block": "deterministic_anchor",
                "regime": regime,
                "param": param,
                "feedback_mode": "user_only",
                "eps": 0.0,
                "state_indices": None,
            }
        )

    # Block 6: Control C1 (decoupled user, eps=0.05)
    for label, regime, param in [
        ("ctrl_c1_wta", "WinnerTakeAll_Top1", 0.65),
        ("ctrl_c1_maj", "Trending_Majority", None),
        ("ctrl_c1_xor", "Diversity_Parity", None),
        ("ctrl_c1_softmax", "Softmax_Exploration", 0.50),
    ]:
        tasks.append(
            {
                "config_id": label,
                "block": "control_c1_decoupled_user",
                "regime": regime,
                "param": param,
                "feedback_mode": "user_only",
                "eps": 0.05,
                "decoupled_user": True,
                "state_indices": q_states,
            }
        )

    return tasks


def score_hypotheses(
    summaries: list[dict[str, Any]],
    perm_result: dict[str, Any],
    audit: dict[str, Any],
) -> dict[str, Any]:
    by_id = {s["config_id"]: s for s in summaries}

    # Controls
    c1_rows = [s for s in summaries if s["block"] == "control_c1_decoupled_user"]
    c1_max_phi = max((s["max_full_phi_pos"] for s in c1_rows), default=0.0)
    c1_max_u = max((s["frac_U_in_any_mc"] for s in c1_rows), default=0.0)
    c1_pass = (c1_max_phi == 0.0) and (c1_max_u == 0.0)

    c2_pass = bool(perm_result["pass_positive_invariance"])

    c3_rows = [by_id["wta_uonly_a1.0000"], by_id["wta_ufeed_a1.0000"]]
    c3_max_phi = max(s["max_full_phi_pos"] for s in c3_rows)
    c3_max_c23 = max(s["frac_C2_or_C3_in_any_mc"] for s in c3_rows)
    c3_pass = (c3_max_phi == 0.0) and (c3_max_c23 == 0.0)

    # H1: Winner-Take-All Collapse into {C1, F, U}
    wta_u = sorted(
        [s for s in summaries if s["block"] == "wta_user_only"],
        key=lambda x: x["param"],
    )
    alphas = [s["param"] for s in wta_u]
    wta_means = [s["mean_full_phi_pos"] for s in wta_u]
    rho_h1 = float(spearmanr(alphas, wta_means).statistic) if len(alphas) >= 3 else float("nan")
    wta_a1 = by_id["wta_uonly_a1.0000"]
    wta_ge75 = [s for s in wta_u if s["param"] >= 0.75 - 1e-9]
    min_c1fu_ge75 = min(s["frac_C1FU_unique_mc"] for s in wta_ge75)
    a1_c1fu_of_pos = (
        (wta_a1["winner_counts"].get("C1FU", 0) / wta_a1["pos_any_states"])
        if wta_a1["pos_any_states"] > 0
        else 0.0
    )
    h1_pass = (
        (not math.isnan(rho_h1))
        and (rho_h1 <= -0.90)
        and (wta_a1["max_full_phi_pos"] == 0.0)
        and (min_c1fu_ge75 >= 0.50)
        and (a1_c1fu_of_pos >= 1.0 - 1e-9)
        and (wta_a1["frac_C2_or_C3_in_any_mc"] == 0.0)
    )

    # H2: Diversity_Parity vs Trending_Majority
    xor_u = by_id["diversity_parity_user_only"]
    maj_u = by_id["trending_majority_user_only"]
    h2_ratio = xor_u["mean_full_phi_pos"] / max(maj_u["mean_full_phi_pos"], 1e-12)
    h2_pass = (
        (h2_ratio >= 2.0)
        and (xor_u["frac_full_unique_mc"] >= 0.25)
        and (maj_u["frac_full_unique_mc"] <= 0.10)
    )

    # H3: Feed-to-Creator Feedback reduces mean full Phi_4 & increases |S|<=3 subcore share
    h3_pairs = [
        ("Trending_Majority", by_id["trending_majority_user_only"], by_id["trending_majority_user_and_feed"]),
        ("Diversity_Parity", by_id["diversity_parity_user_only"], by_id["diversity_parity_user_and_feed"]),
        ("WTA_uniform", by_id["wta_uonly_a0.3333"], by_id["wta_ufeed_a0.3333"]),
    ]
    h3_all_drop_phi = all(uf["mean_full_phi_pos"] < uo["mean_full_phi_pos"] for _, uo, uf in h3_pairs)
    h3_all_raise_sub = all(uf["frac_subcore_le3_of_pos"] >= uo["frac_subcore_le3_of_pos"] for _, uo, uf in h3_pairs)
    h3_pass = h3_all_drop_phi and h3_all_raise_sub

    # H4: Interior optimal exploration temperature T*
    sm_rows = sorted(
        [s for s in summaries if s["block"] == "softmax_user_only"],
        key=lambda x: x["param"],
    )
    best_sm = max(sm_rows, key=lambda x: x["mean_full_phi_pos"])
    t_low = sm_rows[0]
    t_high = sm_rows[-1]
    t_star = best_sm["param"]
    h4_pass = (
        (0.15 < t_star < 3.00)
        and (best_sm["mean_full_phi_pos"] >= 1.10 * t_low["mean_full_phi_pos"])
        and (best_sm["mean_full_phi_pos"] >= 1.10 * t_high["mean_full_phi_pos"])
    )

    # H5: Deterministic anchor alignment
    det_xor = by_id["det_diversity_parity"]
    det_maj = by_id["det_trending_maj"]
    det_wta1 = by_id["det_wta_a1.0"]
    det_rank_ok = det_xor["max_full_phi_pos"] > det_maj["max_full_phi_pos"] > det_wta1["max_full_phi_pos"] == 0.0
    noisy_rank_ok = xor_u["max_full_phi_pos"] > maj_u["max_full_phi_pos"] > wta_a1["max_full_phi_pos"] == 0.0
    det_c1fu_only = (det_wta1["frac_C2_or_C3_in_any_mc"] == 0.0) and (
        det_wta1["winner_counts"].get("C1FU", 0) == det_wta1["pos_any_states"]
    )
    h5_pass = det_rank_ok and noisy_rank_ok and det_c1fu_only and (a1_c1fu_of_pos >= 1.0 - 1e-9)

    # H6: PyPhi upstream issues (>= 2 of 3 concrete probes triggered)
    cond_a = perm_result["n_neg_sia_breaks"] > 0
    cond_b = perm_result["n_mc_tie_breaks"] > 0
    cond_c = audit["cm_cost_probes"][0]["slowdown_factor"] >= 5.0
    h6_hits = int(cond_a) + int(cond_b) + int(cond_c)
    h6_pass = h6_hits >= 2

    return {
        "controls": {
            "C1_decoupled_user": {"pass": c1_pass, "max_full_phi": c1_max_phi, "max_frac_U_in_mc": c1_max_u},
            "C2_permutation": {
                "pass": c2_pass,
                "pos_checked": perm_result["pos_checked"],
                "max_pos_diff": perm_result["max_pos_diff"],
            },
            "C3_starvation": {"pass": c3_pass, "max_full_phi": c3_max_phi, "max_frac_C2C3": c3_max_c23},
        },
        "hypotheses": {
            "H1": {
                "verdict": "SUPPORTED" if h1_pass else "REFUTED",
                "spearman_rho": round(rho_h1, 6),
                "min_C1FU_unique_ge75": round(min_c1fu_ge75, 6),
                "a1_C1FU_of_pos": round(a1_c1fu_of_pos, 6),
                "a1_max_full_phi": wta_a1["max_full_phi_pos"],
            },
            "H2": {
                "verdict": "SUPPORTED" if h2_pass else "REFUTED",
                "xor_mean_full_phi_pos": round(xor_u["mean_full_phi_pos"], 6),
                "maj_mean_full_phi_pos": round(maj_u["mean_full_phi_pos"], 6),
                "ratio_xor_over_maj": round(h2_ratio, 4),
                "xor_frac_full_unique": round(xor_u["frac_full_unique_mc"], 6),
                "maj_frac_full_unique": round(maj_u["frac_full_unique_mc"], 6),
            },
            "H3": {
                "verdict": "SUPPORTED" if h3_pass else "REFUTED",
                "all_drop_phi": h3_all_drop_phi,
                "all_raise_subcore": h3_all_raise_sub,
                "pairs": [
                    {
                        "name": name,
                        "uonly_mean_phi": round(uo["mean_full_phi_pos"], 6),
                        "ufeed_mean_phi": round(uf["mean_full_phi_pos"], 6),
                        "uonly_suble3": round(uo["frac_subcore_le3_of_pos"], 6),
                        "ufeed_suble3": round(uf["frac_subcore_le3_of_pos"], 6),
                    }
                    for name, uo, uf in h3_pairs
                ],
            },
            "H4": {
                "verdict": "SUPPORTED" if h4_pass else "REFUTED",
                "best_T": t_star,
                "best_mean_full_phi_pos": round(best_sm["mean_full_phi_pos"], 6),
                "T_low_mean": round(t_low["mean_full_phi_pos"], 6),
                "T_high_mean": round(t_high["mean_full_phi_pos"], 6),
            },
            "H5": {
                "verdict": "SUPPORTED" if h5_pass else "REFUTED",
                "det_xor_max": round(det_xor["max_full_phi_pos"], 6),
                "det_maj_max": round(det_maj["max_full_phi_pos"], 6),
                "det_wta1_max": round(det_wta1["max_full_phi_pos"], 6),
                "det_rank_ok": det_rank_ok,
                "noisy_rank_ok": noisy_rank_ok,
                "det_c1fu_only": det_c1fu_only,
            },
            "H6": {
                "verdict": "SUPPORTED" if h6_pass else "REFUTED",
                "hits": h6_hits,
                "cond_a_neg_perm_breaks": perm_result["n_neg_sia_breaks"],
                "cond_b_mc_tie_breaks": perm_result["n_mc_tie_breaks"],
                "cond_c_cm_none_slowdown": audit["cm_cost_probes"][0]["slowdown_factor"],
            },
        },
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Gatekeeper Attention Bottleneck n=5 IIT-4.0 study")
    parser.add_argument("--jobs", type=int, default=2, help="Parallel worker processes (max 2)")
    parser.add_argument("--quick", action="store_true", help="Fast CI verification slice")
    args = parser.parse_args()
    jobs = max(1, min(2, args.jobs))

    t_start = time.perf_counter()
    tasks = build_task_list(quick=args.quick)
    print(f"gatekeeper_attention_bottleneck_n5: running {len(tasks)} configs (quick={args.quick}, jobs={jobs})", flush=True)

    results: list[dict[str, Any]] = []
    if jobs == 1:
        for t in tasks:
            results.append(evaluate_config(t))
    else:
        with ProcessPoolExecutor(max_workers=jobs) as ex:
            results = list(ex.map(evaluate_config, tasks))

    summaries = [r["summary"] for r in results]
    all_state_rows = [row for r in results for row in r["state_rows"]]

    perm_states = [0] if args.quick else list(range(32))
    mc_perm_states = [0] if args.quick else [0, 1, 7, 24]
    perm_result = run_permutation_control(perm_states, mc_perm_states)
    audit = run_pyphi_upstream_audit(perm_result, summaries, quick=args.quick)
    verdicts = score_hypotheses(summaries, perm_result, audit)

    total_wall = round(time.perf_counter() - t_start, 2)

    if not args.quick:
        RESULTS_DIR.mkdir(parents=True, exist_ok=True)
        with open(RESULTS_DIR / "summary.json", "w") as f:
            json.dump(
                {
                    "study": "gatekeeper_attention_bottleneck_n5",
                    "total_wall_s": total_wall,
                    "n_configs": len(summaries),
                    "n_state_evals": len(all_state_rows),
                    "n_sia_calls": len(all_state_rows) * len(ALL_SUBSETS),
                    "verdicts": verdicts,
                    "configs": summaries,
                },
                f,
                indent=2,
            )
        if all_state_rows:
            with open(RESULTS_DIR / "state_results.csv", "w", newline="") as f:
                writer = csv.DictWriter(f, fieldnames=list(all_state_rows[0].keys()))
                writer.writeheader()
                writer.writerows(all_state_rows)
        with open(RESULTS_DIR / "pyphi_audit.json", "w") as f:
            json.dump(audit, f, indent=2)

    c = verdicts["controls"]
    h = verdicts["hypotheses"]
    print(f"C1_decoupled_user: {'PASS' if c['C1_decoupled_user']['pass'] else 'FAIL'} (max_full_phi={c['C1_decoupled_user']['max_full_phi']:.6f})")
    print(f"C2_permutation: {'PASS' if c['C2_permutation']['pass'] else 'FAIL'} (pos_checked={c['C2_permutation']['pos_checked']}, max_pos_diff={c['C2_permutation']['max_pos_diff']:.2e})")
    print(f"C3_starvation: {'PASS' if c['C3_starvation']['pass'] else 'FAIL'} (max_full_phi={c['C3_starvation']['max_full_phi']:.6f})")
    for k in ("H1", "H2", "H3", "H4", "H5", "H6"):
        print(f"{k}: {h[k]['verdict']} { {kk: vv for kk, vv in h[k].items() if kk != 'verdict' and kk != 'pairs'} }")
    print(f"AUDIT cm=None slowdown on WTA(1.0): {audit['cm_cost_probes'][0]['slowdown_factor']}x")
    print(f"AUDIT neg_perm_breaks={perm_result['n_neg_sia_breaks']} mc_tie_breaks={perm_result['n_mc_tie_breaks']}")
    print(f"DONE wall_s={total_wall} configs={len(summaries)} state_evals={len(all_state_rows)}")
    if args.quick:
        print("QUICK OK")


if __name__ == "__main__":
    main()
