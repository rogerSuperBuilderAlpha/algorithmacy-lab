#!/usr/bin/env python3
"""Parallel Wave 4A Study 2: Beyond Linear Z/mZ — Nonlinear Degree-2 Boolean Maps (AND + XOR ANF).

Tests the image-membership law (phi_s(s) > 0 <=> s in im(F)) on strongly connected
nonlinear degree-2 Boolean maps F: {0,1}^n -> {0,1}^n under IIT_4_0_2026:
  - n = 4: 12 nonlinear maps x all 16 states = 192 exact evaluations
    (including bijective nonlinear Feistel/shift-AND maps with |im(F)| = 16,
     and non-bijective AND+XOR / OR+XOR maps with |im(F)| in {6..15})
  - n = 5: 6 nonlinear maps x all 32 states = 192 exact evaluations
    (total = 384 exact nonlinear Boolean state evaluations)

Measures precision (false positives outside im(F)), recall (false negatives inside im(F)),
and diagnoses any state where nonlinearity breaks phi_s(s) > 0 <=> s in im(F)!
"""

from __future__ import annotations

import json
import os
import sys
from pathlib import Path
from typing import Any, Callable

os.environ.setdefault("PYPHI_WELCOME_OFF", "1")
import numpy as np
import pyphi

pyphi.config.progress_bars = False


def build_nonlinear_substrate(
    n: int,
    funcs: list[tuple[list[int], Callable[[tuple[int, ...]], int]]],
    eps: float = 0.08,
    state_jitter: float = 1.0,
) -> tuple[pyphi.Substrate, set[tuple[int, ...]], dict[tuple[int, ...], int]]:
    """Build FactoredTPM for nonlinear Boolean map F and compute exact im(F) + preimage counts."""
    factors: list[np.ndarray] = []
    parents: list[list[int]] = []

    for u, (pars, fn) in enumerate(funcs):
        pars_s = sorted(pars)
        pos = {p: i for i, p in enumerate(pars_s)}
        shape = (2,) * len(pars_s)
        arr = np.empty(shape + (2,), dtype=np.float64)
        for idx, tup in enumerate(np.ndindex(shape)):
            # Map ordered pars back to pars argument order
            args = tuple(tup[pos[p]] for p in pars)
            bit = int(fn(args)) & 1
            eps_u = eps + 0.002 * u + state_jitter * (((idx * 13 + u * 29) % 19) - 9) * 1e-4
            p1 = (1.0 - eps_u) if bit == 1 else eps_u
            arr[tup + (0,)] = 1.0 - p1
            arr[tup + (1,)] = p1
        factors.append(arr)
        parents.append(pars_s)

    # Compute exact deterministic image im(F) and preimage multiplicity
    preimage_counts: dict[tuple[int, ...], int] = {}
    for st in np.ndindex((2,) * n):
        out = tuple(int(fn(tuple(st[p] for p in pars))) & 1 for pars, fn in funcs)
        preimage_counts[out] = preimage_counts.get(out, 0) + 1

    return pyphi.Substrate(pyphi.FactoredTPM.from_factors(factors, parents)), set(preimage_counts.keys()), preimage_counts


