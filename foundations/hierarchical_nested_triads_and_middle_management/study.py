"""Verify and summarize the Wave 156 hierarchical nested triads and middle management study."""
from __future__ import annotations

import json
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
RESULTS = HERE / "results"
GATES = ("LITERACY", "AND", "OR", "XOR", "MAJ")
PS = (0.0, 0.33, 0.67, 1.0)
REGIMES = ("FRONTLINE_AI_SUPERVISOR", "SKIP_LEVEL_AI_BYPASS", "EXECUTIVE_DASHBOARD_AI")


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
                "aS": m(lambda x: x["actual_share_S"]),
                "aM": m(lambda x: x["actual_share_M"]),
                "phi_s": m(lambda x: x["E_pi_phi_s"]),
                "Phi": m(lambda x: x["E_pi_Phi"]),
                "TM": m(lambda x: x["mass_TRUE_MACRO_strict"]),
                "P_E_eq_W": m(lambda x: x["P_E_eq_W"]),
                "ESW": m(lambda x: x["complex_mass"].get("ESW", 0.0)),
                "EM": m(lambda x: x["complex_mass"].get("EM", 0.0)),
                "MW": m(lambda x: x["complex_mass"].get("MW", 0.0)),
            }
    skip1 = {g: {"ESW": R[("SKIP_LEVEL_AI_BYPASS", g, 1.0)]["complex_mass"].get("ESW", 0.0),
                 "M_singleton": R[("SKIP_LEVEL_AI_BYPASS", g, 1.0)]["complex_mass"].get("M", 0.0),
                 "aM": R[("SKIP_LEVEL_AI_BYPASS", g, 1.0)]["actual_share_M"],
                 "phi_s": R[("SKIP_LEVEL_AI_BYPASS", g, 1.0)]["E_pi_phi_s"],
                 "P_E_eq_W": R[("SKIP_LEVEL_AI_BYPASS", g, 1.0)]["P_E_eq_W"]} for g in GATES}
    return {
        "formalism": d["formalism"],
        "n_rows": len(d["rows"]),
        "n_issues": len(d["issues"]),
        "n_warnings": len(d["warnings"]),
        "n_nonfinite": sum(r["n_nonfinite"] for r in d["rows"]),
        "max_stationary_residual": max(r["stationary_residual"] for r in d["rows"]),
        "n_cm_checked": d["n_cm_checked"],
        "cm_flags": [[f["regime"], f["gate"], f["p"]] for f in d["full_cm_vs_minimal_cm_differences"]],
        "cm_flags_phi_s_unchanged": all(f["max_abs_delta_phi_s"] == 0 for f in d["full_cm_vs_minimal_cm_differences"]),
        "p0_phi_s_zero": all(r["E_pi_phi_s"] == 0.0 for r in d["rows"] if r["p"] == 0.0),
        "means": means,
        "skip_p1": skip1,
    }


if __name__ == "__main__":
    print(json.dumps(summarize(), indent=2))
