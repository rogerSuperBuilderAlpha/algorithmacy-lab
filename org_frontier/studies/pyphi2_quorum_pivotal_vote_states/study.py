#!/usr/bin/env python3
"""Parallel Stream A3 Study 1: Pivotal-Vote Boundary Study (n = 4, 5, 6 exact; n = 14, 18 UPPER_BOUND).

Evaluates exact phi_s, maximal_complex(), and (at n=4 full big_phi; at n=5 CES distinctions)
across EVERY Hamming weight w = 0, 1, ..., n for EVERY threshold q = 1, 2, ..., n on
all-to-all q-of-n voting councils (eps = 0.08) under both IIT_4_0_2023 and IIT_4_0_2026.

Also evaluates local k = 4 councils at n = 14, 18 under PR #187 UPPER_BOUND across
local Hamming densities w in {0, n//4, n//2, 3*n//4, n} and q in {1, 2, 3, 4},
recording specified_state_certified on every run.
"""

from __future__ import annotations

import json
import os
import sys
import time
from pathlib import Path
from typing import Any

os.environ.setdefault("PYPHI_WELCOME_OFF", "1")
import numpy as np
import pyphi

pyphi.config.progress_bars = False


def build_quorum_all_to_all(n: int, q: int, eps: float = 0.08) -> pyphi.Substrate:
    all_units = list(range(n))
    shape = (2,) * n
    arr = np.empty(shape + (2,), dtype=np.float64)
    for tup in np.ndindex(shape):
        p = (1.0 - eps) if sum(tup) >= q else eps
        arr[tup + (0,)] = 1.0 - p
        arr[tup + (1,)] = p
    factors = [arr.copy() for _ in range(n)]
    parents = [all_units for _ in range(n)]
    return pyphi.Substrate(pyphi.FactoredTPM.from_factors(factors, parents))


def build_quorum_local_k4(n: int, q: int, eps: float = 0.08) -> pyphi.Substrate:
    factors, parents = [], []
    for u in range(n):
        rng_u = np.random.default_rng(45300 + 100 * n + 10 * q + u)
        pars = sorted({u, (u - 1) % n, (u + 1) % n, (u + 2) % n})
        shape = (2,) * len(pars)
        jit = rng_u.uniform(-0.004, 0.004, size=shape)
        arr = np.empty(shape + (2,), dtype=np.float64)
        for tup in np.ndindex(shape):
            p = float(np.clip(((1.0 - eps) if sum(tup) >= q else eps) + jit[tup], 0.02, 0.98))
            arr[tup + (0,)] = 1.0 - p
            arr[tup + (1,)] = p
        factors.append(arr)
        parents.append(pars)
    return pyphi.Substrate(pyphi.FactoredTPM.from_factors(factors, parents))


