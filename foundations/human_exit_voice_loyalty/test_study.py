"""Verification tests for foundations/human_exit_voice_loyalty."""
from __future__ import annotations

from foundations.human_exit_voice_loyalty.study import summarize


def test_human_exit_voice_loyalty() -> None:
    s = summarize()
    assert s["n_A"] == 42
    assert s["n_B"] == 42
    assert s["n_C"] == 28
    assert s["n_issues"] == 0
    assert s["oracy_baseline_tm"] == 0.0
    assert s["oracy_unilateral_peak_tm"] > 0.99
    assert 0.45 < s["literacy_unilateral_peak_tm"] < 0.47
    assert s["maj_unilateral_full_exit_tm"] > 0.29
    assert s["xor_bilateral_zero_at"] == 0.75
    assert s["and_unilateral_zero_at"] == 0.9
    assert s["and_voice_025_tm"] > 0.9
    assert s["and_exit_025_tm"] < 0.2
    assert s["voice_zero_only_at_1"] is True
    assert abs(s["and_baseline_tm_strict"] - 0.16375) < 1e-6
    assert abs(s["xor_baseline_tm"] - 0.905) < 1e-6
