"""OSS governance TPM builder and exact IIT 4.0 evaluator for (M, C, G, I)."""

from __future__ import annotations

import itertools
import os
import time
from typing import Any, Dict, List, Sequence, Tuple

os.environ.setdefault("PYPHI_WELCOME_OFF", "yes")

import numpy as np
import pyphi
from pyphi import connectivity, convert, new_big_phi
from pyphi.tpm import ExplicitTPM

pyphi.config.PROGRESS_BARS = False

NODE_LABELS: Tuple[str, ...] = ("M", "C", "G", "I")
ALL_STATES_4: Tuple[Tuple[int, int, int, int], ...] = tuple(
    convert.le_index2state(i, 4) for i in range(16)
)
MULTI_NODE_SUBSETS: Tuple[Tuple[int, ...], ...] = tuple(
    subset
    for r in (2, 3, 4)
    for subset in itertools.combinations(range(4), r)
)
RULES: Tuple[str, ...] = ("AND", "XOR", "MAJ")
DEFAULT_EPS: float = 0.05
TIE_TOL: float = 1e-12


def subset_label(indices: Sequence[int], labels: Sequence[str] = NODE_LABELS) -> str:
    return "{" + ",".join(labels[i] for i in indices) + "}"


def clip_eps(p: float, eps: float = DEFAULT_EPS) -> float:
    return float(eps + (1.0 - 2.0 * eps) * p)


def rule3(rule: str, x: int, y: int, z: int) -> int:
    if rule == "AND":
        return 1 if (x and y and z) else 0
    if rule == "XOR":
        return (x ^ y ^ z) & 1
    if rule == "MAJ":
        return 1 if (x + y + z) >= 2 else 0
    raise ValueError(f"Unknown merge rule: {rule}")


def build_oss_tpm(
    rule: str,
    alpha: float,
    rho: float,
    eps: float = DEFAULT_EPS,
) -> np.ndarray:
    """Build the (16, 4) state-by-node TPM in little-endian order for (M, C, G, I)."""
    tpm = np.zeros((16, 4), dtype=float)
    for idx, (m, c, g, i) in enumerate(ALL_STATES_4):
        p_i = clip_eps((1.0 - alpha) * rule3(rule, c, m, i) + alpha * rule3(rule, g, m, i), eps)
        p_m = clip_eps((1.0 - rho) * i + rho * rule3(rule, i, c, m), eps)
        p_c = clip_eps((1.0 - rho) * i + rho * m, eps)
        p_g = 0.5 if alpha == 0.0 else clip_eps(0.5 * m + 0.5 * i, eps)
        tpm[idx] = (p_m, p_c, p_g, p_i)
    return tpm


def permute_tpm(tpm: np.ndarray, perm: Sequence[int]) -> np.ndarray:
    """Relabel nodes so new node i corresponds to old node perm[i]."""
    n = tpm.shape[1]
    out = np.zeros_like(tpm)
    for new_idx in range(1 << n):
        new_state = convert.le_index2state(new_idx, n)
        old_state = [0] * n
        for new_i, old_i in enumerate(perm):
            old_state[old_i] = new_state[new_i]
        old_idx = convert.state2le_index(tuple(old_state))
        for new_i, old_i in enumerate(perm):
            out[new_idx, new_i] = tpm[old_idx, old_i]
    return out


def permute_state(state: Tuple[int, ...], perm: Sequence[int]) -> Tuple[int, ...]:
    return tuple(state[old_i] for old_i in perm)


def infer_cm(tpm: np.ndarray) -> np.ndarray:
    return np.asarray(ExplicitTPM(tpm).infer_cm(), dtype=int)


