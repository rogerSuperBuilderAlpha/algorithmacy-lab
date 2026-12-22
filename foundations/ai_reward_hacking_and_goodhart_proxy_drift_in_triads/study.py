"""Summarize the Wave 211 AI reward hacking and Goodhart proxy drift study."""
from __future__ import annotations

import json
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
REGIMES = ("metric_gaming_constant_lock", "human_agreement_gaming", "audited_multi_objective_guardrail")


def load_artifact() -> dict:
    return json.loads((HERE / "results" / "summary.json").read_text(encoding="utf-8"))


def get(rows, regime, gate, g):
    return [r for r in rows if r["regime"] == regime and r["gate"] == gate and r["g"] == g][0]


def summarize() -> dict:
    d = load_artifact()
    rows = d["systems"]
    M, H, A = REGIMES
    gates = d["gates"]
    diff_rows = [a for a in d["cm_audit"] if a["expectation_diffs_ones_minus_minimal"] or a["max_state_phi_s_diff"] > 1e-9
                 or a["max_state_Phi_diff"] > 1e-9 or a["states_with_different_main_complex"]]
    sup = lambda reg, g, k: get(rows, reg, g, 1.0)["complex_support"][k]
    return {
        "n_systems": len(rows),
        "n_cm_ones": len(d["systems_cm_ones"]),
        "n_issues": len(d["issues"]),
        "max_stationary_residual": d["max_stationary_residual"],
        "stationary_unique": all(r["stationary_eigenvalue_1_count"] == 1 for r in rows + d["systems_cm_ones"]),
        "baseline_identical": all(b["regimes_identical_at_g0"] for b in d["baseline_s0_check"]),
        "cm_diff_systems": [(a["regime"], a["gate"], a["g"]) for a in diff_rows],
        "cm_diffs_only_Phi": all(set(a["expectation_diffs_ones_minus_minimal"]) <= {"E_pi_Phi"} and a["max_state_phi_s_diff"] <= 1e-9
                                 and a["states_with_different_main_complex"] == 0 for a in diff_rows),
        "metric_g1_phi_s": {g: get(rows, M, g, 1.0)["E_pi_phi_s"] for g in gates},
        "metric_g1_human_only": {g: sup(M, g, "HUMAN_ONLY") for g in gates},
        "metric_g1_alpha_S": get(rows, M, "AND", 1.0)["alpha_S"],
        "agreement_g1_PWC": get(rows, H, "AND", 1.0)["P_W_eq_C"],
        "agreement_g1_alpha_S": get(rows, H, "AND", 1.0)["alpha_S"],
        "agreement_g1_empty": {g: sup(H, g, "EMPTY") for g in gates},
        "guardrail_g1_shares": [get(rows, A, "AND", 1.0)[k] for k in ("alpha_W", "alpha_S", "alpha_C")],
        "guardrail_g1_phi_s": {g: get(rows, A, g, 1.0)["E_pi_phi_s"] for g in gates},
        "guardrail_g1_Phi": get(rows, A, "AND", 1.0)["E_pi_Phi"],
    }


if __name__ == "__main__":
    print(json.dumps(summarize(), indent=2))
