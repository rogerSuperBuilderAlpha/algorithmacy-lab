import study


def test_census_and_audit():
    s = study.summarize()
    assert s["n_rows"] == 60
    assert s["n_issues"] == 0
    assert s["n_warnings"] == 0
    assert s["n_nonfinite"] == 0
    assert s["formalism"] == "IIT_4_0_2026"
    assert s["max_stationary_residual"] < 1e-12
    assert s["n_cm_checked"] == 30
    assert s["cm_flags_phi_s_unchanged"]
    assert s["p0_phi_s_zero"]


def test_layer_comparison():
    m = study.summarize()["means"]
    skip, front, execu = m["SKIP_LEVEL_AI_BYPASS@1.0"], m["FRONTLINE_AI_SUPERVISOR@1.0"], m["EXECUTIVE_DASHBOARD_AI@1.0"]
    assert skip["aS"] > front["aS"]
    assert abs(front["aS"] - execu["aS"]) < 1e-9
    assert front["TM"] > 0.99 and execu["TM"] > 0.99
    assert skip["TM"] < 0.3


def test_skip_level_separates_M_but_does_not_silence_it():
    s = study.summarize()
    k = s["skip_p1"]
    assert k["LITERACY"]["ESW"] > 0.9 and k["XOR"]["ESW"] > 0.9
    assert all(v["M_singleton"] > 0.999 for v in k.values())
    assert all(v["aM"] > 0.19 for v in k.values())
    assert all(v["phi_s"] == 0.0 for v in k.values())
    assert all(abs(v["P_E_eq_W"] - 0.905) < 1e-6 for v in k.values())


def test_human_dyads_persist():
    m = study.summarize()["means"]
    assert m["FRONTLINE_AI_SUPERVISOR@0.67"]["EM"] > 0.8
    assert m["EXECUTIVE_DASHBOARD_AI@0.67"]["MW"] > 0.8
    assert m["FRONTLINE_AI_SUPERVISOR@1.0"]["EM"] > 0.5
    assert m["EXECUTIVE_DASHBOARD_AI@1.0"]["MW"] > 0.5
