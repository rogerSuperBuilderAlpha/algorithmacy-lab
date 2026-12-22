"""Fast verification tests for foundations/channel_bandwidth_asymmetry."""
from __future__ import annotations

from foundations.channel_bandwidth_asymmetry.study import summarize


def test_census_completeness() -> None:
    s = summarize()
    assert s["formalism"] == "IIT_4_0_2026"
    assert s["n_rows"] == 16
    assert s["regime_counts"] == {"222": 4, "232": 5, "323": 3, "333": 4}
    assert s["n_issues"] == 0


def test_bandwidth_effects() -> None:
    s = summarize()
    assert s["rich_mediator_exceeds_binary_and"] is True
    assert s["sym_strict_dual_equal"] is True
    assert s["veto_bottleneck_zero_phi"] is True
    assert s["parity_bottleneck_below_ternary_mod3"] is True


def test_macro_and_actual() -> None:
    s = summarize()
    assert s["macro_binary_only"] is True
    assert s["actual_shares_sum_to_one"] is True
