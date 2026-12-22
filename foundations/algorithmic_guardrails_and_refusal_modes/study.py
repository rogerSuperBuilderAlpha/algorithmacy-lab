"""Summarize the Wave 145 algorithmic guardrails and refusal modes study."""
from __future__ import annotations

import json
import pathlib

RESULTS = pathlib.Path(__file__).resolve().parent / "results"


def load_artifact() -> dict:
    return json.loads((RESULTS / "summary.json").read_text(encoding="utf-8"))


def summarize() -> dict:
    d = load_artifact()
    sw = d["questions"]["sweeps"]
    q3 = d["questions"]["q3_escalation_vs_S_side_at_q1"]
    S = {(r["gate"], r["mode"], r["q"]): r for r in d["systems"]}
    return {
        "n_systems": len(d["systems"]),
        "n_errors": d["audit"]["n_errors"],
        "n_nonfinite": d["audit"]["n_nonfinite"],
        "clamp_q1": {g: (sw["CLAMP_ZERO_ON_CONFLICT"][g]["TM_strict"][-1], sw["CLAMP_ZERO_ON_CONFLICT"][g]["Phi"][-1], sw["CLAMP_ZERO_ON_CONFLICT"][g]["alpha_S"][-1]) for g in d["gates"]},
        "sticky_q1_Phi": {g: sw["STICKY_HOLD_ON_CONFLICT"][g]["Phi"][-1] for g in d["gates"]},
        "random_defer_q1_Phi": {g: sw["RANDOM_DEFER_ON_CONFLICT"][g]["Phi"][-1] for g in d["gates"]},
        "escalate_alpha_H_above_all": all(q3[g]["escalate_alpha_H_above_all_S_side"] for g in q3),
        "escalate_TM_below_all": {g: q3[g]["escalate_TM_below_all_S_side"] for g in q3},
        "cm_boundary_differences": sorted([c["gate"], c["mode"]] for c in d["cm_boundary_check_r1"] if c["any_difference"]),
        "baseline_matches_prior": (
            S[("AND", "CLAMP_ZERO_ON_CONFLICT", 0.0)]["E_pi_Phi"] == 4.123011
            and S[("XOR", "CLAMP_ZERO_ON_CONFLICT", 0.0)]["E_pi_phi_s"] == 0.200912
            and S[("MAJ", "CLAMP_ZERO_ON_CONFLICT", 0.0)]["E_pi_Phi"] == 13.60165
        ),
    }


if __name__ == "__main__":
    print(json.dumps(summarize(), indent=2))
