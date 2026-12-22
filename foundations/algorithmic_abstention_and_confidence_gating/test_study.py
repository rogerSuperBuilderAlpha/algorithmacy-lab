"""Checks for foundations/algorithmic_abstention_and_confidence_gating."""
from __future__ import annotations

from foundations.algorithmic_abstention_and_confidence_gating.study import AS, GATES, REGIMES, load_artifact, summarize, systems


def test_design_complete() -> None:
    d = load_artifact()
    assert len(d["systems"]) == 90
    assert {(s["arch"], s["gate"], s["value"]) for s in d["systems"]} == {(r, g, a) for r in REGIMES for g in GATES for a in AS}
    assert summarize()["n_errors"] == 0
    for s in d["systems"]:
        assert s["cm_mode"] == "minimal" and s["cm"] == s["cm_minimal"]
        assert s["stationary_residual"] < 1e-9
        assert len(s["states"]) == 8
        assert abs(sum(s["alpha"].values()) - 1.0) < 1e-4
        assert abs(s["alpha_S"] + s["alpha_H"] - 1.0) < 1e-5
        assert abs(sum(s["complex_support"].values()) - 1.0) < 1e-5


def test_baseline_identical_at_zero_abstention() -> None:
    sy = systems()
    for g in GATES:
        ref = sy[(REGIMES[0], g, 0.0)]
        for r in REGIMES[1:]:
            s = sy[(r, g, 0.0)]
            assert s["tpm"] == ref["tpm"]
            assert s["alpha_S"] == ref["alpha_S"] and s["E_pi_phi_s"] == ref["E_pi_phi_s"]


def test_handoff_restores_human_share_but_s_keeps_share_through_consensus() -> None:
    sy = systems()
    for g in GATES:
        a = [sy[("DISAGREEMENT_ABSTENTION_HANDOFF", g, v)]["alpha_S"] for v in AS]
        assert a == sorted(a, reverse=True)
        end = sy[("DISAGREEMENT_ABSTENTION_HANDOFF", g, 1.0)]
        assert end["alpha_H"] > 0.66
        assert 0.27 < end["alpha_S"] < 0.34  # S still holds share via consensus states
    m = load_artifact()["analysis"]["means"]["DISAGREEMENT_ABSTENTION_HANDOFF"]
    assert m["0.2"]["TRUE_MACRO_strict"] > m["0.0"]["TRUE_MACRO_strict"]
    assert m["1.0"]["TRUE_MACRO_strict"] < 0.05


def test_tiebreaker_lowers_ai_share_and_collapses_integration() -> None:
    sy = systems()
    for g in GATES:
        a = [sy[("AGREEMENT_ABSTENTION_TIEBREAKER", g, v)]["alpha_S"] for v in AS]
        assert a == sorted(a, reverse=True)
        end = sy[("AGREEMENT_ABSTENTION_TIEBREAKER", g, 1.0)]
        assert end["E_pi_phi_s"] == 0.0
        assert end["complex_support"]["FULL"] == 0.0
        assert abs(end["alpha_S"] - sy[("DISAGREEMENT_ABSTENTION_HANDOFF", g, 1.0)]["alpha_S"]) < 0.005


def test_hedging_does_not_restore_human_share() -> None:
    sy = systems()
    for g in GATES:
        for v in AS:
            h = sy[("UNCERTAIN_COIN_HEDGING", g, v)]
            assert h["alpha_S"] > 0.45
            if v > 0:
                assert h["alpha_S"] > sy[("DISAGREEMENT_ABSTENTION_HANDOFF", g, v)]["alpha_S"]
                assert h["complex_support"]["FULL"] > 0.9
    for v in AS:  # LITERACY already outputs 0.5 on disagreement, so hedging changes nothing
        assert sy[("UNCERTAIN_COIN_HEDGING", "LITERACY", v)]["tpm"] == sy[("UNCERTAIN_COIN_HEDGING", "LITERACY", 0.0)]["tpm"]


def test_cm_sensitivity_is_known_wave107_pattern() -> None:
    cs = load_artifact()["pyphi_audit"]["cm_sensitivity"]
    assert cs["n_checked"] == 90 and cs["n_differing"] == 8
    for r in cs["rows"]:
        if r["differs"]:
            assert set(r["diffs"]) <= {"E_pi_Phi"}
