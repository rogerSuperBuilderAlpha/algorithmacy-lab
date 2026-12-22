"""Verification tests for foundations/delegation_vs_automation_boundary_in_triads."""
from __future__ import annotations

from foundations.delegation_vs_automation_boundary_in_triads.study import summarize


def test_delegation_vs_automation_boundary() -> None:
    s = summarize()
    assert s["n_systems"] == 90
    assert s["n_cm_ones"] == 90
    assert s["n_issues"] == 0
    assert s["max_stationary_residual"] < 1e-12
    assert s["baseline_identical"]
    assert s["cm_diffs"] == 0
    for aW, aS, aC in s["delegation_a1_shares"].values():
        assert aS > aC > aW
    assert s["delegation_a1_empty"]["AND"] > 0.7
    assert s["delegation_a1_empty"]["XOR"] == 0.0
    assert s["supervision_a1_equals_baseline_majority"]
    assert s["supervision_majority_invariant"]
    assert abs(s["supervision_a1_WC"] - 0.26) < 1e-3
    assert all(v == 1.0 for v in s["automation_a1_S_complex"].values())
    assert all(v == 0.0 for v in s["automation_a1_phi_s"].values())
    assert abs(s["automation_a1_alpha_S"] - 0.655) < 1e-3
