import study


def test_census_audit_and_baseline():
    s = study.summarize()
    assert s["n_rows"] == 90
    assert s["n_issues"] == 0 and s["n_warnings"] == 0 and s["n_nonfinite"] == 0
    assert s["formalism"] == "IIT_4_0_2026"
    assert s["max_stationary_residual"] < 1e-12
    assert len(s["cm_flags"]) == 2 and all(f[3] < 1e-12 for f in s["cm_flags"])
    assert s["a0_equal_across_regimes"]
    assert s["phi_s_zero_at_a1_all_rows"]


def test_fast_ai_slow_humans_ends_with_two_human_singletons():
    m = study.summarize()["means"]
    v = [m[f"{study.FAST}@{x}"] for x in study.AS]
    assert v[-1]["W"] == 1.0 and v[-1]["C"] == 1.0 and v[-1]["WC"] == 0.0
    assert abs(v[-1]["P_WC"] - 0.5) < 1e-9
    aH = [x["aH"] for x in v]
    assert aH == sorted(aH)
    assert all(abs(x["aW"] - x["aC"]) < 1e-9 for x in v)


def test_asymmetric_cadence_shifts_share_to_slow_c_and_makes_c_singleton():
    m = study.summarize()["means"]
    v = [m[f"{study.ASYM}@{x}"] for x in study.AS]
    aC = [x["aC"] for x in v]
    assert aC == sorted(aC)
    assert v[-1]["aC"] > v[-1]["aW"] and v[-1]["C"] == 1.0
    assert v[-1]["WS"] > 0.6


def test_synchronized_slowdown_ends_with_three_singletons_and_equal_shares():
    m = study.summarize()["means"]
    v = [m[f"{study.SYNC}@{x}"] for x in study.AS]
    assert v[-1]["W"] == 1.0 and v[-1]["S"] == 1.0 and v[-1]["C"] == 1.0
    assert all(abs(v[-1][k] - 1 / 3) < 1e-3 for k in ("aW", "aS", "aC"))
    assert abs(v[-1]["P_WC"] - 0.5) < 1e-9
    assert all(x["empty"] == 0.0 for x in v)
