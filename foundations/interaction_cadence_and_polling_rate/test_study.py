import study


def test_census_and_audit():
    s = study.summarize()
    assert s["n_rows"] == 90
    assert s["n_issues"] == 0
    assert s["n_warnings"] == 0
    assert s["formalism"] == "IIT_4_0_2026"
    assert s["max_stationary_residual"] < 1e-12
    assert s["cm_flags_phi_s_unchanged"]
    assert s["f1_identical_across_regimes"]


def test_human_polling_and_lazy_limit():
    s = study.summarize()
    m = s["means"]
    assert s["TM_strict_zero_all_f005"]
    assert m["HUMAN_POLLING_CADENCE|0.05"]["alpha_S"] < m["HUMAN_POLLING_CADENCE|1.0"]["alpha_S"] - 0.2
    assert m["HUMAN_POLLING_CADENCE|0.1"]["TM_strict"] > 0.1


def test_batch_caching():
    m = study.summarize()["means"]
    assert m["ALGO_INGESTION_CADENCE|0.05"]["alpha_S"] > 0.6
    assert m["ALGO_INGESTION_CADENCE|0.05"]["Phi"] < m["ALGO_INGESTION_CADENCE|1.0"]["Phi"]
    assert m["SYNCHRONIZED_SLOW_CADENCE|0.05"]["alpha_S"] > 1 / 3
