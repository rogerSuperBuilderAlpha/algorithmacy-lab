import study


def test_census_audit_and_baseline():
    s = study.summarize()
    assert s["n_rows"] == 90
    assert s["n_issues"] == 0 and s["n_warnings"] == 0 and s["n_nonfinite"] == 0
    assert s["formalism"] == "IIT_4_0_2026"
    assert s["max_stationary_residual"] < 1e-12
    assert s["cm_flags"] == [[study.HUM, "XOR", 0.2, 0.0, 0.5791], [study.HUM, "XNOR", 0.2, 0.0, 0.5791]]
    assert s["m0_equal_across_regimes"]


def test_ai_self_memory_zeroes_phi_s_and_splits_wc_from_singleton_s():
    s = study.summarize()
    m = s["means"]
    v = [m[f"{study.AI}@{x}"] for x in study.MS]
    assert v[-1]["phi_s"] == 0.0
    assert v[-1]["WC"] == 1.0 and v[-1]["S"] == 1.0 and v[-1]["WSC"] == 0.0
    aS = [x["aS"] for x in v]
    assert aS == sorted(aS)
    assert s["ai_m1_equal_across_gates"]


def test_human_self_memory_zeroes_phi_s_and_raises_human_share():
    m = study.summarize()["means"]
    v = [m[f"{study.HUM}@{x}"] for x in study.MS]
    assert v[-1]["phi_s"] == 0.0
    assert abs(v[-1]["WC"] - 0.84) < 1e-3
    aH = [x["aH"] for x in v]
    assert aH == sorted(aH)
    assert abs(v[-1]["aH"] - 0.806) < 1e-3


def test_matched_persistence_keeps_phi_s_positive_and_shares_near_baseline():
    m = study.summarize()["means"]
    v = [m[f"{study.MAT}@{x}"] for x in study.MS]
    assert all(x["phi_s"] > 0.07 for x in v)
    assert v[-1]["phi_s"] < v[0]["phi_s"]
    assert all(abs(x["aW"] - x["aC"]) < 1e-9 for x in v)
    assert all(0.64 < x["aH"] < 0.67 for x in v)
    assert all(x["empty"] == 0.0 for x in v)
