import study


def test_census_and_audit():
    s = study.summarize()
    assert s["n_rows"] == 90
    assert s["n_issues"] == 0
    assert s["n_warnings"] == 0
    assert s["n_nonfinite"] == 0
    assert s["formalism"] == "IIT_4_0_2026"
    assert s["max_stationary_residual"] < 1e-12
    assert s["u0_identical_across_regimes"]
    assert s["cm_flags_phi_s_unchanged"]
    assert len(s["cm_flags"]) == 2
    assert s["empty_max"] == 0.0


def test_unilateral_opt_out_does_not_rescue_wc():
    s = study.summarize()
    m = s["means"]
    assert all(s["u_star_WC_over_WSC"][study.UNI][g] is None for g in study.GATES if g != "XOR")
    assert max(m[f"{study.UNI}@{u}"]["WC"] for u in study.US) < 0.39
    assert m[f"{study.UNI}@1.0"]["WSC"] > 0.63
    assert m[f"{study.UNI}@1.0"]["aC"] > m[f"{study.UNI}@1.0"]["aW"] > m[f"{study.UNI}@1.0"]["aS"]
    pwc = [m[f"{study.UNI}@{u}"]["P_WC"] for u in study.US]
    assert pwc == sorted(pwc, reverse=True)


def test_bilateral_exit_threshold_and_passive_alpha_s():
    s = study.summarize()
    m = s["means"]
    assert m[f"{study.BIL}@0.4"]["WC"] < m[f"{study.BIL}@0.4"]["WSC"]
    assert m[f"{study.BIL}@0.6"]["WC"] > 0.90
    st = s["u_star_WC_over_WSC"][study.BIL]
    assert st["XOR"] == 0.0 and all(st[g] == 0.6 for g in study.GATES if g != "XOR")
    assert all(m[f"{study.BIL}@{u}"]["WC"] == 1.0 for u in (0.8, 1.0))
    assert 0.19 < m[f"{study.BIL}@1.0"]["aS"] < 0.20
    assert s["bil_aS_u1"]["MAJORITY"] > 0.27 and s["bil_aS_u1"]["LITERACY"] < 0.15
    assert abs(m[f"{study.BIL}@1.0"]["P_WC"] - 0.5) < 1e-6
    assert m[f"{study.BIL}@1.0"]["phi_s"] == 0.0


def test_conditional_exit_preserves_alignment_but_less_alpha_h():
    s = study.summarize()
    m = s["means"]
    pwc = [m[f"{study.CON}@{u}"]["P_WC"] for u in study.US]
    assert pwc == sorted(pwc) and pwc[-1] > 0.83
    assert all(m[f"{study.CON}@{u}"]["WC"] == 1.0 for u in (0.8, 1.0))
    assert s["u_star_WC_over_WSC"][study.CON]["XOR"] == 0.0
    assert m[f"{study.CON}@1.0"]["aH"] < m[f"{study.BIL}@1.0"]["aH"]
    assert m[f"{study.CON}@1.0"]["aS"] > m[f"{study.BIL}@1.0"]["aS"]
