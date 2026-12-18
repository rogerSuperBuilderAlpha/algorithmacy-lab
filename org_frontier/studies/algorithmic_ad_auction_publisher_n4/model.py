"""Ad exchange / publisher / patronage TPM builder and exact IIT 4.0 evaluator for (U, B, A, X)."""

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

NODE_LABELS: Tuple[str, ...] = ("U", "B", "A", "X")
ALL_STATES_4: Tuple[Tuple[int, ...], ...] = tuple(convert.le_index2state(i, 4) for i in range(16))
MULTI_NODE_SUBSETS: Tuple[Tuple[int, ...], ...] = tuple(
    subset for r in (2, 3, 4) for subset in itertools.combinations(range(4), r)
)
RULES: Tuple[str, ...] = ("AND", "XOR", "MAJ")
X_ADS: Tuple[float, ...] = (0.0, 0.25, 0.5, 0.75, 1.0)
S_PATS: Tuple[float, ...] = (0.0, 0.25, 0.5, 0.75, 1.0)
EPS_SWEEP: Tuple[float, ...] = (0.01, 0.05, 0.15, 0.30, 0.50)
DEFAULT_EPS: float = 0.05
TIE_TOL: float = 1e-12


def subset_label(indices: Sequence[int], labels: Sequence[str] = NODE_LABELS) -> str:
    return "{" + ",".join(labels[i] for i in indices) + "}"


def clip_eps(p: float, eps: float = DEFAULT_EPS) -> float:
    return float(eps + (1.0 - 2.0 * eps) * p)


def monetization_rule(rule: str, b: int, a: int, x: int) -> int:
    if rule == "AND":
        return 1 if (b & a & x) else 0
    if rule == "XOR":
        return (b ^ a ^ x) & 1
    if rule == "MAJ":
        return 1 if (b + a + x) >= 2 else 0
    raise ValueError(f"Unknown rule: {rule}")


