"""Verify and summarize n=5 stationary macro-resurrection atlas and critical threshold artifacts."""
from __future__ import annotations

import json
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
RESULTS = HERE / "results"


def load_artifact() -> dict:
    return json.loads((RESULTS / "n5_stationary_macro_resurrection_atlas.json").read_text(encoding="utf-8"))


def summarize() -> dict:
    d = load_artifact()
    by_key = {(c["form"], c["eps"]): c for c in d["stationary_32state_atlas"]}
    return {
        "eps_c_bracket": [d["critical_threshold_hierarchy_and_n5_11111"]["eps_c_lower"], d["critical_threshold_hierarchy_and_n5_11111"]["eps_c_upper"]],
        "hierarchy_de_morgan_exact_005": by_key[("hierarchy_and_n5", 0.05)]["stationary_emergence_ratio"] == by_key[("hierarchy_or_n5", 0.05)]["stationary_emergence_ratio"],
        "hierarchy_ratio_005": by_key[("hierarchy_and_n5", 0.05)]["stationary_emergence_ratio"],
        "star_hub_resurrections_005": by_key[("star_hub_and_n5", 0.05)]["n_infinite_resurrection"],
        "majority_ring_tm_005_to_010": [by_key[("majority_ring_n5", 0.05)]["n_TRUE_MACRO"], by_key[("majority_ring_n5", 0.10)]["n_TRUE_MACRO"]],
    }


if __name__ == "__main__":
    print(json.dumps(summarize(), indent=2))
