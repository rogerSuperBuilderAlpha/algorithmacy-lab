"""Checks for foundations/human_calibration_and_automation_bias."""
from __future__ import annotations

from foundations.human_calibration_and_automation_bias.study import BETAS, GATES, REGIMES, load_artifact, summarize, systems


def test_design_complete() -> None:
    d = load_artifact()
    assert len(d["systems"]) == 90
    assert {(s["arch"], s["gate"], s["value"]) for s in d["systems"]} == {(r, g, b) for r in REGIMES for g in GATES for b in BETAS}
    assert summarize()["n_errors"] == 0
    for s in d["systems"]:
        assert s["cm_mode"] == "minimal" and s["cm"] == s["cm_minimal"]
        assert s["stationary_residual"] < 1e-9
        assert len(s["states"]) == 8
        assert abs(sum(s["alpha"].values()) - 1.0) < 1e-4
        assert abs(s["alpha_S"] + s["alpha_H"] - 1.0) < 1e-5
        assert abs(sum(s["complex_support"].values()) - 1.0) < 1e-5


def test_baseline_identical_at_zero_beta() -> None:
    sy = systems()
    for g in GATES:
        ref = sy[(REGIMES[0], g, 0.0)]
        for r in REGIMES[1:]:
            assert sy[(r, g, 0.0)]["tpm"] == ref["tpm"]


def test_single_skeptic_lowers_ai_share_but_no_human_complex() -> None:
    sy = systems()
    cc = load_artifact()["analysis"]["complex_checks"]["ASYMMETRIC_AUTOMATION_BIAS"]
    for g in GATES:
        a = [sy[("ASYMMETRIC_AUTOMATION_BIAS", g, b)]["alpha_S"] for b in BETAS]
        assert a == sorted(a, reverse=True)
        assert sy[("ASYMMETRIC_AUTOMATION_BIAS", g, 1.0)]["alpha_S"] > 0.27
        for b in BETAS:
            assert sy[("ASYMMETRIC_AUTOMATION_BIAS", g, b)]["complex_support"]["HUMAN_ONLY"] == 0.0
            assert cc[str(b)][g]["mass_WC_joint_complex_present"] == 0.0
    # the rubber-stamper W gains more share than the skeptic C
    for g in GATES:
        s = sy[("ASYMMETRIC_AUTOMATION_BIAS", g, 1.0)]
        assert s["alpha"]["W"] > s["alpha"]["C"]


def test_confirmation_bias_raises_human_share_and_fragments() -> None:
    sy = systems()
    cc = load_artifact()["analysis"]["complex_checks"]["CONFIRMATION_BIASED_RELIANCE"]
    for g in GATES:
        a = [sy[("CONFIRMATION_BIASED_RELIANCE", g, b)]["alpha_S"] for b in BETAS]
        assert a == sorted(a, reverse=True)
        end = sy[("CONFIRMATION_BIASED_RELIANCE", g, 1.0)]
        assert end["alpha_H"] > 0.72
        assert end["E_pi_phi_s"] == 0.0
        assert end["TRUE_MACRO_strict"] == 0.0
        assert cc["1.0"][g]["mass_all_singletons"] > 0.999
        assert end["dominant_complex_set"] == "C | W"


def test_contrarian_midrange_low_phi_and_full_opposition_restores_share() -> None:
    m = load_artifact()["analysis"]["means"]["ALGORITHM_AVERSION_CONTRARIAN"]
    assert m["0.4"]["E_pi_phi_s"] < m["0.0"]["E_pi_phi_s"]
    assert m["0.6"]["E_pi_phi_s"] < m["0.0"]["E_pi_phi_s"]
    assert m["0.4"]["E_pi_phi_s"] < m["1.0"]["E_pi_phi_s"]
    assert m["0.6"]["E_pi_phi_s"] < m["1.0"]["E_pi_phi_s"]
    assert abs(m["1.0"]["alpha_S"] - m["0.0"]["alpha_S"]) < 0.005
    assert m["1.0"]["TRUE_MACRO_strict"] > m["0.0"]["TRUE_MACRO_strict"]
    for b in BETAS:
        assert m[str(b)]["alpha_S"] > 0.45


def test_cm_sensitivity_is_known_wave107_pattern() -> None:
    cs = load_artifact()["pyphi_audit"]["cm_sensitivity"]
    assert cs["n_checked"] == 90 and cs["n_differing"] == 12
    for r in cs["rows"]:
        if r["differs"]:
            assert set(r["diffs"]) <= {"E_pi_Phi"}
