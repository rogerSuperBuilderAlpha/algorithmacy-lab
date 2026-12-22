"""Summarize the Wave 208 AI nudge, choice architecture and default options study."""
from __future__ import annotations

import json
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
REGIMES = ("opt_out_status_quo_default", "frictioned_sludge_opt_out", "boost_active_choice_prompt")


def load_artifact() -> dict:
    return json.loads((HERE / "results" / "summary.json").read_text(encoding="utf-8"))


def get(rows, regime, gate, u):
    return [r for r in rows if r["regime"] == regime and r["gate"] == gate and r["u"] == u][0]


def summarize() -> dict:
    d = load_artifact()
    rows = d["systems"]
    O, SL, B = REGIMES
    gates = d["gates"]
    diff_rows = [a for a in d["cm_audit"] if a["expectation_diffs_ones_minus_minimal"] or a["max_state_phi_s_diff"] > 1e-9
                 or a["max_state_Phi_diff"] > 1e-9 or a["states_with_different_main_complex"]]
    return {
        "n_systems": len(rows),
        "n_cm_ones": len(d["systems_cm_ones"]),
        "n_issues": len(d["issues"]),
        "max_stationary_residual": d["max_stationary_residual"],
        "stationary_unique": all(r["stationary_eigenvalue_1_count"] == 1 for r in rows + d["systems_cm_ones"]),
        "baseline_identical": all(b["regimes_identical_at_u0"] for b in d["baseline_s0_check"]),
        "cm_diff_systems": [(a["regime"], a["gate"], a["u"]) for a in diff_rows],
        "cm_diffs_only_Phi": all(set(a["expectation_diffs_ones_minus_minimal"]) <= {"E_pi_Phi"} and a["max_state_phi_s_diff"] <= 1e-9
                                 and a["states_with_different_main_complex"] == 0 for a in diff_rows),
        "optout_u1_phi_s": {g: get(rows, O, g, 1.0)["E_pi_phi_s"] for g in gates},
        "optout_u1_S": {g: get(rows, O, g, 1.0)["complex_frequencies"]["S"] for g in gates},
        "sludge_u1_WC": {g: get(rows, SL, g, 1.0)["complex_frequencies"]["WC"] for g in gates},
        "sludge_u1_alpha_S": get(rows, SL, "AND", 1.0)["alpha_S"],
        "boost_alpha_S": {g: (get(rows, B, g, 0.0)["alpha_S"], get(rows, B, g, 1.0)["alpha_S"]) for g in gates},
        "boost_PWC": (get(rows, B, "AND", 0.0)["P_W_eq_C"], get(rows, B, "AND", 1.0)["P_W_eq_C"]),
    }


if __name__ == "__main__":
    print(json.dumps(summarize(), indent=2))
