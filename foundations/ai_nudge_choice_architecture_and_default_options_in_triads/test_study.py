"""Verification tests for foundations/ai_nudge_choice_architecture_and_default_options_in_triads."""
from __future__ import annotations

from foundations.ai_nudge_choice_architecture_and_default_options_in_triads.study import summarize


def test_counts_and_stationarity() -> None:
    s = summarize()
    assert s["n_systems"] == 90
    assert s["n_cm_ones"] == 90
    assert s["n_issues"] == 0
    assert s["max_stationary_residual"] < 1e-12
    assert s["stationary_unique"]
    assert s["baseline_identical"]


def test_cm_audit_known_bug28_only() -> None:
    s = summarize()
    assert len(s["cm_diff_systems"]) == 10
    assert all(r == "boost_active_choice_prompt" and g in ("XOR", "XNOR") and u > 0 for r, g, u in s["cm_diff_systems"])
    assert s["cm_diffs_only_Phi"]


def test_default_endpoints() -> None:
    s = summarize()
    assert all(v == 0.0 for v in s["optout_u1_phi_s"].values())
    assert all(abs(v - 0.851) < 1e-3 for v in s["optout_u1_S"].values())
    assert all(abs(v - 0.919) < 1e-3 for v in s["sludge_u1_WC"].values())
    assert abs(s["sludge_u1_alpha_S"] - 0.440) < 1e-3


def test_boost_shifts_share_to_humans() -> None:
    s = summarize()
    assert all(b < a for a, b in s["boost_alpha_S"].values())
    assert s["boost_PWC"][1] < s["boost_PWC"][0]
