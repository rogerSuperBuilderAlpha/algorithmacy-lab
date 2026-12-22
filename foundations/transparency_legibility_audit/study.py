"""Verify and summarize the Wave 141 transparency / legibility audit."""
from __future__ import annotations

import json
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
RESULTS = HERE / "results"
INTERV = ("PASSIVE_EXPLAINER", "DISAGREEMENT_AUDITOR", "OVERRIDE_ON_CONFLICT", "PEER_TRANSPARENCY")


def load_artifact() -> dict:
    return json.loads((RESULTS / "summary.json").read_text(encoding="utf-8"))


def summarize() -> dict:
    d = load_artifact()
    means = {}
    for iv in INTERV:
        for a in (0.0, 0.3, 0.7):
            sel = [r for r in d["rows"] if r["intervention"] == iv and r["a"] == a]
            n = len(sel)
            means[f"{iv}|{a}"] = {
                "alpha_H": round(sum(r["actual_share_H"] for r in sel) / n, 4),
                "alpha_S": round(sum(r["actual_share_S"] for r in sel) / n, 4),
                "alpha_E": round(sum(r["actual_share_E"] for r in sel) / n, 4),
                "alpha_S_plus_E": round(sum(r["actual_share_S_plus_E"] for r in sel) / n, 4),
                "S_in_complex": round(sum(r["complex_mass"]["S_in_some_complex"] for r in sel) / n, 4),
                "WEC": round(sum(r["complex_mass"]["explainer_triad_WEC"] for r in sel) / n, 4),
            }
    return {
        "formalism": d["formalism"],
        "n_rows": len(d["rows"]),
        "n_issues": len(d["issues"]),
        "max_stationary_residual": max(r["stationary_residual"] for r in d["rows"]),
        "max_human_only_WC_mass": max(r["complex_mass"]["human_only_WC"] for r in d["rows"]),
        "cm_flag_systems": [[f["intervention"], f["gate"], f["a"]] for f in d["full_cm_vs_minimal_cm_differences"]],
        "cm_flags_phi_s_unchanged": all(f["max_abs_delta_phi_s"] == 0 for f in d["full_cm_vs_minimal_cm_differences"]),
        "means": means,
    }


if __name__ == "__main__":
    print(json.dumps(summarize(), indent=2))
