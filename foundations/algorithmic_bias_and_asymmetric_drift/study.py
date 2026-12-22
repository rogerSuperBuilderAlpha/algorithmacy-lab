"""Verify and summarize the Wave 101 algorithmic bias & asymmetric FP/FN drift study."""
from __future__ import annotations

import json
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
RESULTS = HERE / "results"


def load_artifact() -> dict:
    return json.loads((RESULTS / "summary.json").read_text(encoding="utf-8"))


def summarize() -> dict:
    d = load_artifact()
    by_a = {(r["gate"], r["bias"]): r for r in d["axis_a"]}
    and_b = [r for r in d["axis_b"] if r["gate"] == "AND"]
    xor_b = [r for r in d["axis_b"] if r["gate"] == "XOR"]
    return {
        "n_axis_a": len(d["axis_a"]),
        "n_axis_b": len(d["axis_b"]),
        "and_peak_phi_axis_a": max(r["E_pi_Phi"] for r in d["axis_a"] if r["gate"] == "AND"),
        "and_b0_phi": by_a[("AND", 0.0)]["E_pi_Phi"],
        "and_peak_tm_axis_b": max(r["mass_TRUE_MACRO"] for r in and_b),
        "xor_90pct_cells_axis_b": sum(1 for r in xor_b if r["mass_TRUE_MACRO"] > 0.90),
        "xor_b_neg040_tm": by_a[("XOR", -0.40)]["mass_TRUE_MACRO"],
        "xor_b_pos020_tm": by_a[("XOR", 0.20)]["mass_TRUE_MACRO"],
        "symmetry": d["symmetry_summary"],
    }


if __name__ == "__main__":
    print(json.dumps(summarize(), indent=2))
