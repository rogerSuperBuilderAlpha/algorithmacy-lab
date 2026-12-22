import study

A, B, F = study.REGIMES


def test_census_audit_and_baseline():
    s = study.summarize()
    assert s["n_rows"] == 60
    assert s["node_order"] == ["W", "S", "C", "R"]
    assert s["n_issues"] == 0 and s["n_warnings"] == 0 and s["n_nonfinite"] == 0
    assert s["formalism"] == "IIT_4_0_2026"
    assert s["pyphi_sha"].startswith("929093f0")
    assert s["max_stationary_residual"] < 1e-12
    assert s["n_cm_checked"] == 60
    assert s["r0_identical_across_regimes"]
    # Known cm over-specification (Bug #28): cm = ones changes Phi while phi_s is unchanged (within 1e-12).
    assert len(s["cm_flags"]) == 10
    assert all(f[3] < 1e-12 for f in s["cm_flags"])


def test_audit_the_ai_splits_then_absorbs_regulator():
    s = study.summarize()
    m = s["means"]
    assert m[f"{A}@0.5"]["sr"] > 0.84 and m[f"{A}@0.5"]["wc"] > 0.84
    assert m[f"{A}@1.0"]["wscr"] > 0.41
    assert m[f"{A}@1.0"]["sr"] == 0.0
    assert m[f"{A}@1.0"]["wcr"] == 0.0
    assert abs(m[f"{A}@1.0"]["aH"] - m[f"{A}@0.0"]["aH"]) < 0.015
    assert m[f"{A}@1.0"]["aR"] > 0.22 > 0.11 > m[f"{A}@0.0"]["aR"]
    assert m[f"{A}@0.75"]["phi_s"] > m[f"{A}@1.0"]["phi_s"] > 0.12
    for g in study.GATES:
        assert s["per_gate"][f"{A}:{g}"]["1.0"]["dom"] == "WSCR"


def test_governance_board_builds_WCR_and_raises_human_share():
    s = study.summarize()
    m, p = s["means"], s["per_gate"]
    assert m[f"{B}@0.25"]["wc"] > 0.83 and m[f"{B}@0.5"]["wc"] > 0.81
    assert m[f"{B}@1.0"]["wcr"] > 0.57
    assert m[f"{B}@0.0"]["wcr"] == 0.0
    assert m[f"{B}@1.0"]["aH"] > 0.54 > m[f"{B}@0.0"]["aH"]
    assert m[f"{B}@1.0"]["aS"] < 0.22 < 0.37 < m[f"{B}@0.0"]["aS"]
    for rv in study.RS:
        assert m[f"{B}@{rv}"]["sr"] == 0.0
    for g in ("AND", "OR", "MAJORITY"):
        assert p[f"{B}:{g}"]["1.0"]["dom"] == "WCR"


def test_full_audit_loop_keeps_WC_but_not_human_share():
    s = study.summarize()
    m = s["means"]
    for rv in (0.25, 0.5, 0.75, 1.0):
        assert m[f"{F}@{rv}"]["wc"] > 0.80
    assert m[f"{F}@1.0"]["sr"] < 0.20 < 0.76 < m[f"{F}@0.75"]["sr"]
    assert m[f"{F}@1.0"]["aH"] < m[f"{F}@0.0"]["aH"]
    assert m[f"{F}@1.0"]["aR"] > 0.24
    assert m[f"{F}@1.0"]["wcr"] == 0.0
    for reg in study.REGIMES:
        for rv in study.RS:
            assert m[f"{reg}@{rv}"]["none"] == 0.0
