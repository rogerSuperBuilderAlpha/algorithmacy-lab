"""Verify and summarize the Wave 171 algorithmic personalization and echo-chamber filter bubbles study."""
from __future__ import annotations

import json
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
RESULTS = HERE / "results"
GATES = ("LITERACY", "AND", "OR", "XOR", "MAJ")
PS = (0.0, 0.2, 0.4, 0.6, 0.8, 1.0)
REGIMES = ("ECHO_CHAMBER_SELF_MIRRORING", "POLARIZING_FILTER_BUBBLE", "BIFURCATED_ENGAGEMENT_PUSH")


def load_artifact() -> dict:
    return json.loads((RESULTS / "summary.json").read_text(encoding="utf-8"))


def summarize() -> dict:
    d = load_artifact()
    R = {(r["regime"], r["gate"], r["p"]): r for r in d["rows"]}
    means = {}
    for reg in REGIMES:
        for pv in PS:
            g = [R[(reg, k, pv)] for k in GATES]
            m = lambda f: round(sum(f(y) for y in g) / len(g), 6)
            means[f"{reg}@{pv}"] = {
                "align": m(lambda y: y["P_W_eq_C"]),
                "aW": m(lambda y: y["actual_share_W"]), "aS": m(lambda y: y["actual_share_S"]),
                "aC": m(lambda y: y["actual_share_C"]), "aH": m(lambda y: y["actual_share_H"]),
                "phi_s": m(lambda y: y["E_pi_phi_s"]), "Phi": m(lambda y: y["E_pi_Phi"]),
                "TM": m(lambda y: y["mass_TRUE_MACRO_strict"]),
                "wc": m(lambda y: y["complex_mass"].get("WC", 0.0)), "wsc": m(lambda y: y["complex_mass"].get("WSC", 0.0)),
                "w": m(lambda y: y["complex_mass"].get("W", 0.0)), "c": m(lambda y: y["complex_mass"].get("C", 0.0)),
                "none": m(lambda y: y["complex_mass"].get("_empty", 0.0)),
            }
    per_gate = {}
    for reg in REGIMES:
        for g in GATES:
            per_gate[f"{reg}:{g}"] = {str(pv): {
                "align": R[(reg, g, pv)]["P_W_eq_C"],
                "aW": R[(reg, g, pv)]["actual_share_W"], "aS": R[(reg, g, pv)]["actual_share_S"],
                "aC": R[(reg, g, pv)]["actual_share_C"], "aH": R[(reg, g, pv)]["actual_share_H"],
                "phi_s": R[(reg, g, pv)]["E_pi_phi_s"], "TM": R[(reg, g, pv)]["mass_TRUE_MACRO_strict"],
                "wc": R[(reg, g, pv)]["complex_mass"].get("WC", 0.0), "wsc": R[(reg, g, pv)]["complex_mass"].get("WSC", 0.0),
                "w": R[(reg, g, pv)]["complex_mass"].get("W", 0.0), "c": R[(reg, g, pv)]["complex_mass"].get("C", 0.0),
                "s_cm": R[(reg, g, pv)]["complex_mass"].get("S", 0.0),
                "none": R[(reg, g, pv)]["complex_mass"].get("_empty", 0.0),
                "cm": R[(reg, g, pv)]["cm_minimal"],
                "dom": R[(reg, g, pv)]["dominant_complex"][0]} for pv in PS}
    p0_identical = all(
        R[(REGIMES[0], g, 0.0)]["E_pi_phi_s"] == R[(reg, g, 0.0)]["E_pi_phi_s"]
        and R[(REGIMES[0], g, 0.0)]["actual_share_S"] == R[(reg, g, 0.0)]["actual_share_S"]
        for reg in REGIMES for g in GATES)
    # Q2: first p on the grid where mean P(W = C) <= 0.55, and where singletons {W}, {C} dominate (each >= 0.5 mean mass).
    near_half = [pv for pv in PS if means[f"POLARIZING_FILTER_BUBBLE@{pv}"]["align"] <= 0.55]
    singletons = [pv for pv in PS if means[f"POLARIZING_FILTER_BUBBLE@{pv}"]["w"] >= 0.5 and means[f"POLARIZING_FILTER_BUBBLE@{pv}"]["c"] >= 0.5]
    return {
        "formalism": d["formalism"],
        "pyphi_sha": d["pyphi_sha"],
        "n_rows": len(d["rows"]),
        "n_issues": len(d["issues"]),
        "n_warnings": len(d["warnings"]),
        "n_nonfinite": sum(r["n_nonfinite"] for r in d["rows"]),
        "max_stationary_residual": max(r["stationary_residual"] for r in d["rows"]),
        "n_cm_checked": sum(r["full_cm_check"] is not None for r in d["rows"]),
        "cm_flags": [[f["regime"], f["gate"], f["x"]] for f in d["full_cm_vs_minimal_cm_differences"]],
        "p0_identical_across_regimes": p0_identical,
        "polarizing_first_p_align_near_half": near_half[0] if near_half else None,
        "polarizing_first_p_singletons_dominate": singletons[0] if singletons else None,
        "means": means,
        "per_gate": per_gate,
    }


if __name__ == "__main__":
    print(json.dumps(summarize(), indent=2))
