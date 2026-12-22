import study


def test_census_and_audit():
    s = study.summarize()
    assert s["n_rows"] == 90
    assert s["n_issues"] == 0 and s["n_warnings"] == 0 and s["n_nonfinite"] == 0
    assert s["formalism"] == "IIT_4_0_2026"
    assert s["max_stationary_residual"] < 1e-12
    assert s["cm_flags"] == [] and s["max_cm_delta"] < 1e-9
    assert s["q0_identical_across_regimes"]
    assert all(s["q1_identical_across_gates"].values())


def test_clean_outage_moves_complex_to_wc_and_phi_s_to_zero():
    m = study.summarize()["means"]
    v = [m[f"{study.CLEAN}@{q}"] for q in study.QS]
    assert v[1]["WC"] > 0.72
    assert v[-1]["WC"] == 1.0
    assert v[-1]["phi_s"] == 0.0
    assert v[-1]["aH"] > v[0]["aH"] and abs(v[-1]["aH"] - 0.722) < 1e-3
    assert v[-1]["Phi"] < 1.0


def test_fallback_gives_all_causal_share_to_humans():
    m = study.summarize()["means"]
    v = [m[f"{study.FALLB}@{q}"] for q in study.QS]
    aH = [x["aH"] for x in v]
    assert aH == sorted(aH) and aH[-1] == 1.0
    assert v[-1]["aS"] == 0.0 and v[-1]["WC"] == 1.0 and v[-1]["phi_s"] == 0.0
    assert v[3]["WC"] == 1.0


def test_stale_cache_splits_into_s_and_wc_and_raises_s_share():
    s = study.summarize()
    m = s["means"]
    v = [m[f"{study.STALE}@{q}"] for q in study.QS]
    aH = [x["aH"] for x in v]
    assert aH == sorted(aH, reverse=True) and abs(aH[-1] - 0.515) < 1e-3
    assert v[-1]["WC"] == 1.0 and v[-1]["S"] == 1.0
    assert v[4]["S"] == 1.0
    assert v[-1]["phi_s"] == 0.0 and abs(v[-1]["P_WC"] - 0.8) < 1e-3
    assert s["stale_majority_pwc_constant"]
