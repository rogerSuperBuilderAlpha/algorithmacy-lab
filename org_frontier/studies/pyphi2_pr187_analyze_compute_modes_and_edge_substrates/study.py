#!/usr/bin/env python3
"""Round 38 Track 2: PR #187 pyphi.analyze(..., compute=...) modes & edge-case substrate audit.

Checks:
  1. All valid compute modes of pyphi.analyze(sub, state, compute=...):
     None (full), "sia", "ces", "distinctions", "all_distinctions", and custom callable,
     verifying exact numerical agreement with full analyze() across n = 3, 4, 5 substrates
     (both dense and FactoredTPM). Also verifies invalid compute value raises cleanly.
  2. Edge-case substrates:
     - Disconnected components (2+2 at n=4, 3+3 at n=6): phi_s == 0 exactly, Factored == dense.
     - Pure self-loops (independent units, n=4): phi_s == 0 exactly, Factored == dense.
     - Absorbing/constant units (deterministic p=1 and noisy p=0.99, n=4): no NaN/Inf, Factored == dense.
     - Zero-weight Ising (beta=0, uniform random TPM) at n=4 (EXACT) and n=14 (UPPER_BOUND): phi_s == 0.
     - Extreme beta=50 (near-deterministic float saturation) at n=4 (EXACT) and n=14 (UPPER_BOUND):
       finite phi_s, no NaN/Inf/crash, Factored == dense at n=4.
"""

from __future__ import annotations

import json
import math
import os
import sys
import time
from pathlib import Path
from typing import Any

os.environ.setdefault("PYPHI_WELCOME_OFF", "1")
import numpy as np
import pyphi

pyphi.config.progress_bars = False


def build_ising_ring_factors(n: int, beta: float, seed: int = 3810) -> tuple[list[np.ndarray], list[list[int]]]:
    rng = np.random.default_rng(seed + n)
    factors, parents = [], []
    for i in range(n):
        par = sorted({(i - 1) % n, i, (i + 1) % n})
        ws = rng.uniform(0.8, 1.2, size=len(par))
        shape = (2,) * len(par)
        p_on = np.empty(shape, dtype=np.float64)
        for idx in np.ndindex(*shape):
            h = sum(w * (1.0 if b else -1.0) for w, b in zip(ws, idx))
            # Numerically stable sigmoid for extreme beta
            z = beta * h
            if z >= 0:
                ez = math.exp(-z)
                p = 1.0 / (1.0 + ez)
            else:
                ez = math.exp(z)
                p = ez / (1.0 + ez)
            p_on[idx] = p
        factors.append(np.stack([1.0 - p_on, p_on], axis=-1))
        parents.append(par)
    return factors, parents


def factors_to_dense(factors: list[np.ndarray], parents: list[list[int]]) -> np.ndarray:
    n = len(factors)
    sbn = np.empty((2,) * n + (n,), dtype=np.float64)
    for st in np.ndindex(*((2,) * n)):
        for i in range(n):
            p_idx = tuple(st[j] for j in parents[i])
            sbn[st + (i,)] = factors[i][p_idx + (1,)]
    return sbn


def check_compute_modes() -> list[dict[str, Any]]:
    results = []
    for n in (3, 4, 5):
        factors, parents = build_ising_ring_factors(n, beta=1.0, seed=3800)
        sub_f = pyphi.Substrate.from_factors(factors, parents)
        sub_d = pyphi.Substrate(factors_to_dense(factors, parents))
        state = (1,) * n

        full_f = pyphi.analyze(sub_f, state)
        full_d = pyphi.analyze(sub_d, state)

        sia_f = pyphi.analyze(sub_f, state, compute="sia")
        ces_f = pyphi.analyze(sub_f, state, compute="ces")
        dist_f = pyphi.analyze(sub_f, state, compute="distinctions")
        all_dist_f = pyphi.analyze(sub_f, state, compute="all_distinctions")
        custom_f = pyphi.analyze(sub_f, state, compute=lambda sys_obj: float(sys_obj.sia().phi))

        phi_diff_sia = abs(float(full_f.phi) - float(sia_f.phi))
        phi_diff_dense = abs(float(full_f.phi) - float(full_d.phi))
        phi_diff_custom = abs(float(full_f.phi) - float(custom_f))
        ces_len_match = len(ces_f.distinctions) == len(full_f.ces.distinctions)
        dist_len_match = len(dist_f) == len(full_f.ces.distinctions)
        all_dist_ge = len(all_dist_f) >= len(dist_f)

        # Invalid compute mode should raise ValueError
        invalid_raised = None
        try:
            pyphi.analyze(sub_f, state, compute="nonexistent_mode_xyz")
        except Exception as exc:
            invalid_raised = type(exc).__name__

        results.append({
            "n": n,
            "full_phi": round(float(full_f.phi), 10),
            "phi_diff_sia": phi_diff_sia,
            "phi_diff_dense": phi_diff_dense,
            "phi_diff_custom": phi_diff_custom,
            "ces_len_match": ces_len_match,
            "dist_len_match": dist_len_match,
            "all_dist_ge_dist": all_dist_ge,
            "n_distinctions": len(dist_f),
            "n_all_distinctions": len(all_dist_f),
            "invalid_mode_exc": invalid_raised,
            "ok": (
                phi_diff_sia < 1e-12
                and phi_diff_dense < 1e-12
                and phi_diff_custom < 1e-12
                and ces_len_match
                and dist_len_match
                and all_dist_ge
                and invalid_raised == "ValueError"
            ),
        })
    return results


