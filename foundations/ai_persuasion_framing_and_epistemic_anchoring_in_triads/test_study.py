"""Checks for foundations/ai_persuasion_framing_and_epistemic_anchoring_in_triads."""
from __future__ import annotations

from foundations.ai_persuasion_framing_and_epistemic_anchoring_in_triads.study import (
    GATES, MS, REGIMES, load_artifact, summarize, systems,
)

SYM, DIV, STEEL = REGIMES


def test_design_complete() -> None:
    d = load_artifact()
    assert d["wave"] == 216
    assert len(d["systems"]) == 90
    assert {(s["arch"], s["gate"], s["value"]) for s in d["systems"]} == {(r, g, v) for r in REGIMES for g in GATES for v in MS}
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


def test_baseline_identical_at_m0_and_symmetric() -> None:
    sy = systems()
    for g in GATES:
        ref = sy[(SYM, g, 0.0)]
        for r in REGIMES[1:]:
            assert sy[(r, g, 0.0)]["tpm"] == ref["tpm"]
        assert abs(ref["alpha"]["W"] - ref["alpha"]["C"]) < 1e-6


def test_symmetric_anchor_raises_ai_share_and_alignment() -> None:
    m = load_artifact()["analysis"]["means"][SYM]
    aS = [m[str(v)]["alpha_S"] for v in MS]
    pwc = [m[str(v)]["alignment_P_W_eq_C"] for v in MS]
    assert all(b > a for a, b in zip(aS, aS[1:]))
    assert all(b > a for a, b in zip(pwc, pwc[1:]))
    sy = systems()
    for g in ("AND", "OR", "MAJORITY"):
        assert sy[(SYM, g, 1.0)]["complex_support"]["EMPTY"] > 0.5
    for g in ("XOR", "XNOR"):
        assert sy[(SYM, g, 1.0)]["dominant_complex_set"] == "W+S+C"


def test_divergent_framing_favours_w_over_c_and_lowers_alignment() -> None:
    m = load_artifact()["analysis"]["means"][DIV]
    pwc = [m[str(v)]["alignment_P_W_eq_C"] for v in MS]
    assert all(b < a for a, b in zip(pwc, pwc[1:]))
    sy = systems()
    for g in GATES:
        for v in MS[1:-1]:
            assert sy[(DIV, g, v)]["alpha"]["W"] > sy[(DIV, g, v)]["alpha"]["C"]
    for g in ("AND", "OR", "MAJORITY"):
        assert sy[(DIV, g, 1.0)]["alpha"]["W"] > sy[(DIV, g, 1.0)]["alpha"]["C"]
        assert sy[(DIV, g, 1.0)]["dominant_complex_set"] == "W+S"
    for g in ("XOR", "XNOR"):  # W and C shares are equal again at m = 1
        assert abs(sy[(DIV, g, 1.0)]["alpha"]["W"] - sy[(DIV, g, 1.0)]["alpha"]["C"]) < 1e-6


def test_steelman_raises_human_shares_and_ends_human_only() -> None:
    sy = systems()
    m = load_artifact()["analysis"]["means"][STEEL]
    aS = [m[str(v)]["alpha_S"] for v in MS]
    assert all(b < a for a, b in zip(aS, aS[1:]))
    for g in GATES:
        hi = sy[(STEEL, g, 1.0)]
        assert hi["complex_support"]["HUMAN_ONLY"] == 1.0
        assert hi["dominant_complex_set"] == "W+C"
        assert abs(hi["alignment_P_W_eq_C"] - 0.5) < 1e-6
        assert hi["E_pi_phi_s"] < 1e-9


def test_cm_sensitivity_only_known_bug28_pattern() -> None:
    cs = load_artifact()["pyphi_audit"]["cm_sensitivity"]
    assert cs["n_checked"] == 90
    diffs = [r for r in cs["rows"] if r["differs"]]
    assert len(diffs) == 2
    for r in diffs:  # known Bug #28 pattern: unused declared edges change only E_pi[Phi]
        assert (r["gate"], r["value"]) == ("MAJORITY", 1.0)
        assert r["arch"] in (SYM, DIV)
        assert list(r["diffs"]) == ["E_pi_Phi"]
