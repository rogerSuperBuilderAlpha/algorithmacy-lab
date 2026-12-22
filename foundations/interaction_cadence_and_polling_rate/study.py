"""Verify and summarize the Wave 147 interaction cadence study."""
from __future__ import annotations

import json
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
RESULTS = HERE / "results"
REGIMES = ("HUMAN_POLLING_CADENCE", "ALGO_INGESTION_CADENCE", "SYNCHRONIZED_SLOW_CADENCE")
FS = (0.05, 0.1, 0.25, 0.5, 0.75, 1.0)


def load_artifact() -> dict:
    return json.loads((RESULTS / "summary.json").read_text(encoding="utf-8"))


def summarize() -> dict:
    d = load_artifact()
    means = {}
    for rg in REGIMES:
        for f in FS:
            sel = [r for r in d["rows"] if r["regime"] == rg and r["f"] == f]
            n = len(sel)
            means[f"{rg}|{f}"] = {
                "alpha_S": round(sum(r["actual_share_S"] for r in sel) / n, 4),
                "phi_s": round(sum(r["E_pi_phi_s"] for r in sel) / n, 5),
                "Phi": round(sum(r["E_pi_Phi"] for r in sel) / n, 4),
                "TM_strict": round(sum(r["mass_TRUE_MACRO_strict"] for r in sel) / n, 4),
            }
    f005 = [r for r in d["rows"] if r["f"] == 0.05]
    return {
        "formalism": d["formalism"],
        "n_rows": len(d["rows"]),
        "n_issues": len(d["issues"]),
        "n_warnings": len(d["warnings"]),
        "max_stationary_residual": max(r["stationary_residual"] for r in d["rows"]),
        "max_stationary_residual_f005": max(r["stationary_residual"] for r in f005),
        "TM_strict_zero_all_f005": all(r["mass_TRUE_MACRO_strict"] == 0 for r in f005),
        "cm_flag_systems": [[f["regime"], f["gate"], f["f"]] for f in d["full_cm_vs_minimal_cm_differences"]],
        "cm_flags_phi_s_unchanged": all(f["max_abs_delta_phi_s"] == 0 for f in d["full_cm_vs_minimal_cm_differences"]),
        "f1_identical_across_regimes": all(
            len({(r["E_pi_phi_s"], r["actual_share_S"], r["mass_TRUE_MACRO_strict"]) for r in d["rows"] if r["f"] == 1.0 and r["gate"] == g}) == 1
            for g in ("LITERACY", "AND", "OR", "XOR", "MAJ")),
        "means": means,
    }


if __name__ == "__main__":
    print(json.dumps(summarize(), indent=2))
