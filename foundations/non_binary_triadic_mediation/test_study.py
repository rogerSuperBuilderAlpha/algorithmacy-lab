"""Fast verification tests for foundations/non_binary_triadic_mediation."""
from __future__ import annotations

from foundations.non_binary_triadic_mediation.study import load_artifact, summarize


def test_ternary_and_binary_census_completeness() -> None:
    d = load_artifact()
    assert d["formalism"] == "IIT_4_0_2026"
    assert len(d["ternary_rows"]) == 12
    assert len(d["binary_comparison_rows"]) == 9
    for row in d["ternary_rows"]:
        assert row["q"] == 3
        assert row["n_states"] == 27
        assert "errors" not in row
    for row in d["binary_comparison_rows"]:
        assert row["q"] == 2
        assert row["n_states"] == 8
        assert "errors" not in row


def test_ternary_separation_and_alphabet_scaling() -> None:
    s = summarize()
    assert s["ternary_literacy_zero_phi_s"] is True
    assert s["ternary_parity_goldilocks_peak_010"] is True
    assert s["median_over_min_phi_s_ratio_005"] > 4.5
    assert s["consensus_q3_over_q2_phi_s_005"] > 2.0
    assert s["consensus_q3_over_q2_big_phi_005"] > 1.45
    assert s["parity_q3_over_q2_phi_s_010"] > 1.10
    assert s["macro_nonbinary_blocked"] is True
