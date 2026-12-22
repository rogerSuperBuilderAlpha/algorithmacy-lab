"""Summarize the Wave 124 counterfactual accountability study."""
from __future__ import annotations

import json
import pathlib

HERE = pathlib.Path(__file__).resolve().parent


def load_artifact() -> dict:
    return json.loads((HERE / "results" / "summary.json").read_text(encoding="utf-8"))


def summarize() -> dict:
    d = load_artifact()
    rows = {(r["triad"], r["eps"]): r for r in d["systems"]}
    C = d["correlations"]
    rgi = lambda k: rows[k]["actual_minimal_cm"]["all"]["RGI"]
    return {
        "n_systems": len(rows),
        "spearman_tm_rgi": C["TM_strict_vs_RGI"]["spearman"],
        "pearson_tm_rgi": C["TM_strict_vs_RGI"]["pearson"],
        "literacy_rgi_005": rgi(("literacy_moderator", 0.05)),
        "xor_rgi_005": rgi(("XOR", 0.05)),
        "oracy_rgi_max": max(rgi(("oracy_ring", e)) for e in (0.01, 0.05, 0.15)),
        "and_rgi_increases_with_noise": rgi(("AND", 0.01)) < rgi(("AND", 0.05)) < rgi(("AND", 0.15)),
        "pearl_shapley_spearman_S": C["agreement_pearl_vs_shapley_S"]["spearman"],
        "actual_pearl_spearman_S": C["agreement_actualSingleton_vs_pearl_S"]["spearman"],
        "and_pearl_S_share": rows[("AND", 0.05)]["pearl_share"][1],
        "xor_tm_001": rows[("XOR", 0.01)]["pi_TM_strict"],
        "cm_audit_max_diff": max(max(x["RGI_abs_diff"], x["cause_alpha_total_abs_diff"], x["max_share_abs_diff"]) for x in d["cm_audit"]),
        "n_issues": len(d["issues"]),
    }


if __name__ == "__main__":
    print(json.dumps(summarize(), indent=2))
