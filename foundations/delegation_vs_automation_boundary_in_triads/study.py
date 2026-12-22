"""Summarize the Wave 204 delegation vs automation boundary in triads study."""
from __future__ import annotations

import json
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
REGIMES = ("human_in_the_loop_delegation", "human_on_the_loop_supervision", "human_out_of_the_loop_automation")


def load_artifact() -> dict:
    return json.loads((HERE / "results" / "summary.json").read_text(encoding="utf-8"))


def get(rows, regime, gate, a):
    return [r for r in rows if r["regime"] == regime and r["gate"] == gate and r["a"] == a][0]


def summarize() -> dict:
    d = load_artifact()
    rows = d["systems"]
    D, SUP, A = REGIMES
    shares = lambda r: (r["alpha_W"], r["alpha_S"], r["alpha_C"])
    return {
        "n_systems": len(rows),
        "n_cm_ones": len(d["systems_cm_ones"]),
        "n_issues": len(d["issues"]),
        "max_stationary_residual": d["max_stationary_residual"],
        "baseline_identical": all(b["paradigms_identical_at_a0"] for b in d["baseline_s0_check"]),
        "cm_diffs": sum(1 for a in d["cm_audit"] if a["expectation_diffs_ones_minus_minimal"] or a["max_state_phi_s_diff"] > 1e-9
                        or a["max_state_Phi_diff"] > 1e-9 or a["states_with_different_main_complex"]),
        "delegation_a1_shares": {g: shares(get(rows, D, g, 1.0)) for g in d["gates"]},
        "delegation_a1_empty": {g: get(rows, D, g, 1.0)["complex_frequencies"]["EMPTY"] for g in d["gates"]},
        "supervision_a1_equals_baseline_majority": all(
            get(rows, SUP, g, 1.0)["tpm"] == get(rows, D, "MAJORITY", 0.0)["tpm"] for g in d["gates"]),
        "supervision_majority_invariant": all(
            get(rows, SUP, "MAJORITY", a)["tpm"] == get(rows, SUP, "MAJORITY", 0.0)["tpm"] for a in d["a_values"]),
        "supervision_a1_WC": get(rows, SUP, "AND", 1.0)["complex_frequencies"]["WC"],
        "automation_a1_S_complex": {g: get(rows, A, g, 1.0)["complex_frequencies"]["S"] for g in d["gates"]},
        "automation_a1_phi_s": {g: get(rows, A, g, 1.0)["E_pi_phi_s"] for g in d["gates"]},
        "automation_a1_alpha_S": get(rows, A, "AND", 1.0)["alpha_S"],
    }


if __name__ == "__main__":
    print(json.dumps(summarize(), indent=2))
