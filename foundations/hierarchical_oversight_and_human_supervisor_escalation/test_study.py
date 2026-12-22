import study

X, O, R = study.REGIMES


def test_census_and_audit():
    s = study.summarize()
    assert s["n_rows"] == 60
    assert s["n_issues"] == 0 and s["n_warnings"] == 0 and s["n_nonfinite"] == 0
    assert s["formalism"] == "IIT_4_0_2026"
    assert s["pyphi_sha"].startswith("929093f0")
    assert s["max_stationary_residual"] < 1e-12
    assert s["n_cm_checked"] == 60
    # Known cm over-specification (Bug #28): cm = ones changes Phi while phi_s is unchanged (within 1e-12).
    assert len(s["cm_flags"]) == 11
    assert all(f[3] < 1e-12 for f in s["cm_flags"])
    assert s["e0_identical_across_regimes"]


def test_exception_escalation_does_not_build_WCH():
    s = study.summarize()
    m, p = s["means"], s["per_gate"]
    assert m[f"{X}@1.0"]["aS"] < m[f"{X}@0.0"]["aS"]
    assert m[f"{X}@1.0"]["aHsup"] > m[f"{X}@0.0"]["aHsup"]
    for ev in study.ES:
        assert m[f"{X}@{ev}"]["wch"] == 0.0
        assert m[f"{X}@{ev}"]["phi_s"] == 0.0
    assert m[f"{X}@1.0"]["wsc"] > 0.57
    for g in study.GATES:
        assert p[f"{X}:{g}"]["1.0"]["aS"] < p[f"{X}:{g}"]["0.0"]["aS"]


def test_supervisor_override_shifts_share_and_builds_WCH():
    s = study.summarize()
    m, p = s["means"], s["per_gate"]
    assert m[f"{O}@1.0"]["aS"] < 0.15 < 0.26 < m[f"{O}@0.0"]["aS"]
    assert m[f"{O}@1.0"]["aHsup"] > 0.24 and m[f"{O}@1.0"]["ahumans"] > 0.85
    assert m[f"{O}@0.5"]["wch"] > 0.27 and m[f"{O}@0.75"]["wch"] > 0.50
    assert abs(m[f"{O}@1.0"]["wch"] - 0.636943) < 1e-5
    for g in study.GATES:
        assert p[f"{O}:{g}"]["1.0"]["dom"] == "WCH"
        assert p[f"{O}:{g}"]["1.0"]["aS"] < p[f"{O}:{g}"]["0.0"]["aS"]
    # phi_s of the whole system peaks at the intermediate blend e = 0.5.
    assert m[f"{O}@0.5"]["phi_s"] > m[f"{O}@0.25"]["phi_s"] > m[f"{O}@0.0"]["phi_s"]


def test_rubber_stamp_builds_full_complex_not_SH():
    s = study.summarize()
    m, p = s["means"], s["per_gate"]
    for ev in study.ES:
        assert m[f"{R}@{ev}"]["sh"] == 0.0
        assert m[f"{R}@{ev}"]["wch"] == 0.0
    assert m[f"{R}@1.0"]["wsch"] > 0.46
    assert m[f"{R}@0.0"]["aS"] - m[f"{R}@1.0"]["aS"] < 0.03  # S keeps its share
    assert m[f"{R}@1.0"]["aHsup"] > 0.24
    assert p[f"{R}:LITERACY"]["1.0"]["dom"] == "WSCH"
    assert p[f"{R}:MAJORITY"]["1.0"]["dom"] == "WSCH"
    assert p[f"{R}:AND"]["1.0"]["dom"] == "WSCH"
    assert p[f"{R}:XOR"]["1.0"]["dom"] == "WC"
