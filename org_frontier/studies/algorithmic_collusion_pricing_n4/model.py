"""Exact TPM and CM builders for Algorithmic Price Collusion & Tacit Coordination (n = 4)."""

from __future__ import annotations

import itertools
from typing import Dict, List, Tuple

import numpy as np
import pyphi

ETA0_DEFAULT = 0.02

MARKET_LABELS = ("F1", "F2", "A", "D")
TWO_ALGO_LABELS = ("F1", "F2", "A1", "A2")

REGIMES = (
    "Independent",
    "Bilateral_TitForTat",
    "Shared_Hub_RealPage",
    "Asymmetric_Adoption",
    "Two_Independent_Algos",
)

ALL_SUBSETS_N4: Tuple[Tuple[int, ...], ...] = tuple(
    comb
    for r in (2, 3, 4)
    for comb in itertools.combinations(range(4), r)
)


def subset_label(subset: Tuple[int, ...], labels: Tuple[str, ...]) -> str:
    return "+".join(labels[i] for i in subset)


def build_tpm(
    regime: str,
    c: float,
    e: float,
    eps: float = 0.05,
    eta0: float = ETA0_DEFAULT,
) -> Tuple[np.ndarray, Tuple[str, ...]]:
    """Return (16x4 state-by-node TPM in PyPhi little-endian order, node labels)."""
    if regime not in REGIMES:
        raise ValueError(f"Unknown regime: {regime}")

    tpm = np.zeros((16, 4), dtype=np.float64)

    if regime == "Two_Independent_Algos":
        labels = TWO_ALGO_LABELS
        d_half = eps + (1.0 - 2.0 * eps) * (1.0 - 0.5 * e)
        for idx in range(16):
            f1, f2, a1, a2 = pyphi.convert.le_index2state(idx, 4)
            h = 0.5 * (f1 + f2)
            d_bar = eps + (1.0 - 2.0 * eps) * (1.0 - e * h)

            g_f1 = (1.0 - c) * d_bar + c * a1
            g_f2 = (1.0 - c) * d_bar + c * a2
            g_a = (f1 * f2) + (f1 ^ f2) * d_half

            tpm[idx, 0] = eta0 + (1.0 - 2.0 * eta0) * g_f1
            tpm[idx, 1] = eta0 + (1.0 - 2.0 * eta0) * g_f2
            tpm[idx, 2] = eta0 + (1.0 - 2.0 * eta0) * g_a
            tpm[idx, 3] = eta0 + (1.0 - 2.0 * eta0) * g_a
        return tpm, labels

    labels = MARKET_LABELS
    for idx in range(16):
        f1, f2, a, d = pyphi.convert.le_index2state(idx, 4)
        h = 0.5 * (f1 + f2)
        g_d = 1.0 - e * h

        if regime == "Independent":
            g_f1 = float(d)
            g_f2 = float(d)
            g_a = 0.0
        elif regime == "Bilateral_TitForTat":
            g_f1 = (1.0 - c) * d + c * f2
            g_f2 = (1.0 - c) * d + c * f1
            g_a = 0.0
        elif regime == "Shared_Hub_RealPage":
            g_f1 = (1.0 - c) * d + c * a
            g_f2 = (1.0 - c) * d + c * a
            g_a = 1.0 if (f1 + f2 + d) >= 2 else 0.0
        elif regime == "Asymmetric_Adoption":
            g_f1 = (1.0 - c) * d + c * a
            g_f2 = (1.0 - c) * d + c * f1
            g_a = 1.0 if (f1 + f2 + d) >= 2 else 0.0
        else:
            raise AssertionError("Unreachable")

        tpm[idx, 0] = eta0 + (1.0 - 2.0 * eta0) * g_f1
        tpm[idx, 1] = eta0 + (1.0 - 2.0 * eta0) * g_f2
        tpm[idx, 2] = eta0 + (1.0 - 2.0 * eta0) * g_a
        tpm[idx, 3] = eps + (1.0 - 2.0 * eps) * g_d

    return tpm, labels


