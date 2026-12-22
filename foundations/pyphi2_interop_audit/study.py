"""Verify and summarize PyPhi 2.0 interoperability and performance benchmark artifacts."""
from __future__ import annotations

import json
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
RESULTS = HERE / "results"


def load_artifact() -> dict:
    return json.loads((RESULTS / "pyphi2_interop_and_performance_benchmark.json").read_text(encoding="utf-8"))


def summarize() -> dict:
    d = load_artifact()
    return {
        "relations_roundtrip": d["serialization_benchmark"]["relations_count"],
        "roundtrip_s": d["serialization_benchmark"]["roundtrip_elapsed_s"],
        "d0_to_d1_automorphisms": [
            d["automorphism_group_verification"]["d0_majority_ring_n5"]["order"],
            d["automorphism_group_verification"]["d1_majority_ring_n5"]["order"],
        ],
        "corpus_forms_audited": d["legacy_api_and_corpus_parity"]["corpus_forms_audited"],
        "stationary_parity_rho": d["legacy_api_and_corpus_parity"]["stationary_2023_vs_2026_spearman_all25"],
    }


if __name__ == "__main__":
    print(json.dumps(summarize(), indent=2))
