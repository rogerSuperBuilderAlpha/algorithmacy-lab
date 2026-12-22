"""Fast verification tests for foundations/stochastic_resonance_noise_phase."""
from __future__ import annotations

from foundations.stochastic_resonance_noise_phase.study import summarize


def test_stochastic_resonance_noise_phase() -> None:
    s = summarize()
    assert s["n_cells"] == 112
    assert s["n_errors"] == 0
    assert s["strict_equals_ties"] is True
    assert s["and_or_micro_macro_tm_identical"] is True
    assert s["and_Phi_exceeds_or_everywhere"] is True
    assert s["and_or_Phi_max_gap"] > 0.15
    assert s["and_macro_peak_eps"] == 0.2
    assert s["oracy_macro_peak_eps"] == 0.25
    assert s["oracy_tm_always_zero"] is True
    assert s["xor_tm_eps001"] > 0.99
    assert s["xor_tm_zero_band"] is True
    assert s["veto_tm_eps001"] > 0.99
    assert s["maj_tm_zero_band"] is True