def exact_cm_from_tpm(tpm_sbn: np.ndarray, tol: float = 1e-12) -> np.ndarray:
    """Compute exact 4x4 connectivity matrix using tolerance (avoiding float != noise)."""
    n = tpm_sbn.shape[1]
    cm = np.zeros((n, n), dtype=int)
    states = [pyphi.convert.le_index2state(i, n) for i in range(1 << n)]
    for src in range(n):
        for dst in range(n):
            max_diff = 0.0
            for idx, st in enumerate(states):
                if st[src] == 0:
                    flipped = list(st)
                    flipped[src] = 1
                    idx2 = pyphi.convert.state2le_index(tuple(flipped))
                    diff = abs(float(tpm_sbn[idx2, dst]) - float(tpm_sbn[idx, dst]))
                    if diff > max_diff:
                        max_diff = diff
            if max_diff > tol:
                cm[src, dst] = 1
    return cm


def permute_sbn_tpm(tpm_sbn: np.ndarray, perm: Tuple[int, ...]) -> np.ndarray:
    """Relabel nodes so new node i corresponds to old node perm[i]."""
    n = tpm_sbn.shape[1]
    out = np.zeros_like(tpm_sbn)
    for new_idx in range(1 << n):
        new_st = pyphi.convert.le_index2state(new_idx, n)
        old_st = [0] * n
        for new_i, old_i in enumerate(perm):
            old_st[old_i] = new_st[new_i]
        old_idx = pyphi.convert.state2le_index(tuple(old_st))
        for new_i, old_i in enumerate(perm):
            out[new_idx, new_i] = tpm_sbn[old_idx, old_i]
    return out


def build_grid(quick: bool = False) -> List[Dict[str, object]]:
    """Build the full 196-cell grid (or a fast deterministic quick subset)."""
    if quick:
        return [
            {"regime": "Independent", "c": 0.0, "e": 0.0, "eps": 0.05},
            {"regime": "Independent", "c": 0.0, "e": 0.5, "eps": 0.05},
            {"regime": "Bilateral_TitForTat", "c": 1.0, "e": 0.0, "eps": 0.05},
            {"regime": "Bilateral_TitForTat", "c": 1.0, "e": 0.5, "eps": 0.05},
            {"regime": "Shared_Hub_RealPage", "c": 0.5, "e": 0.5, "eps": 0.05},
            {"regime": "Shared_Hub_RealPage", "c": 1.0, "e": 0.0, "eps": 0.05},
            {"regime": "Shared_Hub_RealPage", "c": 1.0, "e": 0.5, "eps": 0.05},
            {"regime": "Shared_Hub_RealPage", "c": 1.0, "e": 1.0, "eps": 0.05},
            {"regime": "Asymmetric_Adoption", "c": 1.0, "e": 0.0, "eps": 0.05},
            {"regime": "Asymmetric_Adoption", "c": 1.0, "e": 0.5, "eps": 0.05},
            {"regime": "Two_Independent_Algos", "c": 1.0, "e": 0.0, "eps": 0.05},
            {"regime": "Two_Independent_Algos", "c": 1.0, "e": 0.5, "eps": 0.05},
        ]

    cells: List[Dict[str, object]] = []
    seen = set()

    def add(regime: str, c: float, e: float, eps: float) -> None:
        key = (regime, round(c, 4), round(e, 4), round(eps, 4))
        if key not in seen:
            seen.add(key)
            cells.append({"regime": regime, "c": c, "e": e, "eps": eps})

    # 1. Main (c, e) grid at eps = 0.05
    c_vals = [0.0, 0.25, 0.50, 0.75, 0.90, 1.0]
    e_vals = [0.0, 0.25, 0.50, 0.75, 1.0]
    for e in e_vals:
        add("Independent", 0.0, e, 0.05)
    for reg in ("Bilateral_TitForTat", "Shared_Hub_RealPage", "Asymmetric_Adoption", "Two_Independent_Algos"):
        for c in c_vals:
            for e in e_vals:
                add(reg, c, e, 0.05)

    # 2. Fine elasticity sweep at c = 1.0, eps = 0.05
    fine_e = [0.10, 0.20, 0.30, 0.40, 0.60, 0.70, 0.80, 0.90]
    for reg in ("Bilateral_TitForTat", "Shared_Hub_RealPage", "Asymmetric_Adoption", "Two_Independent_Algos"):
        for e in fine_e:
            add(reg, 1.0, e, 0.05)

    # 3. Demand shock noise sweep at c = 1.0
    for eps in (0.02, 0.15, 0.30):
        add("Independent", 0.0, 0.50, eps)
        for reg in ("Bilateral_TitForTat", "Shared_Hub_RealPage", "Asymmetric_Adoption", "Two_Independent_Algos"):
            for e in (0.0, 0.50, 1.0):
                add(reg, 1.0, e, eps)

    return cells
