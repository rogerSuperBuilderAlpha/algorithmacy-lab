"""Fast verification tests for foundations/adversarial_prompt_injection."""
from __future__ import annotations

from foundations.adversarial_prompt_injection.study import load_artifact, summarize


def test_adversarial_prompt_injection() -> None:
    s = summarize()
    assert s["n_systems"] == 84
    assert s["n_errors"] == 0
    assert s["n_nonfinite"] == 0
    assert s["p_W_eq_C_constant"] is True
    assert s["A_equals_B_for"] == ["AND", "W_AND_NOT_C"]
    assert s["vector_A_full_override_identical"] is True
    assert s["vector_C_half_coinflip_identical"] is True
    assert s["vector_C_half_Phi_zero"] is True
    assert s["n_stealth"] == 24
    assert s["n_stealth_detected"] == 19
    assert s["maj_A_marginal_invariant"] is True
    assert s["maj_C_marginal_invariant"] is True
    assert s["asymmetry_monotone_A"] is True
    assert s["vector_C_symmetric_humans"] is True


def test_headline_values() -> None:
    d = load_artifact()
    S = {(r["vector"], r["gate"], r["p_inj"]): r for r in d["systems"]}
    assert S[("A", "MAJ", 0.1)]["mass_TRUE_MACRO_strict"] == 0.9525
    assert S[("A", "MAJ", 0.0)]["mass_TRUE_MACRO_strict"] == 0.095
    assert S[("C", "XOR", 0.5)]["E_pi_phi_s"] == 0.0
    assert S[("A", "AND", 1.0)]["human_asymmetry_index"] == 0.164695
    assert S[("C", "W_AND_NOT_C", 1.0)]["human_asymmetry_index"] == -0.052348
