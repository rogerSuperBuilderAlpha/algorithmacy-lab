"""Verification tests for foundations/two_layer_algorithmic_hierarchy."""
from __future__ import annotations

from foundations.two_layer_algorithmic_hierarchy.study import summarize


def test_two_layer_algorithmic_hierarchy() -> None:
    s = summarize()
    assert s["n_systems"] == 48
    assert s["n_issues"] == 0
    assert s["systems_with_pure_ai_above_1pct"] == 1
    assert abs(s["paired_xor_05_pure_ai"] - 0.375) < 1e-6
    assert s["paired_and_025_hc_dyad"] > 0.97
    assert s["paired_xor_10_full4"] > 0.999
    assert s["serial_and_025_triad3"] > 0.999
    assert s["supervisor_pure_ai_max"] == 0.0
    assert 0.47 < s["alpha_AI_min"] < 0.49
    assert 0.64 < s["alpha_AI_max"] < 0.66
