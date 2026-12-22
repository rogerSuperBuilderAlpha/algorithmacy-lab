import study


def test_census_audit_and_cross_checks():
    s = study.summarize()
    assert s["n_rows"] == 90
    assert s["n_issues"] == 0 and s["n_warnings"] == 0 and s["n_nonfinite"] == 0
    assert s["formalism"] == "IIT_4_0_2026"
    assert s["max_stationary_residual"] < 1e-12
    assert len(s["cm_flags"]) == 3 and all(f[3] == 0.0 for f in s["cm_flags"])
    assert s["paths_2_3_tau0_equal"] and s["paths_1_2_tau1_equal"]


def test_oracy_start_is_pure_human_dyad_and_phi_s_peaks_before_end():
    m = study.summarize()["means"]
    v = [m[f"{study.ORACY}@{t}"] for t in study.TS]
    assert v[0]["phi_s"] == 0.0 and v[0]["WC"] == 1.0 and v[0]["aH"] == 1.0 and v[0]["aS"] == 0.0
    assert v[4]["phi_s"] > v[-1]["phi_s"] and v[4]["phi_s"] == max(x["phi_s"] for x in v)
    assert v[-1]["empty"] > 0.50 and v[-1]["WC"] == 0.0
    aH = [x["aH"] for x in v]
    assert aH == sorted(aH, reverse=True)


def test_literacy_to_algorithmacy_lowers_human_share_and_ends_with_empty_mass():
    m = study.summarize()["means"]
    v = [m[f"{study.COOPT}@{t}"] for t in study.TS]
    assert all(abs(v[0][k] - 1 / 3) < 1e-3 for k in ("aW", "aS", "aC"))
    aH = [x["aH"] for x in v]
    assert aH == sorted(aH, reverse=True)
    assert v[-1]["empty"] > 0.50
    assert v[-1]["phi_s"] < v[0]["phi_s"]


def test_hybrid_mediation_keeps_wsc_and_lowers_phi_s_modestly():
    m = study.summarize()["means"]
    v = [m[f"{study.HYBR}@{t}"] for t in study.TS]
    assert all(x["WSC"] > 0.54 for x in v)
    assert v[-1]["phi_s"] < v[0]["phi_s"]
    assert v[-1]["empty"] == 0.0
    assert abs(v[-1]["aH"] - 0.648) < 1e-3
