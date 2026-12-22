"""Verify and summarize n=5 perceptual-order hierarchy and symmetry-breaking rescue artifacts."""
from __future__ import annotations

import json
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
RESULTS = HERE / "results"


def load_artifacts() -> tuple[dict, dict]:
    rescue = json.loads((RESULTS / "n5_pareto_and_symmetry_rescue.json").read_text(encoding="utf-8"))
    hier = json.loads((RESULTS / "perceptual_order_hierarchy_and_k_seq.json").read_text(encoding="utf-8"))
    return rescue, hier


def summarize() -> dict:
    rescue, hier = load_artifacts()
    fits = rescue["world_bias_linear_polarity_fits"]
    min_r2 = min(float(v["r2"]) for v in fits.values())
    mat = {r["form"]: r for r in hier["order_hierarchy_matrix_abs_peak"]}
    auts = {r["form"]: r["aut_order"] for r in hier["automorphism_and_serialize"]}
    return {
        "linear_polarity_min_r2": min_r2,
        "record_m_in_p0_015": rescue["world_bias_record_p0_015_tau1"],
        "d0_even_order_only": (
            mat["d0_majority_ring_n5"]["order1_mean"] == 0.0
            and mat["d0_majority_ring_n5"]["order2_corr"] > 1.5
            and mat["d0_majority_ring_n5"]["order3_parity"] == 0.0
        ),
        "ring_xor_all_order_blind": (
            mat["ring_xor_n5"]["order1_mean"] == 0.0
            and mat["ring_xor_n5"]["order2_corr"] == 0.0
            and mat["ring_xor_n5"]["order3_parity"] == 0.0
        ),
        "aut_collapse": f"{auts['d0_majority_ring_n5']}->{auts['d1_majority_ring_n5']}",
    }


if __name__ == "__main__":
    print(json.dumps(summarize(), indent=2))
