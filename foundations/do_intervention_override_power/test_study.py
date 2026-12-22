"""Fast verification tests for foundations/do_intervention_override_power."""
from __future__ import annotations

from foundations.do_intervention_override_power.study import summarize


def test_census_completeness() -> None:
    s = summarize()
    assert s["formalism"] == "IIT_4_0_2026"
    assert s["n_baselines"] == 6
    assert s["n_interventions"] == 36
    assert s["n_soft_rows"] == 40
    assert s["n_issues"] == 0


def test_hard_override_effects() -> None:
    s = summarize()
    assert s["all_hard_pins_zero_micro_phi"] is True
    assert s["mediator_pins_zero_everything"] is True
    assert s["xor_all_pins_zero_true_macro"] is True


def test_do_tpm_vs_background_conditioning() -> None:
    s = summarize()
    assert s["a3_vs_b_equivalent"] == 8
    assert s["a2_vs_b_equivalent"] == 31
    assert s["a2_vs_b_divergent_cases"] == [
        "MAJ do(C=0)",
        "MAJ do(C=1)",
        "MAJ do(W=0)",
        "MAJ do(W=1)",
        "literacy_moderator do(S=1)",
    ]
    assert s["cm_overspec_changes"] == 12


def test_soft_override_dial() -> None:
    s = summarize()
    assert s["xor_soft_S1_nonmonotone"] is True
    assert s["xor_soft_S0_persists_to_075"] is True
    assert s["soft_q1_all_zero"] is True
