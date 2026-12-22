"""Checks for foundations/delegation_chains_and_multi_hop_ai_agent_cascades."""
from __future__ import annotations

from foundations.delegation_chains_and_multi_hop_ai_agent_cascades.study import (
    DS, GATES, REGIMES, load_artifact, present_mass, summarize, systems,
)

SERIAL, MANAGER, VERIFIED = REGIMES


def test_design_complete() -> None:
    d = load_artifact()
    assert len(d["systems"]) == 60
    assert {(s["arch"], s["gate"], s["value"]) for s in d["systems"]} == {(r, g, x) for r in REGIMES for g in GATES for x in DS}
    assert summarize()["n_errors"] == 0
    for s in d["systems"]:
        assert s["cm_mode"] == "minimal" and s["cm"] == s["cm_minimal"]
        assert s["stationary_residual"] < 1e-12
        assert len(s["states"]) == 16
        assert abs(sum(s["alpha"].values()) - 1.0) < 1e-4
        assert abs(s["alpha_AI"] + s["alpha_H"] - 1.0) < 1e-5
        assert abs(sum(s["complex_support"].values()) - 1.0) < 1e-5


def test_verified_equals_serial_at_zero_d() -> None:
    sy = systems()
    for g in GATES:
        assert sy[(VERIFIED, g, 0.0)]["tpm"] == sy[(SERIAL, g, 0.0)]["tpm"]


def test_serial_chain_amplifies_ai_share_and_loses_WC() -> None:
    sy = systems()
    for g in GATES:
        lo, hi = sy[(SERIAL, g, 0.0)], sy[(SERIAL, g, 1.0)]
        assert hi["alpha_AI"] > lo["alpha_AI"] + 0.15
        assert hi["alpha_S2"] > lo["alpha_S2"] + 0.2
        assert present_mass(lo, "W+C") > 0.999
        assert present_mass(hi, "W+C") == 0.0
        for d in DS:
            assert present_mass(sy[(SERIAL, g, d)], "S1+S2") == 0.0  # no autonomous AI sub-complex


def test_manager_worker_concentrates_share_in_planner() -> None:
    sy = systems()
    for g in GATES:
        lo, hi = sy[(MANAGER, g, 0.0)], sy[(MANAGER, g, 1.0)]
        assert hi["alpha_S1"] > lo["alpha_S1"]
        assert hi["alpha_S1"] > hi["alpha_S2"]
        assert hi["alpha_AI"] > lo["alpha_AI"]
        for d in DS:
            assert present_mass(sy[(MANAGER, g, d)], "W+C") == 0.0
    m = load_artifact()["analysis"]["means"][MANAGER]
    assert m["0.0"]["alpha_AI"] > 0.6 and m["1.0"]["alpha_AI"] > 0.67


def test_verification_limits_ai_share_but_does_not_keep_WC_at_full_d() -> None:
    sy = systems()
    for g in GATES:
        v, s = sy[(VERIFIED, g, 1.0)], sy[(SERIAL, g, 1.0)]
        assert v["alpha_AI"] < s["alpha_AI"] - 0.1
        assert v["alpha_H"] > s["alpha_H"] + 0.1
        assert v["alpha_S1"] < s["alpha_S1"]
        assert present_mass(v, "W+C") == 0.0
        assert v["dominant_complex_set"] == "W+S2+C"
    m = load_artifact()["analysis"]["means"]
    assert m[VERIFIED]["0.25"]["present_W+C"] > m[SERIAL]["0.25"]["present_W+C"]  # mean over gates; LITERACY is an exception


def test_cm_sensitivity_is_known_wave107_pattern() -> None:
    cs = load_artifact()["pyphi_audit"]["cm_sensitivity"]
    assert cs["n_checked"] == 60 and cs["n_differing"] == 7
    for r in cs["rows"]:
        if r["differs"]:
            assert set(r["diffs"]) <= {"E_pi_Phi"}
