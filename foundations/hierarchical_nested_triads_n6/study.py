"""Verify and summarize the Wave 99A n=6 Hierarchical Composition of Triads study."""
from __future__ import annotations

import json
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
RESULTS = HERE / "results"


def load_artifact() -> dict:
    return json.loads((RESULTS / "summary.json").read_text(encoding="utf-8"))


def summarize() -> dict:
    d = load_artifact()
    by = {(r["architecture"], r["eps"]): r for r in d["rows"]}
    return {
        "n_rows": len(d["rows"]),
        "isolated_005_zero_unified": by[("two_isolated_triads_xor", 0.05)]["mass_unified_n6"] == 0.0,
        "isolated_005_modular_mass": by[("two_isolated_triads_xor", 0.05)]["mass_modular_subcomplex"],
        "human_bridge_005_big_phi": by[("bridged_triads_human_link", 0.05)]["E_pi_big_phi"],
        "human_bridge_010_lift": by[("bridged_triads_human_link", 0.10)]["macro_over_micro"],
        "algo_xor_005_unified_mass": by[("bridged_triads_algo_link_xor", 0.05)]["mass_unified_n6"],
        "algo_xor_005_pi_TM": by[("bridged_triads_algo_link_xor", 0.05)]["mass_TRUE_MACRO"],
        "algo_maj_zero_unified": (
            by[("bridged_triads_algo_link_maj", 0.05)]["mass_unified_n6"] == 0.0
            and by[("bridged_triads_algo_link_maj", 0.10)]["mass_unified_n6"] == 0.0
        ),
        "nested_005_unified_mass": by[("nested_meta_triad_xor", 0.05)]["mass_unified_n6"],
        "nested_005_pi_TM": by[("nested_meta_triad_xor", 0.05)]["mass_TRUE_MACRO"],
        "nested_010_unified_mass": by[("nested_meta_triad_xor", 0.10)]["mass_unified_n6"],
    }


if __name__ == "__main__":
    print(json.dumps(summarize(), indent=2))
