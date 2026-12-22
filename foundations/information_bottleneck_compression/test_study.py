"""Verification tests for foundations/information_bottleneck_compression."""
from __future__ import annotations

from foundations.information_bottleneck_compression.study import summarize


def test_information_bottleneck_compression() -> None:
    s = summarize()
    assert s["n_systems"] == 30
    assert s["n_binary"] == 18
    assert s["n_ternary"] == 12
    assert s["n_issues"] == 0
    assert s["actual_failures"] == 0
    assert abs(s["spearman_I_phi_all"]) < 0.2
    assert s["spearman_I_Phi_all"] > 0.5
    assert s["spearman_I_phi_binary"] < 0.0
    assert s["mod2_I_005"] < 0.25 < s["mod3_I_005"]
    assert s["mod2_phi_005"] > 0.10 and s["mod3_phi_005"] > 0.10
    assert s["rank_gt_phi_zero"] is True
    assert s["binary_mean_I_005"] < s["ternary_mean_I_005"]
