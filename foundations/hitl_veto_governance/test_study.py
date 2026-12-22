"""Checks for foundations/hitl_veto_governance."""
from __future__ import annotations

from foundations.hitl_veto_governance.study import load_artifact, summarize, systems


def test_design_complete() -> None:
    d = load_artifact()
    s = summarize()
    assert s["n_systems"] == 84
    assert s["n_errors"] == 0
    assert all(len(x["states"]) == 8 for x in d["systems"])
    assert max(x["stationary_residual"] for x in d["systems"]) < 1e-9
    for x in d["systems"]:
        assert abs(sum(x["alpha"].values()) - 1.0) < 1e-4
        assert x["TRUE_MACRO_lenient"] >= x["TRUE_MACRO_strict"] - 1e-12


def test_full_rubber_stamp_recovers_baseline_triad() -> None:
    sy = systems()
    for gate in ("AND", "XOR", "MAJ", "W_AND_NOT_C"):
        vals = [sy[(gate, rg, 1.0)] for rg in ("gatekeeper_veto", "disagreement_override", "dual_key")]
        for v in vals[1:]:
            assert v["tpm"] == vals[0]["tpm"]
            assert abs(v["TRUE_MACRO_strict"] - vals[0]["TRUE_MACRO_strict"]) < 1e-9
    assert abs(sy[("XOR", "dual_key", 1.0)]["TRUE_MACRO_strict"] - 0.905) < 1e-6
    assert abs(sy[("W_AND_NOT_C", "dual_key", 1.0)]["TRUE_MACRO_strict"] - 0.9525) < 1e-6


def test_oversight_cliffs() -> None:
    c = load_artifact()["cliffs"]
    assert c["W_AND_NOT_C|disagreement_override"]["r_star_strict_below_5pct"] == 0.1
    assert c["AND|dual_key"]["r_star_strict_below_5pct"] == 0.0
    assert c["MAJ|disagreement_override"]["r_star_strict_below_5pct"] == 0.5
    assert c["W_AND_NOT_C|gatekeeper_veto"]["r_star_strict_below_5pct"] is None


def test_hitl_traps() -> None:
    c = load_artifact()["cliffs"]
    assert summarize()["n_traps"] == 8
    assert c["MAJ|dual_key"]["max_intermediate_minus_r1_strict"] > 0.18
    assert c["AND|gatekeeper_veto"]["hitl_trap_strict"] is True
    assert c["XOR|dual_key"]["hitl_trap_strict"] is False


def test_human_dominance_declines_with_rubber_stamping() -> None:
    sy = systems()
    for gate in ("AND", "XOR", "MAJ", "W_AND_NOT_C"):
        for rg in ("gatekeeper_veto", "disagreement_override", "dual_key"):
            ratios = [sy[(gate, rg, r)]["human_vs_algo_dominance_ratio"] for r in (0.0, 0.1, 0.25, 0.5, 0.75, 0.9, 1.0)]
            assert all(b <= a + 1e-9 for a, b in zip(ratios, ratios[1:]))
            assert ratios[-1] > 1.0
