"""Checks for foundations/private_ai_copilots_vs_shared_mediation_in_quads."""
from __future__ import annotations

from foundations.private_ai_copilots_vs_shared_mediation_in_quads.study import (
    GATES, KS, REGIMES, load_artifact, present_mass, summarize, systems,
)

SILO, A2A, BYPASS = REGIMES


def test_design_complete() -> None:
    d = load_artifact()
    assert len(d["systems"]) == 60
    assert {(s["arch"], s["gate"], s["value"]) for s in d["systems"]} == {(r, g, k) for r in REGIMES for g in GATES for k in KS}
    assert summarize()["n_errors"] == 0
    assert d["pyphi_audit"]["warnings"] == []
    assert d["pyphi_audit"]["max_stationary_residual"] < 1e-12
    for s in d["systems"]:
        assert s["cm_mode"] == "minimal" and s["cm"] == s["cm_minimal"]
        assert s["stationary_residual"] < 1e-12
        assert len(s["states"]) == 16
        assert abs(sum(s["alpha"].values()) - 1.0) < 1e-4
        assert abs(s["alpha"]["S_W"] + s["alpha"]["S_C"] - s["alpha_AI"]) < 1e-5
        assert abs(s["alpha_AI"] + s["alpha_H"] - 1.0) < 1e-5
        assert abs(sum(s["complex_support"].values()) - 1.0) < 1e-5


def test_baseline_identical_at_k0_and_symmetric() -> None:
    sy = systems()
    for g in GATES:
        ref = sy[(SILO, g, 0.0)]
        for r in REGIMES[1:]:
            assert sy[(r, g, 0.0)]["tpm"] == ref["tpm"]
        assert abs(ref["alpha"]["W"] - ref["alpha"]["C"]) < 1e-6
        assert abs(ref["alpha"]["S_W"] - ref["alpha"]["S_C"]) < 1e-6


def test_private_silos_split_at_intermediate_k_but_not_at_full_k() -> None:
    sy = systems()
    for g in GATES:
        mid = sy[(SILO, g, 0.75)]
        assert present_mass(mid, "W+S_W") > 0.5 and present_mass(mid, "S_C+C") > 0.5
        assert present_mass(mid, "W+C") < 0.05
        end = sy[(SILO, g, 1.0)]
        assert end["complex_support"]["FULL"] > 0.7
        assert present_mass(end, "W+S_W") < 0.3
    ref = sy[(SILO, GATES[0], 1.0)]
    for g in GATES:  # copilots copy their owners, so the gate no longer matters
        assert sy[(SILO, g, 1.0)]["tpm"] == ref["tpm"]
    m = load_artifact()["analysis"]["means"][SILO]
    assert abs(m["1.0"]["alpha_H"] - m["0.0"]["alpha_H"]) < 0.02
    assert m["0.75"]["present_W+S_W"] > m["1.0"]["present_W+S_W"]


def test_agent_to_agent_sync_creates_ai_dyad_and_captures_share() -> None:
    sy = systems()
    for g in GATES:
        assert present_mass(sy[(A2A, g, 0.0)], "S_W+S_C") == 0.0
        for k in (0.25, 0.5, 0.75, 1.0):
            assert sy[(A2A, g, k)]["alpha_AI"] > sy[(A2A, g, 0.0)]["alpha_AI"]
        end = sy[(A2A, g, 1.0)]
        assert abs(present_mass(end, "S_W+S_C") - 1.0) < 1e-6
        assert abs(present_mass(end, "W+C") - 1.0) < 1e-6
        assert end["alpha_AI"] > 0.6 > end["alpha_H"]
        assert end["E_pi_phi_s"] == 0.0
    m = load_artifact()["analysis"]["means"][A2A]
    assert m["1.0"]["alpha_AI"] > m["1.0"]["alpha_H"]
    assert m["0.0"]["alpha_AI"] < m["0.0"]["alpha_H"]


def test_human_direct_bypass_makes_human_dyad_main_complex() -> None:
    sy = systems()
    for g in GATES:
        for k in (0.5, 0.75, 1.0):
            s = sy[(BYPASS, g, k)]
            assert s["complex_support"]["HUMAN_ONLY"] == 1.0
            assert abs(present_mass(s, "W+C") - 1.0) < 1e-6
        assert sy[(BYPASS, g, 1.0)]["alpha_H"] > sy[(BYPASS, g, 0.0)]["alpha_H"]
        assert sy[(BYPASS, g, 1.0)]["alpha"]["S_W"] > 0.1  # copilots keep a share even when ignored by humans
    m = load_artifact()["analysis"]["means"][BYPASS]
    assert m["1.0"]["alpha_H"] > 0.68


def test_cm_sensitivity_is_known_wave107_pattern() -> None:
    cs = load_artifact()["pyphi_audit"]["cm_sensitivity"]
    assert cs["n_checked"] == 60 and cs["n_differing"] == 4
    for r in cs["rows"]:
        if r["differs"]:
            assert set(r["diffs"]) <= {"E_pi_Phi"}
