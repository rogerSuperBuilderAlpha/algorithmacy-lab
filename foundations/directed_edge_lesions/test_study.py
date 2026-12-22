"""Fast verification tests for foundations/directed_edge_lesions."""
from __future__ import annotations

from foundations.directed_edge_lesions.study import summarize


def test_census_completeness() -> None:
    s = summarize()
    assert s["formalism"] == "IIT_4_0_2026"
    assert s["n_rows"] == 54
    assert s["triads"] == ["AND", "LITERACY", "MAJ", "ORACY", "W_AND_NOT_C", "XOR"]
    assert s["n_issues"] == 0


def test_single_cuts_micro_vs_macro() -> None:
    s = summarize()
    assert s["all_single_cuts_zero_phi_s"] is True
    assert s["and_input_cut_raises_TM_to_100"] is True
    assert s["maj_input_cut_raises_TM_to_100"] is True
    assert s["literacy_output_cut_creates_TM"] is True


def test_elimination_and_cm_audit() -> None:
    s = summarize()
    assert s["xor_any_single_cut_eliminates_TM"] is True
    assert s["oracy_any_single_cut_eliminates_TM"] is True
    assert abs(s["xor_mirror_phi_gap"] - 0.11) < 1e-3
    assert s["n_full_cm_differences"] == 3
