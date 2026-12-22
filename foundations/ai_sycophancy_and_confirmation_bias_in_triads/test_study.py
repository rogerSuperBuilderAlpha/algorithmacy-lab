"""Verification tests for foundations/ai_sycophancy_and_confirmation_bias_in_triads."""
from __future__ import annotations

from foundations.ai_sycophancy_and_confirmation_bias_in_triads.study import summarize


def test_ai_sycophancy_and_confirmation_bias() -> None:
    s = summarize()
    assert s["n_systems"] == 90
    assert s["n_cm_ones"] == 90
    assert s["n_issues"] == 0
    assert s["max_stationary_residual"] < 1e-12
    assert s["baseline_identical"]
    assert s["cm_diffs"] == 0
    aW, aS, aC = s["single_user_s1"]
    assert aW > aS > aC
    assert all(abs(v - 1 / 3) < 1e-4 for v in s["consensus_s1"])
    assert abs(s["mutual_s1"][1] - 0.4543) < 1e-3
    assert all(v == 0.0 for v in s["mutual_s1_WC"].values())
    assert abs(s["mutual_s1_WSC"] - 0.905) < 1e-6
