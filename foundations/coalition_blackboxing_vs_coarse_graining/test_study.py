"""Verification tests for foundations/coalition_blackboxing_vs_coarse_graining."""
from __future__ import annotations

from foundations.coalition_blackboxing_vs_coarse_graining.study import summarize


def test_coalition_blackboxing_vs_coarse_graining() -> None:
    s = summarize()
    assert s["n_architectures"] == 8
    assert s["oracy_literacy_no_macro_winner"] is True
    assert s["blackbox_beats_coarse_grain_for_conjunctive"] is True
    assert s["xor_coarse_grain_mass"] > 0.90
    assert s["xor_blackbox_mass"] < 0.02
    assert s["and_ties_hidden_macro_mass_gap"] > 0.18
    assert s["n_pyphi_bugs"] == 0
