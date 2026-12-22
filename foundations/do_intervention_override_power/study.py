"""Verify and summarize the Wave 107 do-intervention override power study."""
from __future__ import annotations

import json
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
RESULTS = HERE / "results"


def load_artifact() -> dict:
    return json.loads((RESULTS / "summary.json").read_text(encoding="utf-8"))


def summarize() -> dict:
    d = load_artifact()
    m = d["do_matrix"]
    mediator_pins = [r for r in m if r["node"] == "S" and r["triad"] in ("AND", "MAJ", "XOR", "W_AND_NOT_C")]
    soft = {(r["triad"], r["pin_value"], r["q_override"]): r for r in d["soft_override"]}
    return {
        "formalism": d["formalism"],
        "n_baselines": len(d["baselines"]),
        "n_interventions": len(m),
        "n_soft_rows": len(d["soft_override"]),
        "n_issues": len(d["issues"]),
        "all_hard_pins_zero_micro_phi": all(r["E_pi_phi_s"] == 0.0 for r in m),
        "mediator_pins_zero_everything": all(
            r["E_pi_Phi"] == 0.0 and r["E_pi_n_R"] == 0.0 and r["mass_TRUE_MACRO"] == 0.0 for r in mediator_pins
        ),
        "xor_all_pins_zero_true_macro": all(r["mass_TRUE_MACRO"] == 0.0 for r in m if r["triad"] == "XOR"),
        "a3_vs_b_equivalent": sum(r["A_vs_B_equivalent"] for r in m),
        "a2_vs_b_equivalent": sum(r["A2_vs_B_equivalent"] for r in m),
        "a2_vs_b_divergent_cases": sorted(f"{r['triad']} {r['intervention']}" for r in m if not r["A2_vs_B_equivalent"]),
        "cm_overspec_changes": sum(r["cm_overspec_changes_result"] for r in m),
        "xor_soft_S1_nonmonotone": soft[("XOR", 1, 0.25)]["mass_TRUE_MACRO"] < soft[("XOR", 1, 0.5)]["mass_TRUE_MACRO"],
        "xor_soft_S0_persists_to_075": soft[("XOR", 0, 0.75)]["mass_TRUE_MACRO"] > 0.9,
        "soft_q1_all_zero": all(r["E_pi_Phi"] == 0.0 for r in d["soft_override"] if r["q_override"] == 1.0),
    }


if __name__ == "__main__":
    print(json.dumps(summarize(), indent=2))
