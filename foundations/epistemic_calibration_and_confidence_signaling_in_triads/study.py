"""Verify and summarize the Wave 177 epistemic calibration and confidence signaling study."""
from __future__ import annotations

import json
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
RESULTS = HERE / "results"
GATES = ("LITERACY", "MAJORITY", "XOR", "OR", "AND")
KS = (0.0, 0.2, 0.4, 0.6, 0.8, 1.0)
REGIMES = ("overconfident_ai_anchoring", "calibrated_uncertainty_abstention", "asymmetric_trust_calibration")
SING = ("W", "S", "C")


def load_artifact() -> dict:
    return json.loads((RESULTS / "summary.json").read_text(encoding="utf-8"))


def summarize() -> dict:
    d = load_artifact()
    R = {(r["regime"], r["gate"], r["k"]): r for r in d["rows"]}
    means = {}
    for reg in REGIMES:
        for kv in KS:
            g = [R[(reg, x, kv)] for x in GATES]
            m = lambda f: round(sum(f(y) for y in g) / len(g), 6)
            means[f"{reg}@{kv}"] = {
                "align": m(lambda y: y["P_W_eq_C"]),
                "aW": m(lambda y: y["actual_share_W"]), "aS": m(lambda y: y["actual_share_S"]),
                "aC": m(lambda y: y["actual_share_C"]), "aH": m(lambda y: y["actual_share_H"]),
                "phi_s": m(lambda y: y["E_pi_phi_s"]), "Phi": m(lambda y: y["E_pi_Phi"]),
                "TM": m(lambda y: y["mass_TRUE_MACRO_strict"]),
                **{k.lower(): m(lambda y, k=k: y["complex_mass"].get(k, 0.0)) for k in ("WSC", "WC", "WS", "SC")},
                "singletons": m(lambda y: sum(y["complex_mass"].get(k, 0.0) for k in SING)),
                "none": m(lambda y: y["complex_mass"].get("_empty", 0.0)),
            }
    per_gate = {}
    for reg in REGIMES:
        for g in GATES:
            per_gate[f"{reg}:{g}"] = {str(kv): {
                "align": R[(reg, g, kv)]["P_W_eq_C"],
                "aW": R[(reg, g, kv)]["actual_share_W"], "aS": R[(reg, g, kv)]["actual_share_S"],
                "aC": R[(reg, g, kv)]["actual_share_C"], "aH": R[(reg, g, kv)]["actual_share_H"],
                "phi_s": R[(reg, g, kv)]["E_pi_phi_s"], "Phi": R[(reg, g, kv)]["E_pi_Phi"],
                "TM": R[(reg, g, kv)]["mass_TRUE_MACRO_strict"],
                **{k.lower(): R[(reg, g, kv)]["complex_mass"].get(k, 0.0) for k in ("WSC", "WC", "WS", "SC", "S")},
                "none": R[(reg, g, kv)]["complex_mass"].get("_empty", 0.0),
                "cm": R[(reg, g, kv)]["cm_minimal"],
                "dom": R[(reg, g, kv)]["dominant_complex"][0]} for kv in KS}
    k0_identical = all(
        R[(REGIMES[0], g, 0.0)]["E_pi_phi_s"] == R[(reg, g, 0.0)]["E_pi_phi_s"]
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
        "k0_identical_across_regimes": k0_identical,
        "means": means,
        "per_gate": per_gate,
    }


if __name__ == "__main__":
    print(json.dumps(summarize(), indent=2))
