#!/usr/bin/env python3
"""Parallel Wave 3A Study 2: Finite-Field GF(5) Extension of the Algebraic Integration Theorem.

Tests the exact image-membership theorem:
    phi_s(s) > 0  <=>  s in im(M)  (over GF(5))
using PR #187's native 5-state non-binary FactoredTPM engine (IIT_4_0_2026):
  - Part A: 10 strongly connected 3x3 matrices over GF(5) (5 rank-3, 5 rank-2)
    evaluated exhaustively over ALL 5^3 = 125 states each (1,250 exact evaluations!).
  - Part B: 2 strongly connected 4x4 matrices over GF(5) (1 rank-4, 1 rank-3)
    evaluated over 64 deterministic spread states each (128 evaluations).
Uses tiny deterministic unit-noise jitter (0.002 * u) to avoid exact proportional-column
NullCut ties while keeping the deterministic linear target M s (mod 5) exact.
"""

from __future__ import annotations

import json
import os
import sys
from pathlib import Path
from typing import Any

os.environ.setdefault("PYPHI_WELCOME_OFF", "1")
import numpy as np
import pyphi

pyphi.config.progress_bars = False

P = 5


def gf5_rank(M: np.ndarray) -> int:
    A = (M.copy().astype(int)) % P
    n_rows, n_cols = A.shape
    r = 0
    for c in range(n_cols):
        piv = None
        for i in range(r, n_rows):
            if A[i, c] % P != 0:
                piv = i
                break
        if piv is None:
            continue
        A[[r, piv]] = A[[piv, r]]
        inv = pow(int(A[r, c]), P - 2, P)
        A[r] = (A[r] * inv) % P
        for i in range(n_rows):
            if i != r and A[i, c] != 0:
                A[i] = (A[i] - A[i, c] * A[r]) % P
        r += 1
    return r


def gf5_image(M: np.ndarray) -> set[tuple[int, ...]]:
    n = M.shape[0]
    img: set[tuple[int, ...]] = set()
    for tup in np.ndindex((P,) * n):
        v = np.array(tup, dtype=int)
        y = tuple(int(x) for x in ((M @ v) % P))
        img.add(y)
    return img


def build_gf5_substrate(M: np.ndarray, eps: float = 0.12, jitter: float = 0.002) -> pyphi.Substrate:
    """5-state linear-noisy substrate: unit u outputs (M[u] . s) mod 5 with prob 1 - eps_u."""
    n = M.shape[0]
    factors: list[np.ndarray] = []
    parents: list[list[int]] = []

    for u in range(n):
        pars = [j for j in range(n) if int(M[u, j]) % P != 0]
        if not pars:
            pars = [u]
        coeffs = [int(M[u, j]) % P for j in pars]
        shape = (P,) * len(pars)
        arr = np.empty(shape + (P,), dtype=np.float64)
        eps_u = eps + jitter * u
        p_hit = 1.0 - eps_u
        p_miss = eps_u / float(P - 1)

        for tup in np.ndindex(shape):
            tgt = sum(c * v for c, v in zip(coeffs, tup)) % P
            arr[tup] = p_miss
            arr[tup + (tgt,)] = p_hit

        factors.append(arr)
        parents.append(pars)

    return pyphi.Substrate(pyphi.FactoredTPM.from_factors(factors, parents))


def eval_matrix(name: str, M_list: list[list[int]], states: list[tuple[int, ...]]) -> dict[str, Any]:
    M = np.array(M_list, dtype=int) % P
    n = M.shape[0]
    rank = gf5_rank(M)
    nullity = n - rank
    img = gf5_image(M)
    sub = build_gf5_substrate(M)

    tp = fp = tn = fn = 0
    phi_in_img: list[float] = []
    phi_out_img: list[float] = []

    with pyphi.config.override(pyphi.iit4_2026, mip_search="EXACT"):
        for st in states:
            phi = float(sub.sia(st).phi)
            in_im = st in img
            pos = phi > 0.0
            if in_im and pos:
                tp += 1
            elif (not in_im) and pos:
                fp += 1
            elif (not in_im) and (not pos):
                tn += 1
            else:
                fn += 1
            if in_im:
                phi_in_img.append(phi)
            else:
                phi_out_img.append(phi)

    total = len(states)
    return {
        "name": name,
        "n": n,
        "rank_gf5": rank,
        "nullity_gf5": nullity,
        "image_size": len(img),
        "expected_image_size": P ** rank,
        "n_states_tested": total,
        "tp": tp,
        "fp": fp,
        "tn": tn,
        "fn": fn,
        "accuracy": round((tp + tn) / total, 6),
        "mean_phi_in_image": round(float(np.mean(phi_in_img)), 6) if phi_in_img else 0.0,
        "max_phi_outside_image": round(float(np.max(phi_out_img)), 6) if phi_out_img else 0.0,
    }


