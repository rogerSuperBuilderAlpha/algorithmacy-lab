"""Verify and summarize the Wave 150 strategic gaming study."""
from __future__ import annotations

import json
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
RESULTS = HERE / "results"
GATES = ("LITERACY", "AND", "OR", "XOR", "MAJ")


def load_artifact() -> dict:
    return json.loads((RESULTS / "summary.json").read_text(encoding="utf-8"))


def summarize() -> dict:
    d = load_artifact()
    R = {(r["regime"], r["gate"], r["g"]): r for r in d["rows"]}
    uni = {g: {"aW_g1": R[("UNILATERAL_GOODHART_BIAS", g, 1.0)]["actual_share_W"],
               "aC_g1": R[("UNILATERAL_GOODHART_BIAS", g, 1.0)]["actual_share_C"],
               "aS_g1": R[("UNILATERAL_GOODHART_BIAS", g, 1.0)]["actual_share_S"]} for g in GATES}
    bil_g1 = {g: {"phi_s": R[("BILATERAL_METRIC_INFLATION", g, 1.0)]["E_pi_phi_s"],
                  "Phi": R[("BILATERAL_METRIC_INFLATION", g, 1.0)]["E_pi_Phi"],
                  "TM": R[("BILATERAL_METRIC_INFLATION", g, 1.0)]["mass_TRUE_MACRO_strict"],
                  "aS": R[("BILATERAL_METRIC_INFLATION", g, 1.0)]["actual_share_S"]} for g in GATES}
    adv = {str(g): {"aS": round(sum(R[("ADVERSARIAL_COUNTER_GAMING", x, g)]["actual_share_S"] for x in GATES) / 5, 4),
                    "TM": round(sum(R[("ADVERSARIAL_COUNTER_GAMING", x, g)]["mass_TRUE_MACRO_strict"] for x in GATES) / 5, 4)}
           for g in (0.0, 0.5, 0.75, 1.0)}
    return {
        "formalism": d["formalism"],
        "n_rows": len(d["rows"]),
        "n_issues": len(d["issues"]),
        "n_warnings": len(d["warnings"]),
        "max_stationary_residual": max(r["stationary_residual"] for r in d["rows"]),
        "g0_identical_across_regimes": all(
            len({(r["E_pi_phi_s"], r["actual_share_S"]) for r in d["rows"] if r["g"] == 0.0 and r["gate"] == g}) == 1 for g in GATES),
        "cm_flag_systems": [[f["regime"], f["gate"], f["g"]] for f in d["full_cm_vs_minimal_cm_differences"]],
        "cm_flags_phi_s_unchanged": all(f["max_abs_delta_phi_s"] == 0 for f in d["full_cm_vs_minimal_cm_differences"]),
        "unilateral": uni,
        "bilateral_g1": bil_g1,
        "adversarial_means": adv,
    }


if __name__ == "__main__":
    print(json.dumps(summarize(), indent=2))
