"""Checks for foundations/co_evolution_and_model_collapse_feedback."""
from __future__ import annotations

from foundations.co_evolution_and_model_collapse_feedback.study import GATES, REGIMES, XS, load_artifact, summarize, systems


def test_design_complete() -> None:
    d = load_artifact()
    assert len(d["systems"]) == 90
    assert {(s["arch"], s["gate"], s["value"]) for s in d["systems"]} == {(r, g, x) for r in REGIMES for g in GATES for x in XS}
    assert summarize()["n_errors"] == 0
    for s in d["systems"]:
        assert s["cm_mode"] == "minimal" and s["cm"] == s["cm_minimal"]
        assert s["stationary_residual"] < 1e-9
        assert len(s["states"]) == 8
        assert abs(sum(s["alpha"].values()) - 1.0) < 1e-4
        assert abs(s["alpha_S"] + s["alpha_H"] - 1.0) < 1e-5
        assert abs(sum(s["complex_support"].values()) - 1.0) < 1e-5


def test_baselines_match() -> None:
    sy = systems()
    for g in GATES:
        assert sy[("SYNTHETIC_SELF_TRAINING", g, 0.0)]["tpm"] == sy[("HUMAN_AI_CONVERGENCE_LOOP", g, 0.0)]["tpm"]
        assert sy[("FRESH_HUMAN_ANCHOR_MIXING", g, 0.0)]["tpm"] == sy[("SYNTHETIC_SELF_TRAINING", g, 0.6)]["tpm"]


def test_self_training_collapses_integration_raises_ai_share_detaches_S() -> None:
    sy = systems()
    for g in GATES:
        a = [sy[("SYNTHETIC_SELF_TRAINING", g, x)]["alpha_S"] for x in XS]
        assert a == sorted(a)
        end = sy[("SYNTHETIC_SELF_TRAINING", g, 1.0)]
        assert end["E_pi_phi_s"] == 0.0
        assert end["complex_support"]["PURE_AI"] > 0.999
        assert end["dominant_complex_set"] == "S"
        assert abs(end["alpha_S"] - 0.6549) < 0.001


def test_convergence_loop_reduces_ai_share_and_true_macro() -> None:
    sy = systems()
    m = load_artifact()["analysis"]["means"]["HUMAN_AI_CONVERGENCE_LOOP"]
    for g in GATES:
        a = [sy[("HUMAN_AI_CONVERGENCE_LOOP", g, x)]["alpha_S"] for x in XS]
        assert a == sorted(a, reverse=True)
        end = sy[("HUMAN_AI_CONVERGENCE_LOOP", g, 1.0)]
        assert abs(end["alpha_S"] - 1 / 3) < 1e-3
        assert end["E_pi_phi_s"] == 0.0
    for x in XS[1:]:
        assert m[str(x)]["TRUE_MACRO_strict"] < m["0.0"]["TRUE_MACRO_strict"]


def test_human_anchor_restores_human_complex_and_share() -> None:
    sy = systems()
    cc = load_artifact()["analysis"]["complex_checks"]["FRESH_HUMAN_ANCHOR_MIXING"]
    for g in GATES:
        a = [sy[("FRESH_HUMAN_ANCHOR_MIXING", g, x)]["alpha_S"] for x in XS]
        assert a == sorted(a, reverse=True)
        assert cc["0.0"][g]["mass_WC_joint_complex_present"] == 0.0
        assert cc["0.2"][g]["mass_WC_joint_complex_present"] > 0.1
        assert cc["0.4"][g]["mass_WC_joint_complex_present"] > 0.8
        assert cc["1.0"][g]["mass_WC_joint_complex_present"] > 0.999
        assert sy[("FRESH_HUMAN_ANCHOR_MIXING", g, 1.0)]["E_pi_phi_s"] == 0.0
    for g in ("AND", "OR", "MAJ"):
        assert cc["0.6"][g]["mass_S_singleton_main"] == 0.0


def test_cm_sensitivity_is_known_wave107_pattern() -> None:
    cs = load_artifact()["pyphi_audit"]["cm_sensitivity"]
    assert cs["n_checked"] == 90 and cs["n_differing"] == 2
    for r in cs["rows"]:
        if r["differs"]:
            assert set(r["diffs"]) <= {"E_pi_Phi"}
