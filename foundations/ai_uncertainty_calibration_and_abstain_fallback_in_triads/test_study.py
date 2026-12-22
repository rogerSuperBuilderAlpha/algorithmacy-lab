"""Verification tests for foundations/ai_uncertainty_calibration_and_abstain_fallback_in_triads."""
from __future__ import annotations

from foundations.ai_uncertainty_calibration_and_abstain_fallback_in_triads.study import summarize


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
    assert len(s["cm_diff_systems"]) == 13
    assert all(g in ("XOR", "XNOR") and q > 0 for _, g, q in s["cm_diff_systems"])
    assert s["cm_diffs_only_Phi"]


def test_endpoints() -> None:
    s = summarize()
    assert abs(s["calibrated_q1_phi_s"]["AND"] - 0.1625) < 1e-3
    assert abs(s["override_q1_phi_s"]["AND"] - 0.0229) < 1e-3
    assert s["override_q1_phi_s"]["XNOR"] == 0.0
    assert abs(s["override_q1_empty_AND"] - 0.663) < 1e-3
    assert abs(s["escalation_q1_phi_s"]["AND"] - 0.1832) < 1e-3
    sh = s["escalation_q1_shares"]
    assert all(sh[g][0] > sh[g][2] > sh[g][1] for g in ("AND", "OR", "MAJORITY"))
    assert all(sh[g][2] > sh[g][0] > sh[g][1] for g in ("XOR", "XNOR"))
