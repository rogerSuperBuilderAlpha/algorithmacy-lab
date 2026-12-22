import study


def test_census_and_audit():
    s = study.summarize()
    assert s["n_rows"] == 60
    assert s["n_issues"] == 0
    assert s["formalism"] == "IIT_4_0_2026"
    assert s["max_stationary_residual"] < 1e-12
    assert s["pure_AI_complex_mass_max"] == 0


def test_multi_homing_does_not_reduce_platforms():
    s = study.summarize()
    assert s["multi_homing_phi_increases_all"]
    assert s["multi_homing_ai_share_increases_all"]
    assert s["multi_homing"]["XOR_vs_XOR"]["phi_q1"] == 0.0


def test_polarization():
    p = study.summarize()["polarized"]
    assert p["XOR_vs_XOR"]["full4"] > 0.90
    assert p["XOR_vs_XOR"]["align"] > 0.82
    assert p["AND_vs_OR"]["align"] == 0.5
    assert p["AND_vs_OR"]["dyad"] > 0.95
    assert p["XOR_vs_AND"]["align"] < 0.4


def test_xor_passive_threshold_and_cm():
    s = study.summarize()
    assert s["xor_dominance_min_q_in_fine_sweep"] == 0.73
    assert len(s["cm_flag_systems"]) == 8
    assert s["cm_flags_only_phi_s_zero"]
    assert all(m == "POLARIZED_SILOS" and q in (0.0, 1.0) for _, m, q in s["cm_flag_systems"])
