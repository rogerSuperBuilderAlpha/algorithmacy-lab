"""Recommender cold-start TPM builder and exact IIT 4.0 evaluator for (U, C, R, P)."""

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

NODE_LABELS: Tuple[str, ...] = ("U", "C", "R", "P")
N = 4
ALL_STATES: Tuple[Tuple[int, ...], ...] = tuple(convert.le_index2state(i, N) for i in range(16))
SUBSETS: Tuple[Tuple[int, ...], ...] = tuple(
    s for r in (2, 3, 4) for s in itertools.combinations(range(4), r)
)
RULES: Tuple[str, ...] = ("AND", "XOR", "MAJ")
DEFAULT_EPS: float = 0.05
POS_TOL: float = 1e-12
TIE_TOL: float = 1e-9
CM_ATOL: float = 1e-12


def subset_label(indices: Sequence[int], labels: Sequence[str] = NODE_LABELS) -> str:
    return "{" + ",".join(labels[i] for i in indices) + "}"


SUBSET_LABELS: Tuple[str, ...] = tuple(subset_label(s) for s in SUBSETS)


def noisy(q: float, eps: float) -> float:
    return float(eps + (1.0 - 2.0 * eps) * q)


def gate(rule: str, a: float, b: float) -> float:
    if rule == "AND":
        return 1.0 if (a == 1 and b == 1) else 0.0
    if rule == "XOR":
        return 1.0 if a != b else 0.0
    if rule == "MAJ":
        return 0.5 * (a + b)
    raise ValueError(rule)


def build_tpm(rule: str, e_exp: float, d: float, eps: float = DEFAULT_EPS) -> np.ndarray:
    """(16, 4) state-by-node TPM in little-endian order for (U, C, R, P)."""
    e = float(e_exp)
    d = float(d)
    tpm = np.zeros((16, 4), dtype=float)
    for idx, (u, c, r, p) in enumerate(ALL_STATES):
        q_r = (1.0 - e) * gate(rule, p, u) + e * gate(rule, c, u)
        q_u = (1.0 - d) * r + d * gate(rule, r, c)
        if e == 0.0 and d == 0.0:
            q_c = 0.5
        else:
            vis = 1.0 - (1.0 - e) * (1.0 - d)
            inner = (e * gate(rule, u, r) + d * u) / (e + d)
            q_c = vis * inner + (1.0 - vis) * 0.5
        q_p = (1.0 - e) * gate(rule, u, p) + e * 0.5
        tpm[idx] = (noisy(q_u, eps), noisy(q_c, eps), noisy(q_r, eps), noisy(q_p, eps))
    return tpm


def infer_cm_atol(tpm: np.ndarray, atol: float = CM_ATOL) -> np.ndarray:
    cm = np.zeros((N, N), dtype=int)
    for src in range(N):
        bit = 1 << src
        for dst in range(N):
            md = 0.0
            for idx in range(16):
                if (idx & bit) == 0:
                    md = max(md, abs(float(tpm[idx, dst]) - float(tpm[idx | bit, dst])))
            if md > atol:
                cm[src, dst] = 1
    return cm


def infer_cm_raw(tpm: np.ndarray) -> np.ndarray:
    return np.asarray(ExplicitTPM(tpm).infer_cm(), dtype=int)


def permute_tpm(tpm: np.ndarray, perm: Sequence[int]) -> np.ndarray:
    """Relabel nodes so new node i corresponds to old node perm[i]."""
    out = np.zeros_like(tpm)
    for new_idx in range(16):
        new_state = convert.le_index2state(new_idx, N)
        old_state = [0] * N
        for new_i, old_i in enumerate(perm):
            old_state[old_i] = new_state[new_i]
        old_idx = convert.state2le_index(tuple(old_state))
        for new_i, old_i in enumerate(perm):
            out[new_idx, new_i] = tpm[old_idx, old_i]
    return out


def permute_state(state: Tuple[int, ...], perm: Sequence[int]) -> Tuple[int, ...]:
    return tuple(state[old_i] for old_i in perm)


