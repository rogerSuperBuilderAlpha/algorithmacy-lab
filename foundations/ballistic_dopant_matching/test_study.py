"""Fast verification tests for foundations/ballistic_dopant_matching."""
from __future__ import annotations

from foundations.ballistic_dopant_matching.study import load_artifact, summarize


def test_dopant_polarity_and_sequence_penalty() -> None:
    s = summarize()
    assert s["d1_E_pi_Phi"] > 3000.0
    assert s["d1_record_M_in"] > 4.2
    assert s["polarity_r2"] == 1.0
    assert s["d0_k4_penalty"] < -6.0
    assert s["d1_zero_crossing_k"] == 3
    assert s["automorphism_collapse"] == "10->2"


def test_d0_iid_monotonic_anti_matching() -> None:
    k = load_artifact()["iid_sequence_anti_matching_penalty"]["d0_majority_ring_n5_k1_to_k4"]
    vals = [k["k1"], k["k2"], k["k3"], k["k4"]]
    assert vals == sorted(vals, reverse=True)
