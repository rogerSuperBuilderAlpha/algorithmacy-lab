"""Checks for foundations/algorithmic_drift_and_model_decay_in_triads."""
from __future__ import annotations

from foundations.algorithmic_drift_and_model_decay_in_triads.study import (
    DS, GATES, REGIMES, load_artifact, present_mass, summarize, systems,
)

BIAS, INVERT, STALE = REGIMES


def test_design_complete() -> None:
    d = load_artifact()
    assert len(d["systems"]) == 90
    assert {(s["arch"], s["gate"], s["value"]) for s in d["systems"]} == {(r, g, x) for r in REGIMES for g in GATES for x in DS}
    assert summarize()["n_errors"] == 0
    assert d["pyphi_audit"]["warnings"] == []
    assert d["pyphi_audit"]["max_stationary_residual"] < 1e-12
    for s in d["systems"]:
        assert s["cm_mode"] == "minimal" and s["cm"] == s["cm_minimal"]
        assert s["stationary_residual"] < 1e-12
        assert len(s["states"]) == 8
        assert abs(sum(s["alpha"].values()) - 1.0) < 1e-4
        assert abs(s["alpha_S"] + s["alpha_H"] - 1.0) < 1e-5
        assert abs(sum(s["complex_support"].values()) - 1.0) < 1e-5


def test_baseline_identical_at_d0_and_symmetric() -> None:
    sy = systems()
    for g in GATES:
        ref = sy[(BIAS, g, 0.0)]
        for r in REGIMES[1:]:
            assert sy[(r, g, 0.0)]["tpm"] == ref["tpm"]
        assert abs(ref["alpha"]["W"] - ref["alpha"]["C"]) < 1e-6


def test_bias_drift_moves_share_to_humans_and_wc() -> None:
    sy = systems()
    for g in GATES:
        lo, hi = sy[(BIAS, g, 0.0)], sy[(BIAS, g, 1.0)]
        assert hi["alpha_S"] < lo["alpha_S"]
        assert hi["complex_support"]["HUMAN_ONLY"] == 1.0
        assert abs(present_mass(hi, "W+C") - 1.0) < 1e-6
    m = load_artifact()["analysis"]["means"][BIAS]  # mean agreement rises; MAJORITY alone dips slightly
    assert m["1.0"]["alignment_P_W_eq_C"] > m["0.0"]["alignment_P_W_eq_C"]
    ref = sy[(BIAS, GATES[0], 1.0)]
    for g in GATES:  # S always outputs 1, so the gate no longer matters
        assert sy[(BIAS, g, 1.0)]["tpm"] == ref["tpm"]


def test_inversion_drift_is_u_shaped_and_swaps_xor_xnor() -> None:
    sy = systems()
    m = load_artifact()["analysis"]["means"][INVERT]
    assert m["0.4"]["alpha_S"] < m["0.0"]["alpha_S"] and m["0.6"]["alpha_S"] < m["0.0"]["alpha_S"]
    assert m["1.0"]["alpha_S"] > m["0.4"]["alpha_S"] and m["1.0"]["alpha_S"] > m["0.6"]["alpha_S"]
    assert m["0.6"]["support_HUMAN_ONLY"] == 1.0
    for a, b in ((0.0, 1.0), (0.2, 0.8), (0.4, 0.6)):
        x, y = sy[(INVERT, "XOR", a)], sy[(INVERT, "XNOR", b)]
        assert x["tpm"] == y["tpm"]  # full inversion turns XOR into XNOR and back
        x, y = sy[(INVERT, "XNOR", a)], sy[(INVERT, "XOR", b)]
        assert x["tpm"] == y["tpm"]


def test_staleness_raises_ai_share_and_makes_s_a_persistent_complex() -> None:
    sy = systems()
    for g in GATES:
        lo, hi = sy[(STALE, g, 0.0)], sy[(STALE, g, 1.0)]
        assert hi["alpha_S"] > lo["alpha_S"] > 0.0
        assert hi["alpha_S"] > 0.48
        assert abs(present_mass(hi, "S") - 1.0) < 1e-6
        assert hi["complex_support"]["HUMAN_ONLY"] == 1.0  # {W, C} stays the main complex; {S} coexists
    ref = sy[(STALE, GATES[0], 1.0)]
    for g in GATES:  # S copies itself, so the gate no longer matters
        assert sy[(STALE, g, 1.0)]["tpm"] == ref["tpm"]


def test_cm_sensitivity_no_differences() -> None:
    cs = load_artifact()["pyphi_audit"]["cm_sensitivity"]
    assert cs["n_checked"] == 90 and cs["n_differing"] == 0
