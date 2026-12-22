"""Summarize the Wave 120 Hirschman exit / voice / loyalty study."""
from __future__ import annotations

import json
import pathlib

HERE = pathlib.Path(__file__).resolve().parent


def load_artifact() -> dict:
    return json.loads((HERE / "results" / "summary.json").read_text(encoding="utf-8"))


def summarize() -> dict:
    d = load_artifact()
    A = {(r["triad"], r["param"]): r for r in d["mode_A_unilateral_exit"]}
    B = {(r["triad"], r["param"]): r for r in d["mode_B_bilateral_exit"]}
    C = {(r["triad"], r["param"]): r for r in d["mode_C_voice"]}
    th = d["thresholds"]
    return {
        "n_A": len(A), "n_B": len(B), "n_C": len(C),
        "n_issues": len(d["issues"]),
        "oracy_baseline_tm": A[("oracy_ring", 0.0)]["pi_TM_strict"],
        "oracy_unilateral_peak_tm": th["mode_A_thresholds_strict"]["oracy_ring"]["peak_value"],
        "literacy_unilateral_peak_tm": th["mode_A_thresholds_strict"]["literacy_moderator"]["peak_value"],
        "maj_unilateral_full_exit_tm": A[("MAJ", 1.0)]["pi_TM_strict"],
        "xor_bilateral_zero_at": th["mode_B_thresholds_strict"]["XOR"]["first_param_TM_zero"],
        "and_unilateral_zero_at": th["mode_A_thresholds_strict"]["AND"]["first_param_TM_zero"],
        "and_voice_025_tm": C[("AND", 0.25)]["pi_TM_strict"],
        "and_exit_025_tm": B[("AND", 0.25)]["pi_TM_strict"],
        "voice_zero_only_at_1": all(th["mode_C_thresholds_strict"][g]["first_param_TM_zero"] == 1.0 for g in ("AND", "XOR", "MAJ", "W_AND_NOT_C")),
        "and_baseline_tm_strict": A[("AND", 0.0)]["pi_TM_strict"],
        "xor_baseline_tm": A[("XOR", 0.0)]["pi_TM_strict"],
    }


if __name__ == "__main__":
    print(json.dumps(summarize(), indent=2))
