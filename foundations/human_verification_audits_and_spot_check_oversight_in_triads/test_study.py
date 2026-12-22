import study


def test_census_and_audit():
    s = study.summarize()
    assert s["n_rows"] == 90
    assert s["n_issues"] == 0 and s["n_warnings"] == 0 and s["n_nonfinite"] == 0
    assert s["formalism"] == "IIT_4_0_2026"
    assert s["max_stationary_residual"] < 1e-12
    assert s["cm_flags"] == [] and s["max_cm_delta"] < 1e-9
    assert s["a0_identical_across_regimes"]


def test_disagreement_trigger_equals_mutual_spot_check():
    assert study.summarize()["mutual_equals_disagreement"]


def test_unilateral_audit_keeps_triad_and_shifts_share_to_c():
    m = study.summarize()["means"]
    u = [m[f"{study.UNI}@{a}"] for a in study.AS]
    assert all(x["WSC"] > 0.58 for x in u)
    assert u[-1]["aC"] > u[-1]["aW"] > u[-1]["aS"]
    assert u[-1]["aS"] < u[0]["aS"]
    assert u[-1]["phi_s"] > u[0]["phi_s"]
    assert u[-1]["P_WC"] > 0.67
    assert u[-1]["TM"] == 1.0


def test_mutual_spot_check_decouples_s_into_wc_dyad():
    m = study.summarize()["means"]
    v = [m[f"{study.MUT}@{a}"] for a in study.AS]
    assert v[-1]["WC"] == 1.0 and v[-1]["WSC"] == 0.0
    assert v[3]["WC"] > 0.90
    assert v[-1]["phi_s"] == 0.0 and v[-1]["P_WC"] == 0.5
    assert abs(v[-1]["aW"] - 0.401) < 1e-3 and v[-1]["aS"] < 0.20
    assert abs(v[-1]["aW"] - v[-1]["aC"]) < 1e-9
