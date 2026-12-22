"""Fast verification tests for foundations/byzantine_defection_triads."""
from __future__ import annotations

from foundations.byzantine_defection_triads.study import summarize


def test_census_completeness() -> None:
    s = summarize()
    assert s["formalism"] == "IIT_4_0_2026"
    assert s["n_single"] == 40
    assert s["n_mutual"] == 30
    assert s["n_issues"] == 0


def test_defection_effects() -> None:
    s = summarize()
    assert s["single_contrarian_amplifies_consensus"] is True
    assert s["single_contrarian_reduces_asymmetric"] is True
    assert s["xor_single_partial_defection_zero"] is True
    assert s["mutual_ignoring_zero_all_mediators"] is True
    assert s["mutual_contrarian_restores_xor"] is True


def test_minimal_cm_and_actual_shares() -> None:
    s = summarize()
    assert s["beta_half_minimal_cm_cuts_decoupled_edges"] is True
    assert s["actual_shares_sum_to_one"] is True
