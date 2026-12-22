"""Fast verification tests for foundations/triadic_coordination_macro_emergence."""
from __future__ import annotations

from foundations.triadic_coordination_macro_emergence.study import summarize


def test_oracy_literacy_algorithmacy_separation() -> None:
    s = summarize()
    assert s["n3_rows"] == 20
    assert s["n5_rows"] == 15
    assert s["oracy_and_literacy_zero_macro"] is True
    assert s["literacy_exceeds_and_mediator_actual_share"] is True
    assert s["xor_triad_peak_mass_002"] > 0.95
    assert s["n5_xor_firm_peak_mass_005"] > 0.35
    assert s["n5_indep_dyads_zero_macro"] is True
