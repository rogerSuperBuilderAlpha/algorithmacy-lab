"""Round 37 Track 1: Fine-grained universality of the dissent-collapse phase
transition across scale (n = 12 EXACT, n = 16 & 20 UPPER_BOUND) and alphabet
arity (binary k = 2 vs ternary k = 3 with noisy_mod3) on PR #187 (404a74b81).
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


def build_binary_blended(n: int, p_blend: float, eps: float = 0.15, seed: int = 371) -> pyphi.Substrate:
    rng = np.random.default_rng(seed + n)
    factors, parents = [], []
    for i in range(n):
        par = sorted({(i - 1) % n, i, (i + 1) % n})
        p_mono = np.zeros((2, 2, 2), dtype=np.float64)
        p_xor = np.zeros((2, 2, 2), dtype=np.float64)
        ws = rng.uniform(0.8, 1.2, size=3)
        jit = rng.uniform(-0.015, 0.015, size=(2, 2, 2))
        for idx in np.ndindex((2, 2, 2)):
            logit = sum(w * (1.0 if b else -1.0) for w, b in zip(ws, idx))
            p_mono[idx] = 1.0 / (1.0 + np.exp(-logit))
            p_xor[idx] = float(np.clip(((1.0 - eps) if (sum(idx) % 2 == 1) else eps) + jit[idx], 0.05, 0.95))
        p_on = (1.0 - p_blend) * p_mono + p_blend * p_xor
        factors.append(np.stack([1.0 - p_on, p_on], axis=-1))
        parents.append(par)
    return pyphi.Substrate.from_factors(factors, parents)


def build_ternary_blended(n: int, p_blend: float, eps: float = 0.15, seed: int = 372) -> pyphi.Substrate:
    """Interpolate each ternary unit's conditional distribution between monotone
    ternary consensus (centered ordinal logit) and noisy modular sum
    (sum(parents) mod 3).
    """
    rng = np.random.default_rng(seed + n)
    factors, parents = [], []
    for i in range(n):
        par = sorted({(i - 1) % n, i, (i + 1) % n})
        table = np.zeros((3, 3, 3, 3), dtype=np.float64)
        ws = rng.uniform(0.8, 1.2, size=3)
        jit = rng.uniform(-0.01, 0.01, size=(3, 3, 3, 3))
        for idx in np.ndindex((3, 3, 3)):
            sig = sum(w * (s - 1.0) for w, s in zip(ws, idx))
            logits = np.array([-0.85 * sig, 0.15, 0.85 * sig + 0.05])
            ex = np.exp(logits - np.max(logits))
            p_mono = ex / ex.sum()
            target = sum(idx) % 3
            p_mod = np.full(3, eps / 2.0)
            p_mod[target] = 1.0 - eps
            p = (1.0 - p_blend) * p_mono + p_blend * p_mod + jit[idx]
            p = np.clip(p, 0.01, 0.98)
            table[idx] = p / p.sum()
        factors.append(table)
        parents.append(par)
    return pyphi.Substrate.from_factors(factors, parents, alphabet=[3] * n)


def eval_phi(sub: pyphi.Substrate, st: tuple[int, ...], mode: str) -> float:
    with pyphi.config.override(pyphi.iit4_2026, mip_search=mode):
        return float(pyphi.System(sub, st).sia().phi)


def main() -> None:
    t0 = time.perf_counter()

    # 1. Fine binary sweep across n = 12 (EXACT), 16, 20 (UPPER_BOUND)
    p_grid = [0.50, 0.55, 0.60, 0.65, 0.70, 0.75, 0.80, 0.90, 1.00]
    binary_rows = []
    for n, mode in [(12, "EXACT"), (16, "UPPER_BOUND"), (20, "UPPER_BOUND")]:
        rng = np.random.default_rng(37000 + n)
        rand_states = [tuple(int(x) for x in rng.integers(0, 2, size=n)) for _ in range(32)]
        d1_states = [tuple(0 if j == i else 1 for j in range(n)) for i in range(6)]
        d2_states = [tuple(0 if j in (i, (i + 3) % n) else 1 for j in range(n)) for i in range(6)]
        for p in p_grid:
            sub = build_binary_blended(n, p)
            d0 = eval_phi(sub, (1,) * n, mode)
            d1_pos = sum(eval_phi(sub, st, mode) > 0.0 for st in d1_states)
            d2_pos = sum(eval_phi(sub, st, mode) > 0.0 for st in d2_states)
            r_phis = [eval_phi(sub, st, mode) for st in rand_states]
            r_pos = sum(x > 0.0 for x in r_phis)
            row = {
                "n": n,
                "mode": mode,
                "p_blend": p,
                "d0_pos": d0 > 0.0,
                "d1_pos": d1_pos,
                "d2_pos": d2_pos,
                "rand32_pos": r_pos,
                "rand32_frac": round(r_pos / 32.0, 4),
                "rand32_mean_phi": float(np.mean(r_phis)),
            }
            binary_rows.append(row)
            print(f"bin n={n:2d} p={p:.2f} | d0={int(d0>0)} d1={d1_pos}/6 d2={d2_pos}/6 | rand32={r_pos:2d}/32 ({row['rand32_frac']:.2f}) mean={row['rand32_mean_phi']:.4e}", flush=True)

    # 2. Ternary k = 3 sweep at n = 12 (EXACT) and n = 14 (UPPER_BOUND)
    t_grid = [0.00, 0.25, 0.50, 0.65, 0.75, 0.90, 1.00]
    ternary_rows = []
    for n, mode in [(12, "EXACT"), (14, "UPPER_BOUND")]:
        rng = np.random.default_rng(37500 + n)
        rand_states = [tuple(int(x) for x in rng.integers(0, 3, size=n)) for _ in range(16)]
        d1_states = [tuple(0 if j == i else 2 for j in range(n)) for i in range(4)]
        for p in t_grid:
            sub = build_ternary_blended(n, p)
            d0 = eval_phi(sub, (2,) * n, mode)
            d1_pos = sum(eval_phi(sub, st, mode) > 0.0 for st in d1_states)
            r_phis = [eval_phi(sub, st, mode) for st in rand_states]
            r_pos = sum(x > 0.0 for x in r_phis)
            row = {
                "n": n,
                "mode": mode,
                "p_blend": p,
                "d0_pos": d0 > 0.0,
                "d0_phi": d0,
                "d1_pos": d1_pos,
                "rand16_pos": r_pos,
                "rand16_frac": round(r_pos / 16.0, 4),
                "rand16_mean_phi": float(np.mean(r_phis)),
            }
            ternary_rows.append(row)
            print(f"ter n={n:2d} p={p:.2f} | d0={int(d0>0)} ({d0:.4e}) d1={d1_pos}/4 | rand16={r_pos:2d}/16 ({row['rand16_frac']:.2f}) mean={row['rand16_mean_phi']:.4e}", flush=True)

    # Pinpoint critical p_c (first p where rand_frac > 0) for each size
    pc = {}
    for n in (12, 16, 20):
        hits = [r["p_blend"] for r in binary_rows if r["n"] == n and r["rand32_pos"] > 0]
        pc[f"binary_n{n}"] = hits[0] if hits else None
    for n in (12, 14):
        hits = [r["p_blend"] for r in ternary_rows if r["n"] == n and r["rand16_pos"] > 0]
        pc[f"ternary_n{n}"] = hits[0] if hits else None

    out = {
        "study": "pyphi2_phase_transition_universality_binary_ternary",
        "pyphi_version": pyphi.__version__,
        "critical_p_c": pc,
        "elapsed_s": round(time.perf_counter() - t0, 2),
        "binary_rows": binary_rows,
        "ternary_rows": ternary_rows,
    }
    p = Path(__file__).parent / "results" / "summary.json"
    p.parent.mkdir(exist_ok=True)
    p.write_text(json.dumps(out, indent=2) + "\n")
    print("CRITICAL p_c:", json.dumps(pc), "elapsed_s:", out["elapsed_s"])


if __name__ == "__main__":
    main()
