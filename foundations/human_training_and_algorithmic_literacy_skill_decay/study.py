"""Verify and summarize the Wave 168 human training and algorithmic-literacy skill decay study."""
from __future__ import annotations

import json
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
RESULTS = HERE / "results"
GATES = ("LITERACY", "AND", "OR", "XOR", "MAJ")
SS = (0.0, 0.2, 0.4, 0.6, 0.8, 1.0)
REGIMES = ("DESKILLING_ASYMMETRIC_NOISE", "EXPERT_NOVICE_SKILL_GAP", "MANUAL_DRILL_RECOVERY")


def load_artifact() -> dict:
    return json.loads((RESULTS / "summary.json").read_text(encoding="utf-8"))


def summarize() -> dict:
    d = load_artifact()
    R = {(r["regime"], r["gate"], r["s"]): r for r in d["rows"]}
    means = {}
    for reg in REGIMES:
        for sv in SS:
            g = [R[(reg, k, sv)] for k in GATES]
            m = lambda f: round(sum(f(y) for y in g) / len(g), 6)
            means[f"{reg}@{sv}"] = {
                "aW": m(lambda y: y["actual_share_W"]), "aS": m(lambda y: y["actual_share_S"]),
                "aC": m(lambda y: y["actual_share_C"]), "aH": m(lambda y: y["actual_share_H"]),
                "phi_s": m(lambda y: y["E_pi_phi_s"]), "Phi": m(lambda y: y["E_pi_Phi"]),
                "TM": m(lambda y: y["mass_TRUE_MACRO_strict"]),
                "wc": m(lambda y: y["complex_mass"].get("WC", 0.0)), "wsc": m(lambda y: y["complex_mass"].get("WSC", 0.0)),
                "ws": m(lambda y: y["complex_mass"].get("WS", 0.0)), "sc": m(lambda y: y["complex_mass"].get("SC", 0.0)),
            }
    per_gate = {}
    for reg in REGIMES:
        for g in GATES:
            per_gate[f"{reg}:{g}"] = {str(sv): {
                "aW": R[(reg, g, sv)]["actual_share_W"], "aS": R[(reg, g, sv)]["actual_share_S"],
                "aC": R[(reg, g, sv)]["actual_share_C"], "aH": R[(reg, g, sv)]["actual_share_H"],
                "phi_s": R[(reg, g, sv)]["E_pi_phi_s"],
                "wc": R[(reg, g, sv)]["complex_mass"].get("WC", 0.0), "wsc": R[(reg, g, sv)]["complex_mass"].get("WSC", 0.0),
                "ws": R[(reg, g, sv)]["complex_mass"].get("WS", 0.0), "sc": R[(reg, g, sv)]["complex_mass"].get("SC", 0.0),
                "none": R[(reg, g, sv)]["complex_mass"].get("_empty", 0.0),
                "dom": R[(reg, g, sv)]["dominant_complex"][0]} for sv in SS}
    first_h65 = {}
    for g in GATES:
        hit = [sv for sv in SS if R[("MANUAL_DRILL_RECOVERY", g, sv)]["actual_share_H"] > 0.65]
        first_h65[g] = hit[0] if hit else None
    mean_hit = [sv for sv in SS if means[f"MANUAL_DRILL_RECOVERY@{sv}"]["aH"] > 0.65]
    s0_identical = all(
        R[("DESKILLING_ASYMMETRIC_NOISE", g, 0.0)]["E_pi_phi_s"] == R[("EXPERT_NOVICE_SKILL_GAP", g, 0.0)]["E_pi_phi_s"]
        and R[("DESKILLING_ASYMMETRIC_NOISE", g, 0.0)]["actual_share_S"] == R[("EXPERT_NOVICE_SKILL_GAP", g, 0.0)]["actual_share_S"]
        for g in GATES)
    return {
        "formalism": d["formalism"],
        "n_rows": len(d["rows"]),
        "n_issues": len(d["issues"]),
        "n_warnings": len(d["warnings"]),
        "n_nonfinite": sum(r["n_nonfinite"] for r in d["rows"]),
        "max_stationary_residual": max(r["stationary_residual"] for r in d["rows"]),
        "n_cm_checked": sum(r["full_cm_check"] is not None for r in d["rows"]),
        "cm_flags": [[f["regime"], f["gate"], f["x"]] for f in d["full_cm_vs_minimal_cm_differences"]],
        "s0_identical_deskill_expert": s0_identical,
        "drill_first_s_aH_above_0_65": first_h65,
        "drill_mean_first_s_aH_above_0_65": mean_hit[0] if mean_hit else None,
        "means": means,
        "per_gate": per_gate,
    }


if __name__ == "__main__":
    print(json.dumps(summarize(), indent=2))
