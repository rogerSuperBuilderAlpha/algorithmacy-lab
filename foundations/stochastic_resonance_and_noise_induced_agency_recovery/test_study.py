"""Checks for foundations/stochastic_resonance_and_noise_induced_agency_recovery."""
from __future__ import annotations

from foundations.stochastic_resonance_and_noise_induced_agency_recovery.study import (
    EPS_GRID, GATES, REGIMES, load_artifact, peak_eps, summarize, systems, wc_present_mass,
)

AI, HUMAN, GLOBAL = REGIMES


def test_design_complete() -> None:
    d = load_artifact()
    assert len(d["systems"]) == 120
    assert {(s["arch"], s["gate"], s["value"]) for s in d["systems"]} == {(r, g, e) for r in REGIMES for g in GATES for e in EPS_GRID}
    assert summarize()["n_errors"] == 0
    for s in d["systems"]:
        assert s["cm_mode"] == "minimal" and s["cm"] == s["cm_minimal"]
        assert s["stationary_residual"] < 1e-9
        assert len(s["states"]) == 8
        assert abs(sum(s["alpha"].values()) - 1.0) < 1e-4
        assert abs(s["alpha_S"] + s["alpha_H"] - 1.0) < 1e-5
        assert abs(sum(s["complex_support"].values()) - 1.0) < 1e-5


def test_regimes_identical_at_eps_002() -> None:
    sy = systems()
    for g in GATES:
        ref = sy[(AI, g, 0.02)]
        for r in REGIMES[1:]:
            assert sy[(r, g, 0.02)]["tpm"] == ref["tpm"]


def test_phi_s_shows_interior_resonance_peak() -> None:
    m = load_artifact()["analysis"]["means"]
    peaks = {r: peak_eps([m[r][str(e)]["E_pi_phi_s"] for e in EPS_GRID]) for r in REGIMES}
    assert peaks == {AI: 0.2, HUMAN: 0.15, GLOBAL: 0.1}
    sy = systems()
    assert peak_eps([sy[(HUMAN, "XOR", e)]["E_pi_phi_s"] for e in EPS_GRID]) == 0.15
    assert sy[(HUMAN, "XOR", 0.15)]["E_pi_phi_s"] > 0.28


def test_ai_temperature_does_not_restore_human_agency() -> None:
    sy = systems()
    for g in ("AND", "OR", "MAJ"):
        w = [wc_present_mass(sy[(AI, g, e)]) for e in EPS_GRID]
        assert w == sorted(w, reverse=True)  # {W, C} shrinks as S gets noisier
    for g in ("LITERACY", "AND", "OR"):
        a = [sy[(AI, g, e)]["alpha_S"] for e in EPS_GRID]
        assert a == sorted(a)  # alpha_S rises slightly
    for g in GATES:
        assert wc_present_mass(sy[(AI, g, 0.005)]) >= wc_present_mass(sy[(AI, g, 0.4)]) - 0.1 or g == "XOR"


def test_human_exploration_raises_ai_share_for_maj_and_xor() -> None:
    sy = systems()
    assert sy[(HUMAN, "MAJ", 0.4)]["alpha_S"] > 0.52
    assert sy[(HUMAN, "XOR", 0.4)]["alpha_S"] > sy[(HUMAN, "XOR", 0.005)]["alpha_S"] + 0.03
    for g in ("AND", "OR", "MAJ"):
        assert sy[(HUMAN, g, 0.005)]["complex_support"]["FULL"] > 0.9
        assert sy[(HUMAN, g, 0.005)]["TRUE_MACRO_strict"] < 0.15
        assert sy[(HUMAN, g, 0.02)]["TRUE_MACRO_strict"] > 0.9


def test_global_noise_does_not_melt_complexes_to_empty() -> None:
    sy = systems()
    for g in GATES:
        for e in EPS_GRID:
            assert sy[(GLOBAL, g, e)]["complex_support"]["EMPTY"] < 0.11
        assert sy[(GLOBAL, g, 0.4)]["complex_support"]["EMPTY"] == 0.0


def test_cm_sensitivity() -> None:
    cs = load_artifact()["pyphi_audit"]["cm_sensitivity"]
    assert cs["n_checked"] == 120 and cs["n_differing"] == 0
