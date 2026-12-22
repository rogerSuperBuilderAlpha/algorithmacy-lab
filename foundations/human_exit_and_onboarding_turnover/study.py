"""Summarize the Wave 142 human exit and onboarding turnover study."""
from __future__ import annotations

import json
import pathlib

RESULTS = pathlib.Path(__file__).resolve().parent / "results"


def load_artifact() -> dict:
    return json.loads((RESULTS / "summary.json").read_text(encoding="utf-8"))


def summarize() -> dict:
    d = load_artifact()
    sw = d["questions"]["sweeps"]
    S = {(r["gate"], r["mode"], r["r"]): r for r in d["systems"]}
    return {
        "n_systems": len(d["systems"]),
        "n_errors": d["audit"]["n_errors"],
        "n_nonfinite": d["audit"]["n_nonfinite"],
        "r_star_human_turnover": {g: sw["HUMAN_TURNOVER"][g]["r_star_TM_strict_zero"] for g in d["gates"]},
        "r_star_asymmetric": {g: sw["ASYMMETRIC_TURNOVER"][g]["r_star_TM_strict_zero"] for g in d["gates"]},
        "r_star_algo_reboot": {g: sw["ALGO_REBOOT"][g]["r_star_TM_strict_zero"] for g in d["gates"]},
        "human_turnover_alpha_S_r0_r1": {g: (sw["HUMAN_TURNOVER"][g]["alpha_S"][0], sw["HUMAN_TURNOVER"][g]["alpha_S"][-1]) for g in d["gates"]},
        "algo_reboot_alpha_S_r1": {g: sw["ALGO_REBOOT"][g]["alpha_S"][-1] for g in d["gates"]},
        "asym_SC_micro_mass_r1": {g: d["questions"]["q2_SC_complex"][g]["micro_has_SC_complex_mass"][-1] for g in d["gates"]},
        "cm_boundary_gates_with_difference": sorted({c["gate"] for c in d["cm_boundary_check_r1"] if c["any_difference"]}),
        "baseline_matches_prior": (
            S[("AND", "HUMAN_TURNOVER", 0.0)]["E_pi_Phi"] == 4.123011
            and S[("XOR", "HUMAN_TURNOVER", 0.0)]["E_pi_phi_s"] == 0.200912
            and S[("MAJ", "HUMAN_TURNOVER", 0.0)]["E_pi_Phi"] == 13.60165
        ),
    }


if __name__ == "__main__":
    print(json.dumps(summarize(), indent=2))
