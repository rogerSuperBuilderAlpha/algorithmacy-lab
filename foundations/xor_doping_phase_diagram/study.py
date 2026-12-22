"""Verify and summarize the Wave 89 XOR doping phase diagram and defect geometry study."""
from __future__ import annotations

import json
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
RESULTS = HERE / "results"


def load_artifact() -> dict:
    return json.loads((RESULTS / "summary.json").read_text(encoding="utf-8"))


def summarize() -> dict:
    rows = load_artifact()["rows"]
    by_k = {(r["label"], r["eps"]): r for r in rows}
    return {
        "n_cells": len(rows),
        "peak_mass_cell": max(rows, key=lambda r: r["mass_TRUE_MACRO"])["label"],
        "peak_mass": max(r["mass_TRUE_MACRO"] for r in rows),
        "xor_d5_all_zero_macro": all(by_k[("XOR_d5", e)]["n_TRUE_MACRO"] == 0 for e in (0.05, 0.10, 0.15)),
        "xor_d2_sep_beats_adj_all_eps": all(by_k[("XOR_d2_sep", e)]["mass_TRUE_MACRO"] > by_k[("XOR_d2_adj", e)]["mass_TRUE_MACRO"] for e in (0.05, 0.10, 0.15)),
        "and_d2_adj_beats_sep_all_eps": all(by_k[("AND_d2_adj", e)]["mass_TRUE_MACRO"] > by_k[("AND_d2_sep", e)]["mass_TRUE_MACRO"] for e in (0.05, 0.10, 0.15)),
        "and_d2_adj_over_sep_010": round(by_k[("AND_d2_adj", 0.10)]["mass_TRUE_MACRO"] / by_k[("AND_d2_sep", 0.10)]["mass_TRUE_MACRO"], 4),
    }


if __name__ == "__main__":
    print(json.dumps(summarize(), indent=2))
