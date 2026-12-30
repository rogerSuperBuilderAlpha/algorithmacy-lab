"""PR #187 (404a74b81) Round 27 audit:
1. Other exact_phi / Fraction paths (mechanism CES, 0.3-rounding analyze, deterministic n=5 maximal_complex, exact-MIP n=6 SIA)
2. Memory profiling (peak tracemalloc MB and OS peak RSS MB) at n=8..10 on symmetric rings and asymmetric Ising networks
"""
from __future__ import annotations

import json
import math
import resource
import time
import tracemalloc
from pathlib import Path

import numpy as np
import pyphi


def make_ising_ring(n: int, beta: float, h: float, w_self: float, w_nn: float) -> np.ndarray:
    N = 1 << n
    sbn = np.zeros((N, n), dtype=float)
    for s in range(N):
        spins = [1.0 if ((s >> i) & 1) else -1.0 for i in range(n)]
        for i in range(n):
            field = h + w_self * spins[i] + w_nn * (spins[(i - 1) % n] + spins[(i + 1) % n])
            sbn[s, i] = 1.0 / (1.0 + math.exp(-2.0 * beta * field))
    return sbn


def make_asym_ising(n: int, seed: int) -> np.ndarray:
    rng = np.random.default_rng(seed)
    W = rng.uniform(-0.6, 0.8, size=(n, n))
    h = rng.uniform(-0.3, 0.3, size=n)
    sbn = np.zeros((1 << n, n), dtype=float)
    for s in range(1 << n):
        sp = np.array([1.0 if ((s >> i) & 1) else -1.0 for i in range(n)])
        sbn[s] = 1.0 / (1.0 + np.exp(-2.0 * (h + W @ sp)))
    return sbn


def run() -> dict:
    t0 = time.time()
    rng = np.random.default_rng(202612297)

    # 1. Exact-path timing smoke checks
    exact_paths = {}
    with pyphi.config.override(pyphi.iit4_2026, progress_bars=False):
        t1 = time.perf_counter()
        ces_sum = sum(
            float(d.phi)
            for k in range(3)
            for d in pyphi.System(pyphi.Substrate(make_asym_ising(5, 700 + k)), (1, 0, 1, 0, 1)).ces()
        )
        exact_paths["asym_n5_ces_x3"] = {"s": round(time.perf_counter() - t1, 4), "checksum": round(ces_sum, 8)}

        t1 = time.perf_counter()
        r03_sum = 0.0
        for _ in range(8):
            p = rng.choice([0.1, 0.2, 0.3, 0.7, 0.8, 0.9], size=4)
            sbn = np.tile(p, (16, 1))
            sbn[:, 0] = np.where((np.arange(16) & 2) > 0, 0.7, 0.3)
            sbn[:, 1] = np.where((np.arange(16) & 1) > 0, 0.8, 0.2)
            an = pyphi.analyze(pyphi.Substrate(sbn), (1, 0, 1, 0))
            r03_sum += float(an.sia.phi) + float(an.big_phi)
        exact_paths["round03_n4_analyze_x8"] = {"s": round(time.perf_counter() - t1, 4), "checksum": round(r03_sum, 8)}

        t1 = time.perf_counter()
        det_sum = 0.0
        for _ in range(5):
            sbn = rng.integers(0, 2, size=(32, 5)).astype(float)
            st = tuple(int(x) for x in sbn[int(rng.integers(0, 32))])
            det_sum += float(pyphi.Substrate(sbn).maximal_complex(st).phi)
        exact_paths["det_n5_mc_x5"] = {"s": round(time.perf_counter() - t1, 4), "checksum": round(det_sum, 8)}

    # 2. Memory profiling at n=8..10
    mem_rows = {}
    with pyphi.config.override(pyphi.iit4_2026, progress_bars=False):
        for name, fn in [
            ("sym_n8_mc", lambda: float(pyphi.Substrate(make_ising_ring(8, 0.9, 0.0, 0.3, 0.7)).maximal_complex((1, 0, 1, 0, 1, 0, 1, 0)).phi)),
            ("sym_n10_mc", lambda: float(pyphi.Substrate(make_ising_ring(10, 0.9, 0.0, 0.3, 0.7)).maximal_complex((1, 0, 1, 0, 1, 0, 1, 0, 1, 0)).phi)),
            ("asym_n8_sia", lambda: float(pyphi.System(pyphi.Substrate(make_asym_ising(8, 602)), (1, 0, 1, 1, 0, 1, 0, 1)).sia().phi)),
            ("asym_n10_sia", lambda: float(pyphi.System(pyphi.Substrate(make_asym_ising(10, 604)), (1, 0, 1, 1, 0, 1, 0, 1, 0, 1)).sia().phi)),
        ]:
            tracemalloc.start()
            t1 = time.perf_counter()
            val = fn()
            dt = time.perf_counter() - t1
            _, peak_tm = tracemalloc.get_traced_memory()
            tracemalloc.stop()
            mem_rows[name] = {
                "dt_s": round(dt, 4),
                "peak_tm_mb": round(peak_tm / (1024 * 1024), 3),
                "peak_rss_mb": round(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1024.0, 2),
                "phi": round(val, 8),
            }

    summary = {
        "study": "pyphi2_pr187_exact_paths_and_memory_n8_n10",
        "pyphi_version": pyphi.__version__,
        "exact_paths": exact_paths,
        "memory_n8_n10": mem_rows,
        "elapsed_s": round(time.time() - t0, 2),
    }
    res_dir = Path(__file__).resolve().parent / "results"
    res_dir.mkdir(parents=True, exist_ok=True)
    (res_dir / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")
    print(json.dumps(summary, indent=2))
    return summary


if __name__ == "__main__":
    run()
