"""Round 37 Track 2: Dyadic (k=2) vs Triadic (k=3) vs Tetradic (k=4) local
update rules at organizational scale (n = 12 EXACT, n = 16 UPPER_BOUND)
across monotone (logistic_ising) and synergistic (noisy_xor) families on PR #187.
"""
from __future__ import annotations

import json
import os
import time
from pathlib import Path

os.environ.setdefault("PYPHI_WELCOME_OFF", "1")
import numpy as np
import pyphi

pyphi.config.progress_bars = False


def build_k_input_ring(n: int, k: int, family: str, eps: float = 0.15, seed: int = 378) -> pyphi.Substrate:
    rng = np.random.default_rng(seed + 100 * n + k)
    factors, parents = [], []
    for i in range(n):
        if k == 2:
            # Bidirectional coupled ring: each unit depends on self and left neighbor
            par = sorted({(i - 1) % n, i})
        elif k == 3:
            par = sorted({(i - 1) % n, i, (i + 1) % n})
        elif k == 4:
            par = sorted({(i - 1) % n, i, (i + 1) % n, (i + 2) % n})
        else:
            raise ValueError(k)
        shape = (2,) * len(par)
        p_on = np.zeros(shape, dtype=np.float64)
        ws = rng.uniform(0.8, 1.2, size=len(par))
        jit = rng.uniform(-0.015, 0.015, size=shape)
        for idx in np.ndindex(shape):
            if family == "logistic_ising":
                logit = sum(w * (1.0 if b else -1.0) for w, b in zip(ws, idx))
                p_on[idx] = 1.0 / (1.0 + np.exp(-logit))
            elif family == "noisy_xor":
                p_on[idx] = float(np.clip(((1.0 - eps) if (sum(idx) % 2 == 1) else eps) + jit[idx], 0.05, 0.95))
            else:
                raise ValueError(family)
        factors.append(np.stack([1.0 - p_on, p_on], axis=-1))
        parents.append(par)
    return pyphi.Substrate.from_factors(factors, parents)


def eval_sia(sub: pyphi.Substrate, st: tuple[int, ...], mode: str) -> tuple[float, float | None]:
    with pyphi.config.override(pyphi.iit4_2026, mip_search=mode):
        s = pyphi.System(sub, st).sia()
    return float(s.phi), (float(s.partition_score) if s.partition_score is not None else None)


def main() -> None:
    t0 = time.perf_counter()
    rows = []
    for n, mode in [(12, "EXACT"), (16, "UPPER_BOUND")]:
        rng = np.random.default_rng(37800 + n)
        rand_states = [tuple(int(x) for x in rng.integers(0, 2, size=n)) for _ in range(24)]
        d1_states = [tuple(0 if j == i else 1 for j in range(n)) for i in range(8)]
        for family in ("logistic_ising", "noisy_xor"):
            for k in (2, 3, 4):
                sub = build_k_input_ring(n, k, family)
                d0_phi, d0_score = eval_sia(sub, (1,) * n, mode)
                d1_vals = [eval_sia(sub, st, mode)[0] for st in d1_states]
                r_vals = [eval_sia(sub, st, mode) for st in rand_states]
                r_phis = [v[0] for v in r_vals]
                r_scores = [v[1] for v in r_vals if v[1] is not None]
                row = {
                    "n": n,
                    "mode": mode,
                    "family": family,
                    "k_inputs": k,
                    "d0_phi": d0_phi,
                    "d0_score": d0_score,
                    "d1_pos": sum(p > 0.0 for p in d1_vals),
                    "d1_mean_phi": float(np.mean(d1_vals)),
                    "rand24_pos": sum(p > 0.0 for p in r_phis),
                    "rand24_frac": round(sum(p > 0.0 for p in r_phis) / 24.0, 4),
                    "rand24_mean_phi": float(np.mean(r_phis)),
                    "rand24_mean_score": float(np.mean(r_scores)) if r_scores else 0.0,
                }
                rows.append(row)
                print(
                    f"n={n:2d} {family:14s} k={k} | d0={d0_phi:.4e} | d1={row['d1_pos']}/8 | rand24={row['rand24_pos']:2d}/24 "
                    f"mean_phi={row['rand24_mean_phi']:.4e} mean_score={row['rand24_mean_score']:.4e}",
                    flush=True,
                )

    out = {
        "study": "pyphi2_arity_order_dyadic_triadic_tetradic_n12_16",
        "pyphi_version": pyphi.__version__,
        "elapsed_s": round(time.perf_counter() - t0, 2),
        "rows": rows,
    }
    p = Path(__file__).parent / "results" / "summary.json"
    p.parent.mkdir(exist_ok=True)
    p.write_text(json.dumps(out, indent=2) + "\n")
    print("DONE elapsed_s:", out["elapsed_s"])


if __name__ == "__main__":
    main()
