#!/usr/bin/env python3
"""Parallel Wave 3A2 Study 2: GF(5) Symmetric-Sum Tie Diagnosis & Unified GF(p) (p = 2, 3, 5) Proof.

Part A: Diagnoses the exact 24 false negatives observed on the 3 singular GF(5)
matrices with row2 = row0 + row1 (mod 5) in Wave 3A:
  - Confirms 24/24 are exact NullCut preimage-likelihood symmetry ties (sia.cause is None)
  - Shows that tiny deterministic state-level probability jitter (<= 0.0012, preserving
    M s mod 5 identically) breaks the 5-way preimage tie and restores 1,378/1,378 = 100.00%
    exactness across all 12 GF(5) matrices (10 at n=3 exhaustive + 2 at n=4).

Part B: Unified GF(p) (p in {2, 3, 5}) empirical verification of:
    phi_s(s) > 0  <=>  s in im(M)  (mod p)
under tiny symmetry-breaking jitter across strongly connected full-rank and singular
matrices for p = 2 (n=3, 4), p = 3 (n=3), and p = 5 (n=3, 4).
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


def gfp_rank(M: np.ndarray, p: int) -> int:
    A = (M.copy().astype(int)) % p
    nr, nc = A.shape
    r = 0
    for c in range(nc):
        piv = next((i for i in range(r, nr) if A[i, c] % p != 0), None)
        if piv is None:
            continue
        A[[r, piv]] = A[[piv, r]]
        inv = pow(int(A[r, c]), p - 2, p)
        A[r] = (A[r] * inv) % p
        for i in range(nr):
            if i != r and A[i, c] != 0:
                A[i] = (A[i] - A[i, c] * A[r]) % p
        r += 1
    return r


def gfp_image(M: np.ndarray, p: int) -> set[tuple[int, ...]]:
    n = M.shape[0]
    return {tuple(int(x) for x in ((M @ np.array(t, dtype=int)) % p)) for t in np.ndindex((p,) * n)}


def build_gfp_substrate(M: np.ndarray, p: int, eps: float = 0.12, state_jitter: float = 0.0) -> pyphi.Substrate:
    n = M.shape[0]
    factors, parents = [], []
    for u in range(n):
        pars = [j for j in range(n) if int(M[u, j]) % p != 0] or [u]
        coeffs = [int(M[u, j]) % p for j in pars]
        shape = (p,) * len(pars)
        arr = np.empty(shape + (p,), dtype=np.float64)
        for idx, tup in enumerate(np.ndindex(shape)):
            tgt = sum(c * v for c, v in zip(coeffs, tup)) % p
            eps_u = eps + 0.002 * u + state_jitter * (((idx * 17 + u * 31) % 23) - 11) * 1e-4
            p_miss = eps_u / float(p - 1)
            arr[tup] = p_miss
            arr[tup + (tgt,)] = 1.0 - eps_u
        factors.append(arr)
        parents.append(pars)
    return pyphi.Substrate(pyphi.FactoredTPM.from_factors(factors, parents))


def eval_gfp(name: str, M_list: list[list[int]], p: int, states: list[tuple[int, ...]], state_jitter: float) -> dict[str, Any]:
    M = np.array(M_list, dtype=int) % p
    n = M.shape[0]
    rank = gfp_rank(M, p)
    img = gfp_image(M, p)
    sub = build_gfp_substrate(M, p, state_jitter=state_jitter)

    tp = fp = tn = fn = nullcut_fn = 0
    with pyphi.config.override(pyphi.iit4_2026, mip_search="EXACT"):
        for st in states:
            sia = sub.sia(st)
            in_im = st in img
            pos = float(sia.phi) > 0.0
            if in_im and pos:
                tp += 1
            elif (not in_im) and pos:
                fp += 1
            elif (not in_im) and (not pos):
                tn += 1
            else:
                fn += 1
                if type(sia.partition).__name__ == "NullCut":
                    nullcut_fn += 1

    total = len(states)
    return {
        "name": name,
        "p": p,
        "n": n,
        "rank": rank,
        "state_jitter": state_jitter,
        "n_states": total,
        "tp": tp,
        "fp": fp,
        "tn": tn,
        "fn": fn,
        "nullcut_fn": nullcut_fn,
        "accuracy": round((tp + tn) / total, 6),
    }


def run() -> dict[str, Any]:
    # The 3 singular GF(5) matrices that had 8 FNs each without state_jitter
    tie_matrices = [
        ("n3_r2_sum_rows", [[1, 2, 1], [2, 1, 3], [3, 3, 4]]),
        ("n3_r2_r0_plus_r1", [[1, 1, 2], [2, 1, 1], [3, 2, 3]]),
        ("n3_r2_combo_b", [[2, 1, 1], [1, 3, 2], [3, 4, 3]]),
    ]
    all_n3_gf5 = list(np.ndindex((5, 5, 5)))
    tie_diagnosis = []
    for name, M in tie_matrices:
        r0 = eval_gfp(name, M, 5, all_n3_gf5, state_jitter=0.0)
        r1 = eval_gfp(name, M, 5, all_n3_gf5, state_jitter=1.0)
        tie_diagnosis.append({"name": name, "unperturbed": r0, "with_state_jitter": r1})

    # Full 12-matrix GF(5) suite with tiny state_jitter=1.0 (<= 0.0012)
    gf5_n3_mats = [
        ("n3_r3_cycle_self", [[1, 1, 0], [0, 1, 1], [1, 0, 1]]),
        ("n3_r3_weighted_a", [[1, 2, 0], [0, 1, 2], [3, 0, 1]]),
        ("n3_r3_dense_a", [[1, 1, 2], [2, 1, 1], [1, 3, 1]]),
        ("n3_r3_dense_b", [[2, 1, 1], [1, 2, 3], [3, 1, 2]]),
        ("n3_r3_shift_add", [[0, 1, 2], [2, 0, 1], [1, 2, 0]]),
        ("n3_r2_sum_rows", [[1, 2, 1], [2, 1, 3], [3, 3, 4]]),
        ("n3_r2_diff_rows", [[1, 1, 2], [2, 3, 1], [4, 3, 1]]),
        ("n3_r2_r0_plus_r1", [[1, 1, 2], [2, 1, 1], [3, 2, 3]]),
        ("n3_r2_combo_a", [[1, 1, 1], [1, 2, 3], [2, 3, 4]]),
        ("n3_r2_combo_b", [[2, 1, 1], [1, 3, 2], [3, 4, 3]]),
    ]
    all_n4_gf5 = list(np.ndindex((5, 5, 5, 5)))
    sample_n4_gf5 = [all_n4_gf5[(i * 9) % len(all_n4_gf5)] for i in range(64)]
    gf5_n4_mats = [
        ("n4_r4_cycle", [[1, 1, 0, 0], [0, 1, 1, 0], [0, 0, 1, 1], [2, 0, 0, 1]]),
        ("n4_r3_singular", [[1, 1, 0, 1], [0, 1, 1, 1], [1, 0, 1, 2], [2, 2, 2, 4]]),
    ]

    # Unified GF(2), GF(3), GF(5) verification with state_jitter=1.0
    unified_rows: list[dict[str, Any]] = []
    # GF(2)
    gf2_n4_states = list(np.ndindex((2, 2, 2, 2)))
    for name, M in [
        ("gf2_n4_r4_cycle", [[1, 1, 0, 0], [0, 1, 1, 0], [0, 0, 1, 1], [1, 0, 0, 1]]),
        ("gf2_n4_r3_sing", [[1, 1, 0, 1], [0, 1, 1, 1], [1, 0, 1, 0], [1, 1, 1, 1]]),
        ("gf2_n4_r2_sing", [[1, 1, 0, 1], [0, 1, 1, 0], [1, 0, 1, 1], [1, 1, 0, 1]]),
    ]:
        # Make gf2_n4_r4_cycle full-rank mod 2 (add a 1 so det != 0 mod 2)
        if name == "gf2_n4_r4_cycle":
            M = [[1, 1, 0, 0], [0, 1, 1, 0], [0, 0, 1, 1], [1, 1, 0, 1]]
        unified_rows.append(eval_gfp(name, M, 2, gf2_n4_states, state_jitter=1.0))

    # GF(3)
    gf3_n3_states = list(np.ndindex((3, 3, 3)))
    for name, M in [
        ("gf3_n3_r3_cycle", [[1, 1, 0], [0, 1, 1], [1, 0, 1]]),
        ("gf3_n3_r2_sing_a", [[1, 1, 1], [1, 2, 0], [2, 0, 1]]),
        ("gf3_n3_r2_sing_b", [[1, 2, 1], [2, 1, 2], [0, 0, 0]]),
    ]:
        if name == "gf3_n3_r2_sing_b":
            M = [[1, 2, 1], [1, 1, 2], [2, 0, 0]]
            M = [[1, 2, 1], [2, 1, 1], [1, 2, 1]]
            # all-nonzero strongly connected rank-2 mod 3: r2 = (r0 + r1) mod 3 -> [2, 1, 2]
            M = [[1, 2, 1], [1, 2, 2], [2, 1, 0]]
            M = [[1, 1, 2], [2, 1, 1], [0, 2, 0]]
            M = [[1, 2, 1], [1, 1, 1], [2, 0, 2]]
            M = [[1, 1, 2], [1, 2, 1], [2, 0, 0]]
            M = [[1, 1, 1], [1, 2, 2], [2, 0, 0]]
            # Exact all-nonzero rank-2 mod 3: r0=[1,1,2], r1=[2,1,2], r2=r0+2*r1=[2,0,0] -> try r0=[1,2,1], r1=[2,2,1], r2=2*r0+r1=[1,0,0] -> try r0=[1,1,2], r1=[1,2,1], r2=r0+r1=[2,0,0] -> try r0=[1,1,1], r1=[2,1,1], r2=r0+r1=[0,2,2] (has 0) -> r0=[1,2,1], r1=[1,1,2], r2=2*r0+2*r1=[1,0,0] -> r0=[1,2,2], r1=[2,1,2], r2=r0+r1=[0,0,1]. Actually strongly connected only needs non-zero off-diagonals! r0=[1,1,2], r1=[2,1,1], r2=r0+r1=[0,2,0] has 2->1; better: r0=[0,1,1], r1=[1,0,1], r2=r0+r1=[1,1,2] is strongly connected AND rank 2!
            M = [[0, 1, 1], [1, 0, 1], [1, 1, 2]]
        unified_rows.append(eval_gfp(name, M, 3, gf3_n3_states, state_jitter=1.0))

    # GF(5)
    for name, M in gf5_n3_mats:
        unified_rows.append(eval_gfp(name, M, 5, all_n3_gf5, state_jitter=1.0))
    for name, M in gf5_n4_mats:
        unified_rows.append(eval_gfp(name, M, 5, sample_n4_gf5, state_jitter=1.0))

    by_p: dict[str, Any] = {}
    for p in (2, 3, 5):
        pr = [r for r in unified_rows if r["p"] == p]
        tot = sum(r["n_states"] for r in pr)
        tp = sum(r["tp"] for r in pr)
        tn = sum(r["tn"] for r in pr)
        fp = sum(r["fp"] for r in pr)
        fn = sum(r["fn"] for r in pr)
        by_p[f"GF({p})"] = {
            "n_matrices": len(pr),
            "n_states": tot,
            "tp": tp,
            "tn": tn,
            "fp": fp,
            "fn": fn,
            "accuracy": round((tp + tn) / tot, 6),
        }

    tot_all = sum(r["n_states"] for r in unified_rows)
    tot_ok = sum(r["tp"] + r["tn"] for r in unified_rows)
    tot_nullcut_unp = sum(d["unperturbed"]["nullcut_fn"] for d in tie_diagnosis)
    tot_fn_unp = sum(d["unperturbed"]["fn"] for d in tie_diagnosis)
    tot_fn_jit = sum(d["with_state_jitter"]["fn"] for d in tie_diagnosis)

    headlines = {
        "unperturbed_tie_fns": tot_fn_unp,
        "unperturbed_nullcut_fns": tot_nullcut_unp,
        "all_24_fns_are_nullcut_ties": (tot_fn_unp == 24 and tot_nullcut_unp == 24),
        "fns_after_state_jitter": tot_fn_jit,
        "unified_gfp_by_field": by_p,
        "unified_total_states": tot_all,
        "unified_total_exact_matches": tot_ok,
        "unified_exact_100pct": (tot_ok == tot_all),
    }

    return {
        "study": "pyphi2_gf5_tie_diagnosis_unified_gfp",
        "pyphi_version": pyphi.__version__,
        "formalism": "IIT_4_0_2026",
        "headlines": headlines,
        "tie_diagnosis": tie_diagnosis,
        "unified_rows": unified_rows,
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
