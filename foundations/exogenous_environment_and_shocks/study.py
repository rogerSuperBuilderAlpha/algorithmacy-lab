"""Verify and summarize the Wave 144 exogenous environment study."""
from __future__ import annotations

import json
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
RESULTS = HERE / "results"
ARCHS = ("SHARED_WORLD", "ALGO_GATEKEEPER", "ASYMMETRIC_SENSOR", "PERFORMATIVE_LOOP")


def load_artifact() -> dict:
    return json.loads((RESULTS / "summary.json").read_text(encoding="utf-8"))


def summarize() -> dict:
    d = load_artifact()
    means = {}
    for a in ARCHS:
        for w in (0.1, 0.4, 0.8):
            sel = [r for r in d["rows"] if r["architecture"] == a and r["w"] == w]
            n = len(sel)
            means[f"{a}|{w}"] = {
                "alpha_S": round(sum(r["actual_share_S"] for r in sel) / n, 4),
                "alpha_H": round(sum(r["actual_share_H"] for r in sel) / n, 4),
                "P_W_eq_E": round(sum(r["P_W_eq_E"] for r in sel) / n, 4),
                "P_C_eq_E": round(sum(r["P_C_eq_E"] for r in sel) / n, 4),
                "S_in_complex": round(sum(r["complex_mass"]["_S_in_some_complex"] for r in sel) / n, 4),
                "ES": round(sum(r["complex_mass"].get("ES", 0.0) for r in sel) / n, 4),
            }
    return {
        "formalism": d["formalism"],
        "n_rows": len(d["rows"]),
        "n_issues": len(d["issues"]),
        "max_stationary_residual": max(r["stationary_residual"] for r in d["rows"]),
        "max_EWSC_mass": max(r["complex_mass"]["EWSC"] for r in d["rows"]),
        "max_EWC_mass": max(r["complex_mass"]["EWC"] for r in d["rows"]),
        "cm_flag_systems": [[f["architecture"], f["gate"], f["w"]] for f in d["full_cm_vs_minimal_cm_differences"]],
        "cm_flags_phi_s_unchanged": all(f["max_abs_delta_phi_s"] == 0 for f in d["full_cm_vs_minimal_cm_differences"]),
        "means": means,
    }


if __name__ == "__main__":
    print(json.dumps(summarize(), indent=2))
