"""Checks for foundations/human_veto_and_kill_switch_governance."""
from __future__ import annotations

from foundations.human_veto_and_kill_switch_governance.study import GATES, REGIMES, VS, load_artifact, summarize, systems


def test_design_complete() -> None:
    d = load_artifact()
    assert len(d["systems"]) == 90
    assert {(s["arch"], s["gate"], s["value"]) for s in d["systems"]} == {(r, g, v) for r in REGIMES for g in GATES for v in VS}
    assert summarize()["n_errors"] == 0
    for s in d["systems"]:
        assert s["cm_mode"] == "minimal" and s["cm"] == s["cm_minimal"]
        assert s["stationary_residual"] < 1e-9
        assert len(s["states"]) == 8
        assert abs(sum(s["alpha"].values()) - 1.0) < 1e-4
        assert abs(s["alpha_S"] + s["alpha_H"] - 1.0) < 1e-5
        assert abs(sum(s["complex_support"].values()) - 1.0) < 1e-5


def test_baseline_identical_at_zero_v() -> None:
    sy = systems()
    for g in GATES:
        ref = sy[(REGIMES[0], g, 0.0)]
        for r in REGIMES[1:]:
            assert sy[(r, g, 0.0)]["tpm"] == ref["tpm"]


def test_unilateral_veto_creates_W_dominated_hierarchy() -> None:
    sy = systems()
    cc = load_artifact()["analysis"]["complex_checks"]["UNILATERAL_HUMAN_VETO"]
    for g in GATES:
        a = [sy[("UNILATERAL_HUMAN_VETO", g, v)]["alpha_S"] for v in VS]
        assert a == sorted(a, reverse=True)
        end = sy[("UNILATERAL_HUMAN_VETO", g, 1.0)]
        assert end["alpha"]["W"] > end["alpha"]["C"]
        assert end["alpha"]["W"] > end["alpha_S"]
        assert end["E_pi_phi_s"] == 0.0
        for v in VS:
            assert cc[str(v)][g]["mass_WC_joint_complex_present"] == 0.0


def test_dual_sign_off_lowers_ai_share_without_empty_states() -> None:
    sy = systems()
    for g in GATES:
        a = [sy[("DUAL_HUMAN_SIGN_OFF", g, v)]["alpha_S"] for v in VS]
        assert a == sorted(a, reverse=True)
        assert sy[("DUAL_HUMAN_SIGN_OFF", g, 1.0)]["alpha_H"] > 0.66
        assert abs(sy[("DUAL_HUMAN_SIGN_OFF", g, 1.0)]["alpha"]["W"] - sy[("DUAL_HUMAN_SIGN_OFF", g, 1.0)]["alpha"]["C"]) < 1e-6
        for v in VS[1:]:  # v = 0 is the baseline, where EMPTY mass is 0.095 for some gates
            assert sy[("DUAL_HUMAN_SIGN_OFF", g, v)]["complex_support"]["EMPTY"] == 0.0


def test_kill_switch_lowers_ai_share_but_collapses_integration() -> None:
    sy = systems()
    m = load_artifact()["analysis"]["means"]["EMERGENCY_KILL_SWITCH_FALLBACK"]
    cc = load_artifact()["analysis"]["complex_checks"]["EMERGENCY_KILL_SWITCH_FALLBACK"]
    for g in GATES:
        a = [sy[("EMERGENCY_KILL_SWITCH_FALLBACK", g, v)]["alpha_S"] for v in VS]
        assert a == sorted(a, reverse=True)
        assert sy[("EMERGENCY_KILL_SWITCH_FALLBACK", g, 1.0)]["E_pi_phi_s"] == 0.0
    assert m["1.0"]["support_EMPTY"] > 0.8
    for v in VS:
        assert sum(cc[str(v)][g]["mass_WC_joint_complex_present"] for g in GATES) / len(GATES) < 0.05


def test_cm_sensitivity_is_known_wave107_pattern() -> None:
    cs = load_artifact()["pyphi_audit"]["cm_sensitivity"]
    assert cs["n_checked"] == 90 and cs["n_differing"] == 11
    for r in cs["rows"]:
        if r["differs"]:
            assert set(r["diffs"]) <= {"E_pi_Phi"}
