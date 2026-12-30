#!/usr/bin/env python3
"""Subprocess worker for Round 44 Track 3 benchmark (measures exact wall_s & peak_rss_mb)."""
from __future__ import annotations

import json
import math
import os
import resource
import sys
import time

os.environ.setdefault("PYPHI_WELCOME_OFF", "1")
import numpy as np
import pyphi

pyphi.config.progress_bars = False


def make_dense_sbu(n: int, symmetric: bool, seed: int) -> np.ndarray:
    rng = np.random.default_rng(seed)
    sbu = np.empty((2,) * n + (n,), dtype=np.float64)
    if symmetric:
        # Circulant Ising ring
        for st in np.ndindex(*((2,) * n)):
            for i in range(n):
                h = (1.0 if st[(i - 1) % n] else -1.0) + (1.0 if st[i] else -1.0) + (1.0 if st[(i + 1) % n] else -1.0)
                sbu[st + (i,)] = 1.0 / (1.0 + math.exp(-0.9 * h))
    else:
        # Asymmetric random weights per unit on 3-neighbor ring
        ws = rng.uniform(0.4, 1.3, size=(n, 3))
        bias = rng.uniform(-0.3, 0.3, size=n)
        for st in np.ndindex(*((2,) * n)):
            for i in range(n):
                nb = (st[(i - 1) % n], st[i], st[(i + 1) % n])
                h = bias[i] + sum(w * (1.0 if b else -1.0) for w, b in zip(ws[i], nb))
                sbu[st + (i,)] = 1.0 / (1.0 + math.exp(-h))
    return sbu


def make_factored_ring(n: int, seed: int) -> pyphi.Substrate:
    rng = np.random.default_rng(seed)
    factors, parents = [], []
    for i in range(n):
        par = sorted({(i - 1) % n, i, (i + 1) % n})
        shape = (2, 2, 2)
        jit = rng.uniform(-0.005, 0.005, size=shape)
        p_on = np.empty(shape, dtype=np.float64)
        for idx in np.ndindex(*shape):
            p_on[idx] = float(np.clip((0.85 if sum(idx) % 2 == 1 else 0.15) + jit[idx], 0.05, 0.95))
        factors.append(np.stack([1.0 - p_on, p_on], axis=-1))
        parents.append(par)
    return pyphi.Substrate.from_factors(factors, parents)


def run_workload(name: str) -> dict:
    t0 = time.perf_counter()
    phi_val = None
    if name.startswith("mc_asym_n"):
        n = int(name.split("n")[-1])
        sub = pyphi.Substrate(make_dense_sbu(n, symmetric=False, seed=4400 + n))
        st = (1,) * n
        with pyphi.config.override(pyphi.iit4_2026):
            mc = sub.maximal_complex(st)
        phi_val = float(mc.phi) if mc is not None else 0.0
    elif name.startswith("mc_sym_n"):
        n = int(name.split("n")[-1])
        sub = pyphi.Substrate(make_dense_sbu(n, symmetric=True, seed=4450 + n))
        st = (1,) * n
        with pyphi.config.override(pyphi.iit4_2026):
            mc = sub.maximal_complex(st)
        phi_val = float(mc.phi) if mc is not None else 0.0
    elif name.startswith("analyze_n"):
        n = int(name.split("n")[-1])
        sub = pyphi.Substrate(make_dense_sbu(n, symmetric=False, seed=4480 + n))
        with pyphi.config.override(pyphi.iit4_2026):
            an = pyphi.analyze(sub, (1,) * n)
        phi_val = float(an.phi)
    elif name.startswith("ub_n"):
        n = int(name.split("n")[-1])
        if not hasattr(pyphi.Substrate, "from_factors"):
            return {"status": "unsupported", "reason": "no Substrate.from_factors"}
        sub = make_factored_ring(n, seed=4500 + n)
        with pyphi.config.override(pyphi.iit4_2026, mip_search="UPPER_BOUND"):
            sia = pyphi.System(sub, (1,) * n).sia()
        phi_val = float(sia.phi)
    elif name.startswith("macro_n"):
        n = int(name.split("n")[-1])
        from pyphi import macro
        sub = pyphi.Substrate(make_dense_sbu(n, symmetric=True, seed=4600 + n))
        bounds = macro.SearchBounds(max_micro_units=min(3, n), max_update_grain=1, max_depth=1)
        res = macro.complexes(sub, ((1,) * n,), bounds=bounds)
        phi_val = float(res.maximal_complex.phi) if res.maximal_complex is not None else 0.0
    elif name == "actual_n4":
        from pyphi import actual
        sub = pyphi.Substrate(make_dense_sbu(4, symmetric=False, seed=4700))
        tr = actual.Transition(sub, (1, 1, 1, 1), (1, 1, 1, 1), (0, 1, 2, 3), (0, 1, 2, 3))
        acc = actual.account(tr)
        phi_val = float(sum(l.alpha for l in acc.irreducible_causes) + sum(l.alpha for l in acc.irreducible_effects))
    else:
        raise ValueError(name)

    dt = time.perf_counter() - t0
    rss_mb = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1024.0
    return {
        "status": "ok",
        "pyphi_version": pyphi.__version__,
        "phi": round(phi_val, 8),
        "time_s": round(dt, 4),
        "peak_rss_mb": round(rss_mb, 1),
    }


if __name__ == "__main__":
    print(json.dumps(run_workload(sys.argv[1])))
