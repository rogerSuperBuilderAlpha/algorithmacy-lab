"""Checks for foundations/ai_explanation_rationalization_and_human_trust_in_triads."""
from __future__ import annotations

from foundations.ai_explanation_rationalization_and_human_trust_in_triads.study import (
    ES, GATES, REGIMES, load_artifact, summarize, systems,
)

FAITH, POSTHOC, ASYM = REGIMES


def test_design_complete() -> None:
    d = load_artifact()
    assert d["wave"] == 207
    assert len(d["systems"]) == 90
    assert {(s["arch"], s["gate"], s["value"]) for s in d["systems"]} == {(r, g, e) for r in REGIMES for g in GATES for e in ES}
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


def test_baseline_identical_at_e0_and_symmetric() -> None:
    sy = systems()
    for g in GATES:
        ref = sy[(FAITH, g, 0.0)]
        for r in REGIMES[1:]:
            assert sy[(r, g, 0.0)]["tpm"] == ref["tpm"]
        assert abs(ref["alpha"]["W"] - ref["alpha"]["C"]) < 1e-6


def test_faithful_explanation_lowers_ai_share_and_agreement() -> None:
    m = load_artifact()["analysis"]["means"][FAITH]
    aS = [m[str(e)]["alpha_S"] for e in ES]
    pwc = [m[str(e)]["alignment_P_W_eq_C"] for e in ES]
    assert all(b < a for a, b in zip(aS, aS[1:]))
    assert all(b < a for a, b in zip(pwc, pwc[1:]))
    assert abs(pwc[-1] - 0.5) < 1e-6
    sy = systems()
    for g in ("AND", "OR"):
        assert sy[(FAITH, g, 1.0)]["dominant_complex_set"] == "W"


def test_post_hoc_rationalization_raises_ai_share_and_agreement() -> None:
    m = load_artifact()["analysis"]["means"][POSTHOC]
    aS = [m[str(e)]["alpha_S"] for e in ES]
    pwc = [m[str(e)]["alignment_P_W_eq_C"] for e in ES]
    assert all(b > a for a, b in zip(aS, aS[1:]))
    assert all(b > a for a, b in zip(pwc, pwc[1:]))
    assert abs(pwc[-1] - 0.905) < 1e-6
    assert m["0.8"]["support_PURE_AI"] > 0.5
    sy = systems()
    for g in ("AND", "OR", "MAJORITY"):
        for e in ES[1:]:
            assert "S" in sy[(POSTHOC, g, e)]["dominant_complex_set"].split(" | ")


def test_asymmetric_explanation_favours_novice_and_collapses_at_e1() -> None:
    sy = systems()
    for g in GATES:
        for e in ES[1:]:
            assert sy[(ASYM, g, e)]["alpha"]["C"] > sy[(ASYM, g, e)]["alpha"]["W"]
    for g in ("AND", "OR", "MAJORITY"):
        assert sy[(ASYM, g, 1.0)]["complex_support"]["EMPTY"] > 0.74
    for g in ("XOR", "XNOR"):
        assert sy[(ASYM, g, 1.0)]["complex_support"]["FULL"] == 1.0


def test_cm_sensitivity_only_known_bug28_pattern() -> None:
    cs = load_artifact()["pyphi_audit"]["cm_sensitivity"]
    assert cs["n_checked"] == 90
    diffs = [r for r in cs["rows"] if r["differs"]]
    assert len(diffs) == 3
    for r in diffs:  # known Bug #28 pattern: unused declared edges change only E_pi[Phi]
        assert list(r["diffs"]) == ["E_pi_Phi"]
