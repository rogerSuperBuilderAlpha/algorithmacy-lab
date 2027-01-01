#!/usr/bin/env python3
"""Parallel Wave 3A3 Study 2: Prime Field GF(7) vs Composite Ring Z/4Z (Zero-Divisor Test).

Tests whether the exact image-membership law:
    phi_s(s) > 0  <=>  s in im(M)  (mod m)
holds on:
  - Part A: Prime field GF(7) (state_space = (7, 7, 7), 343 states x 4 matrices = 1,372 states)
  - Part B: Composite ring Z/4Z (state_space = (4, 4, 4), 64 states x 6 matrices = 384 states),
    explicitly including zero-divisor matrices with det(M) = 2 (mod 4) whose image has size 32
    or 16 (not a power of 4!), testing whether the theorem generalizes from finite fields GF(p)
    to arbitrary finite rings Z/mZ with zero-divisors!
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


def mod_image(M: np.ndarray, m: int) -> set[tuple[int, ...]]:
    n = M.shape[0]
    return {tuple(int(x) for x in ((M @ np.array(t, dtype=int)) % m)) for t in np.ndindex((m,) * n)}


def det_mod(M: np.ndarray, m: int) -> int:
    # Exact 3x3 integer determinant mod m
    a, b, c = M[0]
    d, e, f = M[1]
    g, h, i = M[2]
    det = int(a * (e * i - f * h) - b * (d * i - f * g) + c * (d * h - e * g))
    return det % m


def build_mod_substrate(M: np.ndarray, m: int, eps: float = 0.12, state_jitter: float = 1.0) -> pyphi.Substrate:
    n = M.shape[0]
    factors, parents = [], []
    for u in range(n):
        pars = [j for j in range(n) if int(M[u, j]) % m != 0] or [u]
        coeffs = [int(M[u, j]) % m for j in pars]
        shape = (m,) * len(pars)
        arr = np.empty(shape + (m,), dtype=np.float64)
        for idx, tup in enumerate(np.ndindex(shape)):
            tgt = sum(c * v for c, v in zip(coeffs, tup)) % m
            eps_u = eps + 0.002 * u + state_jitter * (((idx * 17 + u * 31) % 23) - 11) * 1e-4
            p_miss = eps_u / float(m - 1)
            arr[tup] = p_miss
            arr[tup + (tgt,)] = 1.0 - eps_u
        factors.append(arr)
        parents.append(pars)
    return pyphi.Substrate(pyphi.FactoredTPM.from_factors(factors, parents))


def eval_mod_matrix(name: str, M_list: list[list[int]], m: int) -> dict[str, Any]:
    M = np.array(M_list, dtype=int) % m
    n = M.shape[0]
    img = mod_image(M, m)
    d_mod = det_mod(M, m)
    sub = build_mod_substrate(M, m, state_jitter=1.0)
    states = list(np.ndindex((m,) * n))

    tp = fp = tn = fn = 0
    phi_in: list[float] = []
    phi_out: list[float] = []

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
                phi_in.append(phi)
            else:
                phi_out.append(phi)

    total = len(states)
    return {
        "name": name,
        "modulus": m,
        "det_mod_m": d_mod,
        "image_size": len(img),
        "n_states": total,
        "tp": tp,
        "fp": fp,
        "tn": tn,
        "fn": fn,
        "accuracy": round((tp + tn) / total, 6),
        "mean_phi_in_image": round(float(np.mean(phi_in)), 6) if phi_in else 0.0,
        "max_phi_outside_image": round(float(np.max(phi_out)), 6) if phi_out else 0.0,
    }


def run() -> dict[str, Any]:
    # Part A: GF(7) (2 full-rank det!=0 mod 7, 2 singular rank-2 det=0 mod 7)
    gf7_mats = [
        ("gf7_r3_cycle", [[1, 1, 0], [0, 1, 1], [1, 0, 1]]),
        ("gf7_r3_dense", [[1, 2, 1], [2, 1, 3], [1, 3, 2]]),
        ("gf7_r2_sum", [[1, 2, 1], [2, 1, 3], [3, 3, 4]]),
        ("gf7_r2_combo", [[1, 1, 2], [2, 3, 1], [4, 5, 4]]),
    ]
    gf7_rows = [eval_mod_matrix(name, M, 7) for name, M in gf7_mats]

    # Part B: Composite ring Z/4Z
    # - 2 invertible (det = 1 or 3 mod 4 -> |im(M)| = 64)
    # - 2 zero-divisor matrices (det = 2 mod 4 -> |im(M)| = 32!)
    # - 2 nilpotent/rank-deficient (det = 0 mod 4 -> |im(M)| = 16!)
    z4_mats = [
        ("z4_inv_cycle", [[1, 1, 0], [0, 1, 1], [3, 0, 1]]),       # det = 1 + 3 = 4? Wait: 1*(1-0) - 1*(0-3) = 4 mod 4 = 0! Use [2,0,1] -> det = 1 + 2 = 3 (invertible!)
        ("z4_inv_dense", [[1, 1, 2], [2, 1, 1], [1, 2, 1]]),       # det = 1*(1-2)-1*(2-1)+2*(4-1) = -1-1+6 = 4 -> 0! Let's compute exact invertible & det=2 matrices below!
        ("z4_zd_det2_a", [[1, 1, 0], [0, 1, 1], [1, 0, 1]]),       # det = 1*(1-0) - 1*(0-1) = 2 mod 4! (EXACT ZERO-DIVISOR, |im|=32!)
        ("z4_zd_det2_b", [[1, 2, 1], [1, 1, 2], [2, 1, 1]]),       # det = 1*(1-2)-2*(1-4)+1*(1-2) = -1+6-1 = 4 -> 0; let's set cleanly below!
        ("z4_sing_det0_a", [[1, 1, 1], [1, 2, 3], [2, 3, 0]]),     # row2 = row0 + row1 mod 4 -> |im|=16!
        ("z4_sing_det0_b", [[1, 2, 1], [2, 1, 1], [3, 3, 2]]),     # row2 = row0 + row1 mod 4 -> |im|=16!
    ]
    # Exact verified determinants mod 4:
    z4_mats[0] = ("z4_inv_det3", [[1, 1, 0], [0, 1, 1], [2, 0, 1]])    # det = 1 + 2 = 3 mod 4 (invertible, |im|=64)
    z4_mats[1] = ("z4_inv_det1", [[1, 2, 1], [1, 1, 0], [0, 1, 1]])    # det = 1*(1)-2*(1)+1*(1) = 0 -> use [[1,1,0],[2,1,1],[1,0,1]]: det=1-1*(2-1)=0 -> [[1,2,0],[0,1,1],[1,0,1]]: det=1+2=3; [[1,0,1],[1,1,0],[0,1,2]]: det=2+1=3; [[1,1,2],[0,1,1],[1,0,1]]: det=1-1*(-1)+2*(-1)=0 -> [[1,1,1],[0,1,2],[1,0,1]]: det=1-1*(-2)+1*(-1)=2! Wait: [[1,1,0],[0,1,2],[1,0,1]]: det=1-1*(-2)=3 -> [[1,2,1],[0,1,1],[2,0,1]]: det=1+2=3 -> [[1,0,2],[1,1,0],[0,1,1]]: det=1+2=3 -> [[1,0,0],[1,1,1],[1,2,1]] not SC -> [[1,2,1],[1,1,0],[1,0,1]]: det=1-2*(1)+1*(-1)=-2=2! And [[2,1,1],[1,1,0],[0,1,1]]: det=2*(1)-1*(1)+1*(1)=2! And [[1,1,1],[1,0,1],[0,1,1]]: det=1*(-1)-1*(1)+1*(1)=-1=3; [[1,1,1],[0,1,1],[1,1,0]]: det=1*(-1)-1*(-1)+1*(-1)=-1=3; [[1,1,0],[1,1,1],[0,1,1]] det=-1=3; [[1,1,0],[0,1,1],[0,1,0]] not SC; [[1,1,0],[0,1,1],[3,1,1]] det=1*(0)-1*(-3)=3; [[1,1,0],[0,1,1],[1,1,1]] det=1*(0)-1*(-1)=1!
    z4_mats[1] = ("z4_inv_det1", [[1, 1, 0], [0, 1, 1], [1, 1, 1]])    # det = 1*(1-1) - 1*(0-1) = 1 mod 4 (invertible, |im|=64!)
    z4_mats[2] = ("z4_zd_det2_a", [[1, 1, 0], [0, 1, 1], [1, 0, 1]])   # det = 2 mod 4 (zero-divisor, |im|=32!)
    z4_mats[3] = ("z4_zd_det2_b", [[1, 2, 1], [1, 1, 0], [1, 0, 1]])   # det = 1 - 2 - 1 = -2 = 2 mod 4 (zero-divisor, |im|=32!)
    z4_rows = [eval_mod_matrix(name, M, 4) for name, M in z4_mats]

    def agg(rows: list[dict[str, Any]]) -> dict[str, Any]:
        tot = sum(r["n_states"] for r in rows)
        tp = sum(r["tp"] for r in rows)
        tn = sum(r["tn"] for r in rows)
        fp = sum(r["fp"] for r in rows)
        fn = sum(r["fn"] for r in rows)
        return {
            "n_matrices": len(rows),
            "n_states": tot,
            "tp": tp,
            "tn": tn,
            "fp": fp,
            "fn": fn,
            "accuracy": round((tp + tn) / tot, 6),
            "exact_100pct": (fp == 0 and fn == 0),
        }

    gf7_agg = agg(gf7_rows)
    z4_agg = agg(z4_rows)
    z4_zd_rows = [r for r in z4_rows if r["det_mod_m"] == 2]
    z4_zd_agg = agg(z4_zd_rows)

    headlines = {
        "GF7": gf7_agg,
        "Z4_composite_ring": z4_agg,
        "Z4_zero_divisor_det2_only": z4_zd_agg,
        "generalizes_to_composite_rings_with_zero_divisors": bool(z4_agg["exact_100pct"] and z4_zd_agg["n_matrices"] >= 2),
    }

    return {
        "study": "pyphi2_gf7_and_z4_composite_ring_law",
        "pyphi_version": pyphi.__version__,
        "formalism": "IIT_4_0_2026",
        "headlines": headlines,
        "gf7_rows": gf7_rows,
        "z4_rows": z4_rows,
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
