import study


def test_census_and_audit():
    s = study.summarize()
    assert s["n_rows"] == 90
    assert s["n_issues"] == 0 and s["n_warnings"] == 0 and s["n_nonfinite"] == 0
    assert s["formalism"] == "IIT_4_0_2026"
    assert s["max_stationary_residual"] < 1e-12
    assert s["c0_identical_across_regimes"]
    assert len(s["cm_flags"]) == 3
    assert all(f[3] == 0.0 for f in s["cm_flags"])


def test_intent_specification_raises_phi_s_and_restores_wsc():
    m = study.summarize()["means"]
    v = [m[f"{study.INT}@{c}"] for c in study.CS]
    assert v[-1]["phi_s"] > v[0]["phi_s"]
    assert v[-1]["WSC"] > 0.65 and v[0]["WSC"] < 0.15
    assert v[-1]["WC"] < v[0]["WC"]
    assert v[-1]["P_WC"] > v[0]["P_WC"]
    assert v[-1]["Phi"] > v[0]["Phi"]


def test_idempotent_integration_raises_human_share_but_phi_s_zero():
    m = study.summarize()["means"]
    v = [m[f"{study.IDEM}@{c}"] for c in study.CS]
    aH = [x["aH"] for x in v]
    assert aH == sorted(aH) and abs(aH[-1] - 0.785) < 1e-3
    assert v[3]["WC"] == 1.0 and v[-1]["WC"] == 1.0
    assert v[-1]["phi_s"] == 0.0
    pw = [x["P_WC"] for x in v]
    assert pw == sorted(pw)


def test_joint_algorithmacy_ends_like_idempotent_with_lower_human_share():
    m = study.summarize()["means"]
    j = m[f"{study.JOINT}@1.0"]
    i = m[f"{study.IDEM}@1.0"]
    assert j["phi_s"] == 0.0 and j["WC"] == 1.0
    assert abs(j["P_WC"] - i["P_WC"]) < 1e-9
    assert i["aH"] > j["aH"] > m[f"{study.JOINT}@0.0"]["aH"]
    assert m[f"{study.JOINT}@0.2"]["phi_s"] > m[f"{study.JOINT}@0.0"]["phi_s"]
