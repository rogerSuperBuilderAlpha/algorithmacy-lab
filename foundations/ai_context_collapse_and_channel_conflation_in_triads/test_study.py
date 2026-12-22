"""Checks for foundations/ai_context_collapse_and_channel_conflation_in_triads."""
from __future__ import annotations

from foundations.ai_context_collapse_and_channel_conflation_in_triads.study import (
    GATES, KS, REGIMES, load_artifact, summarize, systems,
)

BROAD, SELF, ROLE = REGIMES


def test_design_complete() -> None:
    d = load_artifact()
    assert d["wave"] == 209
    assert len(d["systems"]) == 90
    assert {(s["arch"], s["gate"], s["value"]) for s in d["systems"]} == {(r, g, k) for r in REGIMES for g in GATES for k in KS}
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


def test_baseline_identical_at_k0_and_symmetric() -> None:
    sy = systems()
    for g in GATES:
        ref = sy[(BROAD, g, 0.0)]
        for r in REGIMES[1:]:
            assert sy[(r, g, 0.0)]["tpm"] == ref["tpm"]
        assert abs(ref["alpha"]["W"] - ref["alpha"]["C"]) < 1e-6


def test_broadcast_converges_to_majority_with_humans_copying_s() -> None:
    sy = systems()
    # at k = 1 both humans copy S and S is MAJORITY(W, S, C): one TPM for all 5 gates
    ref = sy[(BROAD, "MAJORITY", 1.0)]
    for g in GATES:
        assert sy[(BROAD, g, 1.0)]["tpm"] == ref["tpm"]
        for row in ref["tpm"]:
            assert row[0] == row[2]
    m = load_artifact()["analysis"]["means"][BROAD]
    aS = [m[str(k)]["alpha_S"] for k in KS]
    pwc = [m[str(k)]["alignment_P_W_eq_C"] for k in KS]
    assert all(b > a for a, b in zip(aS, aS[1:]))
    assert all(b > a for a, b in zip(pwc, pwc[1:]))
    assert m["1.0"]["support_EMPTY"] > 0.65


def test_self_censorship_collapses_complexes() -> None:
    sy = systems()
    m = load_artifact()["analysis"]["means"][SELF]
    assert m["1.0"]["support_EMPTY"] > 0.98
    assert m["1.0"]["E_pi_phi_s"] == 0.0
    phi = [m[str(k)]["E_pi_Phi"] for k in KS]
    assert all(b < a for a, b in zip(phi, phi[1:]))
    for g in GATES:
        assert sy[(SELF, g, 1.0)]["complex_support"]["EMPTY"] > 0.90


def test_role_compartmentalization_favours_w_and_splits_by_gate() -> None:
    sy = systems()
    m = load_artifact()["analysis"]["means"][ROLE]
    aW = [m[str(k)]["alpha_W"] for k in KS]
    aC = [m[str(k)]["alpha_C"] for k in KS]
    assert all(b > a for a, b in zip(aW, aW[1:]))
    assert all(b < a for a, b in zip(aC, aC[1:]))
    for g in GATES:
        for k in KS[1:]:
            assert sy[(ROLE, g, k)]["alpha"]["W"] > sy[(ROLE, g, k)]["alpha"]["C"]
    for g in ("AND", "OR", "MAJORITY"):
        assert sy[(ROLE, g, 1.0)]["complex_support"]["EMPTY"] > 0.80
    for g in ("XOR", "XNOR"):
        assert sy[(ROLE, g, 1.0)]["complex_support"]["FULL"] == 1.0


def test_cm_sensitivity_only_known_bug28_pattern() -> None:
    cs = load_artifact()["pyphi_audit"]["cm_sensitivity"]
    assert cs["n_checked"] == 90
    diffs = [r for r in cs["rows"] if r["differs"]]
    assert len(diffs) == 5
    for r in diffs:  # known Bug #28 pattern: unused declared edges change only E_pi[Phi]
        assert r["arch"] == BROAD and r["value"] == 1.0
        assert list(r["diffs"]) == ["E_pi_Phi"]
