"""Fast verification tests for foundations/external_environment_matching_triads."""
from __future__ import annotations

from foundations.external_environment_matching_triads.study import summarize


def test_external_matching_vs_internal_macro_pareto() -> None:
    s = summarize()
    assert s["n_rows"] == 12
    assert s["pareto_005"] == [
        "algorithmacy_mediator_and",
        "algorithmacy_mediator_maj",
        "algorithmacy_mediator_xor",
        "algorithmacy_mediator_veto",
    ]
    assert s["pareto_010"] == [
        "algorithmacy_mediator_and",
        "algorithmacy_mediator_maj",
        "algorithmacy_mediator_veto",
    ]
    # MAJ dominates external matching
    assert s["maj_005_M_corr"] > 1.5
    assert s["maj_005_Phi_corr"] > 10.0
    # VETO dominates internal macro emergence but is a pure external anti-matcher
    assert s["veto_005_int_pi_TM"] > 0.90
    assert s["veto_010_int_pi_TM"] > 0.90
    assert s["veto_005_M_corr"] < -0.15
    assert s["veto_005_M_bias"] < -0.15
    assert s["veto_005_phi_corr_lt_iid"] is True
    # XOR matches symmetric correlation but anti-matches biased consensus
    assert s["xor_005_M_corr_pos_and_bias_neg"] is True
