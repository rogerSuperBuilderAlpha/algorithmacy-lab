"""Checks for foundations/multi_agent_ai_debate_and_ensemble."""
from __future__ import annotations

from foundations.multi_agent_ai_debate_and_ensemble.study import ARCHS, GATES, KS, load_artifact, summarize, systems


def test_design_complete() -> None:
    d = load_artifact()
    assert len(d["systems"]) == 60
    assert {(s["arch"], s["gate"], s["k"]) for s in d["systems"]} == {(a, g, k) for a in ARCHS for g in GATES for k in KS}
    assert summarize()["n_errors"] == 0
    for s in d["systems"]:
        assert s["cm_mode"] == "minimal" and s["cm"] == s["cm_minimal"]
        assert s["stationary_residual"] < 1e-9
        assert len(s["states"]) == 16
        assert abs(sum(s["alpha"].values()) - 1.0) < 1e-4
        assert abs(s["alpha_AI"] + s["alpha_H"] - 1.0) < 1e-5
        assert abs(sum(s["complex_support"].values()) - 1.0) < 1e-5


def test_high_coupling_pure_ai_capture() -> None:
    sy = systems()
    for a in ("AI_DEBATE_CONSENSUS", "ADVERSARIAL_REDTEAM"):
        for g in GATES:
            s = sy[(a, g, 0.8)]
            assert s["complex_support"]["PURE_AI"] > 0.999
            assert s["dominant_complex_set"] == "A1+A2"
            assert s["complex_support"]["FULL"] == 0.0
    # independent ensemble: separate single-AI complexes, never a joint {A1, A2} complex
    for g in GATES:
        for x in sy[("INDEPENDENT_ENSEMBLE", g, 0.8)]["states"]:
            assert all(c["nodes"] != "A1+A2" for c in x["complexes"])


def test_adversarial_does_not_reduce_ai_share_at_high_k() -> None:
    sy = systems()
    for g in GATES:
        adv = sy[("ADVERSARIAL_REDTEAM", g, 0.8)]["alpha_AI"]
        deb = sy[("AI_DEBATE_CONSENSUS", g, 0.8)]["alpha_AI"]
        assert adv > 0.67 and deb > 0.67
        assert abs(adv - deb) < 0.005


def test_judge_filter_restores_human_share() -> None:
    sy = systems()
    for g in GATES:
        ai = [sy[("AI_JUDGE_FILTER", g, k)]["alpha_AI"] for k in KS]
        assert ai[0] > ai[1] > ai[2]
        assert sy[("AI_JUDGE_FILTER", g, 0.8)]["dominant_complex_set"] == "W+A2+C"
    assert sy[("AI_JUDGE_FILTER", "LITERACY", 0.8)]["alpha_H"] > 0.5
    assert sy[("AI_JUDGE_FILTER", "AND", 0.8)]["alpha_H"] > 0.5


def test_cm_sensitivity_and_duality() -> None:
    d = load_artifact()
    cs = d["pyphi_audit"]["cm_sensitivity"]
    assert cs["n_checked"] == 30 and cs["n_differing"] == 0
    sy = systems()
    for a in ARCHS:
        for k in KS:
            assert sy[(a, "AND", k)]["alpha"] == sy[(a, "OR", k)]["alpha"]
            assert sy[(a, "AND", k)]["E_pi_phi_s"] == sy[(a, "OR", k)]["E_pi_phi_s"]
