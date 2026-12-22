"""Fast verification tests for foundations/human_exit_and_onboarding_turnover."""
from __future__ import annotations

from foundations.human_exit_and_onboarding_turnover.study import load_artifact, summarize


def test_turnover_study() -> None:
    s = summarize()
    assert s["n_systems"] == 105
    assert s["n_errors"] == 0
    assert s["n_nonfinite"] == 0
    assert s["baseline_matches_prior"] is True
    assert s["r_star_human_turnover"]["XOR"] == 0.1
    assert s["r_star_human_turnover"]["MAJ"] == 1.0
    assert s["r_star_asymmetric"]["LITERACY"] is None
    assert s["r_star_algo_reboot"]["MAJ"] == 0.1
    assert s["r_star_algo_reboot"]["XOR"] == 1.0


def test_shares_complexes_and_cm() -> None:
    s = summarize()
    assert s["human_turnover_alpha_S_r0_r1"]["MAJ"][1] > s["human_turnover_alpha_S_r0_r1"]["MAJ"][0]
    assert s["human_turnover_alpha_S_r0_r1"]["AND"][1] < s["human_turnover_alpha_S_r0_r1"]["AND"][0]
    assert all(abs(v - 0.49118) < 1e-9 for v in s["algo_reboot_alpha_S_r1"].values())
    assert s["asym_SC_micro_mass_r1"]["LITERACY"] == 1.0
    assert s["asym_SC_micro_mass_r1"]["XOR"] == 0
    assert s["cm_boundary_gates_with_difference"] == ["MAJ", "OR", "XOR"]
    d = load_artifact()
    assert all(c["mode"] == "ASYMMETRIC_TURNOVER" for c in d["cm_boundary_check_r1"] if c["any_difference"])
