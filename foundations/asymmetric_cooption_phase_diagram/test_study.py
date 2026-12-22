"""Fast verification tests for foundations/asymmetric_cooption_phase_diagram."""
from __future__ import annotations

from foundations.asymmetric_cooption_phase_diagram.study import summarize


def test_asymmetric_cooption_phase_diagram() -> None:
    s = summarize()
    assert s["n_rows"] == 50
    assert s["n_and"] == 25
    assert s["n_xor"] == 25
    assert s["max_mirror_symmetry_error"] == 0.0
    assert s["unilateral_zero_micro_and_zero_triadic_macro"] is True
    assert s["employer_mid_capture_100pct_macro_dyad_SC"] is True
    assert s["employer_full_capture_micro_dyad_SC"] is True
    assert s["and_offdiag_peak_pi_TM"] > 0.95
    assert s["and_offdiag_peak_pi_TM"] > 5.0 * s["and_diag_11_pi_TM"]
    assert s["xor_offdiag_peak_triad_mass"] == 1.0
    assert s["xor_diag_11_triad_mass"] > 0.90
    assert s["employer_full_capture_actual_shift_pp"] > 15.0
