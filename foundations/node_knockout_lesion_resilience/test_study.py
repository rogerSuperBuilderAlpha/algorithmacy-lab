"""Fast verification tests for foundations/node_knockout_lesion_resilience."""
from __future__ import annotations

from foundations.node_knockout_lesion_resilience.study import summarize


def test_lesion_vulnerability_and_polarity_asymmetry() -> None:
    s = summarize()
    assert s["n_configs"] == 6
    assert all(v > 1.5 for v in s["lvrs_tm"].values())
    assert s["lvrs_tm"]["hierarchy_and_n5@0.05"] > 5.0
    assert s["lvrs_tm"]["shared_mediator_hub_xor@0.05"] > 4.0
    assert s["hub_xor_algo_tm_clamp0"] == 0.0
    assert s["hub_xor_algo_tm_clamp1"] == 0.0
    assert s["hierarchy_exec_phi_asymmetry"] > 7.0
    assert s["bg_probe_errors"] == 0