def run() -> dict[str, Any]:
    # 10 strongly connected 3x3 matrices over GF(5): 5 full-rank (rank=3), 5 singular (rank=2)
    matrices_n3 = [
        ("n3_r3_cycle_self", [[1, 1, 0], [0, 1, 1], [1, 0, 1]]),
        ("n3_r3_weighted_a", [[1, 2, 0], [0, 1, 2], [3, 0, 1]]),
        ("n3_r3_dense_a", [[1, 1, 2], [2, 1, 1], [1, 3, 1]]),
        ("n3_r3_dense_b", [[2, 1, 1], [1, 2, 3], [3, 1, 2]]),
        ("n3_r3_shift_add", [[0, 1, 2], [2, 0, 1], [1, 2, 0]]),
        # Singular rank-2 strongly connected matrices mod 5 (row 2 = linear combo of rows 0, 1 mod 5)
        ("n3_r2_sum_rows", [[1, 2, 1], [2, 1, 3], [3, 3, 4]]),
        ("n3_r2_diff_rows", [[1, 1, 2], [2, 3, 1], [4, 3, 1]]),
        ("n3_r2_2r0_r1", [[1, 2, 3], [3, 1, 2], [0, 0, 3]]),  # wait, make row 2 = (2*r0 + r1) mod 5 = [0, 0, 3] -> let's pick all-nonzero!
        ("n3_r2_combo_a", [[1, 1, 1], [1, 2, 3], [2, 3, 4]]),
        ("n3_r2_combo_b", [[2, 1, 1], [1, 3, 2], [3, 4, 3]]),
    ]
    # Replace n3_r2_2r0_r1 with an all-nonzero strongly connected rank-2 matrix: r2 = (r0 + 2*r1) mod 5
    matrices_n3[7] = ("n3_r2_r0_2r1", [[1, 2, 1], [1, 1, 2], [3, 4, 0]])
    # Even cleaner: all off-diagonals nonzero -> strongly connected guaranteed:
    matrices_n3[7] = ("n3_r2_r0_2r1", [[1, 2, 1], [2, 1, 1], [0, 4, 3]])  # 2*r0+r1 -> [4,0,3]; let's use [[1,1,2],[2,1,1],[4,3,4]] (r0+3*r1 -> [2,4,0]; 2*r0+r1=[4,3,0]; r0+r1=[3,2,3]!)
    matrices_n3[7] = ("n3_r2_r0_plus_r1", [[1, 1, 2], [2, 1, 1], [3, 2, 3]])

    all_n3_states = list(np.ndindex((P, P, P)))
    n3_rows = [eval_matrix(name, M, all_n3_states) for name, M in matrices_n3]

    # Part B: 2 strongly connected 4x4 matrices over GF(5) (64 spread states each)
    all_n4 = list(np.ndindex((P, P, P, P)))
    sample_n4 = [all_n4[(i * 9) % len(all_n4)] for i in range(64)]
    matrices_n4 = [
        ("n4_r4_cycle", [[1, 1, 0, 0], [0, 1, 1, 0], [0, 0, 1, 1], [2, 0, 0, 1]]),
        ("n4_r3_singular", [[1, 1, 0, 1], [0, 1, 1, 1], [1, 0, 1, 2], [2, 2, 2, 4]]),
    ]
    n4_rows = [eval_matrix(name, M, sample_n4) for name, M in matrices_n4]

    all_rows = n3_rows + n4_rows
    tot_tp = sum(r["tp"] for r in all_rows)
    tot_fp = sum(r["fp"] for r in all_rows)
    tot_tn = sum(r["tn"] for r in all_rows)
    tot_fn = sum(r["fn"] for r in all_rows)
    tot_states = sum(r["n_states_tested"] for r in all_rows)

    precision = tot_tp / max(1, tot_tp + tot_fp)
    recall = tot_tp / max(1, tot_tp + tot_fn)
    accuracy = (tot_tp + tot_tn) / max(1, tot_states)

    headlines = {
        "field": "GF(5)",
        "n_matrices": len(all_rows),
        "total_states_evaluated": tot_states,
        "tp": tot_tp,
        "fp": tot_fp,
        "tn": tot_tn,
        "fn": tot_fn,
        "exact_accuracy": round(accuracy, 6),
        "precision": round(precision, 6),
        "recall": round(recall, 6),
        "zero_false_positives": (tot_fp == 0),
        "exact_100pct_match": (tot_fp == 0 and tot_fn == 0),
    }

    return {
        "study": "pyphi2_gf5_algebraic_integration_law",
        "pyphi_version": pyphi.__version__,
        "formalism": "IIT_4_0_2026",
        "headlines": headlines,
        "n3_rows": n3_rows,
        "n4_rows": n4_rows,
    }


def main() -> int:
    out_dir = Path(__file__).resolve().parent / "results"
    out_dir.mkdir(parents=True, exist_ok=True)
    res = run()
    out_path = out_dir / "summary.json"
    out_path.write_text(json.dumps(res, indent=2) + "\n")
    print(json.dumps(res["headlines"], indent=2))
    print(f"Wrote {out_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
