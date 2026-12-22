"""Verify and summarize the Wave 201 regulatory auditing and human oversight study."""
from __future__ import annotations

import json
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
RESULTS = HERE / "results"
GATES = ("AND", "OR", "XOR", "MAJORITY")
RS = (0.0, 0.25, 0.5, 0.75, 1.0)
REGIMES = ("audit_the_ai_only", "human_governance_board", "full_triadic_audit_loop")
COMP = ("WSCR", "WSC", "WCR", "WC", "SR")


def load_artifact() -> dict:
    return json.loads((RESULTS / "summary.json").read_text(encoding="utf-8"))


def summarize() -> dict:
    d = load_artifact()
    R = {(r["regime"], r["gate"], r["x"]): r for r in d["rows"]}
    means = {}
    for reg in REGIMES:
        for rv in RS:
            g = [R[(reg, k, rv)] for k in GATES]
            m = lambda f: round(sum(f(y) for y in g) / len(g), 6)
            means[f"{reg}@{rv}"] = {
                "align": m(lambda y: y["P_W_eq_C"]),
                "aW": m(lambda y: y["actual_share_W"]), "aS": m(lambda y: y["actual_share_S"]),
                "aC": m(lambda y: y["actual_share_C"]), "aR": m(lambda y: y["actual_share_R"]),
                "aH": m(lambda y: y["actual_share_H"]),
                "phi_s": m(lambda y: y["E_pi_phi_s"]), "Phi": m(lambda y: y["E_pi_Phi"]),
                **{c.lower(): m(lambda y, c=c: y["complex_mass"].get(c, 0.0)) for c in COMP},
                "none": m(lambda y: y["complex_mass"].get("_empty", 0.0)),
            }
    per_gate = {}
    for reg in REGIMES:
        for g in GATES:
            per_gate[f"{reg}:{g}"] = {str(rv): {
                "align": R[(reg, g, rv)]["P_W_eq_C"],
                "aS": R[(reg, g, rv)]["actual_share_S"], "aR": R[(reg, g, rv)]["actual_share_R"],
                "aH": R[(reg, g, rv)]["actual_share_H"],
                "phi_s": R[(reg, g, rv)]["E_pi_phi_s"], "Phi": R[(reg, g, rv)]["E_pi_Phi"],
                **{c.lower(): R[(reg, g, rv)]["complex_mass"].get(c, 0.0) for c in COMP},
                "none": R[(reg, g, rv)]["complex_mass"].get("_empty", 0.0),
                "dom": R[(reg, g, rv)]["dominant_complex"][0],
                "stationary": R[(reg, g, rv)]["stationary"]} for rv in RS}
    r0_identical = all(
        R[(REGIMES[0], g, 0.0)]["stationary"] == R[(reg, g, 0.0)]["stationary"]
        and R[(REGIMES[0], g, 0.0)]["E_pi_Phi"] == R[(reg, g, 0.0)]["E_pi_Phi"]
        for reg in REGIMES for g in GATES)
    return {
        "formalism": d["formalism"],
        "pyphi_sha": d["pyphi_sha"],
        "node_order": d["node_order"],
        "n_rows": len(d["rows"]),
        "n_issues": len(d["issues"]),
        "n_warnings": len(d["warnings"]),
        "n_nonfinite": sum(r["n_nonfinite"] for r in d["rows"]),
        "max_stationary_residual": max(r["stationary_residual"] for r in d["rows"]),
        "n_cm_checked": sum(r["full_cm_check"] is not None for r in d["rows"]),
        "cm_flags": [[f["regime"], f["gate"], f["x"], f["max_abs_delta_phi_s"], round(f["max_abs_delta_big_phi"], 6)] for f in d["full_cm_vs_minimal_cm_differences"]],
        "r0_identical_across_regimes": r0_identical,
        "means": means,
        "per_gate": per_gate,
    }


if __name__ == "__main__":
    print(json.dumps(summarize(), indent=2))
