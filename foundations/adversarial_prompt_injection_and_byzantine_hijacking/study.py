"""Verify and summarize the Wave 174 adversarial prompt injection and Byzantine hijacking study."""
from __future__ import annotations

import json
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
RESULTS = HERE / "results"
GATES = ("LITERACY", "MAJORITY", "XOR", "COOPTIVE", "AND")
AS = (0.0, 0.2, 0.4, 0.6, 0.8, 1.0)
REGIMES = ("output_hijack_constant", "targeted_inversion_byzantine", "asymmetric_split_spoofing")
SING = ("W", "S", "C")


def load_artifact() -> dict:
    return json.loads((RESULTS / "summary.json").read_text(encoding="utf-8"))


def summarize() -> dict:
    d = load_artifact()
    R = {(r["regime"], r["gate"], r["a"]): r for r in d["rows"]}
    means = {}
    for reg in REGIMES:
        for av in AS:
            g = [R[(reg, k, av)] for k in GATES]
            m = lambda f: round(sum(f(y) for y in g) / len(g), 6)
            means[f"{reg}@{av}"] = {
                "align": m(lambda y: y["P_W_eq_C"]), "pW1": m(lambda y: y["P_W_eq_1"]), "pC1": m(lambda y: y["P_C_eq_1"]),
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
            per_gate[f"{reg}:{g}"] = {str(av): {
                "align": R[(reg, g, av)]["P_W_eq_C"], "pW1": R[(reg, g, av)]["P_W_eq_1"], "pC1": R[(reg, g, av)]["P_C_eq_1"],
                "aW": R[(reg, g, av)]["actual_share_W"], "aS": R[(reg, g, av)]["actual_share_S"],
                "aC": R[(reg, g, av)]["actual_share_C"], "aH": R[(reg, g, av)]["actual_share_H"],
                "phi_s": R[(reg, g, av)]["E_pi_phi_s"], "Phi": R[(reg, g, av)]["E_pi_Phi"],
                "TM": R[(reg, g, av)]["mass_TRUE_MACRO_strict"],
                **{k.lower(): R[(reg, g, av)]["complex_mass"].get(k, 0.0) for k in ("WSC", "WC", "WS", "SC", "S")},
                "none": R[(reg, g, av)]["complex_mass"].get("_empty", 0.0),
                "cm": R[(reg, g, av)]["cm_minimal"],
                "dom": R[(reg, g, av)]["dominant_complex"][0]} for av in AS}
    a0_identical = all(
        R[(REGIMES[0], g, 0.0)]["E_pi_phi_s"] == R[(reg, g, 0.0)]["E_pi_phi_s"]
        and R[(REGIMES[0], g, 0.0)]["actual_share_S"] == R[(reg, g, 0.0)]["actual_share_S"]
        for reg in REGIMES for g in GATES)
    hijack_a1_identical = all(
        R[("output_hijack_constant", g, 1.0)]["E_pi_Phi"] == R[("output_hijack_constant", GATES[0], 1.0)]["E_pi_Phi"]
        for g in GATES)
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
        "a0_identical_across_regimes": a0_identical,
        "hijack_a1_identical_across_gates": hijack_a1_identical,
        "means": means,
        "per_gate": per_gate,
    }


if __name__ == "__main__":
    print(json.dumps(summarize(), indent=2))
