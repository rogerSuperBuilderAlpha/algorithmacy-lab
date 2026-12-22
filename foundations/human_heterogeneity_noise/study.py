"""Verify and summarize the Wave 122 human heterogeneity and noise study."""
from __future__ import annotations

import json
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
RESULTS = HERE / "results"


def load_artifact() -> dict:
    return json.loads((RESULTS / "summary.json").read_text(encoding="utf-8"))


def summarize() -> dict:
    d = load_artifact()
    R = {(r["sweep"], r["triad"], r["noise"]): r for r in d["rows"]}
    A = [r for r in d["rows"] if r["sweep"] == "A"]
    return {
        "formalism": d["formalism"],
        "n_rows": len(d["rows"]),
        "n_sweep_A": len(A),
        "n_sweep_B": sum(r["sweep"] == "B" for r in d["rows"]),
        "n_issues": len(d["issues"]),
        "and_A_never_100_TM": max(r["mass_TRUE_MACRO_strict"] for r in A if r["triad"] == "AND") < 0.5,
        "maj_A_TM_at_coin_flip": R[("A", "MAJ", 0.5)]["mass_TRUE_MACRO_strict"],
        "lost_alpha_C_flows_to_W_in_AND": (R[("A", "AND", 0.5)]["actual_share_W"] - R[("A", "AND", 0.01)]["actual_share_W"])
        > (R[("A", "AND", 0.5)]["actual_share_S"] - R[("A", "AND", 0.01)]["actual_share_S"]),
        "maj_A_CG_star_at_high_noise": R[("A", "MAJ", 0.45)]["CG_star"],
        "phi_s_resonance_B": all(
            max(R[("B", t, e)]["E_pi_phi_s"] for e in (0.05, 0.15, 0.30)) > max(R[("B", t, 0.01)]["E_pi_phi_s"], R[("B", t, 0.45)]["E_pi_phi_s"])
            for t in ("ORACY", "XOR", "MAJ", "AND")),
        "xor_B_TM_constant": len({R[("B", "XOR", e)]["mass_TRUE_MACRO_strict"] for e in (0.01, 0.05, 0.15, 0.30, 0.45)}) == 1,
        "n_full_cm_differences": len(d["full_cm_vs_minimal_cm_differences"]),
    }


if __name__ == "__main__":
    print(json.dumps(summarize(), indent=2))
