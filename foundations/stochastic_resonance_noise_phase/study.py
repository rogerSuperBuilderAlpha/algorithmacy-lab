"""Summarize the Wave 110 stochastic resonance noise phase study."""
from __future__ import annotations

import json
import pathlib

RESULTS = pathlib.Path(__file__).resolve().parent / "results"


def load_artifact() -> dict:
    return json.loads((RESULTS / "summary.json").read_text(encoding="utf-8"))


def summarize() -> dict:
    d = load_artifact()
    res = d["resonance"]
    sym = d["and_or_symmetry"]
    rows = {(r["triad"], r["eps"]): r for r in d["rows"]}
    return {
        "n_cells": d["audit"]["n_cells"],
        "n_errors": d["audit"]["n_errors"],
        "strict_equals_ties": all(r["mass_TRUE_MACRO"] == r["mass_TRUE_MACRO_incl_ties"] for r in d["rows"]),
        "and_or_micro_macro_tm_identical": sym["max_abs_micro_diff"] == 0 and sym["max_abs_macro_diff"] == 0 and sym["max_abs_TM_diff"] == 0,
        "and_Phi_exceeds_or_everywhere": all(c["Phi_diff_OR_minus_AND"] < 0 for c in sym["rows"]),
        "and_or_Phi_max_gap": sym["max_abs_Phi_diff"],
        "and_macro_peak_eps": res["AND"]["macro"]["eps_star"],
        "oracy_macro_peak_eps": res["oracy_ring"]["macro"]["eps_star"],
        "oracy_tm_always_zero": all(rows[("oracy_ring", e)]["mass_TRUE_MACRO"] == 0 for e in d["eps"]),
        "xor_tm_eps001": rows[("XOR", 0.001)]["mass_TRUE_MACRO"],
        "xor_tm_zero_band": all(rows[("XOR", e)]["mass_TRUE_MACRO"] == 0 for e in (0.08, 0.10, 0.15)),
        "veto_tm_eps001": rows[("W_AND_NOT_C", 0.001)]["mass_TRUE_MACRO"],
        "maj_tm_zero_band": all(rows[("MAJ", e)]["mass_TRUE_MACRO"] == 0 for e in (0.08, 0.10, 0.15, 0.20, 0.25)),
    }


if __name__ == "__main__":
    print(json.dumps(summarize(), indent=2))
