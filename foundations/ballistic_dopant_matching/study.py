"""Verify and summarize ballistic dopant-arrival, polarity law, and IID sequence matching artifacts."""
from __future__ import annotations

import json
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
RESULTS = HERE / "results"


def load_artifact() -> dict:
    return json.loads((RESULTS / "ballistic_dopant_and_sequence_matching_summary.json").read_text(encoding="utf-8"))


def summarize() -> dict:
    d = load_artifact()
    return {
        "d1_E_pi_Phi": d["single_node_and_doping_pareto_breakout"]["d1_majority_ring_n5"]["E_pi_Phi"],
        "d1_record_M_in": d["exact_linear_polarity_law"]["record_M_in_p015_tau1"],
        "polarity_r2": d["exact_linear_polarity_law"]["r_squared"],
        "d0_k4_penalty": d["iid_sequence_anti_matching_penalty"]["d0_majority_ring_n5_k1_to_k4"]["k4"],
        "d1_zero_crossing_k": d["iid_sequence_anti_matching_penalty"]["d1_zero_crossing_k"],
        "automorphism_collapse": f"{d['automorphism_collapse_and_serialization']['d0_automorphisms']}->{d['automorphism_collapse_and_serialization']['d1_automorphisms']}",
    }


if __name__ == "__main__":
    print(json.dumps(summarize(), indent=2))
