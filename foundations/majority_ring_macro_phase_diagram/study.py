"""Verify and summarize the 2D (d=0..5, eps) majority-ring macro phase diagram."""
from __future__ import annotations

import json
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
RESULTS = HERE / "results"


def load_artifact() -> dict:
    return json.loads((RESULTS / "majority_ring_2d_doping_noise_macro_phase_diagram.json").read_text(encoding="utf-8"))


def summarize() -> dict:
    d = load_artifact()
    rows = d["grid_rows"]
    peak_d_by_eps = {}
    for e in (0.05, 0.10, 0.15):
        sub = [r for r in rows if r["eps"] == e]
        best = max(sub, key=lambda r: r["E_pi_macro"])
        peak_d_by_eps[str(e)] = best["d"]
    max_mass_row = max(rows, key=lambda r: r["mass_TRUE_MACRO"])
    return {
        "n_grid_cells": len(rows),
        "d0_lower_bracket": d["d0_lower_bracket"],
        "d0_upper_bracket": d["d0_upper_bracket"],
        "peak_d_by_eps": peak_d_by_eps,
        "record_mass_cell": {"d": max_mass_row["d"], "eps": max_mass_row["eps"], "mass_TRUE_MACRO": max_mass_row["mass_TRUE_MACRO"]},
    }


if __name__ == "__main__":
    print(json.dumps(summarize(), indent=2))
