"""Verify and summarize the Wave 98 ternary (q=3) algorithmic mediation & alphabet-scaling study."""
from __future__ import annotations

import json
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
RESULTS = HERE / "results"


def load_artifact() -> dict:
    return json.loads((RESULTS / "summary.json").read_text(encoding="utf-8"))


def summarize() -> dict:
    d = load_artifact()
    by3 = {(r["architecture"], r["eps"]): r for r in d["ternary_rows"]}
    by2 = {(r["architecture"], r["eps"]): r for r in d["binary_comparison_rows"]}

    return {
        "n_ternary_rows": len(d["ternary_rows"]),
        "n_binary_rows": len(d["binary_comparison_rows"]),
        "formalism": d["formalism"],
        "ternary_literacy_zero_phi_s": all(
            by3[("ternary_literacy_moderator", e)]["E_pi_phi_s"] == 0.0 for e in (0.05, 0.10, 0.15)
        ),
        "ternary_parity_goldilocks_peak_010": (
            by3[("ternary_modular_parity", 0.10)]["E_pi_phi_s"]
            > by3[("ternary_modular_parity", 0.05)]["E_pi_phi_s"]
            and by3[("ternary_modular_parity", 0.10)]["E_pi_phi_s"]
            > by3[("ternary_modular_parity", 0.15)]["E_pi_phi_s"]
        ),
        "median_over_min_phi_s_ratio_005": round(
            by3[("ternary_median_compromise", 0.05)]["E_pi_phi_s"]
            / by3[("ternary_consensus_min", 0.05)]["E_pi_phi_s"],
            3,
        ),
        "consensus_q3_over_q2_phi_s_005": round(
            by3[("ternary_consensus_min", 0.05)]["E_pi_phi_s"]
            / by2[("binary_consensus_and", 0.05)]["E_pi_phi_s"],
            3,
        ),
        "consensus_q3_over_q2_big_phi_005": round(
            by3[("ternary_consensus_min", 0.05)]["E_pi_big_phi"]
            / by2[("binary_consensus_and", 0.05)]["E_pi_big_phi"],
            3,
        ),
        "parity_q3_over_q2_phi_s_010": round(
            by3[("ternary_modular_parity", 0.10)]["E_pi_phi_s"]
            / by2[("binary_modular_xor", 0.10)]["E_pi_phi_s"],
            3,
        ),
        "macro_nonbinary_blocked": (
            d["macro_nonbinary_probe"]["state_with_2"]["status"] == "error"
            and d["macro_nonbinary_probe"]["state_binary_looking"]["status"] == "error"
        ),
    }


if __name__ == "__main__":
    print(json.dumps(summarize(), indent=2))
