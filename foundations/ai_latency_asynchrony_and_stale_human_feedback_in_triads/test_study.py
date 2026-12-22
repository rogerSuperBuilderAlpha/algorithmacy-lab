"""Checks for foundations/ai_latency_asynchrony_and_stale_human_feedback_in_triads."""
from __future__ import annotations

from foundations.ai_latency_asynchrony_and_stale_human_feedback_in_triads.study import (
    GATES, REGIMES, TAUS, load_artifact, present_mass, summarize, systems,
)

FASTAI, SLOWAI, ASYM = REGIMES


def test_design_complete() -> None:
    d = load_artifact()
    assert d["wave"] == 213
    assert len(d["systems"]) == 90
    assert {(s["arch"], s["gate"], s["value"]) for s in d["systems"]} == {(r, g, v) for r in REGIMES for g in GATES for v in TAUS}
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


def test_baseline_identical_at_tau0_and_symmetric() -> None:
    sy = systems()
    for g in GATES:
        ref = sy[(FASTAI, g, 0.0)]
        for r in REGIMES[1:]:
            assert sy[(r, g, 0.0)]["tpm"] == ref["tpm"]
        assert abs(ref["alpha"]["W"] - ref["alpha"]["C"]) < 1e-6


def test_fast_ai_slow_humans_lowers_ai_share_and_splits_humans() -> None:
    sy = systems()
    m = load_artifact()["analysis"]["means"][FASTAI]
    aS = [m[str(v)]["alpha_S"] for v in TAUS]
    assert all(b < a for a, b in zip(aS, aS[1:]))
    for g in GATES:
        hi = sy[(FASTAI, g, 1.0)]
        assert hi["dominant_complex_set"] == "C | W"
        assert present_mass(hi, "W") == 1.0 and present_mass(hi, "C") == 1.0
        assert abs(hi["alignment_P_W_eq_C"] - 0.5) < 1e-6


def test_slow_ai_fast_humans_converges_to_equal_shares() -> None:
    sy = systems()
    m = load_artifact()["analysis"]["means"][SLOWAI]
    pwc = [m[str(v)]["alignment_P_W_eq_C"] for v in TAUS]
    assert all(b < a for a, b in zip(pwc, pwc[1:]))
    ref = sy[(SLOWAI, "AND", 1.0)]
    for g in GATES:
        hi = sy[(SLOWAI, g, 1.0)]
        assert hi["tpm"] == ref["tpm"]
        for k in ("W", "S", "C"):
            assert abs(hi["alpha"][k] - 1 / 3) < 1e-4
        assert hi["complex_support"]["HUMAN_ONLY"] == 1.0
        assert hi["dominant_complex_set"] == "S | W+C"


def test_asymmetric_latency_favours_lagged_c() -> None:
    sy = systems()
    m = load_artifact()["analysis"]["means"][ASYM]
    aW = [m[str(v)]["alpha_W"] for v in TAUS]
    aC = [m[str(v)]["alpha_C"] for v in TAUS]
    assert all(b < a for a, b in zip(aW, aW[1:]))
    assert all(b > a for a, b in zip(aC, aC[1:]))
    for g in GATES:
        for v in TAUS[1:]:
            assert sy[(ASYM, g, v)]["alpha"]["C"] > sy[(ASYM, g, v)]["alpha"]["W"]
        assert present_mass(sy[(ASYM, g, 1.0)], "C") > 1.0 - 1e-6


def test_cm_sensitivity_only_known_bug28_pattern() -> None:
    cs = load_artifact()["pyphi_audit"]["cm_sensitivity"]
    assert cs["n_checked"] == 90
    diffs = [r for r in cs["rows"] if r["differs"]]
    assert len(diffs) == 2
    for r in diffs:  # known Bug #28 pattern: unused declared edges change only E_pi[Phi]
        assert (r["arch"], r["gate"]) == (FASTAI, "XNOR")
        assert list(r["diffs"]) == ["E_pi_Phi"]
