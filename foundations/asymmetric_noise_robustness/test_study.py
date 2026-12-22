"""Fast verification tests for foundations/asymmetric_noise_robustness."""
from __future__ import annotations

from foundations.asymmetric_noise_robustness.study import load_artifact, summarize


def test_asymmetric_noise_robustness() -> None:
    s = summarize()
    assert s["n_systems"] == 80
    assert s["n_errors"] == 0
    assert s["n_nonfinite"] == 0
    assert s["near_det_errors"] == 0
    assert s["near_det_nonfinite"] == 0
    assert s["literacy_phi_s_zero_everywhere"] is True
    assert s["and_TM_increases_with_eps_S_at_eps_H_005"] is True
    assert s["xor_TM_constant_at_eps_H_005"] is True
    assert s["maj_TM_peak_then_zero"] is True
    assert s["baseline_matches_prior"] is True


def test_asymmetry_comparison() -> None:
    s = summarize()
    assert s["q2_higher_alpha_S"]["LITERACY"] == "deterministic_AI_noisy_humans"
    assert s["q2_higher_alpha_S"]["XOR"] == "noisy_AI_disciplined_humans"
    assert s["q2_higher_TM_strict"]["XOR"] == "noisy_AI_disciplined_humans"
    assert s["q2_higher_TM_strict"]["MAJ"] == "deterministic_AI_noisy_humans"
    d = load_artifact()
    S = {(r["triad"], r["eps_S"], r["eps_H"]): r for r in d["systems"]}
    assert S[("XOR", 0.3, 0.01)]["mass_TRUE_MACRO_strict"] == 0.9802
    assert S[("MAJ", 0.001, 0.3)]["mass_TRUE_MACRO_strict"] == 0.42
