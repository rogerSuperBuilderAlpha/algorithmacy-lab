import study


def test_census_and_audit():
    s = study.summarize()
    assert s["n_rows"] == 90
    assert s["n_issues"] == 0
    assert s["n_warnings"] == 0
    assert s["n_nonfinite"] == 0
    assert s["formalism"] == "IIT_4_0_2026"
    assert s["max_stationary_residual"] < 1e-12
    assert s["r0_identical_across_regimes"]
    assert s["cm_flags"] == []


def test_ai_rate_limit_raises_alpha_s_and_makes_s_singleton():
    s = study.summarize()
    m = s["means"]
    aS = [m[f"{study.AI}@{x}"]["aS"] for x in study.RS]
    assert aS == sorted(aS) and aS[-1] > 0.48
    Ssing = [m[f"{study.AI}@{x}"]["S"] for x in study.RS]
    assert Ssing[1] > 0.70 and Ssing[-1] == 1.0
    assert m[f"{study.AI}@1.0"]["WC"] == 1.0 and m[f"{study.AI}@1.0"]["WSC"] == 0.0
    assert s["ai_r1_identical_gates"]
    assert m[f"{study.AI}@1.0"]["phi_s"] == 0.0


def test_human_cooldown_raises_alpha_h_then_fragments():
    s = study.summarize()
    m = s["means"]
    aH = [m[f"{study.HUM}@{x}"]["aH"] for x in study.RS]
    assert aH == sorted(aH) and aH[-1] > 0.80
    assert m[f"{study.HUM}@0.8"]["WC"] > 0.61
    assert m[f"{study.HUM}@1.0"]["WC"] == 0.0
    assert m[f"{study.HUM}@1.0"]["W"] == 1.0 and m[f"{study.HUM}@1.0"]["C"] == 1.0
    assert abs(m[f"{study.HUM}@1.0"]["P_WC"] - 0.5) < 1e-6


def test_synchronized_cooling_melts_into_singletons():
    s = study.summarize()
    m = s["means"]
    assert m[f"{study.SYNC}@0.2"]["WSC"] < 0.28
    assert m[f"{study.SYNC}@0.6"]["WSC"] < m[f"{study.SYNC}@0.0"]["WSC"] / 2
    for k in ("W", "S", "C"):
        assert m[f"{study.SYNC}@1.0"][k] == 1.0
    assert all(abs(m[f"{study.SYNC}@{x}"]["aS"] - 1 / 3) < 0.013 for x in study.RS)
    assert s["sync_r1_identical_gates"]
