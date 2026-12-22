"""Checks for foundations/regulatory_audit_and_third_party_oversight."""
from __future__ import annotations

from foundations.regulatory_audit_and_third_party_oversight.study import AS, GATES, REGIMES, load_artifact, summarize, systems


def test_design_complete() -> None:
    d = load_artifact()
    assert len(d["systems"]) == 60
    assert {(s["arch"], s["gate"], s["value"]) for s in d["systems"]} == {(r, g, a) for r in REGIMES for g in GATES for a in AS}
    assert summarize()["n_errors"] == 0
    for s in d["systems"]:
        assert s["cm_mode"] == "minimal" and s["cm"] == s["cm_minimal"]
        assert s["stationary_residual"] < 1e-9
        assert len(s["states"]) == 16
        assert abs(sum(s["alpha"].values()) - 1.0) < 1e-4
        assert abs(s["alpha_AI"] + s["alpha_H"] - 1.0) < 1e-5
        assert abs(s["alpha_S"] + s["alpha_A"] - s["alpha_AI"]) < 1e-5
        assert abs(sum(s["complex_support"].values()) - 1.0) < 1e-5


def test_compliance_loop_shifts_share_from_humans_to_auditor() -> None:
    sy = systems()
    m = load_artifact()["analysis"]["means"]["COMPLIANCE_LOOP_ON_AI"]
    assert m["1.0"]["alpha_H"] < m["0.0"]["alpha_H"] - 0.08
    assert m["1.0"]["alpha_A"] > m["0.0"]["alpha_A"] + 0.08
    for g in GATES:
        assert abs(sy[("COMPLIANCE_LOOP_ON_AI", g, 1.0)]["alpha_S"] - 0.355) < 0.002
    # all gates converge to the same system at a = 1 (S copies A)
    ref = sy[("COMPLIANCE_LOOP_ON_AI", "LITERACY", 1.0)]["tpm"]
    for g in GATES:
        assert sy[("COMPLIANCE_LOOP_ON_AI", g, 1.0)]["tpm"] == ref


def test_human_alerts_lower_ai_share_and_bring_human_complex() -> None:
    sy = systems()
    cc = load_artifact()["analysis"]["complex_by_gate"]["HUMAN_FACING_AUDIT_ALERTS"]
    for g in GATES:
        a = [sy[("HUMAN_FACING_AUDIT_ALERTS", g, v)]["alpha_S"] for v in AS]
        assert a == sorted(a, reverse=True)
        assert cc[g]["0.0"]["WC"] == 0.0
        assert max(cc[g][str(v)]["WC"] for v in AS[1:]) > 0.1
        assert cc[g]["1.0"]["SA"] == 0.0


def test_co_signing_transfers_dominance_to_regulator() -> None:
    sy = systems()
    m = load_artifact()["analysis"]["means"]["REGULATORY_CO_SIGNING"]
    for g in GATES:
        lo, hi = sy[("REGULATORY_CO_SIGNING", g, 0.0)], sy[("REGULATORY_CO_SIGNING", g, 1.0)]
        assert hi["alpha_A"] > hi["alpha_S"]  # regulator overtakes AI
        assert abs(lo["alpha_H"] - hi["alpha_H"]) < 0.01  # human share unchanged
        assert hi["dominant_complex_set"] == "W+C+A"
    assert m["0.33"]["TRUE_MACRO_strict"] > 0.8


def test_cm_sensitivity_is_known_wave107_pattern() -> None:
    cs = load_artifact()["pyphi_audit"]["cm_sensitivity"]
    assert cs["n_checked"] == 60 and cs["n_differing"] == 17
    for r in cs["rows"]:
        if r["differs"]:
            assert set(r["diffs"]) <= {"E_pi_Phi"}
