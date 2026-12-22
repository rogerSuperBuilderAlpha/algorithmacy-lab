"""Fast verification tests for foundations/ring_scaling_and_dopant_universality."""
from __future__ import annotations

from foundations.ring_scaling_and_dopant_universality.study import summarize


def test_ring_scaling_and_dopant_universality() -> None:
    s = summarize()
    assert s["n_scaling_rows"] == 12
    assert s["d1_beats_d0_all_n_eps"] is True
    assert s["de_morgan_errors"]["macro_E_pi_max_err"] == 0.0
    assert s["de_morgan_errors"]["macro_mass_max_err"] == 0.0
    assert s["de_morgan_errors"]["matching_antisymmetry_max_err"] == 0.0
    assert s["xor_peak_mass_010"] > 0.35
    assert abs(s["and_tau1_M_in"] + s["or_tau1_M_in"]) < 1e-9
    assert abs(s["copy_tau1_M_in"]) < 0.05
