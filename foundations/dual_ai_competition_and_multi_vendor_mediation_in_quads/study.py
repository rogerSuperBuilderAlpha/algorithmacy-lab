"""Verify and summarize the Wave 184 dual-AI competition and multi-vendor mediation study."""
from __future__ import annotations

import json
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
RESULTS = HERE / "results"
GATES = ("LITERACY", "MAJORITY", "XOR", "AND")
CS = (0.0, 0.25, 0.5, 0.75, 1.0)
REGIMES = ("split_vendor_mediation", "contrarian_red_team_ai", "ai_to_ai_crosscheck")
COMP = ("WS1S2C", "WS1C", "WS2C", "WC", "S1S2", "WS1")


def load_artifact() -> dict:
    return json.loads((RESULTS / "summary.json").read_text(encoding="utf-8"))


def summarize() -> dict:
    d = load_artifact()
    R = {(r["regime"], r["gate"], r["x"]): r for r in d["rows"]}
    means = {}
    for reg in REGIMES:
        for c in CS:
            g = [R[(reg, k, c)] for k in GATES]
            m = lambda f: round(sum(f(y) for y in g) / len(g), 6)
            means[f"{reg}@{c}"] = {
                "align": m(lambda y: y["P_W_eq_C"]),
                "aW": m(lambda y: y["actual_share_W"]), "aS1": m(lambda y: y["actual_share_S1"]),
                "aS2": m(lambda y: y["actual_share_S2"]), "aC": m(lambda y: y["actual_share_C"]),
                "aAI": m(lambda y: y["actual_share_AI"]), "aH": m(lambda y: y["actual_share_H"]),
                "phi_s": m(lambda y: y["E_pi_phi_s"]), "Phi": m(lambda y: y["E_pi_Phi"]),
                "TM": m(lambda y: y["mass_TRUE_MACRO_strict"]),
                **{k.lower(): m(lambda y, k=k: y["complex_mass"].get(k, 0.0)) for k in COMP},
                "none": m(lambda y: y["complex_mass"].get("_empty", 0.0)),
            }
    per_gate = {}
    for reg in REGIMES:
        for g in GATES:
            per_gate[f"{reg}:{g}"] = {str(c): {
                "align": R[(reg, g, c)]["P_W_eq_C"],
                "aS1": R[(reg, g, c)]["actual_share_S1"], "aS2": R[(reg, g, c)]["actual_share_S2"],
                "aAI": R[(reg, g, c)]["actual_share_AI"], "aH": R[(reg, g, c)]["actual_share_H"],
                "phi_s": R[(reg, g, c)]["E_pi_phi_s"], "Phi": R[(reg, g, c)]["E_pi_Phi"],
                **{k.lower(): R[(reg, g, c)]["complex_mass"].get(k, 0.0) for k in COMP},
                "none": R[(reg, g, c)]["complex_mass"].get("_empty", 0.0),
                "cm": R[(reg, g, c)]["cm_minimal"],
                "dom": R[(reg, g, c)]["dominant_complex"][0]} for c in CS}
    c0_split_contrarian_identical = all(
        R[(REGIMES[0], g, 0.0)]["E_pi_Phi"] == R[(REGIMES[1], g, 0.0)]["E_pi_Phi"]
        and R[(REGIMES[0], g, 0.0)]["actual_share_S1"] == R[(REGIMES[1], g, 0.0)]["actual_share_S1"]
        for g in GATES)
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
        "c0_split_contrarian_identical": c0_split_contrarian_identical,
        "means": means,
        "per_gate": per_gate,
    }


if __name__ == "__main__":
    print(json.dumps(summarize(), indent=2))
