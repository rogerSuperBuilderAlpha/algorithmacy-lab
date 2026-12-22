import study

G = study.GATES


def test_census_and_audit():
    s = study.summarize()
    assert s["n_rows"] == 75
    assert s["n_issues"] == 0
    assert s["n_warnings"] == 0
    assert s["n_nonfinite"] == 0
    assert s["formalism"] == "IIT_4_0_2026"
    assert s["max_stationary_residual"] < 1e-12
    assert s["q0_identical_HFL_FAST"]
    assert s["cm_flags_phi_s_unchanged"]
    assert len(s["cm_flag_systems"]) == 8


def test_q1_ai_lag_shifts_share_to_buffer_without_SD_complex():
    s = study.summarize()
    m = s["means"]
    a0, a1 = m[f"{study.AI}@0.0"], m[f"{study.AI}@1.0"]
    assert a1["aS"] < a0["aS"] - 0.2
    assert a1["aD"] > a0["aD"] + 0.2
    assert abs(a1["aW"] - a0["aW"]) < 0.01
    assert s["SD_complex_max"] == 0.0
    assert a1["WSDC"] > 0.4
    assert a1["TM"] < 0.1
    assert s["ai_TM"]["XOR"][1.0] == 0.0


def test_q2_stale_human_telemetry_keeps_cooption():
    s = study.summarize()
    m = s["means"]
    assert s["hfl_TM"]["LITERACY"][1.0] == 1.0
    assert s["hfl_TM"]["XOR"][1.0] == 0.0
    assert m[f"{study.HFL}@0.5"]["TM"] > m[f"{study.HFL}@0.0"]["TM"]
    assert all(abs(m[f"{study.HFL}@{q}"]["aS"] - m[f"{study.HFL}@0.0"]["aS"]) < 0.02 for q in study.QS)
    assert m[f"{study.HFL}@1.0"]["phi_s"] > m[f"{study.HFL}@0.0"]["phi_s"]


def test_q3_slow_peer_channel_forms_WDC_complex():
    s = study.summarize()
    assert all(v == 1.0 for q in (0.75, 1.0) for v in s["fast_WDC"][q].values())
    assert s["WC_complex_max"] == 0.0
    assert all(abs(v - 0.375) < 1e-6 for v in s["fast_TM_q1"].values())
    assert all(v == "WDC" for v in s["fast_CG_q1"].values())
    m = s["means"]
    assert m[f"{study.FAST}@1.0"]["aS"] < 0.16
    assert m[f"{study.FAST}@0.75"]["S_in"] < 0.1
