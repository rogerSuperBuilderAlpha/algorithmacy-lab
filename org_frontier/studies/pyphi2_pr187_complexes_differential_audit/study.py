#!/usr/bin/env python3
"""Round 41 Track 2: PR #187 deep differential audit of Substrate.maximal_complex()
and Substrate.complexes() vs independent exhaustive per-subset System.sia() sweeps
across 54 substrates (random asymmetric, symmetric, mixed-arity (3,2,2,2)) under
both IIT_4_0_2023 and IIT_4_0_2026 (108 full differential checks).
"""

from __future__ import annotations

import itertools
import json
import os
import sys
import time
from pathlib import Path
from typing import Any

os.environ.setdefault("PYPHI_WELCOME_OFF", "1")
import numpy as np
import pyphi
from pyphi import validate

pyphi.config.progress_bars = False


def make_random_binary_sub(n: int, rng: np.random.Generator, symmetric: bool = False) -> pyphi.Substrate:
    factors, parents = [], []
    if symmetric:
        # Circulant symmetric ring with identical factor across all units
        base_p = rng.uniform(0.1, 0.9, size=(2, 2, 2))
        for i in range(n):
            par = sorted({(i - 1) % n, i, (i + 1) % n})
            factors.append(np.stack([1.0 - base_p, base_p], axis=-1))
            parents.append(par)
    else:
        for i in range(n):
            k = int(rng.integers(2, min(4, n) + 1))
            par = sorted(int(x) for x in rng.choice(n, size=k, replace=False))
            p_on = rng.uniform(0.05, 0.95, size=(2,) * k)
            factors.append(np.stack([1.0 - p_on, p_on], axis=-1))
            parents.append(par)
    return pyphi.Substrate.from_factors(factors, parents)


def make_mixed_arity_sub(rng: np.random.Generator) -> pyphi.Substrate:
    # Mixed arity (3, 2, 2, 2) at n = 4
    arities = (3, 2, 2, 2)
    factors, parents = [], []
    for i in range(4):
        par = sorted(int(x) for x in rng.choice(4, size=3, replace=False))
        shape = tuple(arities[j] for j in par) + (arities[i],)
        raw = rng.uniform(0.05, 1.0, size=shape)
        raw /= raw.sum(axis=-1, keepdims=True)
        factors.append(raw)
        parents.append(par)
    return pyphi.Substrate.from_factors(factors, parents)


def check_substrate(sub: pyphi.Substrate, state: tuple[int, ...], fm: Any) -> dict[str, Any]:
    n = len(state)
    with pyphi.config.override(fm, mip_search="EXACT"):
        mc = sub.maximal_complex(state)
        cxs = list(sub.complexes(state))
        # Independent exhaustive per-subset SIA sweep
        subset_phis: dict[tuple[int, ...], float] = {}
        for r in range(1, n + 1):
            for subset in itertools.combinations(range(n), r):
                sia = pyphi.System(sub, state, subset=subset).sia()
                subset_phis[subset] = float(sia.phi)

    best_phi = max(subset_phis.values()) if subset_phis else 0.0
    mc_phi = float(mc.phi) if mc is not None else 0.0
    mc_units = tuple(mc.unit_indices) if mc is not None else ()
    mc_phi_diff = abs(mc_phi - best_phi)

    # Check mc is in argmax (within 1e-9 tie tol)
    if best_phi <= 1e-12:
        mc_in_argmax = (mc is None) or (mc_phi <= 1e-12)
    else:
        mc_in_argmax = (mc_units in subset_phis) and (abs(subset_phis[mc_units] - best_phi) <= 1e-9)

    # Check complexes() non-overlapping and each matches independent SIA
    cx_max_diff = 0.0
    cx_non_overlap = True
    try:
        validate.non_overlapping(cxs)
    except Exception:
        cx_non_overlap = False
    for c in cxs:
        u = tuple(c.unit_indices)
        cx_max_diff = max(cx_max_diff, abs(float(c.phi) - subset_phis[u]))

    # Note: maximal_complex should equal the highest-phi complex in complexes() when non-empty
    cxs_best = max((float(c.phi) for c in cxs), default=0.0)
    mc_vs_cxs_diff = abs(mc_phi - cxs_best)

    ok = (
        mc_phi_diff <= 1e-10
        and mc_in_argmax
        and cx_non_overlap
        and cx_max_diff <= 1e-10
        and mc_vs_cxs_diff <= 1e-10
    )
    return {
        "ok": ok,
        "best_phi": round(best_phi, 8),
        "mc_phi": round(mc_phi, 8),
        "mc_units": list(mc_units),
        "n_complexes": len(cxs),
        "mc_phi_diff": mc_phi_diff,
        "cx_max_diff": cx_max_diff,
        "mc_vs_cxs_diff": mc_vs_cxs_diff,
        "cx_non_overlap": cx_non_overlap,
        "mc_in_argmax": mc_in_argmax,
    }


