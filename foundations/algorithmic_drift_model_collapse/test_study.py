"""Fast verification tests for foundations/algorithmic_drift_model_collapse."""
from __future__ import annotations

from foundations.algorithmic_drift_model_collapse.study import summarize


def test_algorithmic_drift_model_collapse() -> None:
    s = summarize()
    assert s["n_positive"] == 42
    assert s["n_negative"] == 30
    assert s["n_errors"] == 0
    assert s["limit_all_identical"] is True
    assert s["limit_pi_TM"] == 0.0
    assert s["limit_S_share"] > 0.65
    assert s["S_share_increases_positive"] is True
    assert s["xor_pos_pi_TM"][0.5] > 0.80
    assert s["xor_pos_pi_TM"][0.75] < 0.10
    assert s["maj_neg_pi_TM"][0.0] < 0.10
    assert s["maj_neg_pi_TM"][0.5] > 0.80
    assert s["and_or_pos_identical_after_drift"] is True