def check_edge_substrates() -> list[dict[str, Any]]:
    cases = []

    def _run_case(name: str, factors: list[np.ndarray], parents: list[list[int]], state: tuple[int, ...], compare_dense: bool, expected_zero: bool | None = None) -> dict[str, Any]:
        n = len(factors)
        mode = "EXACT" if n <= 12 else "UPPER_BOUND"
        sub_f = pyphi.Substrate.from_factors(factors, parents)
        with pyphi.config.override(pyphi.iit4_2026, mip_search=mode):
            sia_f = pyphi.System(sub_f, state).sia()
        phi_f = float(sia_f.phi)
        finite = math.isfinite(phi_f)
        dense_diff = None
        if compare_dense:
            sub_d = pyphi.Substrate(factors_to_dense(factors, parents))
            with pyphi.config.override(pyphi.iit4_2026, mip_search=mode):
                sia_d = pyphi.System(sub_d, state).sia()
            dense_diff = abs(phi_f - float(sia_d.phi))
        ok = finite and (dense_diff is None or dense_diff < 1e-12)
        if expected_zero is True:
            ok = ok and (abs(phi_f) < 1e-12)
        return {
            "case": name,
            "n": n,
            "mode": mode,
            "phi_factored": round(phi_f, 10),
            "finite": finite,
            "dense_diff": dense_diff,
            "expected_zero": expected_zero,
            "ok": ok,
        }

    # 1. Disconnected components: 2+2 (n=4) and 3+3 (n=6)
    for half in (2, 3):
        f1, p1 = build_ising_ring_factors(half, beta=1.2, seed=100)
        f2, p2 = build_ising_ring_factors(half, beta=1.2, seed=200)
        p2_shifted = [[j + half for j in par] for par in p2]
        cases.append(_run_case(f"disconnected_{half}+{half}", f1 + f2, p1 + p2_shifted, (1,) * (2 * half), compare_dense=True, expected_zero=True))

    # 2. Pure self-loops (n=4)
    factors_sl, parents_sl = [], []
    for i in range(4):
        p_on = np.array([0.15, 0.85], dtype=np.float64)
        factors_sl.append(np.stack([1.0 - p_on, p_on], axis=-1))
        parents_sl.append([i])
    cases.append(_run_case("pure_self_loops_n4", factors_sl, parents_sl, (1, 0, 1, 0), compare_dense=True, expected_zero=True))

    # 3. Absorbing/constant units (deterministic p=1.0 and noisy p=0.99)
    for label, p_const in (("absorbing_det_n4", 1.0), ("absorbing_noisy_n4", 0.99)):
        f, p = build_ising_ring_factors(4, beta=1.0, seed=300)
        # Replace unit 0 with constant-1 absorbing unit
        f[0] = np.broadcast_to(np.array([1.0 - p_const, p_const], dtype=np.float64), f[0].shape).copy()
        cases.append(_run_case(label, f, p, (1, 1, 1, 1), compare_dense=True, expected_zero=True))

    # 4. Zero-weight Ising (beta=0) at n=4 (EXACT) and n=14 (UPPER_BOUND)
    for n in (4, 14):
        f, p = build_ising_ring_factors(n, beta=0.0, seed=400)
        cases.append(_run_case(f"zero_weight_ising_n{n}", f, p, (1,) * n, compare_dense=(n <= 6), expected_zero=True))

    # 5. Extreme beta=50 (near-deterministic float saturation) at n=4 (EXACT) and n=14 (UPPER_BOUND)
    for n in (4, 14):
        f, p = build_ising_ring_factors(n, beta=50.0, seed=500)
        cases.append(_run_case(f"extreme_beta50_ising_n{n}", f, p, (1,) * n, compare_dense=(n <= 6), expected_zero=None))

    return cases


def main() -> None:
    t0 = time.perf_counter()
    compute_rows = check_compute_modes()
    edge_rows = check_edge_substrates()
    all_ok = all(r["ok"] for r in compute_rows) and all(r["ok"] for r in edge_rows)

    out = {
        "pyphi_version": pyphi.__version__,
        "elapsed_s": round(time.perf_counter() - t0, 3),
        "all_ok": all_ok,
        "compute_modes": compute_rows,
        "edge_substrates": edge_rows,
    }
    out_path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).parent / "results" / "summary.json"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(out, indent=2) + "\n", encoding="utf-8")
    for r in compute_rows:
        print(f"[COMPUTE n={r['n']}] phi={r['full_phi']:.6f} diffs=({r['phi_diff_sia']:.1e},{r['phi_diff_dense']:.1e},{r['phi_diff_custom']:.1e}) inv={r['invalid_mode_exc']} ok={r['ok']}")
    for r in edge_rows:
        print(f"[EDGE {r['case']:26s}] n={r['n']:2d} {r['mode']:11s} phi={r['phi_factored']:.6f} dense_diff={r['dense_diff']} ok={r['ok']}")
    print(f"ALL_OK={all_ok} elapsed_s={out['elapsed_s']}")


if __name__ == "__main__":
    main()