def run() -> dict[str, Any]:
    t0 = time.perf_counter()

    small_records: list[dict[str, Any]] = []
    for n in (4, 5, 6):
        for q in range(1, n + 1):
            sub = build_quorum_all_to_all(n, q)
            for w in range(0, n + 1):
                st = (1,) * w + (0,) * (n - w)
                for vname, preset in [("IIT_4_0_2023", pyphi.iit4_2023), ("IIT_4_0_2026", pyphi.iit4_2026)]:
                    with pyphi.config.override(preset, mip_search="EXACT"):
                        sia = sub.sia(st)
                        mc = sub.maximal_complex(st)
                        rec: dict[str, Any] = {
                            "n": n,
                            "q": q,
                            "w": w,
                            "formalism": vname,
                            "phi_s": round(float(sia.phi), 6),
                            "mc_size": len(mc.unit_indices) if mc is not None else 0,
                            "mc_units": list(mc.unit_indices) if mc is not None else [],
                            "mc_phi_s": round(float(mc.phi), 6) if mc is not None else 0.0,
                        }
                        if n == 4 and vname == "IIT_4_0_2026" and sia.phi > 0.0:
                            an = pyphi.analyze(sub, st)
                            rec["big_phi"] = round(float(an.big_phi), 6)
                            rec["n_distinctions"] = len(an.distinctions)
                        elif n == 5 and vname == "IIT_4_0_2026" and sia.phi > 0.0:
                            an = pyphi.analyze(sub, st, compute="ces")
                            rec["n_distinctions"] = len(an.distinctions)
                            rec["ces_phi_sum"] = round(float(sum(d.phi for d in an.distinctions)), 6)
                        small_records.append(rec)

    large_records: list[dict[str, Any]] = []
    with pyphi.config.override(pyphi.iit4_2026, mip_search="UPPER_BOUND"):
        for n in (14, 18):
            # Evaluate all-0 (w=0), periodic pivotal patterns, and all-1 (w=n)
            states = [
                ("w0_all_zero", (0,) * n),
                ("w_quarter", tuple(1 if i % 4 == 0 else 0 for i in range(n))),
                ("w_half", tuple(1 if i % 2 == 0 else 0 for i in range(n))),
                ("w_three_quarter", tuple(0 if i % 4 == 0 else 1 for i in range(n))),
                ("wn_all_one", (1,) * n),
            ]
            for q in (1, 2, 3, 4):
                sub = build_quorum_local_k4(n, q)
                for sname, st in states:
                    ts = time.perf_counter()
                    sia = sub.sia(st)
                    dt = round(time.perf_counter() - ts, 4)
                    large_records.append({
                        "n": n,
                        "q": q,
                        "state_name": sname,
                        "w": sum(st),
                        "phi_s": round(float(sia.phi), 6),
                        "specified_state_certified": sia.specified_state_certified,
                        "runtime_s": dt,
                    })

    # Extract exact positive-(q, w) pairs for whole-system phi_s and pivotal mc_size
    pos_2026 = [
        {"n": r["n"], "q": r["q"], "w": r["w"], "phi_s": r["phi_s"], "mc_size": r["mc_size"]}
        for r in small_records
        if r["formalism"] == "IIT_4_0_2026" and r["phi_s"] > 0.0
    ]
    pos_2023 = [
        {"n": r["n"], "q": r["q"], "w": r["w"], "phi_s": r["phi_s"], "mc_size": r["mc_size"]}
        for r in small_records
        if r["formalism"] == "IIT_4_0_2023" and r["phi_s"] > 0.0
    ]
    large_pos = [
        {"n": r["n"], "q": r["q"], "state_name": r["state_name"], "w": r["w"], "phi_s": r["phi_s"], "cert": r["specified_state_certified"]}
        for r in large_records
        if r["phi_s"] > 0.0
    ]

    # Check exact duality law: whole-system phi_s > 0 iff (q == 1 and w == 0) OR (q == n and w == n)
    exact_duality_2026 = all(
        (r["phi_s"] > 0.0) == ((r["q"] == 1 and r["w"] == 0) or (r["q"] == r["n"] and r["w"] == r["n"]))
        for r in small_records
        if r["formalism"] == "IIT_4_0_2026"
    )
    exact_duality_2023 = all(
        (r["phi_s"] > 0.0) == ((r["q"] == 1 and r["w"] == 0) or (r["q"] == r["n"] and r["w"] == r["n"]))
        for r in small_records
        if r["formalism"] == "IIT_4_0_2023"
    )

    headlines = {
        "exact_extremal_pivotal_duality_2026": exact_duality_2026,
        "exact_extremal_pivotal_duality_2023": exact_duality_2023,
        "n_positive_small_2026": len(pos_2026),
        "n_positive_small_2023": len(pos_2023),
        "positive_small_2026": pos_2026,
        "positive_large_2026": large_pos,
        "n_small_evals": len(small_records),
        "n_large_evals": len(large_records),
    }

    return {
        "study": "pyphi2_quorum_pivotal_vote_states",
        "pyphi_version": pyphi.__version__,
        "headlines": headlines,
        "small_records": small_records,
        "large_records": large_records,
        "elapsed_s": round(time.perf_counter() - t0, 3),
    }


def main() -> int:
    out_dir = Path(__file__).resolve().parent / "results"
    out_dir.mkdir(parents=True, exist_ok=True)
    res = run()
    out_path = out_dir / "summary.json"
    out_path.write_text(json.dumps(res, indent=2) + "\n")
    print(json.dumps(res["headlines"], indent=2))
    print(f"Wrote {out_path} in {res['elapsed_s']}s")
    return 0


if __name__ == "__main__":
    sys.exit(main())
