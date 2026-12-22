"""Checks for foundations/information_bottlenecks_and_lossy_compression."""
from __future__ import annotations

from foundations.information_bottlenecks_and_lossy_compression.study import (
    BS, GATES, REGIMES, load_artifact, summarize, systems, wc_main_mass,
)

PROMPT, OUTPUT, SYMM = REGIMES


def test_design_complete() -> None:
    d = load_artifact()
    assert len(d["systems"]) == 90
    assert {(s["arch"], s["gate"], s["value"]) for s in d["systems"]} == {(r, g, b) for r in REGIMES for g in GATES for b in BS}
    assert summarize()["n_errors"] == 0
    for s in d["systems"]:
        assert s["cm_mode"] == "minimal" and s["cm"] == s["cm_minimal"]
        assert s["stationary_residual"] < 1e-9
        assert len(s["states"]) == 8
        assert abs(sum(s["alpha"].values()) - 1.0) < 1e-4
        assert abs(s["alpha_S"] + s["alpha_H"] - 1.0) < 1e-5
        assert abs(sum(s["complex_support"].values()) - 1.0) < 1e-5


def test_hybrid_baseline_identical_at_zero_b() -> None:
    sy = systems()
    for g in GATES:
        ref = sy[(PROMPT, g, 0.0)]
        for r in REGIMES[1:]:
            assert sy[(r, g, 0.0)]["tpm"] == ref["tpm"]


def test_prompt_compression_coin_flip_S_still_holds_share() -> None:
    sy = systems()
    ref = sy[(PROMPT, GATES[0], 1.0)]
    for g in GATES:
        a = [sy[(PROMPT, g, b)]["alpha_S"] for b in BS]
        assert a == sorted(a, reverse=True)
        end = sy[(PROMPT, g, 1.0)]
        assert end["tpm"] == ref["tpm"]  # S' is a coin flip, so the gate no longer matters
        assert all(abs(row[1] - 0.5) < 1e-9 for row in end["tpm"])
        assert 0.27 < end["alpha_S"] < 0.29  # the coin-flip S still drives W and C
        assert wc_main_mass(end) > 0.999
        assert end["E_pi_phi_s"] == 0.0


def test_output_summarization_restores_WC_sooner_but_maj_keeps_ai_share() -> None:
    sy = systems()
    for g in GATES:
        a = [sy[(OUTPUT, g, b)]["alpha_S"] for b in BS]
        assert a == sorted(a, reverse=True)
        for b in BS[2:]:
            assert wc_main_mass(sy[(OUTPUT, g, b)]) > 0.999
    assert sy[(OUTPUT, "MAJ", 1.0)]["alpha_S"] > 0.37
    assert sy[(OUTPUT, "LITERACY", 1.0)]["alpha_S"] < sy[(PROMPT, "LITERACY", 1.0)]["alpha_S"]
    for g in GATES:
        assert sy[(OUTPUT, g, 1.0)]["alpha_H"] < 0.80


def test_symmetric_threshold() -> None:
    sy = systems()
    for g in GATES:
        for b in BS[1:]:
            assert wc_main_mass(sy[(SYMM, g, b)]) > 0.5  # {W, C} dominant from b = 0.2
        assert sy[(SYMM, g, 0.8)]["alpha_H"] < 0.80 or g != "MAJ"
        end = sy[(SYMM, g, 1.0)]
        assert abs(end["alpha_H"] - 1.0) < 1e-6 and end["alpha_S"] == 0.0
        assert wc_main_mass(end) > 0.999
    for g in ("LITERACY", "AND", "OR", "XOR"):
        assert sy[(SYMM, g, 0.8)]["alpha_H"] > 0.80
    assert 0.79 < sy[(SYMM, "MAJ", 0.8)]["alpha_H"] < 0.80


def test_cm_sensitivity() -> None:
    cs = load_artifact()["pyphi_audit"]["cm_sensitivity"]
    assert cs["n_checked"] == 90 and cs["n_differing"] == 0
    assert cs["n_minimal_not_full"] == 90
