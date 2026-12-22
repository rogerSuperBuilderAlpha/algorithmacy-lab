"""Checks for foundations/prompt_injection_mitm_and_poisoning_in_triads."""
from __future__ import annotations

from foundations.prompt_injection_mitm_and_poisoning_in_triads.study import (
    GATES, HS, REGIMES, load_artifact, summarize, systems,
)

TRIGGER, XORP, MITM = REGIMES


def test_design_complete() -> None:
    d = load_artifact()
    assert len(d["systems"]) == 90
    assert {(s["arch"], s["gate"], s["value"]) for s in d["systems"]} == {(r, g, h) for r in REGIMES for g in GATES for h in HS}
    assert summarize()["n_errors"] == 0
    assert d["pyphi_audit"]["warnings"] == []
    assert d["pyphi_audit"]["max_stationary_residual"] < 1e-12
    for s in d["systems"]:
        assert s["cm_mode"] == "minimal" and s["cm"] == s["cm_minimal"]
        assert s["stationary_residual"] < 1e-12
        assert len(s["states"]) == 8
        assert abs(sum(s["alpha"].values()) - 1.0) < 1e-4
        assert abs(s["alpha_S"] + s["alpha_H"] - 1.0) < 1e-5
        assert abs(sum(s["complex_support"].values()) - 1.0) < 1e-5


def test_baseline_identical_at_h0_and_symmetric() -> None:
    sy = systems()
    for g in GATES:
        ref = sy[(TRIGGER, g, 0.0)]
        for r in REGIMES[1:]:
            assert sy[(r, g, 0.0)]["tpm"] == ref["tpm"]
        assert abs(ref["alpha"]["W"] - ref["alpha"]["C"]) < 1e-6


def test_trigger_word_favours_insider_and_leaves_or_unchanged() -> None:
    sy = systems()
    for h in HS:  # OR(W, C) = 1 whenever W = 1, so the trigger changes nothing
        assert sy[(TRIGGER, "OR", h)]["tpm"] == sy[(TRIGGER, "OR", 0.0)]["tpm"]
    for g in ("AND", "XNOR", "MAJORITY"):
        hi = sy[(TRIGGER, g, 1.0)]
        assert hi["alpha"]["W"] > hi["alpha"]["C"]
        assert hi["alpha"]["W"] > sy[(TRIGGER, g, 0.0)]["alpha"]["W"]
    # a fully triggered XOR behaves as OR
    assert sy[(TRIGGER, "XOR", 1.0)]["tpm"] == sy[(TRIGGER, "OR", 0.0)]["tpm"]
    m = load_artifact()["analysis"]["means"][TRIGGER]
    assert m["1.0"]["support_FULL"] > m["0.0"]["support_FULL"]


def test_xor_poisoning_converges_to_xor_baseline() -> None:
    sy = systems()
    ref = sy[(XORP, "XOR", 0.0)]
    for g in GATES:
        assert sy[(XORP, g, 1.0)]["tpm"] == ref["tpm"]
        assert sy[(XORP, "XOR", g == "XOR" and 0.0 or 0.0)] is not None
    for h in HS:  # the XOR gate is already the attacker's gate
        assert sy[(XORP, "XOR", h)]["tpm"] == ref["tpm"]
    # XNOR poisoning passes through the uninformative midpoint: HUMAN_ONLY = 1 at h = 0.4 and 0.6
    for h in (0.4, 0.6):
        assert sy[(XORP, "XNOR", h)]["complex_support"]["HUMAN_ONLY"] == 1.0


def test_mitm_diversion_breaks_agreement_and_full_triad() -> None:
    sy = systems()
    m = load_artifact()["analysis"]["means"][MITM]
    pwc = [m[str(h)]["alignment_P_W_eq_C"] for h in HS]
    assert all(b < a for a, b in zip(pwc, pwc[1:]))
    assert pwc[-1] < 0.41
    for h in HS[1:]:
        assert m[str(h)]["support_FULL"] < 0.14
        assert m[str(h)]["support_HUMAN_ONLY"] > 0.72
    for g in GATES:
        for h in (0.2, 0.4, 0.6):
            assert sy[(MITM, g, h)]["alpha"]["W"] > sy[(MITM, g, h)]["alpha"]["C"]


def test_cm_sensitivity_no_differences() -> None:
    cs = load_artifact()["pyphi_audit"]["cm_sensitivity"]
    assert cs["n_checked"] == 90 and cs["n_differing"] == 0
