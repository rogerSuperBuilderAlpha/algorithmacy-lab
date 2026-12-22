"""Verify and summarize the Wave 159 adversarial prompt injection and capture study."""
from __future__ import annotations

import json
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
RESULTS = HERE / "results"
GATES = ("LITERACY", "AND", "OR", "XOR", "MAJ")
CS = (0.0, 0.2, 0.4, 0.6, 0.8, 1.0)
REGIMES = ("UNILATERAL_CAPTURE_BY_W", "CONSTANT_INJECTION_HIJACK", "INVERSION_POISONING")


def load_artifact() -> dict:
    return json.loads((RESULTS / "summary.json").read_text(encoding="utf-8"))


def summarize() -> dict:
    d = load_artifact()
    R = {(r["regime"], r["gate"], r["c"]): r for r in d["rows"]}
    means = {}
    for reg in REGIMES:
        for cv in CS:
            g = [R[(reg, x, cv)] for x in GATES]
            m = lambda f: round(sum(f(x) for x in g) / len(g), 6)
            means[f"{reg}@{cv}"] = {
                "aW": m(lambda x: x["actual_share_W"]),
                "aS": m(lambda x: x["actual_share_S"]),
                "aC": m(lambda x: x["actual_share_C"]),
                "phi_s": m(lambda x: x["E_pi_phi_s"]),
                "Phi": m(lambda x: x["E_pi_Phi"]),
                "TM": m(lambda x: x["mass_TRUE_MACRO_strict"]),
            }
    inv = {g: {str(cv): {"phi_s": R[("INVERSION_POISONING", g, cv)]["E_pi_phi_s"],
                         "TM": R[("INVERSION_POISONING", g, cv)]["mass_TRUE_MACRO_strict"]} for cv in (0.0, 0.4, 0.6, 1.0)} for g in GATES}
    const1 = {g: {"aS": R[("CONSTANT_INJECTION_HIJACK", g, 1.0)]["actual_share_S"],
                  "phi_s": R[("CONSTANT_INJECTION_HIJACK", g, 1.0)]["E_pi_phi_s"],
                  "Phi": R[("CONSTANT_INJECTION_HIJACK", g, 1.0)]["E_pi_Phi"],
                  "cm": R[("CONSTANT_INJECTION_HIJACK", g, 1.0)]["cm_minimal"]} for g in GATES}
    return {
        "formalism": d["formalism"],
        "n_rows": len(d["rows"]),
        "n_issues": len(d["issues"]),
        "n_warnings": len(d["warnings"]),
        "n_nonfinite": sum(r["n_nonfinite"] for r in d["rows"]),
        "max_stationary_residual": max(r["stationary_residual"] for r in d["rows"]),
        "c0_identical": all(len({(R[(reg, g, 0.0)]["E_pi_phi_s"], R[(reg, g, 0.0)]["actual_share_S"]) for reg in REGIMES}) == 1 for g in GATES),
        "cm_flags": [[f["regime"], f["gate"], f["c"]] for f in d["full_cm_vs_minimal_cm_differences"]],
        "cm_flags_phi_s_unchanged": all(f["max_abs_delta_phi_s"] == 0 for f in d["full_cm_vs_minimal_cm_differences"]),
        "means": means,
        "inversion": inv,
        "constant_c1": const1,
    }


if __name__ == "__main__":
    print(json.dumps(summarize(), indent=2))