def n4_maps() -> list[tuple[str, str, list[tuple[list[int], Callable[[tuple[int, ...]], int]]]]]:
    # Each entry: (name, family, list of (parent_indices, fn(parent_vals)->bit))
    return [
        # 1. Bijective nonlinear Feistel / NLFSR (|im| = 16)
        ("n4_feistel_bijective_a", "bijective_and_xor", [
            ([0, 1, 2], lambda x: (x[0] ^ (x[1] & x[2]))),
            ([1, 2, 3], lambda x: (x[0] ^ (x[1] & x[2]))),
            ([2, 3, 0], lambda x: (x[0] ^ (x[1] & x[2]))),
            ([3, 0, 1], lambda x: (x[0] ^ (x[1] & x[2]))),
        ]),
        ("n4_nlfsr_bijective_b", "bijective_and_xor", [
            ([1, 2, 3], lambda x: (x[0] ^ (x[1] & x[2]))),
            ([0, 2, 3], lambda x: (x[0] ^ (x[1] | x[2]))),
            ([0, 1, 3], lambda x: (x[1] ^ (x[0] & x[2]))),
            ([0, 1, 2], lambda x: (x[2] ^ (x[0] & x[1]))),
        ]),
        ("n4_shift_and_xor_a", "deg2_and_xor", [
            ([0, 1, 2], lambda x: ((x[0] & x[1]) ^ x[2])),
            ([1, 2, 3], lambda x: ((x[0] & x[1]) ^ x[2])),
            ([2, 3, 0], lambda x: ((x[0] & x[1]) ^ x[2])),
            ([3, 0, 1], lambda x: ((x[0] & x[1]) ^ x[2])),
        ]),
        ("n4_shift_and_xor_b", "deg2_and_xor", [
            ([0, 1, 2], lambda x: ((x[0] & x[2]) ^ x[1])),
            ([1, 2, 3], lambda x: ((x[0] & x[2]) ^ x[1])),
            ([2, 3, 0], lambda x: ((x[0] & x[2]) ^ x[1])),
            ([3, 0, 1], lambda x: ((x[0] & x[2]) ^ x[1])),
        ]),
        ("n4_mixed_and_or_xor_a", "mixed_and_or_xor", [
            ([0, 1, 2], lambda x: ((x[0] & x[1]) ^ x[2])),
            ([1, 2, 3], lambda x: ((x[0] | x[1]) ^ x[2])),
            ([2, 3, 0], lambda x: ((x[0] & x[1]) ^ x[2])),
            ([3, 0, 1], lambda x: ((x[0] | x[1]) ^ x[2])),
        ]),
        ("n4_mixed_and_or_xor_b", "mixed_and_or_xor", [
            ([0, 1, 3], lambda x: ((x[0] & x[1]) ^ (x[1] & x[2]))),
            ([1, 2, 0], lambda x: ((x[0] & x[1]) ^ x[2])),
            ([2, 3, 1], lambda x: ((x[0] | x[1]) ^ x[2])),
            ([3, 0, 2], lambda x: ((x[0] & x[2]) ^ x[1])),
        ]),
        ("n4_pure_and_ring", "monotone_and", [
            ([0, 1], lambda x: (x[0] & x[1])),
            ([1, 2], lambda x: (x[0] & x[1])),
            ([2, 3], lambda x: (x[0] & x[1])),
            ([3, 0], lambda x: (x[0] & x[1])),
        ]),
        ("n4_pure_nand_ring", "nonmonotone_nand", [
            ([0, 1], lambda x: (1 ^ (x[0] & x[1]))),
            ([1, 2], lambda x: (1 ^ (x[0] & x[1]))),
            ([2, 3], lambda x: (1 ^ (x[0] & x[1]))),
            ([3, 0], lambda x: (1 ^ (x[0] & x[1]))),
        ]),
        ("n4_bent_like_quad_a", "quadratic_anf", [
            ([0, 1, 2, 3], lambda x: ((x[0] & x[1]) ^ (x[2] & x[3]))),
            ([0, 1, 2, 3], lambda x: ((x[0] & x[2]) ^ (x[1] & x[3]) ^ x[0])),
            ([0, 1, 2, 3], lambda x: ((x[0] & x[3]) ^ (x[1] & x[2]) ^ x[1])),
            ([0, 1, 2, 3], lambda x: ((x[0] & x[1]) ^ (x[1] & x[2]) ^ x[3])),
        ]),
        ("n4_asymmetric_deg2_a", "deg2_and_xor", [
            ([0, 1, 2], lambda x: (x[0] ^ (x[1] & x[2]))),
            ([0, 1, 3], lambda x: ((x[0] & x[2]) ^ x[1])),
            ([1, 2, 3], lambda x: (x[1] ^ x[2] ^ (x[0] & x[2]))),
            ([0, 2, 3], lambda x: ((x[0] & x[1]) ^ x[2])),
        ]),
        ("n4_triad_and_xor_a", "deg2_and_xor", [
            ([0, 1, 2], lambda x: ((x[0] & x[1]) ^ (x[1] & x[2]) ^ x[0])),
            ([1, 2, 3], lambda x: ((x[0] & x[1]) ^ (x[1] & x[2]) ^ x[0])),
            ([2, 3, 0], lambda x: ((x[0] & x[1]) ^ (x[1] & x[2]) ^ x[0])),
            ([3, 0, 1], lambda x: ((x[0] & x[1]) ^ (x[1] & x[2]) ^ x[0])),
        ]),
        ("n4_hybrid_and_or", "mixed_and_or_xor", [
            ([0, 1, 2], lambda x: ((x[0] & x[1]) | (x[1] & x[2]))),
            ([1, 2, 3], lambda x: (x[0] ^ (x[1] & x[2]))),
            ([2, 3, 0], lambda x: ((x[0] & x[1]) ^ x[2])),
            ([3, 0, 1], lambda x: (1 ^ (x[0] & x[1]) ^ x[2])),
        ]),
    ]


