"""Checks for foundations/memory_horizon_and_stateful_context_windows."""
from __future__ import annotations

from foundations.memory_horizon_and_stateful_context_windows.study import (
    ARCHS4, GATES, MS, REGIMES3, RS, joint_mass, load_artifact, summarize, systems3, systems4)


def test_design_complete() -> None:
    d = load_artifact()
    assert len(d["systems_3node"]) == 75 and len(d["systems_4node"]) == 40
    assert {(s["arch"], s["gate"], s["value"]) for s in d["systems_3node"]} == {(a, g, v) for a in REGIMES3 for g in GATES for v in MS}
    assert {(s["arch"], s["gate"], s["value"]) for s in d["systems_4node"]} == {(a, g, v) for a in ARCHS4 for g in GATES for v in RS}
    assert summarize()["n_errors"] == 0
    for s in d["systems_3node"] + d["systems_4node"]:
        assert s["cm_mode"] == "minimal" and s["cm"] == s["cm_minimal"]
        assert s["stationary_residual"] < 1e-9
        assert len(s["states"]) == 2 ** len(s["cm"])
        assert abs(sum(s["alpha"].values()) - 1.0) < 1e-4
        assert abs(s["alpha_AI"] + s["alpha_H"] - 1.0) < 1e-5
        assert abs(sum(s["complex_support"].values()) - 1.0) < 1e-5


def test_algo_memory_raises_ai_share_and_detaches_singleton_S() -> None:
    sy = systems3()
    for g in GATES:
        a = [sy[("ALGO_MEMORY_ASYMMETRY", g, v)]["alpha_S"] for v in MS]
        assert a == sorted(a) and a[-1] > a[0]
        assert 0.58 < a[-1] < 0.60
        s = sy[("ALGO_MEMORY_ASYMMETRY", g, 0.9)]
        assert s["dominant_complex_set"] == "C | S | W"
        assert s["complex_support"]["PURE_AI"] > 0.88
        assert s["complex_support"]["FULL"] == 0.0
        assert s["TRUE_MACRO_strict"] == 0.0


def test_human_memory_raises_human_share() -> None:
    sy = systems3()
    for g in GATES:
        a = [sy[("HUMAN_MEMORY_ASYMMETRY", g, v)]["alpha_S"] for v in MS]
        assert a == sorted(a, reverse=True)
        assert sy[("HUMAN_MEMORY_ASYMMETRY", g, 0.9)]["complex_support"]["PURE_AI"] == 0.0
        assert sy[("HUMAN_MEMORY_ASYMMETRY", g, 0.9)]["alpha_H"] > 0.69


def test_symmetric_high_memory_freezes_into_singletons() -> None:
    sy = systems3()
    for g in GATES:
        s = sy[("SYMMETRIC_MEMORY", g, 0.9)]
        assert s["dominant_complex_set"] == "C | S | W"
        assert s["resolved_macro_all_singleton_mass"] > 0.8
    for g in ("LITERACY", "XOR", "MAJ"):
        assert sy[("SYMMETRIC_MEMORY", g, 0.9)]["TRUE_MACRO_strict"] == 0.0
        assert sy[("SYMMETRIC_MEMORY", g, 0.9)]["resolved_macro_all_singleton_mass"] > 0.999


def test_private_register_ai_share_and_joint_SM_complex() -> None:
    sy = systems4()
    for g in GATES:
        for r in RS:
            s = sy[("PRIVATE_AI_CONTEXT_REGISTER", g, r)]
            assert 0.63 < s["alpha_AI"] < 0.68
            assert s["complex_support"]["FULL"] == 0.0
        for r in (0.1, 0.4):
            assert joint_mass(sy[("PRIVATE_AI_CONTEXT_REGISTER", g, r)]) > 0.44
        assert joint_mass(sy[("PRIVATE_AI_CONTEXT_REGISTER", g, 0.9)]) < 1e-9


def test_shared_ledger_restores_human_share_only_at_low_retention() -> None:
    sy = systems4()
    q = load_artifact()["analysis"]["q2_private_vs_shared"]
    for g in GATES:
        gaps = [q[g][str(r)]["shared_minus_private_alpha_H"] for r in RS]
        assert gaps[0] > 0.06
        assert gaps[0] > gaps[-1]
        assert gaps[-1] >= -1e-9
        assert joint_mass(sy[("SHARED_INSTITUTIONAL_MEMORY", g, 0.1)]) < 0.2
        assert sy[("SHARED_INSTITUTIONAL_MEMORY", g, 0.9)]["alpha_M"] > sy[("PRIVATE_AI_CONTEXT_REGISTER", g, 0.9)]["alpha_M"]


def test_cm_sensitivity_is_known_wave107_pattern() -> None:
    cs = load_artifact()["pyphi_audit"]["cm_sensitivity"]
    assert cs["n_checked"] == 70 and cs["n_differing"] == 2
    for r in cs["rows"]:
        if r["differs"]:
            assert set(r["diffs"]) <= {"E_pi_Phi"}
