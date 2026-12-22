"""Checks for foundations/algorithmic_opacity_and_human_observability_in_triads."""
from __future__ import annotations

from foundations.algorithmic_opacity_and_human_observability_in_triads.study import (
    GATES, OS, REGIMES, load_artifact, present_mass, summarize, systems,
)

NOISE, ASYM, MUTUAL = REGIMES


def test_design_complete() -> None:
    d = load_artifact()
    assert len(d["systems"]) == 90
    assert {(s["arch"], s["gate"], s["value"]) for s in d["systems"]} == {(r, g, o) for r in REGIMES for g in GATES for o in OS}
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


def test_baseline_identical_at_o0_and_symmetric() -> None:
    sy = systems()
    for g in GATES:
        ref = sy[(NOISE, g, 0.0)]
        for r in REGIMES[1:]:
            assert sy[(r, g, 0.0)]["tpm"] == ref["tpm"]
        assert abs(ref["alpha"]["W"] - ref["alpha"]["C"]) < 1e-6


def test_output_noise_opacity_moves_share_to_humans_and_wc() -> None:
    sy = systems()
    for g in GATES:
        lo, hi = sy[(NOISE, g, 0.0)], sy[(NOISE, g, 1.0)]
        assert hi["alpha_S"] < lo["alpha_S"]
        assert hi["alpha_H"] > lo["alpha_H"]
        assert hi["complex_support"]["HUMAN_ONLY"] == 1.0
        assert abs(present_mass(hi, "W+C") - 1.0) < 1e-6
        assert hi["E_pi_phi_s"] == 0.0
    ref = sy[(NOISE, GATES[0], 1.0)]
    for g in GATES:  # S is pure noise at o = 1, so the gate no longer matters
        assert sy[(NOISE, g, 1.0)]["tpm"] == ref["tpm"]


def test_asymmetric_transparency_splits_human_shares() -> None:
    sy = systems()
    for g in GATES:
        hi = sy[(ASYM, g, 1.0)]
        assert hi["alpha"]["W"] > hi["alpha"]["C"]  # W still reads S clearly, C does not
        assert hi["alpha"]["W"] > sy[(ASYM, g, 0.0)]["alpha"]["W"]
        assert hi["alpha"]["C"] < sy[(ASYM, g, 0.0)]["alpha"]["C"]
    m = load_artifact()["analysis"]["means"][ASYM]
    assert m["1.0"]["support_FULL"] > m["0.8"]["support_FULL"]  # full triad returns for AND, OR, MAJORITY at o = 1
    for g in ("AND", "OR", "MAJORITY"):
        assert sy[(ASYM, g, 1.0)]["dominant_complex_set"] == "W+S+C"
    for g in ("XOR", "XNOR"):
        assert sy[(ASYM, g, 1.0)]["dominant_complex_set"] == "W+C"


def test_mutual_black_box_compensation_gives_human_dyad() -> None:
    sy = systems()
    for g in GATES:
        for o in (0.4, 0.6, 0.8, 1.0):
            s = sy[(MUTUAL, g, o)]
            assert s["complex_support"]["HUMAN_ONLY"] == 1.0
            assert abs(present_mass(s, "W+C") - 1.0) < 1e-6
        assert sy[(MUTUAL, g, 1.0)]["alpha_S"] < sy[(NOISE, g, 1.0)]["alpha_S"]
    m = load_artifact()["analysis"]["means"][MUTUAL]
    assert m["1.0"]["alpha_H"] > 0.78
    assert abs(m["1.0"]["alignment_P_W_eq_C"] - 0.5) < 1e-6


def test_cm_sensitivity_no_differences() -> None:
    cs = load_artifact()["pyphi_audit"]["cm_sensitivity"]
    assert cs["n_checked"] == 90 and cs["n_differing"] == 0
