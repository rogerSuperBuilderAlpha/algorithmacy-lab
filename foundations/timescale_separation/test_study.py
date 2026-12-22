"""Fast verification tests for foundations/timescale_separation."""
from __future__ import annotations

from foundations.timescale_separation.study import summarize


def test_census_completeness() -> None:
    s = summarize()
    assert s["formalism"] == "IIT_4_0_2026"
    assert s["n_rows"] == 108
    assert s["n_issues"] == 0
    assert s["tau0_consistent"] is True


def test_timescale_effects() -> None:
    s = summarize()
    assert s["all_TM_zero_at_tau_095"] is True
    assert s["alpha_S_falls_in_A"] is True
    assert s["alpha_S_rises_in_B_except_literacy"] is True
    assert s["literacy_B_noop"] is True


def test_resonance_and_cm_audit() -> None:
    s = summarize()
    assert s["xor_A_TM_collapses_at_025"] is True
    assert s["oracy_resonance_phi_s_at_025"] is True
    assert s["literacy_inertia_creates_TM"] is True
    assert s["n_full_cm_differences"] == 9
