"""Checks for foundations/ai_memory_drift_and_stale_context_windows_in_triads."""
from __future__ import annotations

from foundations.ai_memory_drift_and_stale_context_windows_in_triads.study import (
    DS, GATES, REGIMES, load_artifact, present_mass, summarize, systems,
)

UNIF, ASYM, CATA = REGIMES


def test_design_complete() -> None:
    d = load_artifact()
    assert d["wave"] == 210
    assert len(d["systems"]) == 90
    assert {(s["arch"], s["gate"], s["value"]) for s in d["systems"]} == {(r, g, v) for r in REGIMES for g in GATES for v in DS}
    assert summarize()["n_errors"] == 0
    assert d["pyphi_audit"]["warnings"] == []
    assert d["pyphi_audit"]["max_stationary_residual"] < 1e-12
    assert d["pyphi_audit"]["systems_with_nonunique_stationary"] == []
    for s in d["systems"]:
        assert s["cm_mode"] == "minimal" and s["cm"] == s["cm_minimal"]
        assert s["stationary_residual"] < 1e-12
        assert len(s["states"]) == 8
        assert abs(sum(s["alpha"].values()) - 1.0) < 1e-4
        assert abs(s["alpha_S"] + s["alpha_H"] - 1.0) < 1e-5
        assert abs(sum(s["complex_support"].values()) - 1.0) < 1e-5


def test_baseline_identical_at_d0_and_symmetric() -> None:
    sy = systems()
    for g in GATES:
        ref = sy[(UNIF, g, 0.0)]
        for r in REGIMES[1:]:
            assert sy[(r, g, 0.0)]["tpm"] == ref["tpm"]
        assert abs(ref["alpha"]["W"] - ref["alpha"]["C"]) < 1e-6


def test_uniform_stale_memory_splits_ai_and_humans() -> None:
    sy = systems()
    m = load_artifact()["analysis"]["means"][UNIF]
    aS = [m[str(v)]["alpha_S"] for v in DS]
    assert all(b > a for a, b in zip(aS, aS[1:]))
    ref = sy[(UNIF, "AND", 1.0)]
    for g in GATES:  # S depends only on its own prior at d = 1
        hi = sy[(UNIF, g, 1.0)]
        assert hi["tpm"] == ref["tpm"]
        assert hi["complex_support"]["HUMAN_ONLY"] == 1.0
        assert present_mass(hi, "W+C") == 1.0 and present_mass(hi, "S") == 1.0
        assert hi["E_pi_phi_s"] == 0.0


def test_asymmetric_amnesia_favours_retained_w_and_equals_reset_for_xor_gates() -> None:
    sy = systems()
    for g in GATES:
        for v in DS[1:]:
            assert sy[(ASYM, g, v)]["alpha"]["W"] > sy[(ASYM, g, v)]["alpha"]["C"] or g in ("XOR", "XNOR")
    for g in ("AND", "OR", "MAJORITY"):
        hi = sy[(ASYM, g, 1.0)]
        assert hi["alpha"]["W"] > hi["alpha"]["C"]
        assert hi["complex_support"]["FULL"] > 0.6
    for g in ("XOR", "XNOR"):  # marginalizing C leaves XOR/XNOR uninformative: same as the reset
        for v in DS:
            assert sy[(ASYM, g, v)]["tpm"] == sy[(CATA, g, v)]["tpm"]
        assert sy[(ASYM, g, 1.0)]["complex_support"]["HUMAN_ONLY"] == 1.0


def test_catastrophic_reset_moves_complex_to_humans() -> None:
    sy = systems()
    m = load_artifact()["analysis"]["means"][CATA]
    aS = [m[str(v)]["alpha_S"] for v in DS]
    pwc = [m[str(v)]["alignment_P_W_eq_C"] for v in DS]
    assert all(b < a for a, b in zip(aS, aS[1:]))
    assert all(b < a for a, b in zip(pwc, pwc[1:]))
    ref = sy[(CATA, "AND", 1.0)]
    for g in GATES:
        hi = sy[(CATA, g, 1.0)]
        assert hi["tpm"] == ref["tpm"]
        assert hi["complex_support"]["HUMAN_ONLY"] == 1.0
        assert hi["dominant_complex_set"] == "W+C"


def test_cm_sensitivity_only_known_bug28_pattern() -> None:
    cs = load_artifact()["pyphi_audit"]["cm_sensitivity"]
    assert cs["n_checked"] == 90
    diffs = [r for r in cs["rows"] if r["differs"]]
    assert len(diffs) == 1
    for r in diffs:  # known Bug #28 pattern: unused declared edges change only E_pi[Phi]
        assert (r["arch"], r["gate"], r["value"]) == (ASYM, "AND", 1.0)
        assert list(r["diffs"]) == ["E_pi_Phi"]
