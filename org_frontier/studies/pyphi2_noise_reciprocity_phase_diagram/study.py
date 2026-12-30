#!/usr/bin/env python3
"""Parallel Wave 2A2 Study 1: 2D Noise-vs-Reciprocity Phase Diagram (n = 6).

Sweeps a 6 x 5 grid of:
  - channel noise eps in {0.01, 0.05, 0.10, 0.15, 0.25, 0.35}
  - reciprocity weight w in {0.0, 0.25, 0.50, 0.75, 1.0}
on a 6-unit Mobius platform (2 controllers, 2 intermediaries, 2 workers)
at d = 0 (unanimous) and d = 1 (single worker dissent) under both
IIT_4_0_2023 and IIT_4_0_2026.

Identifies:
  - Optimal noise eps*(w) under IIT_4_0_2026 vs IIT_4_0_2023
  - Exact reciprocity threshold w_c(eps) where phi_s > 0 turns on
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

EPS_GRID = [0.01, 0.05, 0.10, 0.15, 0.25, 0.35]
W_GRID = [0.0, 0.25, 0.50, 0.75, 1.0]


def build_mobius_blend(eps: float, w: float) -> pyphi.Substrate:
    """6-unit Mobius platform blending one-way coercion (w=0) and reciprocal XOR (w=1)."""
    factors: list[np.ndarray] = []
    parents: list[list[int]] = []

    for u in range(6):
        if u < 2:
            # Controllers [0, 1]
            pars = sorted({0, 1, u + 2, u + 4})
        elif u < 4:
            # Intermediaries [2, 3]
            pars = sorted({u, u - 2, u + 2})
        else:
            # Workers [4, 5]
            pars = sorted({u, u - 2, 9 - u})

        pos = {p: idx for idx, p in enumerate(pars)}
        shape = (2,) * len(pars)
        arr = np.empty(shape + (2,), dtype=np.float64)

        for tup in np.ndindex(shape):
            if u < 2:
                # Coercive: controller couples only to peer controller
                p_c = (1.0 - eps) if (tup[pos[0]] == 1 and tup[pos[1]] == 1) else eps
                # Reciprocal: parity of self + peer + intermediary + worker
                par = (tup[pos[0]] ^ tup[pos[1]] ^ tup[pos[u + 2]] ^ tup[pos[u + 4]])
                p_r = (1.0 - eps) if par == 1 else eps
            elif u < 4:
                p_c = (1.0 - eps) if tup[pos[u - 2]] == 1 else eps
                par = (tup[pos[u]] ^ tup[pos[u - 2]] ^ tup[pos[u + 2]])
                p_r = (1.0 - eps) if par == 1 else eps
            else:
                p_c = (1.0 - eps) if tup[pos[u - 2]] == 1 else eps
                par = (tup[pos[u]] ^ tup[pos[u - 2]] ^ tup[pos[9 - u]])
                p_r = (1.0 - eps) if par == 1 else eps

            p = (1.0 - w) * p_c + w * p_r
            arr[tup + (0,)] = 1.0 - p
            arr[tup + (1,)] = p

        factors.append(arr)
        parents.append(pars)

    return pyphi.Substrate(pyphi.FactoredTPM.from_factors(factors, parents))


def run() -> dict[str, Any]:
    t0 = time.perf_counter()
    st_d0 = (1, 1, 1, 1, 1, 1)
    st_d1 = (1, 1, 1, 1, 1, 0)

    grid_rows: list[dict[str, Any]] = []
    for w in W_GRID:
        for eps in EPS_GRID:
            sub = build_mobius_blend(eps, w)
            row: dict[str, Any] = {"w": w, "eps": eps}
            for vname, preset in [("IIT_4_0_2023", pyphi.iit4_2023), ("IIT_4_0_2026", pyphi.iit4_2026)]:
                with pyphi.config.override(preset, mip_search="EXACT"):
                    row[f"{vname}_d0"] = round(float(sub.sia(st_d0).phi), 6)
                    row[f"{vname}_d1"] = round(float(sub.sia(st_d1).phi), 6)
            grid_rows.append(row)

    # Extract optimal noise eps*(w) for each w > 0 under 2023 vs 2026 (d=0 and d=1)
    opt_noise: dict[str, dict[str, Any]] = {}
    for w in W_GRID:
        if w == 0.0:
            continue
        sub_rows = [r for r in grid_rows if r["w"] == w]
        entry: dict[str, Any] = {}
        for key in ("IIT_4_0_2023_d0", "IIT_4_0_2026_d0", "IIT_4_0_2023_d1", "IIT_4_0_2026_d1"):
            best = max(sub_rows, key=lambda r: r[key])
            entry[key] = {"eps_star": best["eps"], "max_phi_s": best[key]}
        opt_noise[f"w={w:.2f}"] = entry

    # Extract reciprocity turn-on threshold w_c(eps)
    w_threshold: dict[str, dict[str, Any]] = {}
    for eps in EPS_GRID:
        sub_rows = sorted([r for r in grid_rows if r["eps"] == eps], key=lambda r: r["w"])
        entry = {}
        for key in ("IIT_4_0_2023_d0", "IIT_4_0_2026_d0", "IIT_4_0_2023_d1", "IIT_4_0_2026_d1"):
            pos = [r["w"] for r in sub_rows if r[key] > 0.0]
            entry[key] = pos[0] if pos else None
        w_threshold[f"eps={eps:.2f}"] = entry

    headlines = {
        "w0_all_zero": all(
            r["IIT_4_0_2026_d0"] == 0.0 and r["IIT_4_0_2026_d1"] == 0.0
            for r in grid_rows if r["w"] == 0.0
        ),
        "opt_noise_w1_00": opt_noise["w=1.00"],
        "opt_noise_w0_50": opt_noise["w=0.50"],
        "w_c_by_eps_2026_d0": {k: v["IIT_4_0_2026_d0"] for k, v in w_threshold.items()},
        "w_c_by_eps_2026_d1": {k: v["IIT_4_0_2026_d1"] for k, v in w_threshold.items()},
        "any_interior_resonance_2026": any(
            opt_noise[wk][k]["eps_star"] > 0.01
            for wk in opt_noise for k in ("IIT_4_0_2026_d0", "IIT_4_0_2026_d1")
        ),
        "any_interior_resonance_2023": any(
            opt_noise[wk][k]["eps_star"] > 0.01
            for wk in opt_noise for k in ("IIT_4_0_2023_d0", "IIT_4_0_2023_d1")
        ),
    }

    return {
        "study": "pyphi2_noise_reciprocity_phase_diagram",
        "pyphi_version": pyphi.__version__,
        "eps_grid": EPS_GRID,
        "w_grid": W_GRID,
        "headlines": headlines,
        "opt_noise_by_w": opt_noise,
        "w_threshold_by_eps": w_threshold,
        "grid_rows": grid_rows,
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
