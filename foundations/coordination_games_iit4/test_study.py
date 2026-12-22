"""Fast verification tests for foundations/coordination_games_iit4."""
from __future__ import annotations

from foundations.coordination_games_iit4.study import summarize


def test_census_and_controls() -> None:
    s = summarize()
    assert s["formalism"] == "IIT_4_0_2026"
    assert s["n_rows"] == 45
    assert s["n_issues"] == 0
    assert s["direct_S_passive"] is True
    assert s["matching_pennies_zero_welfare"] is True


def test_welfare_autonomy() -> None:
    s = summarize()
    assert s["n_free_lunch"] == 0
    assert s["n_welfare_gains"] > 0
    assert s["staghunt_enforcer_beta1_class"] == "welfare_gain_low_cooption"
    assert s["bos_enforcer_beta4_TM"] > 0.999


def test_cm_audit() -> None:
    assert summarize()["n_full_cm_differences"] == 0

