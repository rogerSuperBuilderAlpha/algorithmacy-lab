"""Summarize the Wave 137 asymmetric human vs algorithmic noise study."""
from __future__ import annotations

import json
import pathlib

RESULTS = pathlib.Path(__file__).resolve().parent / "results"


def load_artifact() -> dict:
    return json.loads((RESULTS / "summary.json").read_text(encoding="utf-8"))


def summarize() -> dict:
    d = load_artifact()
    S = {(r["triad"], r["eps_S"], r["eps_H"]): r for r in d["systems"]}
    q1 = d["questions"]["q1_temperature_sweep_eps_H_0.05"]
    q2 = d["questions"]["q2_asymmetry_comparison"]
    return {
        "n_systems": len(d["systems"]),
        "n_errors": d["audit"]["n_errors"],
        "n_nonfinite": d["audit"]["n_nonfinite"],
        "near_det_errors": d["audit"]["near_deterministic_eps_S_0.001"]["n_errors"],
        "near_det_nonfinite": d["audit"]["near_deterministic_eps_S_0.001"]["n_nonfinite"],
        "literacy_phi_s_zero_everywhere": all(r["E_pi_phi_s"] == 0.0 for r in d["systems"] if r["triad"] == "LITERACY"),
        "and_TM_increases_with_eps_S_at_eps_H_005": q1["AND"]["TRUE_MACRO_strict"] == sorted(q1["AND"]["TRUE_MACRO_strict"]),
        "xor_TM_constant_at_eps_H_005": len(set(q1["XOR"]["TRUE_MACRO_strict"])) == 1,
        "maj_TM_peak_then_zero": q1["MAJ"]["TRUE_MACRO_strict"][-2] > q1["MAJ"]["TRUE_MACRO_strict"][0] and q1["MAJ"]["TRUE_MACRO_strict"][-1] == 0.0,
        "q2_higher_alpha_S": {t: q2[t]["higher_alpha_S"] for t in q2},
        "q2_higher_TM_strict": {t: q2[t]["higher_TM_strict"] for t in q2},
        "baseline_matches_prior": (
            S[("AND", 0.05, 0.05)]["E_pi_Phi"] == 4.123011
            and S[("XOR", 0.05, 0.05)]["E_pi_phi_s"] == 0.200912
            and S[("MAJ", 0.05, 0.05)]["E_pi_Phi"] == 13.60165
        ),
    }


if __name__ == "__main__":
    print(json.dumps(summarize(), indent=2))
