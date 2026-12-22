"""Verification tests for foundations/ai_reward_hacking_and_goodhart_proxy_drift_in_triads."""
from __future__ import annotations

from foundations.ai_reward_hacking_and_goodhart_proxy_drift_in_triads.study import summarize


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
    assert len(s["cm_diff_systems"]) == 5
    assert all(r == "human_agreement_gaming" and g == 1.0 for r, _, g in s["cm_diff_systems"])
    assert s["cm_diffs_only_Phi"]


def test_metric_gaming_endpoint() -> None:
    s = summarize()
    assert all(v == 0.0 for v in s["metric_g1_phi_s"].values())
    assert all(v == 1.0 for v in s["metric_g1_human_only"].values())
    assert abs(s["metric_g1_alpha_S"] - 0.289) < 1e-3


def test_agreement_and_guardrail_endpoints() -> None:
    s = summarize()
    assert abs(s["agreement_g1_PWC"] - 0.905) < 1e-3
    assert abs(s["agreement_g1_alpha_S"] - 0.492) < 1e-3
    assert all(abs(v - 0.655) < 1e-3 for v in s["agreement_g1_empty"].values())
    assert all(abs(x - 1 / 3) < 1e-3 for x in s["guardrail_g1_shares"])
    assert all(v == 0.0 for v in s["guardrail_g1_phi_s"].values())
    assert abs(s["guardrail_g1_Phi"] - 28.943) < 1e-2
