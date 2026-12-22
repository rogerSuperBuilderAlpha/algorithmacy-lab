"""Fast verification tests for foundations/multi_step_horizon_memory."""
from __future__ import annotations

from foundations.multi_step_horizon_memory.study import load_artifact, summarize


def test_multi_step_horizon_memory() -> None:
    s = summarize()
    assert s["n_systems"] == 48
    assert s["n_errors"] == 0
    assert s["n_nonfinite"] == 0
    assert s["max_pi_Tk_vs_pi_T1"] < 1e-8
    assert s["k1_D_CI_zero"] is True
    assert s["temporal_emergence_phi_s"] == ["MAJ", "NAND"]
    assert s["temporal_emergence_Phi"] == ["MAJ", "NAND"]
    assert s["and_or_same_phi_s_and_TM"] is True
    assert s["xor_collapsed_from_k3"] is True
    assert s["w_and_not_c_collapsed_from_k3"] is True
    assert s["even_k_phi_s_zero_mediators"] is True
    assert s["oracy_conditionally_independent_all_k"] is True
    assert s["literacy_tm_only_at_k5"] == [5]
    assert s["nonci_default_rejected"] == 35


def test_headline_values() -> None:
    d = load_artifact()
    S = {(r["triad"], r["k"]): r for r in d["systems"]}
    assert S[("MAJ", 2)]["E_pi_Phi"] == 16.421896
    assert S[("MAJ", 3)]["E_pi_phi_s"] == 0.095897
    assert S[("NAND", 3)]["E_pi_phi_s"] == 0.146056
    assert S[("XOR", 2)]["mass_TRUE_MACRO_strict"] == 0.82805
    assert S[("LITERACY", 5)]["dominant_macro_partition_CG"] == "((0, 2),)"
