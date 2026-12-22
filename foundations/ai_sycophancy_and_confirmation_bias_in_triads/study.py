"""Summarize the Wave 200 AI sycophancy and confirmation bias study."""
from __future__ import annotations

import json
import pathlib

HERE = pathlib.Path(__file__).resolve().parent


def load_artifact() -> dict:
    return json.loads((HERE / "results" / "summary.json").read_text(encoding="utf-8"))


def get(rows, regime, gate, s):
    return [r for r in rows if r["regime"] == regime and r["gate"] == gate and r["s"] == s][0]


def summarize() -> dict:
    d = load_artifact()
    rows = d["systems"]
    su = get(rows, "single_user_sycophancy", "AND", 1.0)
    co = get(rows, "consensus_sycophancy", "XOR", 1.0)
    mu = get(rows, "mutual_flattery_echo_chamber", "MAJORITY", 1.0)
    return {
        "n_systems": len(rows),
        "n_cm_ones": len(d["systems_cm_ones"]),
        "n_issues": len(d["issues"]),
        "max_stationary_residual": d["max_stationary_residual"],
        "baseline_identical": all(b["regimes_identical_at_s0"] for b in d["baseline_s0_check"]),
        "cm_diffs": sum(1 for a in d["cm_audit"] if a["expectation_diffs_ones_minus_minimal"] or a["max_state_phi_s_diff"] > 1e-9
                        or a["max_state_Phi_diff"] > 1e-9 or a["states_with_different_main_complex"]),
        "single_user_s1": (su["alpha_W"], su["alpha_S"], su["alpha_C"]),
        "consensus_s1": (co["alpha_W"], co["alpha_S"], co["alpha_C"]),
        "mutual_s1": (mu["alpha_W"], mu["alpha_S"], mu["alpha_C"]),
        "mutual_s1_WC": {g: get(rows, "mutual_flattery_echo_chamber", g, 1.0)["complex_frequencies"]["WC"] for g in d["gates"]},
        "mutual_s1_WSC": mu["complex_frequencies"]["WSC"],
    }


if __name__ == "__main__":
    print(json.dumps(summarize(), indent=2))
