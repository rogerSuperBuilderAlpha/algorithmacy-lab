import study


def test_census_audit_and_baseline():
    s = study.summarize()
    assert s["n_rows"] == 90
    assert s["n_issues"] == 0 and s["n_warnings"] == 0 and s["n_nonfinite"] == 0
    assert s["formalism"] == "IIT_4_0_2026"
    assert s["max_stationary_residual"] < 1e-12
    assert s["cm_flags"] == [] and s["max_cm_delta_phi_s"] == 0.0 and s["max_cm_delta_Phi"] == 0.0
    assert s["t0_equal_across_regimes"]
    assert s["phi_s_zero_at_t1"] == {study.UNAS: True, study.AIG: False, study.PEER: False}


def test_unassisted_turnover_noise_zeroes_phi_s_and_lowers_newcomer_share():
    m = study.summarize()["means"]
    v = [m[f"{study.UNAS}@{x}"] for x in study.TS]
    assert v[-1]["phi_s"] == 0.0
    assert v[-1]["aC"] < v[-1]["aW"]
    assert abs(v[-1]["P_WC"] - 0.5) < 1e-9
    assert v[-1]["empty"] > 0.26 and v[-1]["WS"] > 0.6


def test_ai_guided_onboarding_lowers_phi_s_and_veteran_share():
    m = study.summarize()["means"]
    v = [m[f"{study.AIG}@{x}"] for x in study.TS]
    assert v[-1]["phi_s"] < v[0]["phi_s"] and v[-1]["phi_s"] > 0.04
    assert v[-1]["aW"] < v[0]["aW"] and v[-1]["aS"] > v[0]["aS"]
    assert v[-1]["empty"] > 0.45


def test_peer_mentorship_raises_phi_s_and_keeps_complexes_nonempty():
    m = study.summarize()["means"]
    v = [m[f"{study.PEER}@{x}"] for x in study.TS]
    assert v[-1]["phi_s"] > v[0]["phi_s"]
    aH = [x["aH"] for x in v]
    assert aH == sorted(aH)
    assert all(x["empty"] == 0.0 for x in v)
    assert all(x["WC"] + x["WSC"] > 0.89 for x in v)
