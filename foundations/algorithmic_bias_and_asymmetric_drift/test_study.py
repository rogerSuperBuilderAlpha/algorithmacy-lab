"""Fast verification tests for foundations/algorithmic_bias_and_asymmetric_drift."""
from __future__ import annotations

from foundations.algorithmic_bias_and_asymmetric_drift.study import summarize


def test_bias_resonance_and_demorgan_mirror() -> None:
    s = summarize()
    assert s["n_axis_a"] == 44
    assert s["n_axis_b"] == 32
    assert s["and_peak_phi_axis_a"] > s["and_b0_phi"] * 1.25
    assert s["and_peak_tm_axis_b"] > 0.35
    assert s["xor_90pct_cells_axis_b"] == 14
    assert s["xor_b_neg040_tm"] > 0.90
    assert s["xor_b_pos020_tm"] < 0.35
    assert s["symmetry"]["dm_max_diff_E_macro"] == 0.0
    assert s["symmetry"]["dm_max_diff_mass_TM"] == 0.0