def build_tpm(
    rule: str,
    x_ad: float,
    s_pat: float,
    eps: float = DEFAULT_EPS,
    u_decoupled: bool = False,
) -> np.ndarray:
    """Build the (16, 4) state-by-node TPM in LOLI order for (U, B, A, X)."""
    tpm = np.zeros((16, 4), dtype=float)
    w_u = 0.0 if u_decoupled else (1.0 - x_ad) + s_pat
    w_x = x_ad
    for idx, (u, b, a, x) in enumerate(ALL_STATES_4):
        p_u = 0.5 if u_decoupled else clip_eps(b, eps)
        if w_u + w_x <= 0.0:
            p_b = 0.5 if u_decoupled else clip_eps(u, eps)
        else:
            p_b = clip_eps((w_u * u + w_x * x) / (w_u + w_x), eps)
        p_a = clip_eps(x_ad * x, eps)
        g = monetization_rule(rule, b, a, x)
        p_x = clip_eps(x_ad * g, eps)
        tpm[idx] = (p_u, p_b, p_a, p_x)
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
    x_ad: float,
    s_pat: float,
    eps: float = DEFAULT_EPS,
    u_decoupled: bool = False,
) -> Dict[str, Any]:
    """Evaluate all 16 states and all 11 multi-node subsystems with exact IIT 4.0 sia."""
    t0 = time.perf_counter()
    tpm = build_tpm(rule, x_ad, s_pat, eps, u_decoupled)
    cm = infer_cm(tpm)
    net = pyphi.Network(tpm, cm=cm, node_labels=NODE_LABELS)
    strong = {sub: bool(connectivity.is_strong(cm, sub)) for sub in MULTI_NODE_SUBSETS}

    phi_4_raw: List[float] = []
    best_per_state: List[float] = []
    n_sia_calls = 0
    n_neg_sia = 0
    min_neg_sia = 0.0
    n_pos_states = 0
    n_tied_max_states = 0
    subset_unique_wins = {subset_label(s): 0 for s in MULTI_NODE_SUBSETS}
    subset_any_wins = {subset_label(s): 0 for s in MULTI_NODE_SUBSETS}
    node_inclusion = {lbl: 0 for lbl in NODE_LABELS}
    winners_outside_adtech = 0

    for state in ALL_STATES_4:
        sub_phis: Dict[Tuple[int, ...], float] = {}
        for sub in MULTI_NODE_SUBSETS:
            if not strong[sub]:
                sub_phis[sub] = 0.0
                continue
            res = new_big_phi.sia(pyphi.Subsystem(net, state, sub))
            n_sia_calls += 1
            val = float(res.phi)
            if val < 0.0:
                n_neg_sia += 1
                min_neg_sia = min(min_neg_sia, val)
            sub_phis[sub] = val

        phi_4_raw.append(sub_phis[(0, 1, 2, 3)])
        best = max(max(0.0, v) for v in sub_phis.values())
        best_per_state.append(best)
        if best > TIE_TOL:
            n_pos_states += 1
            winners = [s for s, v in sub_phis.items() if v > TIE_TOL and abs(v - best) <= TIE_TOL]
            if len(winners) > 1:
                n_tied_max_states += 1
            else:
                subset_unique_wins[subset_label(winners[0])] += 1
            included = set()
            for w in winners:
                subset_any_wins[subset_label(w)] += 1
                included.update(NODE_LABELS[i] for i in w)
                if 0 in w:
                    winners_outside_adtech += 1
            for lbl in included:
                node_inclusion[lbl] += 1

    n_states = 16
    denom = n_pos_states if n_pos_states > 0 else 1
    ax_bax = subset_any_wins["{A,X}"] + subset_any_wins["{B,A,X}"]
    return {
        "rule": rule,
        "x_ad": x_ad,
        "s_pat": s_pat,
        "eps": eps,
        "u_decoupled": u_decoupled,
        "cm_edges": int(cm.sum()),
        "cm_row_U_sum": int(cm[0, :].sum()),
        "cm_col_U_sum": int(cm[:, 0].sum()),
        "cm_all_zero": bool(cm.sum() == 0),
        "tpm_all_half": bool(np.allclose(tpm, 0.5)),
        "strong_4": strong[(0, 1, 2, 3)],
        "mean_pos_phi_4": float(np.mean([max(0.0, v) for v in phi_4_raw])),
        "mean_raw_phi_4": float(np.mean(phi_4_raw)),
        "min_raw_phi_4": float(np.min(phi_4_raw)),
        "mean_best_phi": float(np.mean(best_per_state)),
        "max_best_phi": float(np.max(best_per_state)),
        "neg_phi_4_states": int(sum(1 for v in phi_4_raw if v < -TIE_TOL)),
        "n_pos_states": n_pos_states,
        "tied_max_states": n_tied_max_states,
        "unique_4_win_rate": subset_unique_wins["{U,B,A,X}"] / n_states,
        "any_4_win_rate": subset_any_wins["{U,B,A,X}"] / n_states,
        "UB_any_rate": subset_any_wins["{U,B}"] / n_states,
        "UB_unique_rate": subset_unique_wins["{U,B}"] / n_states,
        "U_inclusion_rate": node_inclusion["U"] / n_states,
        "B_inclusion_rate": node_inclusion["B"] / n_states,
        "A_inclusion_rate": node_inclusion["A"] / n_states,
        "X_inclusion_rate": node_inclusion["X"] / n_states,
        "ax_bax_any_pos_share": ax_bax / denom if n_pos_states > 0 else 0.0,
        "winners_containing_U": winners_outside_adtech,
        "subset_unique_wins": subset_unique_wins,
        "subset_any_wins": subset_any_wins,
        "n_sia_calls": n_sia_calls,
        "n_neg_sia": n_neg_sia,
        "min_neg_sia": min_neg_sia,
        "elapsed_s": time.perf_counter() - t0,
    }
