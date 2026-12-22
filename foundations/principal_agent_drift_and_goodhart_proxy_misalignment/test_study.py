import study

G = study.GATES


def test_census_and_audit():
    s = study.summarize()
    assert s["n_rows"] == 90
    assert s["n_issues"] == 0
    assert s["n_warnings"] == 0
    assert s["n_nonfinite"] == 0
    assert s["formalism"] == "IIT_4_0_2026"
    assert s["max_stationary_residual"] < 1e-12
    assert s["d0_identical_across_regimes"]
    assert s["cm_flags_phi_s_unchanged"]
    assert len(s["cm_flags"]) == 7
    assert s["pwc_all"] == [0.905]
    assert s["wc_complex_max"] == 0.0


def test_sycophancy_excludes_c_into_ws():
    s = study.summarize()
    m = s["means"]
    aW = [m[f"{study.SYC}@{d}"]["aW"] for d in study.DS]
    aC = [m[f"{study.SYC}@{d}"]["aC"] for d in study.DS]
    assert aW == sorted(aW) and aC == sorted(aC, reverse=True)
    assert m[f"{study.SYC}@1.0"]["aW"] > 0.33 and m[f"{study.SYC}@1.0"]["aC"] < 0.18
    assert m[f"{study.SYC}@0.2"]["WS"] > 0.69
    assert all(v == 1.0 for v in s["syc_WS_d1"].values())
    assert s["syc_d1_identical_gates"]
    assert m[f"{study.SYC}@1.0"]["phi_s"] == 0.0


def test_harmony_proxy_keeps_wsc_and_pushes_states_to_one():
    s = study.summarize()
    m = s["means"]
    pw = [m[f"{study.HAR}@{d}"]["P_W1"] for d in study.DS]
    assert pw == sorted(pw) and pw[-1] > 0.82
    assert m[f"{study.HAR}@1.0"]["WSC"] > 0.90
    aS = [m[f"{study.HAR}@{d}"]["aS"] for d in study.DS]
    assert aS[-1] > aS[0] and all(abs(m[f"{study.HAR}@{d}"]["aW"] - m[f"{study.HAR}@{d}"]["aC"]) < 1e-9 for d in study.DS)


def test_controversy_proxy_pushes_states_to_zero_and_xor_unchanged():
    s = study.summarize()
    m = s["means"]
    pw = [m[f"{study.CON}@{d}"]["P_W1"] for d in study.DS]
    assert pw == sorted(pw, reverse=True) and pw[-1] < 0.18
    assert m[f"{study.CON}@1.0"]["WSC"] > 0.90
    assert s["controversy_xor_constant"]
    for d in study.DS:
        assert abs(m[f"{study.CON}@{d}"]["WSC"] - m[f"{study.HAR}@{d}"]["WSC"]) < 1e-9
        assert abs(m[f"{study.CON}@{d}"]["aS"] - m[f"{study.HAR}@{d}"]["aS"]) < 1e-3