def evaluate_cell(rule: str, e_exp: float, d: float, eps: float = DEFAULT_EPS) -> Dict[str, Any]:
    t0 = time.perf_counter()
    tpm = build_tpm(rule, e_exp, d, eps)
    cm = infer_cm_atol(tpm)
    cm_raw = infer_cm_raw(tpm)
    net = pyphi.Network(tpm, cm=cm, node_labels=NODE_LABELS)
    strong = {s: bool(connectivity.is_strong(cm, s)) for s in SUBSETS}

    n_sia = 0
    n_unreach = 0
    n_neg = 0
    worst_neg = 0.0
    phi4_raw: List[float] = []
    unique_wins = {subset_label(s): 0 for s in SUBSETS}
    any_wins = {subset_label(s): 0 for s in SUBSETS}
    incl = {l: 0 for l in NODE_LABELS}
    n_pos = 0
    n_tied = 0
    subset_pos_mean = {subset_label(s): [] for s in SUBSETS}

    for state in ALL_STATES:
        phis: Dict[Tuple[int, ...], float] = {}
        for sub in SUBSETS:
            if not strong[sub]:
                phis[sub] = 0.0
                continue
            n_sia += 1
            try:
                v = float(new_big_phi.sia(pyphi.Subsystem(net, state, sub)).phi)
            except pyphi.exceptions.StateUnreachableError:
                n_unreach += 1
                v = 0.0
            phis[sub] = v
            if v < -POS_TOL:
                n_neg += 1
                worst_neg = min(worst_neg, v)
        for sub in SUBSETS:
            subset_pos_mean[subset_label(sub)].append(max(0.0, phis[sub]))
        f4 = phis[(0, 1, 2, 3)]
        phi4_raw.append(f4)
        best = max(max(0.0, v) for v in phis.values())
        if best > POS_TOL:
            n_pos += 1
            winners = [s for s in SUBSETS if phis[s] > POS_TOL and abs(phis[s] - best) <= TIE_TOL]
            if len(winners) > 1:
                n_tied += 1
            else:
                unique_wins[subset_label(winners[0])] += 1
            nodes = set()
            for w in winners:
                any_wins[subset_label(w)] += 1
                nodes.update(NODE_LABELS[i] for i in w)
            for l in nodes:
                incl[l] += 1

    dp = n_pos if n_pos else 1
    out: Dict[str, Any] = {
        "rule": rule,
        "e_exp": e_exp,
        "d": d,
        "eps": eps,
        "cm_edges": int(cm.sum()),
        "cm_C_in": int(cm[:, 1].sum()),
        "cm_C_out": int(cm[1, :].sum()),
        "cm_P_in": int(cm[:, 3].sum()),
        "cm_P_out": int(cm[3, :].sum()),
        "raw_infer_cm_spurious": int(np.sum((cm_raw == 1) & (cm == 0))),
        "raw_infer_cm_missing": int(np.sum((cm_raw == 0) & (cm == 1))),
        "all_half": bool(np.all(tpm == 0.5)),
        "mean_pos_phi_4": float(np.mean([max(0.0, v) for v in phi4_raw])),
        "max_pos_phi_4": float(max(max(0.0, v) for v in phi4_raw)),
        "mean_raw_phi_4": float(np.mean(phi4_raw)),
        "n_pos_states": n_pos,
        "n_tied_states": n_tied,
        "unique_4_win_rate": unique_wins["{U,C,R,P}"] / 16,
        "any_4_share": any_wins["{U,C,R,P}"] / 16,
        "UC_any_share": any_wins["{U,C}"] / 16,
        "UC_unique_share": unique_wins["{U,C}"] / 16,
        "URP_any_share": any_wins["{U,R,P}"] / 16,
        "RP_any_share": any_wins["{R,P}"] / 16,
        "URP_RP_any_pos_share": (any_wins["{U,R,P}"] + any_wins["{R,P}"]) / dp if n_pos else 0.0,
        "UC_any_pos_share": any_wins["{U,C}"] / dp if n_pos else 0.0,
        "any_4_pos_share": any_wins["{U,C,R,P}"] / dp if n_pos else 0.0,
        "n_sia_calls": n_sia,
        "n_unreachable": n_unreach,
        "n_neg_sia": n_neg,
        "worst_neg_sia": worst_neg,
        "elapsed_s": time.perf_counter() - t0,
    }
    for l in NODE_LABELS:
        out[f"{l}_inclusion_rate"] = incl[l] / 16
    for k in SUBSET_LABELS:
        out[f"uniq_{k}"] = unique_wins[k]
        out[f"any_{k}"] = any_wins[k]
        out[f"meanpos_{k}"] = float(np.mean(subset_pos_mean[k]))
    return out
