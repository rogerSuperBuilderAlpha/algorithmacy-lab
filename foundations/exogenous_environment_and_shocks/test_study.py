import study


def test_census_and_audit():
    s = study.summarize()
    assert s["n_rows"] == 60
    assert s["n_issues"] == 0
    assert s["formalism"] == "IIT_4_0_2026"
    assert s["max_stationary_residual"] < 1e-12
    assert s["cm_flags_phi_s_unchanged"]
    assert s["cm_flag_systems"] == [["ALGO_GATEKEEPER", "MAJ", 0.1], ["ALGO_GATEKEEPER", "MAJ", 0.4], ["ALGO_GATEKEEPER", "MAJ", 0.8]]


def test_shared_world_and_gatekeeper():
    m = study.summarize()["means"]
    assert m["SHARED_WORLD|0.8"]["alpha_S"] < m["SHARED_WORLD|0.1"]["alpha_S"] - 0.15
    assert m["SHARED_WORLD|0.8"]["P_W_eq_E"] > 0.75
    assert m["ALGO_GATEKEEPER|0.8"]["alpha_S"] > m["SHARED_WORLD|0.8"]["alpha_S"] + 0.15
    assert m["ASYMMETRIC_SENSOR|0.8"]["P_W_eq_E"] > m["ASYMMETRIC_SENSOR|0.8"]["P_C_eq_E"] + 0.2


def test_performative_loop():
    s = study.summarize()
    assert s["max_EWSC_mass"] == 0.0
    assert s["max_EWC_mass"] == 0.0
    assert s["means"]["PERFORMATIVE_LOOP|0.8"]["ES"] == 1.0
    assert s["means"]["PERFORMATIVE_LOOP|0.8"]["alpha_S"] > s["means"]["PERFORMATIVE_LOOP|0.1"]["alpha_S"]