def main() -> None:
    t0 = time.perf_counter()
    rng = np.random.default_rng(4141)
    suite: list[tuple[str, pyphi.Substrate, tuple[int, ...]]] = []

    # 20 asymmetric binary (12 at n=4, 6 at n=5, 2 at n=6)
    for n, cnt in ((4, 12), (5, 6), (6, 2)):
        for k in range(cnt):
            sub = make_random_binary_sub(n, rng, symmetric=False)
            st = tuple(int(x) for x in rng.integers(0, 2, size=n))
            suite.append((f"asym_n{n}_{k}", sub, st))

    # 16 symmetric binary (10 at n=4, 6 at n=5)
    for n, cnt in ((4, 10), (5, 6)):
        for k in range(cnt):
            sub = make_random_binary_sub(n, rng, symmetric=True)
            st = tuple(int(x) for x in rng.integers(0, 2, size=n))
            suite.append((f"sym_n{n}_{k}", sub, st))

    # 18 mixed-arity (3,2,2,2) at n=4
    for k in range(18):
        sub = make_mixed_arity_sub(rng)
        st = (int(rng.integers(0, 3)), int(rng.integers(0, 2)), int(rng.integers(0, 2)), int(rng.integers(0, 2)))
        suite.append((f"mixed3222_{k}", sub, st))

    failures = []
    max_mc_diff = 0.0
    max_cx_diff = 0.0
    total_checks = 0
    by_family: dict[str, dict[str, int]] = {}

    for fm_name, fm in (("IIT_4_0_2023", pyphi.iit4_2023), ("IIT_4_0_2026", pyphi.iit4_2026)):
        for label, sub, st in suite:
            res = check_substrate(sub, st, fm)
            total_checks += 1
            fam = label.split("_")[0] + "_" + fm_name
            by_family.setdefault(fam, {"pass": 0, "fail": 0})
            max_mc_diff = max(max_mc_diff, res["mc_phi_diff"])
            max_cx_diff = max(max_cx_diff, res["cx_max_diff"])
            if res["ok"]:
                by_family[fam]["pass"] += 1
            else:
                by_family[fam]["fail"] += 1
                failures.append({"label": label, "formalism": fm_name, **res})

    out = {
        "pyphi_version": pyphi.__version__,
        "elapsed_s": round(time.perf_counter() - t0, 3),
        "n_substrates": len(suite),
        "total_checks": total_checks,
        "passed": total_checks - len(failures),
        "failed": len(failures),
        "max_mc_phi_diff": max_mc_diff,
        "max_cx_phi_diff": max_cx_diff,
        "by_family": by_family,
        "failures": failures[:10],
    }
    out_path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).parent / "results" / "summary.json"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(out, indent=2) + "\n", encoding="utf-8")
    print(f"COMPLEXES AUDIT: {out['passed']}/{out['total_checks']} PASS | failed={out['failed']} | max_mc_diff={max_mc_diff:.2e} | max_cx_diff={max_cx_diff:.2e} | elapsed_s={out['elapsed_s']}")
    if failures:
        print("FAILURES:", json.dumps(failures[:5], indent=2))


if __name__ == "__main__":
    main()
