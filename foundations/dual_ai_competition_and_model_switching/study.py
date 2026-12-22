"""Verify and summarize the Wave 164 dual-AI competition and model switching study."""
from __future__ import annotations

import json
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
RESULTS = HERE / "results"
GATES = ("LITERACY", "AND", "OR", "XOR", "MAJ")
PS = (0.0, 0.25, 0.5, 1.0)
REGIMES = ("HOMOGENEOUS_DUOPOLY", "FACTIONAL_AI_ALIGNMENT", "COMPETITIVE_DISAGREEMENT_AND_ARBITRATION")


def load_artifact() -> dict:
    return json.loads((RESULTS / "summary.json").read_text(encoding="utf-8"))


def summarize() -> dict:
    d = load_artifact()
    R = {(r["regime"], r["gate"], r["p"]): r for r in d["rows"]}
    means = {}
    for reg in REGIMES:
        for pv in PS:
            g = [R[(reg, x, pv)] for x in GATES]
            m = lambda f: round(sum(f(x) for x in g) / len(g), 6)
            means[f"{reg}@{pv}"] = {
                "aS1": m(lambda x: x["actual_share_S1"]), "aS2": m(lambda x: x["actual_share_S2"]),
                "aAI": m(lambda x: x["actual_share_AI"]), "aH": m(lambda x: x["actual_share_H"]),
                "phi_s": m(lambda x: x["E_pi_phi_s"]), "Phi": m(lambda x: x["E_pi_Phi"]),
                "TM": m(lambda x: x["mass_TRUE_MACRO_strict"]), "full": m(lambda x: x["full_complex_mass"]),
            }
    per_gate = {}
    for reg in REGIMES:
        for g in GATES:
            per_gate[f"{reg}:{g}"] = {str(pv): {
                "aAI": R[(reg, g, pv)]["actual_share_AI"], "aH": R[(reg, g, pv)]["actual_share_H"],
                "aS1": R[(reg, g, pv)]["actual_share_S1"], "aS2": R[(reg, g, pv)]["actual_share_S2"],
                "phi_s": R[(reg, g, pv)]["E_pi_phi_s"], "Phi": R[(reg, g, pv)]["E_pi_Phi"],
                "full": R[(reg, g, pv)]["full_complex_mass"],
                "dec": dict(R[(reg, g, pv)]["complex_decomposition_top"])} for pv in PS}
    p0_same_noncompetitive = all(
        R[("HOMOGENEOUS_DUOPOLY", g, 0.0)]["E_pi_Phi"] == R[("FACTIONAL_AI_ALIGNMENT", g, 0.0)]["E_pi_Phi"]
        and R[("HOMOGENEOUS_DUOPOLY", g, 0.0)]["actual_share_AI"] == R[("FACTIONAL_AI_ALIGNMENT", g, 0.0)]["actual_share_AI"]
        for g in GATES)
    return {
        "formalism": d["formalism"],
        "n_rows": len(d["rows"]),
        "n_issues": len(d["issues"]),
        "n_warnings": len(d["warnings"]),
        "n_nonfinite": sum(r["n_nonfinite"] for r in d["rows"]),
        "max_stationary_residual": max(r["stationary_residual"] for r in d["rows"]),
        "n_cm_checked": sum(r["full_cm_check"] is not None for r in d["rows"]),
        "p0_same_noncompetitive": p0_same_noncompetitive,
        "cm_flags": [[f["regime"], f["gate"], f["p"]] for f in d["full_cm_vs_minimal_cm_differences"]],
        "cm_flags_phi_s_unchanged": all(f["max_abs_delta_phi_s"] == 0 for f in d["full_cm_vs_minimal_cm_differences"]),
        "competitive_phi_s_all_zero": all(r["E_pi_phi_s"] == 0.0 for r in d["rows"] if r["regime"].startswith("COMPETITIVE")),
        "means": means,
        "per_gate": per_gate,
    }


if __name__ == "__main__":
    print(json.dumps(summarize(), indent=2))
