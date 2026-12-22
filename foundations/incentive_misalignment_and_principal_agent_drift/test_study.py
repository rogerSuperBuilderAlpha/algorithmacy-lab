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
    assert s["cm_checked_all"]
    assert s["cm_flag_systems"] == []


def test_q1_bias_reduces_alpha_s_restores_wc_and_skews_states():
    s = study.summarize()
    m = s["means"]
    aS = [m[f"{study.BIAS}@{d}"]["aS"] for d in study.DS]
    assert aS == sorted(aS, reverse=True) and aS[0] - aS[-1] > 0.05
    assert all(v == 1.0 for v in s["bias_WC_d1"].values())
    assert all(v == 1.0 for v in s["bias_WC_d08"].values())
    assert m[f"{study.BIAS}@1.0"]["phi_s"] == 0.0
    pw = [m[f"{study.BIAS}@{d}"]["P_W1"] for d in study.DS]
    assert pw == sorted(pw) and pw[-1] > 0.86
    assert all(v == sorted(v) for v in s["bias_P_W1_by_gate"].values())
    assert s["bias_d1_identical_gates"]


def test_q2_sycophancy_keeps_wsc_and_shifts_share_from_c_to_w():
    s = study.summarize()
    m = s["means"]
    aW = [m[f"{study.SYC}@{d}"]["aW"] for d in study.DS]
    aC = [m[f"{study.SYC}@{d}"]["aC"] for d in study.DS]
    assert aW == sorted(aW) and aC == sorted(aC, reverse=True)
    assert aW[-1] > 0.39 and aC[-1] < 0.26
    assert all(abs(m[f"{study.SYC}@{d}"]["aS"] - 0.346) < 0.006 for d in study.DS)
    assert s["syc_d1_identical_gates"]
    assert all(v > 0.58 for v in s["syc_WSC_d1"].values())
    assert all(v < 0.08 for v in s["syc_WS_d1"].values())
    assert all(v == 1.0 for v in s["syc_TM_d1"].values())
    assert max(m[f"{study.SYC}@{d}"]["WS"] for d in study.DS) < 0.25


def test_q3_human_conflict_collapses_integration_alpha_s_hump():
    s = study.summarize()
    m = s["means"]
    pwc = [m[f"{study.MIS}@{d}"]["P_WC"] for d in study.DS]
    assert pwc == sorted(pwc, reverse=True) and pwc[-1] < 0.56
    phi = [m[f"{study.MIS}@{d}"]["phi_s"] for d in study.DS[1:]]
    assert phi == sorted(phi, reverse=True)
    assert all(v == 0.0 for v in s["mis_phi_d1"].values())
    aS = [m[f"{study.MIS}@{d}"]["aS"] for d in study.DS]
    assert max(aS) == aS[3] and aS[3] > 0.38 and aS[-1] < aS[3]
    assert m[f"{study.MIS}@0.6"]["WC"] < 0.05 and m[f"{study.MIS}@0.6"]["empty"] > 0.26
