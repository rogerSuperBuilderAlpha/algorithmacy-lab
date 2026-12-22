import study


def test_census_and_audit():
    s = study.summarize()
    assert s["n_rows"] == 90
    assert s["n_issues"] == 0
    assert s["n_warnings"] == 0
    assert s["n_nonfinite"] == 0
    assert s["formalism"] == "IIT_4_0_2026"
    assert s["max_stationary_residual"] < 1e-12
    assert s["c0_identical"]
    assert s["cm_flags_phi_s_unchanged"]


def test_unilateral_capture_keeps_S_share_and_shifts_humans():
    m = study.summarize()["means"]
    a, b = m["UNILATERAL_CAPTURE_BY_W@0.0"], m["UNILATERAL_CAPTURE_BY_W@1.0"]
    assert b["aS"] > a["aS"]
    assert b["aW"] > a["aW"] and b["aC"] < a["aC"]
    assert b["TM"] == 0.0 and b["phi_s"] == 0.0
    assert m["UNILATERAL_CAPTURE_BY_W@0.4"]["TM"] > 0.9


def test_constant_injection_destroys_integration_not_share():
    k = study.summarize()["constant_c1"]
    assert all(v["phi_s"] == 0.0 and v["Phi"] == 0.0 for v in k.values())
    assert all(v["aS"] > 0.49 for v in k.values())
    assert all(v["cm"][0][1] == 0 and v["cm"][2][1] == 0 for v in k.values())


def test_inversion_symmetry_and_midpoint_collapse():
    inv = study.summarize()["inversion"]
    for g in ("LITERACY", "XOR"):
        assert abs(inv[g]["1.0"]["phi_s"] - inv[g]["0.0"]["phi_s"]) < 1e-9
        assert inv[g]["1.0"]["TM"] == inv[g]["0.0"]["TM"]
    assert inv["MAJ"]["1.0"]["phi_s"] == 0.0
    m = study.summarize()["means"]
    assert m["INVERSION_POISONING@0.4"]["phi_s"] < 0.5 * m["INVERSION_POISONING@0.0"]["phi_s"]
    assert m["INVERSION_POISONING@0.6"]["phi_s"] < 0.5 * m["INVERSION_POISONING@0.0"]["phi_s"]
