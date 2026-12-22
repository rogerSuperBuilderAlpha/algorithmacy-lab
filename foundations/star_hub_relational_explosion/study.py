"""Verify and summarize Star-Hub n=3..7 relational law and 4-metric bandwidth ladder."""
from __future__ import annotations

import json
import math
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
RESULTS = HERE / "results"


def load_artifacts() -> tuple[dict, dict]:
    law = json.loads((RESULTS / "star_hub_n3_to_n7_law.json").read_text(encoding="utf-8"))
    ladder = json.loads((RESULTS / "star_hub_4metric_bandwidth_ladder.json").read_text(encoding="utf-8"))
    return law, ladder


def verify_combinatorial_law(law: dict) -> bool:
    for row in law["verified_ladder"]:
        n = int(row["n"])
        if row["n_distinctions"] != 2 ** (n - 1):
            return False
        if row["n_relations"] != 2 ** (2 ** (n - 1) - 1):
            return False
        if row["ratio_r_over_d"] != 2 ** (2 ** (n - 1) - n):
            return False
        if row["aut_order"] != math.factorial(n - 1):
            return False
    return True


def summarize() -> dict:
    law, ladder = load_artifacts()
    rows = ladder["rows"]
    return {
        "combinatorial_law_exact": verify_combinatorial_law(law),
        "n7_relations": law["verified_ladder"][-1]["n_relations"],
        "big_phi_fold_k8_vs_k2": round(rows[-1]["e_big_phi"] / rows[0]["e_big_phi"], 2),
        "alpha_fold_k8_vs_k2": round(rows[-1]["e_sum_alpha"] / rows[0]["e_sum_alpha"], 2),
        "peak_m_in_kh4": rows[2]["peak_m_in"],
    }


if __name__ == "__main__":
    print(json.dumps(summarize(), indent=2))
