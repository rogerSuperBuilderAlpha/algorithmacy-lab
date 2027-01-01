#!/usr/bin/env python3
"""Parallel Wave 2A3 Study 2: Epistemic Diversity vs Cognitive Homogeneity (n = 4, 5, 6).

Compares 4 epistemic rule compositions on a fully connected decision committee (eps = 0.10):
  1. homogeneous_majority: all n units compute strict majority (groupthink)
  2. majority_plus_1_redteam: n-1 majority units + 1 contrarian/red-team unit
  3. majority_plus_parity_mix: floor(n/2) majority units + ceil(n/2) parity/XOR units
  4. full_epistemic_diversity: balanced mix of majority, parity, and contrarian units

Evaluates exact phi_s across all Hamming weights w = 0..n (n = 4, 5) and d = 0, 1, 2 (n = 6)
under both IIT_4_0_2023 and IIT_4_0_2026, plus full analyze() (big_phi, distinctions, relations)
at n = 4.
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


def _unit_rules(n: int, comp: str) -> list[str]:
    if comp == "homogeneous_majority":
        return ["maj"] * n
    if comp == "majority_plus_1_redteam":
        return ["maj"] * (n - 1) + ["anti"]
    if comp == "majority_plus_parity_mix":
        k_maj = n // 2
        return ["maj"] * k_maj + ["xor"] * (n - k_maj)
    if comp == "full_epistemic_diversity":
        if n == 4:
            return ["maj", "xor", "xor", "anti"]
        if n == 5:
            return ["maj", "maj", "xor", "xor", "anti"]
        if n == 6:
            return ["maj", "maj", "xor", "xor", "anti", "anti"]
    raise ValueError((n, comp))


def build_committee(n: int, comp: str, eps: float = 0.10) -> pyphi.Substrate:
    rules = _unit_rules(n, comp)
    q = math.ceil(n / 2)
    pars = list(range(n))
    shape = (2,) * n
    factors, parents = [], []

    for u in range(n):
        rule = rules[u]
        arr = np.empty(shape + (2,), dtype=np.float64)
        for tup in np.ndindex(shape):
            w = sum(tup)
            if rule == "maj":
                fire = (w >= q)
            elif rule == "anti":
                fire = (w < q)
            elif rule == "xor":
                fire = (w % 2 == 1)
            else:
                raise ValueError(rule)
            p = (1.0 - eps) if fire else eps
            arr[tup + (0,)] = 1.0 - p
            arr[tup + (1,)] = p
        factors.append(arr)
        parents.append(pars)

    return pyphi.Substrate(pyphi.FactoredTPM.from_factors(factors, parents))


def run() -> dict[str, Any]:
    t0 = time.perf_counter()
    comps = [
        "homogeneous_majority",
        "majority_plus_1_redteam",
        "majority_plus_parity_mix",
        "full_epistemic_diversity",
    ]
    rows: list[dict[str, Any]] = []

    for n in (4, 5, 6):
        weights = list(range(n + 1)) if n <= 5 else [n, n - 1, n - 2]
        for comp in comps:
            sub = build_committee(n, comp)
            for w in weights:
                st = (1,) * w + (0,) * (n - w)
                row: dict[str, Any] = {
                    "n": n,
                    "comp": comp,
                    "rules": _unit_rules(n, comp),
                    "weight": w,
                    "disagreement": bool(1 <= w <= n - 1),
                }
                for vname, preset in [("IIT_4_0_2023", pyphi.iit4_2023), ("IIT_4_0_2026", pyphi.iit4_2026)]:
                    with pyphi.config.override(preset, mip_search="EXACT"):
                        sia = sub.sia(st)
                        entry: dict[str, Any] = {"phi_s": round(float(sia.phi), 6)}
                        if n == 4:
                            an = pyphi.analyze(sub, st)
                            entry["big_phi"] = round(float(an.big_phi), 6)
                            entry["n_distinctions"] = len(an.distinctions)
                            entry["sum_relation_phi"] = round(float(an.relations.sum_phi()), 6)
                        row[vname] = entry
                rows.append(row)

    # Aggregate headlines across disagreement states (1 <= w <= n - 1) and all tested states
    summary_by_comp: dict[str, dict[str, Any]] = {}
    for comp in comps:
        c_rows = [r for r in rows if r["comp"] == comp]
        dis_rows = [r for r in c_rows if r["disagreement"]]
        n4_rows = [r for r in c_rows if r["n"] == 4]
        n4_dis = [r for r in n4_rows if r["disagreement"]]
        summary_by_comp[comp] = {
            "mean_phi_s_2026_all": round(float(np.mean([r["IIT_4_0_2026"]["phi_s"] for r in c_rows])), 6),
            "mean_phi_s_2026_disagreement": round(float(np.mean([r["IIT_4_0_2026"]["phi_s"] for r in dis_rows])), 6),
            "frac_pos_2026_disagreement": round(
                float(np.mean([1.0 if r["IIT_4_0_2026"]["phi_s"] > 0.0 else 0.0 for r in dis_rows])), 4
            ),
            "n4_mean_big_phi_2026_all": round(float(np.mean([r["IIT_4_0_2026"]["big_phi"] for r in n4_rows])), 6),
            "n4_mean_big_phi_2026_disagreement": round(float(np.mean([r["IIT_4_0_2026"]["big_phi"] for r in n4_dis])), 6),
        }

    headlines = {
        "homogeneous_disagreement_all_zero": (
            summary_by_comp["homogeneous_majority"]["frac_pos_2026_disagreement"] == 0.0
        ),
        "summary_by_comp": summary_by_comp,
    }

    return {
        "study": "pyphi2_epistemic_diversity_vs_homogeneity",
        "pyphi_version": pyphi.__version__,
        "headlines": headlines,
        "rows": rows,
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
