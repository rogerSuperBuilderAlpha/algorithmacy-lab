"""Verify and summarize the Wave 180 hierarchical oversight and human supervisor escalation study."""
from __future__ import annotations

import json
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
RESULTS = HERE / "results"
GATES = ("LITERACY", "MAJORITY", "XOR", "AND")
ES = (0.0, 0.25, 0.5, 0.75, 1.0)
REGIMES = ("exception_escalation_to_supervisor", "supervisor_overrides_ai_output", "rubber_stamp_supervisor_capture")
COMP = ("WSCH", "WCH", "WSC", "WC", "SH", "WSH", "SCH")


def load_artifact() -> dict:
    return json.loads((RESULTS / "summary.json").read_text(encoding="utf-8"))


def summarize() -> dict:
    d = load_artifact()
    R = {(r["regime"], r["gate"], r["x"]): r for r in d["rows"]}
    means = {}
    for reg in REGIMES:
        for ev in ES:
            g = [R[(reg, k, ev)] for k in GATES]
            m = lambda f: round(sum(f(y) for y in g) / len(g), 6)
            means[f"{reg}@{ev}"] = {
                "align": m(lambda y: y["P_W_eq_C"]),
                "aW": m(lambda y: y["actual_share_W"]), "aS": m(lambda y: y["actual_share_S"]),
                "aC": m(lambda y: y["actual_share_C"]), "aHsup": m(lambda y: y["actual_share_H_sup"]),
                "ahumans": m(lambda y: y["actual_share_humans"]),
                "phi_s": m(lambda y: y["E_pi_phi_s"]), "Phi": m(lambda y: y["E_pi_Phi"]),
                "TM": m(lambda y: y["mass_TRUE_MACRO_strict"]),
                **{k.lower(): m(lambda y, k=k: y["complex_mass"].get(k, 0.0)) for k in COMP},
                "none": m(lambda y: y["complex_mass"].get("_empty", 0.0)),
            }
    per_gate = {}
    for reg in REGIMES:
        for g in GATES:
            per_gate[f"{reg}:{g}"] = {str(ev): {
                "align": R[(reg, g, ev)]["P_W_eq_C"],
                "aW": R[(reg, g, ev)]["actual_share_W"], "aS": R[(reg, g, ev)]["actual_share_S"],
                "aC": R[(reg, g, ev)]["actual_share_C"], "aHsup": R[(reg, g, ev)]["actual_share_H_sup"],
                "ahumans": R[(reg, g, ev)]["actual_share_humans"],
                "phi_s": R[(reg, g, ev)]["E_pi_phi_s"], "Phi": R[(reg, g, ev)]["E_pi_Phi"],
                **{k.lower(): R[(reg, g, ev)]["complex_mass"].get(k, 0.0) for k in COMP},
                "none": R[(reg, g, ev)]["complex_mass"].get("_empty", 0.0),
                "cm": R[(reg, g, ev)]["cm_minimal"],
                "dom": R[(reg, g, ev)]["dominant_complex"][0]} for ev in ES}
    e0_identical = all(
        R[(REGIMES[0], g, 0.0)]["E_pi_Phi"] == R[(reg, g, 0.0)]["E_pi_Phi"]
        and R[(REGIMES[0], g, 0.0)]["actual_share_S"] == R[(reg, g, 0.0)]["actual_share_S"]
        for reg in REGIMES for g in GATES)
    return {
        "formalism": d["formalism"],
        "pyphi_sha": d["pyphi_sha"],
        "n_rows": len(d["rows"]),
        "n_issues": len(d["issues"]),
        "n_warnings": len(d["warnings"]),
        "n_nonfinite": sum(r["n_nonfinite"] for r in d["rows"]),
        "max_stationary_residual": max(r["stationary_residual"] for r in d["rows"]),
        "n_cm_checked": sum(r["full_cm_check"] is not None for r in d["rows"]),
        "cm_flags": [[f["regime"], f["gate"], f["x"], f["max_abs_delta_phi_s"], round(f["max_abs_delta_big_phi"], 6)] for f in d["full_cm_vs_minimal_cm_differences"]],
        "e0_identical_across_regimes": e0_identical,
        "means": means,
        "per_gate": per_gate,
    }


if __name__ == "__main__":
    print(json.dumps(summarize(), indent=2))
