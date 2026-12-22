"""Fast verification tests for foundations/human_heterogeneity_noise."""
from __future__ import annotations

from foundations.human_heterogeneity_noise.study import summarize


def test_census_completeness() -> None:
    s = summarize()
    assert s["formalism"] == "IIT_4_0_2026"
    assert s["n_rows"] == 66
    assert s["n_sweep_A"] == 36 and s["n_sweep_B"] == 30
    assert s["n_issues"] == 0


def test_expert_novice_sweep() -> None:
    s = summarize()
    assert s["and_A_never_100_TM"] is True
    assert s["maj_A_TM_at_coin_flip"] == 0.5
    assert s["lost_alpha_C_flows_to_W_in_AND"] is True
    assert s["maj_A_CG_star_at_high_noise"] == "WS"


def test_hallucinating_algorithm_and_cm_audit() -> None:
    s = summarize()
    assert s["phi_s_resonance_B"] is True
    assert s["xor_B_TM_constant"] is True
    assert s["n_full_cm_differences"] == 2
