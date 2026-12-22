import study


def test_census_and_audit():
    s = study.summarize()
    assert s["n_rows"] == 90
    assert s["n_issues"] == 0
    assert s["n_warnings"] == 0
    assert s["formalism"] == "IIT_4_0_2026"
    assert s["max_stationary_residual"] < 1e-12
    assert s["g0_identical_across_regimes"]
    assert s["cm_flags_phi_s_unchanged"]


def test_unilateral_padding_loses_causal_share():
    u = study.summarize()["unilateral"]
    assert all(v["aW_g1"] < v["aC_g1"] for v in u.values())
    assert u["XOR"]["aS_g1"] == 0.5


def test_bilateral_collapse_and_adversarial():
    s = study.summarize()
    b = s["bilateral_g1"]
    assert all(v["phi_s"] == 0.0 and v["TM"] == 0.0 for v in b.values())
    assert b["OR"]["aS"] < b["AND"]["aS"]
    a = s["adversarial_means"]
    assert a["0.75"]["TM"] > a["0.0"]["TM"]
    assert a["1.0"]["TM"] == 0.0
    assert a["1.0"]["aS"] > a["0.0"]["aS"]
