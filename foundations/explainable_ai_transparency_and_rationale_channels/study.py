"""Verify and summarize the Wave 167 explainable-AI transparency and rationale channels study."""
from __future__ import annotations

import json
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
RESULTS = HERE / "results"
GATES = ("LITERACY", "AND", "OR", "XOR", "MAJ")
XS = (0.0, 0.33, 0.67, 1.0)
REGIMES = ("FAITHFUL_RATIONALE_CHANNEL", "POST_HOC_RATIONALIZATION", "COUNTERFACTUAL_CHALLENGE_EXPLANATION")


def load_artifact() -> dict:
    return json.loads((RESULTS / "summary.json").read_text(encoding="utf-8"))


def summarize() -> dict:
    d = load_artifact()
    R = {(r["regime"], r["gate"], r["x"]): r for r in d["rows"]}
    means = {}
    for reg in REGIMES:
        for xv in XS:
            g = [R[(reg, k, xv)] for k in GATES]
            m = lambda f: round(sum(f(y) for y in g) / len(g), 6)
            means[f"{reg}@{xv}"] = {
                "aS": m(lambda y: y["actual_share_S"]), "aR": m(lambda y: y["actual_share_R"]),
                "aAI": m(lambda y: y["actual_share_AI"]), "aH": m(lambda y: y["actual_share_H"]),
                "phi_s": m(lambda y: y["E_pi_phi_s"]), "Phi": m(lambda y: y["E_pi_Phi"]),
                "TM": m(lambda y: y["mass_TRUE_MACRO_strict"]),
                "wc": m(lambda y: y["wc_complex_mass"]), "full": m(lambda y: y["full_complex_mass"]),
                "none": m(lambda y: y["complex_mass"].get("_empty", 0.0)),
            }
    per_gate = {}
    for reg in REGIMES:
        for g in GATES:
            per_gate[f"{reg}:{g}"] = {str(xv): {
                "aS": R[(reg, g, xv)]["actual_share_S"], "aR": R[(reg, g, xv)]["actual_share_R"],
                "aAI": R[(reg, g, xv)]["actual_share_AI"], "aH": R[(reg, g, xv)]["actual_share_H"],
                "phi_s": R[(reg, g, xv)]["E_pi_phi_s"], "Phi": R[(reg, g, xv)]["E_pi_Phi"],
                "wc": R[(reg, g, xv)]["wc_complex_mass"], "full": R[(reg, g, xv)]["full_complex_mass"],
                "none": R[(reg, g, xv)]["complex_mass"].get("_empty", 0.0)} for xv in XS}
    return {
        "formalism": d["formalism"],
        "n_rows": len(d["rows"]),
        "n_issues": len(d["issues"]),
        "n_warnings": len(d["warnings"]),
        "n_nonfinite": sum(r["n_nonfinite"] for r in d["rows"]),
        "max_stationary_residual": max(r["stationary_residual"] for r in d["rows"]),
        "n_cm_checked": sum(r["full_cm_check"] is not None for r in d["rows"]),
        "cm_flags": [[f["regime"], f["gate"], f["x"]] for f in d["full_cm_vs_minimal_cm_differences"]],
        "cm_flags_phi_s_unchanged": all(f["max_abs_delta_phi_s"] == 0 for f in d["full_cm_vs_minimal_cm_differences"]),
        "max_cm_flag_delta_big_phi": max([f["max_abs_delta_big_phi"] for f in d["full_cm_vs_minimal_cm_differences"]] or [0.0]),
        "max_big_phi": max(s["big_phi"] for r in d["rows"] for s in r["states"]),
        "means": means,
        "per_gate": per_gate,
    }


if __name__ == "__main__":
    print(json.dumps(summarize(), indent=2))
