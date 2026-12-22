"""Summarize the Wave 214 AI uncertainty calibration and abstain fallback study."""
from __future__ import annotations

import json
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
REGIMES = ("calibrated_disagreement_abstention", "overconfident_disagreement_override", "selective_human_escalation")


def load_artifact() -> dict:
    return json.loads((HERE / "results" / "summary.json").read_text(encoding="utf-8"))


def get(rows, regime, gate, q):
    return [r for r in rows if r["regime"] == regime and r["gate"] == gate and r["q"] == q][0]


def summarize() -> dict:
    d = load_artifact()
    rows = d["systems"]
    CAL, OV, ESC = REGIMES
    gates = d["gates"]
    diff_rows = [a for a in d["cm_audit"] if a["expectation_diffs_ones_minus_minimal"] or a["max_state_phi_s_diff"] > 1e-9
                 or a["max_state_Phi_diff"] > 1e-9 or a["states_with_different_main_complex"]]
    phi1 = lambda reg: {g: get(rows, reg, g, 1.0)["E_pi_phi_s"] for g in gates}
    return {
        "n_systems": len(rows),
        "n_cm_ones": len(d["systems_cm_ones"]),
        "n_issues": len(d["issues"]),
        "max_stationary_residual": d["max_stationary_residual"],
        "stationary_unique": all(r["stationary_eigenvalue_1_count"] == 1 for r in rows + d["systems_cm_ones"]),
        "baseline_identical": all(b["regimes_identical_at_q0"] for b in d["baseline_s0_check"]),
        "cm_diff_systems": [(a["regime"], a["gate"], a["q"]) for a in diff_rows],
        "cm_diffs_only_Phi": all(set(a["expectation_diffs_ones_minus_minimal"]) <= {"E_pi_Phi"} and a["max_state_phi_s_diff"] <= 1e-9
                                 and a["states_with_different_main_complex"] == 0 for a in diff_rows),
        "calibrated_q1_phi_s": phi1(CAL),
        "override_q1_phi_s": phi1(OV),
        "escalation_q1_phi_s": phi1(ESC),
        "escalation_q1_shares": {g: (get(rows, ESC, g, 1.0)["alpha_W"], get(rows, ESC, g, 1.0)["alpha_S"], get(rows, ESC, g, 1.0)["alpha_C"]) for g in gates},
        "override_q1_empty_AND": get(rows, OV, "AND", 1.0)["complex_support"]["EMPTY"],
    }


if __name__ == "__main__":
    print(json.dumps(summarize(), indent=2))
