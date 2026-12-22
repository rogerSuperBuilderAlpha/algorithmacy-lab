"""Summarize the Wave 128 information bottleneck compression study."""
from __future__ import annotations

import json
import pathlib

HERE = pathlib.Path(__file__).resolve().parent


def load_artifact() -> dict:
    return json.loads((HERE / "results" / "summary.json").read_text(encoding="utf-8"))


def summarize() -> dict:
    d = load_artifact()
    rows = {(r["rule"], r["eps"]): r for r in d["systems"]}
    C = d["correlations"]
    return {
        "n_systems": len(rows),
        "n_binary": sum(1 for r in d["systems"] if r["part"] == "A"),
        "n_ternary": sum(1 for r in d["systems"] if r["part"] == "B"),
        "n_issues": len(d["issues"]),
        "spearman_I_phi_all": C["all_30"]["I_vs_E_pi_phi_s"]["spearman"],
        "spearman_I_Phi_all": C["all_30"]["I_vs_E_pi_Phi"]["spearman"],
        "spearman_I_phi_binary": C["binary_18"]["I_vs_E_pi_phi_s"]["spearman"],
        "mod2_I_005": rows[("MOD2_PARITY", 0.05)]["I_Sp_WC"],
        "mod3_I_005": rows[("MOD3_SUM", 0.05)]["I_Sp_WC"],
        "mod2_phi_005": rows[("MOD2_PARITY", 0.05)]["E_pi_phi_s"],
        "mod3_phi_005": rows[("MOD3_SUM", 0.05)]["E_pi_phi_s"],
        "rank_gt_phi_zero": all(rows[("RANK_GT", e)]["E_pi_phi_s"] == 0.0 for e in (0.02, 0.05, 0.15)),
        "binary_mean_I_005": d["binary_vs_ternary_means"]["0.05"]["I_Sp_WC"]["binary_mean"],
        "ternary_mean_I_005": d["binary_vs_ternary_means"]["0.05"]["I_Sp_WC"]["ternary_mean"],
        "actual_failures": sum(r["actual_failures"] for r in d["systems"]),
    }


if __name__ == "__main__":
    print(json.dumps(summarize(), indent=2))
