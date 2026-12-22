"""Verification tests for foundations/counterfactual_accountability."""
from __future__ import annotations

from foundations.counterfactual_accountability.study import summarize


def test_counterfactual_accountability() -> None:
    s = summarize()
    assert s["n_systems"] == 24
    assert s["n_issues"] == 0
    assert s["spearman_tm_rgi"] < 0.0
    assert s["pearson_tm_rgi"] < 0.0
    assert 0.24 < s["literacy_rgi_005"] < 0.26
    assert s["xor_rgi_005"] < 0.03
    assert s["oracy_rgi_max"] == 0.0
    assert s["and_rgi_increases_with_noise"] is True
    assert s["pearl_shapley_spearman_S"] == 1.0
    assert s["actual_pearl_spearman_S"] < 0.0
    assert s["and_pearl_S_share"] == 1.0
    assert abs(s["xor_tm_001"] - 0.9802) < 1e-4
    assert s["cm_audit_max_diff"] == 0.0
