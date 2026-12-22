"""Fast verification tests for foundations/algorithmic_personalization_vs_broadcast."""
from __future__ import annotations

from foundations.algorithmic_personalization_vs_broadcast.study import summarize


def test_personalization_study() -> None:
    s = summarize()
    assert s["n_systems"] == 60
    assert s["n_errors"] == 0
    assert s["n_nonfinite"] == 0
    assert all(v == 1.0 for v in s["echo_gamma1_both_echo"].values())
    assert all(v == 1.0 for v in s["cross_gamma1_full4"].values())
    assert s["echo_gamma_star_majority"]["AND"] == 0.33
    assert s["echo_gamma_star_majority"]["XOR"] == 0.67
    assert s["alignment_gamma1"] == [0.5]


def test_human_dyad_and_cm() -> None:
    s = summarize()
    assert s["max_mass_WC_is_a_complex"] == 0.0
    assert s["cm_differences"] == 0
    assert s["backbone_MAJ_Phi"][1] > 200
