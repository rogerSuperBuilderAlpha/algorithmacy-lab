"""Verification tests for foundations/state_dependent_emergence_landscape."""
from __future__ import annotations

from foundations.state_dependent_emergence_landscape.study import summarize


def test_state_dependent_emergence_landscape() -> None:
    s = summarize()
    assert s["n_states"] == 144
    assert s["n_systems"] == 18
    assert s["n_tm_states"] == 56
    assert abs(s["pooled_spearman_pi_tm"] + 0.0549) < 1e-3
    assert s["and_spearman_pi_tm"] < -0.6
    assert s["xor_spearman_pi_tm"] > 0.6
    assert abs(s["xor_tm_mass"] - 0.905) < 1e-6
    assert abs(s["and_tm_mass"] - 0.345) < 1e-5
    assert s["consensus_fraction_tm"] == 0.5
    assert s["disagreement_fraction_tm"] == 0.375
    assert s["n_switching_systems"] == 8
    assert s["xor_switches"] is False
    assert s["self_accounts_defined"] == 130
    assert s["self_S_share_spearman_tm"] < 0.0
