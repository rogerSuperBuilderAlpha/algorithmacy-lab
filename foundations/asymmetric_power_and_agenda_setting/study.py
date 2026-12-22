"""Summarize the Wave 143 asymmetric power and agenda-setting study."""
from __future__ import annotations

import json
import pathlib

HERE = pathlib.Path(__file__).resolve().parent


def load_artifact() -> dict:
    return json.loads((HERE / "results" / "summary.json").read_text(encoding="utf-8"))


def get(rows, gate, regime, p):
    return [r for r in rows if r["gate"] == gate and r["regime"] == regime and r["p"] == p][0]


def summarize() -> dict:
    d = load_artifact()
    rows = d["systems"]
    ib = get(rows, "XOR", "INPUT_BIAS", 1.0)
    return {
        "n_systems": len(rows),
        "n_issues": len(d["issues"]),
        "input_bias_p1_tm": {g: get(rows, g, "INPUT_BIAS", 1.0)["pi_TM_strict"] for g in d["gates"]},
        "input_bias_p1_alpha": (ib["alpha_M"], ib["alpha_S"], ib["alpha_W"]),
        "input_bias_p025_tm": {g: get(rows, g, "INPUT_BIAS", 0.25)["pi_TM_strict"] for g in d["gates"]},
        "compliance_p1_tm": {g: get(rows, g, "COMPLIANCE_ASYMMETRY", 1.0)["pi_TM_strict"] for g in d["gates"]},
        "dual_tm": {g: [get(rows, g, "DUAL_CHANNEL_BOSS", p)["pi_TM_strict"] for p in d["p_levels"]] for g in d["gates"]},
        "dual_p1_complex": {g: get(rows, g, "DUAL_CHANNEL_BOSS", 1.0)["dominant_complex"] for g in d["gates"]},
        "cm_phi_s_changed": sum(1 for s in d["cm_sensitivity_p1"] if abs(s["diff_phi_s"]) > 1e-9),
        "cm_Phi_changed": sum(1 for s in d["cm_sensitivity_p1"] if abs(s["diff_Phi"]) > 1e-9),
    }


if __name__ == "__main__":
    print(json.dumps(summarize(), indent=2))
