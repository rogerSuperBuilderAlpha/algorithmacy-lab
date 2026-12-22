import study


def test_census_and_audit():
    s = study.summarize()
    assert s["n_rows"] == 90
    assert s["n_issues"] == 0 and s["n_warnings"] == 0 and s["n_nonfinite"] == 0
    assert s["formalism"] == "IIT_4_0_2026"
    assert s["max_stationary_residual"] < 1e-12
    assert s["l0_identical_across_regimes"]
    assert len(s["cm_flags"]) == 1
    assert s["cm_flags"][0][:3] == [study.PERF, "MAJORITY", 1.0]
    assert s["cm_flags"][0][3] == 0.0


def test_performative_legibility_lowers_human_share():
    m = study.summarize()["means"]
    aH = [m[f"{study.PERF}@{l}"]["aH"] for l in study.LS]
    assert aH == sorted(aH, reverse=True)
    assert abs(aH[0] - 0.6543) < 1e-3 and abs(aH[-1] - 0.5312) < 1e-3
    e = m[f"{study.PERF}@1.0"]
    assert e["WC"] == 0.0 and e["empty"] > 0.50
    assert e["phi_s"] < m[f"{study.PERF}@0.0"]["phi_s"]


def test_mechanism_simplification_converges_to_literacy():
    s = study.summarize()
    assert s["mech_literacy_constant"] and s["mech_l1_all_gates_equal_literacy"]
    m = s["means"]
    assert m[f"{study.MECH}@1.0"]["aH"] > m[f"{study.MECH}@0.0"]["aH"]
    assert m[f"{study.MECH}@1.0"]["WSC"] > 0.63
    assert m[f"{study.MECH}@1.0"]["WC"] < m[f"{study.MECH}@0.0"]["WC"]


def test_direct_coupling_raises_human_share_and_wc_but_phi_s_zero():
    m = study.summarize()["means"]
    v = [m[f"{study.LEGD}@{l}"] for l in study.LS]
    aH = [x["aH"] for x in v]
    assert aH == sorted(aH) and abs(aH[-1] - 0.8518) < 1e-3
    assert v[-1]["WC"] == 1.0 and v[4]["WC"] == 1.0
    assert v[-1]["phi_s"] == 0.0 and v[-1]["P_WC"] == 0.5
