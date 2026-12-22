"""Checks for foundations/asymmetric_expertise_and_human_skill_disparity_in_triads."""
from __future__ import annotations

from foundations.asymmetric_expertise_and_human_skill_disparity_in_triads.study import (
    GATES, REGIMES, SS, load_artifact, present_mass, summarize, systems,
)

REL, RELIANCE, GATE = REGIMES


def test_design_complete() -> None:
    d = load_artifact()
    assert len(d["systems"]) == 90
    assert {(s["arch"], s["gate"], s["value"]) for s in d["systems"]} == {(r, g, s) for r in REGIMES for g in GATES for s in SS}
    assert summarize()["n_errors"] == 0
    for s in d["systems"]:
        assert s["cm_mode"] == "minimal" and s["cm"] == s["cm_minimal"]
        assert s["stationary_residual"] < 1e-12
        assert len(s["states"]) == 8
        assert abs(sum(s["alpha"].values()) - 1.0) < 1e-4
        assert abs(s["alpha_S"] + s["alpha_H"] - 1.0) < 1e-5
        assert abs(sum(s["complex_support"].values()) - 1.0) < 1e-5


def test_baseline_identical_at_zero_s() -> None:
    sy = systems()
    for g in GATES:
        ref = sy[(REL, g, 0.0)]
        for r in REGIMES[1:]:
            assert sy[(r, g, 0.0)]["tpm"] == ref["tpm"]
        assert abs(ref["alpha"]["W"] - ref["alpha"]["C"]) < 1e-6


def test_reliability_asymmetry_shifts_share_to_skilled_human_and_ai() -> None:
    sy = systems()
    for g in GATES:
        lo, hi = sy[(REL, g, 0.0)], sy[(REL, g, 1.0)]
        assert hi["alpha"]["C"] < lo["alpha"]["C"]
        assert hi["alpha"]["W"] > lo["alpha"]["W"]
        assert hi["alpha_S"] > lo["alpha_S"]
        assert hi["alpha"]["W"] > hi["alpha"]["C"]


def test_reliance_asymmetry_favours_junior_and_collapses_at_full_s() -> None:
    sy = systems()
    for g in GATES:
        hi = sy[(RELIANCE, g, 1.0)]
        assert hi["alpha"]["C"] > hi["alpha"]["W"]
        assert hi["alpha_S"] < sy[(RELIANCE, g, 0.0)]["alpha_S"]
        assert present_mass(hi, "W+C") == 0.0
    m = load_artifact()["analysis"]["means"][RELIANCE]
    assert m["1.0"]["support_EMPTY"] > 0.45
    assert m["1.0"]["support_HUMAN_ONLY"] == 0.0


def test_gate_weighting_amplifies_senior_human_and_converges() -> None:
    sy = systems()
    ref = sy[(GATE, GATES[0], 1.0)]
    for g in GATES:
        hi = sy[(GATE, g, 1.0)]
        assert hi["tpm"] == ref["tpm"]  # S copies W, so the gate no longer matters
        assert hi["alpha"]["W"] > hi["alpha_S"] > hi["alpha"]["C"]
        assert hi["alpha"]["W"] > sy[(GATE, g, 0.0)]["alpha"]["W"]
        assert hi["TRUE_MACRO_strict"] > 0.999


def test_cm_sensitivity_is_known_wave107_pattern() -> None:
    cs = load_artifact()["pyphi_audit"]["cm_sensitivity"]
    assert cs["n_checked"] == 90 and cs["n_differing"] == 1
    for r in cs["rows"]:
        if r["differs"]:
            assert set(r["diffs"]) <= {"E_pi_Phi"}
