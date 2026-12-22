"""Fast verification tests for foundations/multi_mediator_competition."""
from __future__ import annotations

from foundations.multi_mediator_competition.study import load_artifact, summarize


def test_census_completeness_and_formalism() -> None:
    d = load_artifact()
    assert d["formalism"] == "IIT_4_0_2026"
    assert len(d["rows"]) == 18
    for row in d["rows"]:
        assert 0.0 <= row["mass_TRUE_MACRO"] <= 1.0
        assert 0 <= row["n_TRUE_MACRO"] <= row["n_states"]
        if row["eps"] == 0.05:
            assert row["E_pi_big_phi"] > 0.0
            assert row["E_pi_n_distinctions"] > 0.0
            assert "ces_errors" not in row


def test_multi_mediator_competition_pareto_inversion() -> None:
    s = summarize()
    assert s["n_rows"] == 18
    assert s["n4_tm_ranking_005"] == [
        "dual_mediators_adversarial_xor",
        "dual_mediators_asymmetric_and_xor",
        "dual_mediators_cooperative_maj",
        "dual_mediators_independent",
    ]
    assert s["n4_big_phi_ranking_005"] == [
        "dual_mediators_cooperative_maj",
        "dual_mediators_asymmetric_and_xor",
        "dual_mediators_independent",
        "dual_mediators_adversarial_xor",
    ]
    assert s["adversarial_xor_tm_005"] > 0.80
    assert s["cooperative_maj_tm_005"] < 0.10
    assert s["independent_and_tm_005"] < 0.05
    assert s["asymmetric_and_xor_goldilocks_peak"] is True
    assert s["pareto_inversion_adversarial_vs_cooperative"] is True


def test_n5_chain_vs_alternating_ring_tradeoff() -> None:
    s = summarize()
    assert s["n5_chain_tm_005"] > 0.60
    assert s["n5_chain_tm_005"] > s["n5_ring_tm_005"]
    assert s["n5_ring_big_phi_005"] > 30000.0
    assert s["n5_ring_over_chain_big_phi_ratio"] > 1000.0
