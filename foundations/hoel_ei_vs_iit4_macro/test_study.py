"""Verification tests for foundations/hoel_ei_vs_iit4_macro."""
from __future__ import annotations

from foundations.hoel_ei_vs_iit4_macro.study import summarize


def test_hoel_ei_vs_iit4_macro() -> None:
    s = summarize()
    assert s["n_systems"] == 18
    assert s["n_hoel_partitions"] == 4140
    assert s["n_dial_rows"] == 15
    assert s["n_noise_rows"] == 20
    assert abs(s["literacy_delta_EI"] - 0.133045) < 1e-5
    assert s["literacy_tm"] == 0.0
    assert s["max_delta_EI_system"] == "literacy_moderator"
    assert s["xor_delta_EI"] == 0.0
    assert abs(s["xor_tm"] - 0.905) < 1e-6
    assert s["wandnotc_delta_EI"] < 0.01
    assert s["wandnotc_tm"] > 0.95
    assert s["spearman_delta_EI_tm"] < 0.5
    assert s["pearson_delta_EI_tm"] < 0.0
    assert s["dial_xor_alpha0_delta_EI"] > 0.13
    assert s["dial_xor_alpha1_tm"] > 0.9
    assert s["xor_noise_all_zero_delta_EI"] is True
