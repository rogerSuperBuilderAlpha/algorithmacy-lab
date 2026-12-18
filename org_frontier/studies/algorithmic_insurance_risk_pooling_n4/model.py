"""Insurance risk-pool TPM builder and exact IIT 4.0 evaluator for (H, L, U, P)."""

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

NODE_LABELS: Tuple[str, ...] = ("H", "L", "U", "P")
ALL_STATES_4: Tuple[Tuple[int, int, int, int], ...] = tuple(
    convert.le_index2state(i, 4) for i in range(16)
)
MULTI_NODE_SUBSETS: Tuple[Tuple[int, ...], ...] = tuple(
    subset for r in (2, 3, 4) for subset in itertools.combinations(range(4), r)
)
RULES: Tuple[str, ...] = ("AND", "XOR", "MAJ")
GRID: Tuple[float, ...] = (0.0, 0.25, 0.5, 0.75, 1.0)
NOISE_EPS: Tuple[float, ...] = (0.01, 0.05, 0.15, 0.30, 0.50)
ANCHORS: Tuple[Tuple[float, float], ...] = ((0.0, 0.0), (1.0, 0.0), (0.0, 1.0), (1.0, 1.0), (0.5, 0.0), (0.5, 0.5))
DEFAULT_EPS: float = 0.05
TIE_TOL: float = 1e-12


def subset_label(indices: Sequence[int], labels: Sequence[str] = NODE_LABELS) -> str:
    return "{" + ",".join(labels[i] for i in indices) + "}"


ALL_LABELS: Tuple[str, ...] = tuple(subset_label(s) for s in MULTI_NODE_SUBSETS)


def clip_eps(p: float, eps: float = DEFAULT_EPS) -> float:
    return float(eps + (1.0 - 2.0 * eps) * p)


def mutualization(sigma: float, m: float) -> float:
    return float(1.0 - sigma * (1.0 - m))


def underwriting_rule(rule: str, h: int, l: int, p: int) -> int:
    if rule == "AND":
        return 1 if (h & l & p) else 0
    if rule == "XOR":
        return (h ^ l ^ p) & 1
    if rule == "MAJ":
        return 1 if (h + l + p) >= 2 else 0
    raise ValueError(f"Unknown underwriting rule: {rule}")


def build_pool_tpm(rule: str, sigma: float, m: float, eps: float = DEFAULT_EPS) -> np.ndarray:
    """Build the (16, 4) state-by-node TPM in LOLI order for (H, L, U, P)."""
    mu = mutualization(sigma, m)
    tpm = np.zeros((16, 4), dtype=float)
    for idx, (h, l, u, p) in enumerate(ALL_STATES_4):
        g = underwriting_rule(rule, h, l, p)
        p_u = clip_eps(g, eps)
        contrib = mu * 0.5 * (h + l) + (1.0 - mu) * l
        p_p = clip_eps(contrib * (0.5 + 0.5 * u), eps)
        p_h = clip_eps(mu * (0.5 * p + 0.5 * u), eps)
        p_l = clip_eps((0.5 * p + 0.5 * u) * (1.0 - 0.5 * (1.0 - mu) * h), eps)
        tpm[idx] = (p_h, p_l, p_u, p_p)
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


def evaluate_cell(rule: str, sigma: float, m: float, eps: float = DEFAULT_EPS) -> Dict[str, Any]:
    """Evaluate all 16 states and all 11 multi-node subsystems with exact IIT 4.0 sia."""
    t0 = time.perf_counter()
    tpm = build_pool_tpm(rule, sigma, m, eps)
    cm = infer_cm(tpm)
    net = pyphi.Network(tpm, cm=cm, node_labels=NODE_LABELS)
    strong = {sub: bool(connectivity.is_strong(cm, sub)) for sub in MULTI_NODE_SUBSETS}

    phi_4_raw: List[float] = []
    n_sia = 0
    n_neg = 0
    min_neg = 0.0
    n_pos_states = 0
    n_unique_4 = 0
    n_tied = 0
    uniq = {k: 0 for k in ALL_LABELS}
    anyw = {k: 0 for k in ALL_LABELS}
    incl = {lbl: 0 for lbl in NODE_LABELS}
    h_in_any_winner = 0

    for state in ALL_STATES_4:
        phis: Dict[Tuple[int, ...], float] = {}
        for sub in MULTI_NODE_SUBSETS:
            if not strong[sub]:
                phis[sub] = 0.0
                continue
            res = new_big_phi.sia(pyphi.Subsystem(net, state, sub))
            n_sia += 1
            val = float(res.phi)
            if val < 0.0:
                n_neg += 1
                min_neg = min(min_neg, val)
            phis[sub] = val
        phi_4_raw.append(phis[(0, 1, 2, 3)])
        best = max(max(0.0, v) for v in phis.values())
        if best > TIE_TOL:
            n_pos_states += 1
            winners = [s for s, v in phis.items() if v > TIE_TOL and abs(v - best) <= TIE_TOL]
            if len(winners) > 1:
                n_tied += 1
            else:
                uniq[subset_label(winners[0])] += 1
                if winners[0] == (0, 1, 2, 3):
                    n_unique_4 += 1
            nodes = set()
            for w in winners:
                anyw[subset_label(w)] += 1
                nodes.update(NODE_LABELS[i] for i in w)
            for lbl in nodes:
                incl[lbl] += 1
            if "H" in nodes:
                h_in_any_winner += 1

    n_states = 16
    dp = n_pos_states if n_pos_states else 1

    def share(keys: Sequence[str]) -> float:
        return sum(anyw[k] for k in keys) / dp if n_pos_states else 0.0

    return {
        "rule": rule,
        "sigma": sigma,
        "m": m,
        "eps": eps,
        "mu": mutualization(sigma, m),
        "cm_edges": int(cm.sum()),
        "cm_col_H_sum": int(cm[:, 0].sum()),
        "cm_all_zero": bool(cm.sum() == 0),
        "strong_4": strong[(0, 1, 2, 3)],
        "mean_pos_phi_4": float(np.mean([max(0.0, v) for v in phi_4_raw])),
        "max_pos_phi_4": float(max(max(0.0, v) for v in phi_4_raw)),
        "mean_raw_phi_4": float(np.mean(phi_4_raw)),
        "min_raw_phi_4": float(min(phi_4_raw)),
        "pos_phi_4_states": int(sum(1 for v in phi_4_raw if v > TIE_TOL)),
        "neg_phi_4_states": int(sum(1 for v in phi_4_raw if v < -TIE_TOL)),
        "n_pos_states": n_pos_states,
        "unique_4_win_rate": n_unique_4 / n_states,
        "any_4_win_rate": anyw["{H,L,U,P}"] / n_states,
        "tied_max_states": n_tied,
        "H_inclusion_rate": incl["H"] / n_states,
        "L_inclusion_rate": incl["L"] / n_states,
        "U_inclusion_rate": incl["U"] / n_states,
        "P_inclusion_rate": incl["P"] / n_states,
        "H_in_any_winner_states": h_in_any_winner,
        "solidarity_share": share(("{H,L,P}", "{H,L,U,P}")),
        "cherry_share": share(("{L,U}", "{U,P}")),
        "LUP_share": share(("{L,U,P}",)),
        "subset_unique_wins": uniq,
        "subset_any_wins": anyw,
        "n_sia_calls": n_sia,
        "n_neg_sia": n_neg,
        "min_neg_sia": min_neg,
        "elapsed_s": time.perf_counter() - t0,
    }
