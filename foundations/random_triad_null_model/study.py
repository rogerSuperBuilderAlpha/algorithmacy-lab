"""Summarize the Wave 135 random triad null model study."""
from __future__ import annotations

import json
import pathlib

HERE = pathlib.Path(__file__).resolve().parent


def load_artifact() -> dict:
    return json.loads((HERE / "results" / "summary.json").read_text(encoding="utf-8"))


def summarize() -> dict:
    d = load_artifact()
    S = d["null_summaries"]
    R = d["canonical_percentile_ranks"]
    return {
        "n_systems": len(d["systems"]),
        "n_random": sum(1 for r in d["systems"] if r["group"] != "CANONICAL"),
        "n_issues": len(d["issues"]),
        "star_pct_tm_positive": S["SHARP_STAR"]["pct_TM_strict_positive"],
        "star_mean_tm": S["SHARP_STAR"]["pi_TM_strict"]["mean"],
        "star_mean_alpha_S": S["SHARP_STAR"]["alpha_S"]["mean"],
        "uniform_mean_alpha_S": S["UNIFORM_DENSE"]["alpha_S"]["mean"],
        "xor_tm_rank_star": R["XOR"]["SHARP_STAR"]["pi_TM_strict"],
        "xor_tm_rank_sharp_dense": R["XOR"]["SHARP_DENSE"]["pi_TM_strict"],
        "xor_phi_rank_uniform": R["XOR"]["UNIFORM_DENSE"]["E_pi_phi_s"],
        "maj_Phi_rank_star": R["MAJ"]["SHARP_STAR"]["E_pi_Phi"],
        "seed": d["seed"],
    }


if __name__ == "__main__":
    print(json.dumps(summarize(), indent=2))