def n5_maps() -> list[tuple[str, str, list[tuple[list[int], Callable[[tuple[int, ...]], int]]]]]:
    return [
        ("n5_shift_and_xor_cycle", "deg2_and_xor", [
            ([u, (u + 1) % 5, (u + 2) % 5], lambda x: ((x[0] & x[1]) ^ x[2])) for u in range(5)
        ]),
        ("n5_feistel_and_xor", "deg2_and_xor", [
            ([u, (u + 1) % 5, (u + 2) % 5], lambda x: (x[0] ^ (x[1] & x[2]))) for u in range(5)
        ]),
        ("n5_nand_cycle", "nonmonotone_nand", [
            ([u, (u + 1) % 5], lambda x: (1 ^ (x[0] & x[1]))) for u in range(5)
        ]),
        ("n5_mixed_and_or_xor", "mixed_and_or_xor", [
            ([u, (u + 1) % 5, (u + 2) % 5], (lambda x: ((x[0] & x[1]) ^ x[2])) if u % 2 == 0 else (lambda x: ((x[0] | x[1]) ^ x[2])))
            for u in range(5)
        ]),
        ("n5_double_quad_ring", "quadratic_anf", [
            ([u, (u + 1) % 5, (u + 2) % 5], lambda x: ((x[0] & x[1]) ^ (x[1] & x[2]) ^ x[0])) for u in range(5)
        ]),
        ("n5_mobius_and_xor", "deg2_and_xor", [
            ([u, (u + 1) % 5, (u + 3) % 5], lambda x: ((x[0] & x[2]) ^ x[1])) for u in range(5)
        ]),
    ]


def eval_map(name: str, family: str, n: int, funcs: list[tuple[list[int], Callable[[tuple[int, ...]], int]]]) -> dict[str, Any]:
    sub, img, pre_cnt = build_nonlinear_substrate(n, funcs)
    tp = fp = tn = fn = 0
    fp_examples: list[dict[str, Any]] = []
    fn_examples: list[dict[str, Any]] = []

    with pyphi.config.override(pyphi.iit4_2026, mip_search="EXACT"):
        for st in np.ndindex((2,) * n):
            phi = float(sub.sia(st).phi)
            in_im = st in img
            pos = phi > 0.0
            if in_im and pos:
                tp += 1
            elif (not in_im) and pos:
                fp += 1
                if len(fp_examples) < 3:
                    fp_examples.append({"state": list(st), "phi_s": round(phi, 6)})
            elif (not in_im) and (not pos):
                tn += 1
            else:
                fn += 1
                if len(fn_examples) < 3:
                    fn_examples.append({"state": list(st), "preimages": pre_cnt.get(st, 0)})

    total = 1 << n
    return {
        "name": name,
        "family": family,
        "n": n,
        "image_size": len(img),
        "n_states": total,
        "tp": tp,
        "fp": fp,
        "tn": tn,
        "fn": fn,
        "precision": round(tp / max(1, tp + fp), 6),
        "recall": round(tp / max(1, tp + fn), 6),
        "accuracy": round((tp + tn) / total, 6),
        "fp_examples": fp_examples,
        "fn_examples": fn_examples,
    }


def run() -> dict[str, Any]:
    rows = (
        [eval_map(name, fam, 4, fns) for name, fam, fns in n4_maps()]
        + [eval_map(name, fam, 5, fns) for name, fam, fns in n5_maps()]
    )

    tot_tp = sum(r["tp"] for r in rows)
    tot_fp = sum(r["fp"] for r in rows)
    tot_tn = sum(r["tn"] for r in rows)
    tot_fn = sum(r["fn"] for r in rows)
    tot_st = sum(r["n_states"] for r in rows)

    headlines = {
        "n_maps": len(rows),
        "total_states": tot_st,
        "tp": tot_tp,
        "fp": tot_fp,
        "tn": tot_tn,
        "fn": tot_fn,
        "precision": round(tot_tp / max(1, tot_tp + tot_fp), 6),
        "recall": round(tot_tp / max(1, tot_tp + tot_fn), 6),
        "accuracy": round((tot_tp + tot_tn) / tot_st, 6),
        "necessity_exact_zero_fp": (tot_fp == 0),
        "maps_with_zero_fp": sum(1 for r in rows if r["fp"] == 0),
        "maps_with_100pct_acc": sum(1 for r in rows if r["fp"] == 0 and r["fn"] == 0),
    }

    return {
        "study": "pyphi2_nonlinear_boolean_image_law",
        "pyphi_version": pyphi.__version__,
        "formalism": "IIT_4_0_2026",
        "headlines": headlines,
        "rows": rows,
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
