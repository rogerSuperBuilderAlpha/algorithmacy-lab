"""Marketplace TPM builder and exact IIT 4.0 evaluator for (W, B, S, D)."""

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

NODE_LABELS: Tuple[str, ...] = ("W", "B", "S", "D")
ALL_STATES_4: Tuple[Tuple[int, int, int, int], ...] = tuple(
    convert.le_index2state(i, 4) for i in range(16)
)
MULTI_NODE_SUBSETS: Tuple[Tuple[int, ...], ...] = tuple(
    subset
    for r in (2, 3, 4)
    for subset in itertools.combinations(range(4), r)
)
RULES: Tuple[str, ...] = ("AND", "XOR", "MAJ")
MODES: Tuple[str, ...] = ("opaque", "transparent")
DEFAULT_EPS: float = 0.05
TIE_TOL: float = 1e-12


def subset_label(indices: Sequence[int], labels: Sequence[str] = NODE_LABELS) -> str:
    return "{" + ",".join(labels[i] for i in indices) + "}"


def clip_eps(p: float, eps: float = DEFAULT_EPS) -> float:
    return float(eps + (1.0 - 2.0 * eps) * p)


def dispatch_rule(rule: str, w: int, b: int, d: int) -> int:
    if rule == "AND":
        return 1 if (w & b & d) else 0
    if rule == "XOR":
        return (w ^ b ^ d) & 1
    if rule == "MAJ":
        return 1 if (w + b + d) >= 2 else 0
    raise ValueError(f"Unknown dispatch rule: {rule}")


def build_marketplace_tpm(
    rule: str,
    mode: str,
    kappa: float,
    rho: float,
    eps: float = DEFAULT_EPS,
    exogenous_d: bool = False,
) -> np.ndarray:
    """Build the (16, 4) state-by-node TPM in LOLI order for (W, B, S, D)."""
    if mode not in MODES:
        raise ValueError(f"Unknown mode: {mode}")
    tpm = np.zeros((16, 4), dtype=float)
    for idx, (w, b, s, d) in enumerate(ALL_STATES_4):
        g = dispatch_rule(rule, w, b, d)
        p_s = clip_eps(kappa * g, eps)
        if mode == "opaque":
            p_w = clip_eps((1.0 - rho) * s, eps)
            p_b = clip_eps(d * (1.0 - 0.5 * s), eps)
        else:
            p_w = clip_eps(0.5 * (1.0 - rho) * s + 0.5 * b, eps)
            p_b = clip_eps(0.5 * d * (1.0 - 0.5 * s) + 0.5 * w, eps)
        if exogenous_d:
            p_d = 0.5
        else:
            p_d = clip_eps(0.5 * b + 0.5 * s, eps)
        tpm[idx] = (p_w, p_b, p_s, p_d)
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
    mode: str,
    kappa: float,
    rho: float,
    eps: float = DEFAULT_EPS,
    exogenous_d: bool = False,
) -> Dict[str, Any]:
    """Evaluate all 16 states and all 11 multi-node subsystems with exact IIT 4.0 sia."""
    t0 = time.perf_counter()
    tpm = build_marketplace_tpm(
        rule=rule, mode=mode, kappa=kappa, rho=rho, eps=eps, exogenous_d=exogenous_d
    )
    cm = infer_cm(tpm)
    net = pyphi.Network(tpm, cm=cm, node_labels=NODE_LABELS)

    # Pre-check which multi-node subsets are strongly connected in cm.
    strong_subsets = {
        sub: bool(connectivity.is_strong(cm, sub)) for sub in MULTI_NODE_SUBSETS
    }

    phi_4_raw: List[float] = []
    phi_4_pos: List[float] = []
    n_sia_calls = 0
    n_neg_sia = 0
    min_neg_sia = 0.0
    n_pos_states = 0
    n_unique_4_wins = 0
    n_tied_max_states = 0

    subset_unique_wins: Dict[str, int] = {subset_label(s): 0 for s in MULTI_NODE_SUBSETS}
    subset_any_wins: Dict[str, int] = {subset_label(s): 0 for s in MULTI_NODE_SUBSETS}
    node_inclusion_any: Dict[str, int] = {lbl: 0 for lbl in NODE_LABELS}
    max_phi_per_state: List[float] = []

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
            if val < 0.0:
                n_neg_sia += 1
                if val < min_neg_sia:
                    min_neg_sia = val
            sub_phis[sub] = val

        f4 = sub_phis[(0, 1, 2, 3)]
        phi_4_raw.append(f4)
        phi_4_pos.append(max(0.0, f4))

        best_val = max(max(0.0, v) for v in sub_phis.values())
        max_phi_per_state.append(best_val)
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

    elapsed = time.perf_counter() - t0
    n_states = 16
    denom_pos = n_pos_states if n_pos_states > 0 else 1

    loop_2_labels = ("{W,S}", "{B,S}", "{S,D}")
    loop_2_any = sum(subset_any_wins[k] for k in loop_2_labels)
    loop_2_unique = sum(subset_unique_wins[k] for k in loop_2_labels)
    bsd_sd_any = subset_any_wins["{B,S,D}"] + subset_any_wins["{S,D}"]
    bsd_sd_unique = subset_unique_wins["{B,S,D}"] + subset_unique_wins["{S,D}"]

    return {
        "rule": rule,
        "mode": mode,
        "kappa": kappa,
        "rho": rho,
        "eps": eps,
        "exogenous_d": exogenous_d,
        "cm_edges": int(cm.sum()),
        "cm_col_S_sum": int(cm[:, 2].sum()),
        "cm_col_D_sum": int(cm[:, 3].sum()),
        "strong_4": strong_subsets[(0, 1, 2, 3)],
        "mean_pos_phi_4": float(np.mean(phi_4_pos)),
        "max_pos_phi_4": float(np.max(phi_4_pos)),
        "mean_raw_phi_4": float(np.mean(phi_4_raw)),
        "min_raw_phi_4": float(np.min(phi_4_raw)),
        "pos_phi_4_states": int(sum(1 for v in phi_4_raw if v > TIE_TOL)),
        "neg_phi_4_states": int(sum(1 for v in phi_4_raw if v < -TIE_TOL)),
        "n_pos_states": n_pos_states,
        "unique_4_win_rate": n_unique_4_wins / n_states,
        "any_4_win_rate": subset_any_wins["{W,B,S,D}"] / n_states,
        "tied_max_rate": n_tied_max_states / n_states,
        "W_inclusion_rate": node_inclusion_any["W"] / n_states,
        "B_inclusion_rate": node_inclusion_any["B"] / n_states,
        "S_inclusion_rate": node_inclusion_any["S"] / n_states,
        "D_inclusion_rate": node_inclusion_any["D"] / n_states,
        "bsd_sd_unique_pos_share": bsd_sd_unique / denom_pos if n_pos_states > 0 else 0.0,
        "bsd_sd_any_pos_share": bsd_sd_any / denom_pos if n_pos_states > 0 else 0.0,
        "loop_2_unique_rate": loop_2_unique / n_states,
        "loop_2_any_rate": loop_2_any / n_states,
        "subset_unique_wins": subset_unique_wins,
        "subset_any_wins": subset_any_wins,
        "n_sia_calls": n_sia_calls,
        "n_neg_sia": n_neg_sia,
        "min_neg_sia": min_neg_sia,
        "elapsed_s": elapsed,
    }
