"""Checks for foundations/ai_hallucination_fabrication_and_grounding_in_triads."""
from __future__ import annotations

from foundations.ai_hallucination_fabrication_and_grounding_in_triads.study import (
    GATES, GS, REGIMES, load_artifact, present_mass, summarize, systems,
)

UNGR, SEL, RAG = REGIMES


def test_design_complete() -> None:
    d = load_artifact()
    assert d["wave"] == 206
    assert len(d["systems"]) == 90
    assert {(s["arch"], s["gate"], s["value"]) for s in d["systems"]} == {(r, g, v) for r in REGIMES for g in GATES for v in GS}
    assert summarize()["n_errors"] == 0
    assert d["pyphi_audit"]["warnings"] == []
    assert d["pyphi_audit"]["max_stationary_residual"] < 1e-12
    assert d["pyphi_audit"]["systems_with_nonunique_stationary"] == []
    for s in d["systems"]:
        assert s["cm_mode"] == "minimal" and s["cm"] == s["cm_minimal"]
        assert s["stationary_residual"] < 1e-12
        assert len(s["states"]) == 8
        assert abs(sum(s["alpha"].values()) - 1.0) < 1e-4
        assert abs(s["alpha_S"] + s["alpha_H"] - 1.0) < 1e-5
        assert abs(sum(s["complex_support"].values()) - 1.0) < 1e-5


def test_baseline_identical_at_g0_and_symmetric() -> None:
    sy = systems()
    for g in GATES:
        ref = sy[(UNGR, g, 0.0)]
        for r in REGIMES[1:]:
            assert sy[(r, g, 0.0)]["tpm"] == ref["tpm"]
        assert abs(ref["alpha"]["W"] - ref["alpha"]["C"]) < 1e-6
        assert abs(ref["alignment_P_W_eq_C"] - 0.905) < 1e-6  # both humans copy S: (1-eps)^2 + eps^2


def test_g1_forgets_the_gate_in_every_regime() -> None:
    sy = systems()
    for r in REGIMES:
        ref = sy[(r, "AND", 1.0)]["tpm"]
        for g in GATES:
            assert sy[(r, g, 1.0)]["tpm"] == ref


def test_ungrounded_hallucination_isolates_ai_singleton() -> None:
    sy = systems()
    m = load_artifact()["analysis"]["means"][UNGR]
    aS = [m[str(v)]["alpha_S"] for v in GS]
    assert all(b > a for a, b in zip(aS[1:], aS[2:]))
    assert aS[-1] > 0.65
    for g in GATES:
        hi = sy[(UNGR, g, 1.0)]
        assert hi["complex_support"]["PURE_AI"] == 1.0
        assert hi["E_pi_phi_s"] == 0.0
        assert abs(hi["alignment_P_W_eq_C"] - 0.905) < 1e-6


def test_selective_grounding_captures_w_and_drops_c() -> None:
    sy = systems()
    m = load_artifact()["analysis"]["means"][SEL]
    aW = [m[str(v)]["alpha_W"] for v in GS]
    aC = [m[str(v)]["alpha_C"] for v in GS]
    assert all(b > a for a, b in zip(aW, aW[1:]))
    assert all(b < a for a, b in zip(aC, aC[1:]))
    for g in GATES:
        hi = sy[(SEL, g, 1.0)]
        assert hi["complex_support"]["MIXED"] == 1.0
        assert present_mass(hi, "W+S") == 1.0
        assert hi["dominant_complex_set"] == "W+S"


def test_retrieval_grounding_lowers_ai_share_and_restores_full_triad_at_g1() -> None:
    sy = systems()
    m = load_artifact()["analysis"]["means"][RAG]
    aS = [m[str(v)]["alpha_S"] for v in GS]
    assert all(b < a for a, b in zip(aS, aS[1:]))
    pwc = [m[str(v)]["alignment_P_W_eq_C"] for v in GS]
    assert all(b < a for a, b in zip(pwc, pwc[1:]))
    for g in GATES:
        hi = sy[(RAG, g, 1.0)]
        assert hi["complex_support"]["FULL"] > 0.74
        assert hi["dominant_complex_set"] == "W+S+C"
        for v in (0.2, 0.4, 0.6, 0.8):  # intermediate g: {W, C} appears as a complex (mean HUMAN_ONLY 0.38-0.60)
            assert m[str(v)]["present_W+C"] > 0.4
        for g in ("AND", "OR", "MAJORITY"):
            for v in (0.2, 0.4, 0.6, 0.8):
                assert sy[(RAG, g, v)]["complex_support"]["HUMAN_ONLY"] > 0.5


def test_cm_sensitivity_only_known_bug28_pattern() -> None:
    cs = load_artifact()["pyphi_audit"]["cm_sensitivity"]
    assert cs["n_checked"] == 90
    diffs = [r for r in cs["rows"] if r["differs"]]
    assert len(diffs) == 7
    for r in diffs:  # known Bug #28 pattern: unused declared edges change only E_pi[Phi], MAJORITY only
        assert r["gate"] == "MAJORITY"
        assert list(r["diffs"]) == ["E_pi_Phi"]
