import study


def test_census_audit_and_baseline():
    s = study.summarize()
    assert s["n_rows"] == 90
    assert s["n_issues"] == 0 and s["n_warnings"] == 0 and s["n_nonfinite"] == 0
    assert s["formalism"] == "IIT_4_0_2026"
    assert s["max_stationary_residual"] < 1e-12
    assert len(s["cm_flags"]) == 9 and all(f[3] == 0.0 for f in s["cm_flags"])
    assert s["c0_equal_across_protocols"]
    assert s["phi_s_zero_at_c1"] == {study.AIQ: False, study.PEER: True, study.MAJV: True}


def test_ai_quality_improvement_raises_phi_s_wsc_and_agreement():
    m = study.summarize()["means"]
    v = [m[f"{study.AIQ}@{x}"] for x in study.CS]
    assert v[-1]["phi_s"] > v[0]["phi_s"] and v[-1]["phi_s"] > 0.10
    assert v[-1]["WSC"] > v[0]["WSC"] + 0.4
    pwc = [x["P_WC"] for x in v]
    assert pwc == sorted(pwc)
    assert all(x["empty"] == 0.0 for x in v)


def test_peer_double_check_raises_human_share_and_keeps_wc_complex():
    m = study.summarize()["means"]
    v = [m[f"{study.PEER}@{x}"] for x in study.CS]
    aH = [x["aH"] for x in v]
    assert aH == sorted(aH)
    assert v[-1]["WC"] == 1.0 and v[-1]["phi_s"] == 0.0
    assert abs(v[-1]["P_WC"] - 0.5) < 1e-9
    assert all(x["empty"] == 0.0 for x in v)


def test_majority_vote_gating_raises_agreement_and_ends_mostly_empty():
    m = study.summarize()["means"]
    v = [m[f"{study.MAJV}@{x}"] for x in study.CS]
    pwc = [x["P_WC"] for x in v]
    assert pwc == sorted(pwc)
    assert v[-1]["phi_s"] == 0.0
    assert v[-1]["empty"] > 0.6
