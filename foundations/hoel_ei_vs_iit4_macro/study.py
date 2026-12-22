"""Summarize the Wave 112 Hoel ΔEI vs IIT 4.0 macro emergence study."""
from __future__ import annotations

import json
import pathlib

HERE = pathlib.Path(__file__).resolve().parent


def load_artifact() -> dict:
    return json.loads((HERE / "results" / "summary.json").read_text(encoding="utf-8"))


def summarize() -> dict:
    d = load_artifact()
    a = {r["system"]: r for r in d["part_a_18_systems"]}
    b = {(r["gate"], r["alpha"]): r for r in d["part_b_dial"]}
    c = {(r["gate"], r["eps"]): r for r in d["part_c_noise"]}
    corr = d["correlations_delta_EI"]
    return {
        "n_systems": len(a),
        "n_hoel_partitions": d["n_hoel_partitions"],
        "n_dial_rows": len(d["part_b_dial"]),
        "n_noise_rows": len(d["part_c_noise"]),
        "literacy_delta_EI": a["literacy_moderator"]["delta_EI"],
        "literacy_tm": a["literacy_moderator"]["pi_TM_valid_systems"],
        "xor_delta_EI": a["XOR"]["delta_EI"],
        "xor_tm": a["XOR"]["pi_TM_valid_systems"],
        "wandnotc_delta_EI": a["W_AND_NOT_C"]["delta_EI"],
        "wandnotc_tm": a["W_AND_NOT_C"]["pi_TM_valid_systems"],
        "max_delta_EI_system": max(a, key=lambda k: a[k]["delta_EI"]),
        "spearman_delta_EI_tm": corr["pi_TM_valid_systems"]["spearman"],
        "pearson_delta_EI_tm": corr["pi_TM_valid_systems"]["pearson"],
        "dial_xor_alpha0_delta_EI": b[("XOR", 0.0)]["delta_EI"],
        "dial_xor_alpha1_tm": b[("XOR", 1.0)]["pi_TM_valid_systems"],
        "xor_noise_all_zero_delta_EI": all(c[("XOR", e)]["delta_EI"] == 0.0 for e in (0.01, 0.05, 0.1, 0.2, 0.3)),
    }


if __name__ == "__main__":
    print(json.dumps(summarize(), indent=2))