def evaluate_cell(
    rule: str,
    alpha: float,
    rho: float,
    eps: float = DEFAULT_EPS,
) -> Dict[str, Any]:
    """Evaluate all 16 states and all 11 multi-node subsystems with exact IIT 4.0 sia."""
    t0 = time.perf_counter()
    tpm = build_oss_tpm(rule=rule, alpha=alpha, rho=rho, eps=eps)
    cm = infer_cm(tpm)
    net = pyphi.Network(tpm, cm=cm, node_labels=NODE_LABELS)
    strong_subsets = {sub: bool(connectivity.is_strong(cm, sub)) for sub in MULTI_NODE_SUBSETS}

    phi_4_raw: List[float] = []
    phi_4_pos: List[float] = []
    n_sia_calls = 0
    n_neg_sia = 0
    min_neg_sia = 0.0
    max_abs_sia = 0.0
    n_pos_states = 0
    n_unique_4_wins = 0
    n_tied_max_states = 0
    n_joint_mc = 0

    subset_unique_wins: Dict[str, int] = {subset_label(s): 0 for s in MULTI_NODE_SUBSETS}
    subset_any_wins: Dict[str, int] = {subset_label(s): 0 for s in MULTI_NODE_SUBSETS}
    node_inclusion_any: Dict[str, int] = {lbl: 0 for lbl in NODE_LABELS}

    for state in ALL_STATES_4:
        sub_phis: Dict[Tuple[int, ...], float] = {}
        for sub in MULTI_NODE_SUBSETS:
            if not strong_subsets[sub]:
                sub_phis[sub] = 0.0
                continue
            subsystem = pyphi.Subsystem(net, state, sub)
            res = new_big_phi.sia(subsystem)
            n_sia_calls += 1
            val = float(res.phi)
            max_abs_sia = max(max_abs_sia, abs(val))
            if val < 0.0:
                n_neg_sia += 1
                min_neg_sia = min(min_neg_sia, val)
            sub_phis[sub] = val

        f4 = sub_phis[(0, 1, 2, 3)]
        phi_4_raw.append(f4)
        phi_4_pos.append(max(0.0, f4))

        best_val = max(max(0.0, v) for v in sub_phis.values())
        if best_val > TIE_TOL:
            n_pos_states += 1
            winners = [
                sub for sub, v in sub_phis.items() if v > TIE_TOL and abs(v - best_val) <= TIE_TOL
            ]
            if len(winners) > 1:
                n_tied_max_states += 1
            else:
                w0 = winners[0]
                subset_unique_wins[subset_label(w0)] += 1
                if w0 == (0, 1, 2, 3):
                    n_unique_4_wins += 1
            included_nodes = set()
            for wsub in winners:
                subset_any_wins[subset_label(wsub)] += 1
                for ni in wsub:
                    included_nodes.add(NODE_LABELS[ni])
            for lbl in included_nodes:
                node_inclusion_any[lbl] += 1
            if "M" in included_nodes and "C" in included_nodes:
                n_joint_mc += 1

    n_states = 16
    denom_pos = n_pos_states if n_pos_states > 0 else 1
    auto_labels = ("{G,I}", "{M,I}")
    row = {
        "rule": rule,
        "alpha": alpha,
        "rho": rho,
        "eps": eps,
        "cm_edges": int(cm.sum()),
        "cm_G_row_sum": int(cm[2, :].sum()),
        "cm_G_col_sum": int(cm[:, 2].sum()),
        "cm_all_zero": bool(cm.sum() == 0),
        "tpm_all_half": bool(np.all(tpm == 0.5)),
        "strong_4": strong_subsets[(0, 1, 2, 3)],
        "mean_pos_phi_4": float(np.mean(phi_4_pos)),
        "max_pos_phi_4": float(np.max(phi_4_pos)),
        "mean_raw_phi_4": float(np.mean(phi_4_raw)),
        "min_raw_phi_4": float(np.min(phi_4_raw)),
        "max_abs_sia": max_abs_sia,
        "n_pos_states": n_pos_states,
        "unique_4_win_rate": n_unique_4_wins / n_states,
        "any_4_win_rate": subset_any_wins["{M,C,G,I}"] / n_states,
        "unique_MC_win_rate": subset_unique_wins["{M,C}"] / n_states,
        "auto_GI_MI_unique_pos_share": sum(subset_unique_wins[k] for k in auto_labels) / denom_pos if n_pos_states else 0.0,
        "tied_max_states": n_tied_max_states,
        "tied_max_rate": n_tied_max_states / n_states,
        "joint_MC_pos_share": n_joint_mc / denom_pos if n_pos_states else 0.0,
        "joint_MC_state_rate": n_joint_mc / n_states,
        "M_inclusion_rate": node_inclusion_any["M"] / n_states,
        "C_inclusion_rate": node_inclusion_any["C"] / n_states,
        "G_inclusion_rate": node_inclusion_any["G"] / n_states,
        "I_inclusion_rate": node_inclusion_any["I"] / n_states,
        "C_inclusion_pos_share": node_inclusion_any["C"] / denom_pos if n_pos_states else 0.0,
        "n_sia_calls": n_sia_calls,
        "n_neg_sia": n_neg_sia,
        "min_neg_sia": min_neg_sia,
        "elapsed_s": time.perf_counter() - t0,
    }
    for k in subset_unique_wins:
        row["uniq_" + k] = subset_unique_wins[k]
        row["any_" + k] = subset_any_wins[k]
    return row
