"""Verification tests for foundations/algorithmic_drift_retraining."""
from __future__ import annotations

from foundations.algorithmic_drift_retraining.study import summarize


def test_algorithmic_drift_retraining() -> None:
    s = summarize()
    assert s["n_systems"] == 75
    assert s["n_issues"] == 0
    assert s["alignment_all_0905"]
    assert abs(s["xor_self_phi"][0] - 0.2009) < 1e-3
    assert s["xor_self_phi"][-1] < 0.002
    assert all(abs(v - 0.905) < 1e-3 for v in s["xor_self_tm"])
    assert abs(s["xor_syc_tm"][0] - 0.905) < 1e-3
    assert s["xor_syc_tm"][-1] < 0.10
    assert max(s["lit_contrast_tm"]) > 0.25
    assert s["and_contrast_tm"][-1] < s["and_contrast_tm"][0]
    assert all(abs(v - 0.095) < 1e-3 for v in s["syc_g8_tm"].values())
