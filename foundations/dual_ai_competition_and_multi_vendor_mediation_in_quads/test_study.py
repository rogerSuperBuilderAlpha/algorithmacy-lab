import study

V, T, X = study.REGIMES


def test_census_and_audit():
    s = study.summarize()
    assert s["n_rows"] == 60
    assert s["node_order"] == ["W", "S1", "S2", "C"]
    assert s["n_issues"] == 0 and s["n_warnings"] == 0 and s["n_nonfinite"] == 0
    assert s["formalism"] == "IIT_4_0_2026"
    assert s["pyphi_sha"].startswith("929093f0")
    assert s["max_stationary_residual"] < 1e-12
    assert s["n_cm_checked"] == 60
    # Known cm over-specification (Bug #28): cm = ones changes Phi while phi_s is unchanged (within 1e-12).
    assert len(s["cm_flags"]) == 8
    assert all(f[3] < 1e-12 for f in s["cm_flags"])
    assert s["c0_split_contrarian_identical"]


def test_split_vendor_does_not_restore_humans_or_cut_ai_share():
    s = study.summarize()
    m, p = s["means"], s["per_gate"]
    assert m[f"{V}@1.0"]["wc"] < m[f"{V}@0.0"]["wc"]
    assert m[f"{V}@1.0"]["aAI"] > m[f"{V}@0.0"]["aAI"]
    assert m[f"{V}@1.0"]["aH"] < m[f"{V}@0.0"]["aH"]
    assert m[f"{V}@1.0"]["align"] < m[f"{V}@0.0"]["align"]
    assert m[f"{V}@1.0"]["ws1s2c"] > 0.35  # the split pulls both AIs into the full complex
    assert m[f"{V}@0.0"]["ws1s2c"] == 0.0
    assert m[f"{V}@1.0"]["s1s2"] == 0.0
    assert m[f"{V}@1.0"]["phi_s"] > 0.10
    assert abs(p[f"{V}:AND"]["0.75"]["wc"] - 0.952254) < 1e-5
    assert p[f"{V}:AND"]["1.0"]["dom"] == "WS1S2C"


def test_contrarian_red_team_frees_WC_but_washes_out_agreement():
    s = study.summarize()
    m, p = s["means"], s["per_gate"]
    assert m[f"{T}@1.0"]["wc"] > 0.96 > 0.28 > m[f"{T}@0.0"]["wc"]
    assert m[f"{T}@1.0"]["align"] < 0.52 < 0.75 < m[f"{T}@0.0"]["align"]
    assert abs(m[f"{T}@1.0"]["aH"] - m[f"{T}@0.0"]["aH"]) < 0.02
    for c in study.CS:
        assert m[f"{T}@{c}"]["phi_s"] == 0.0
    for g in study.GATES:
        assert p[f"{T}:{g}"]["1.0"]["wc"] > 0.93
        assert abs(p[f"{T}:{g}"]["1.0"]["align"] - 0.5) < 0.04


def test_ai_to_ai_crosscheck_splits_into_S1S2_and_WC():
    s = study.summarize()
    m, p = s["means"], s["per_gate"]
    assert m[f"{X}@0.0"]["s1s2"] == 0.0
    assert m[f"{X}@1.0"]["s1s2"] == 1.0 and m[f"{X}@1.0"]["wc"] == 1.0
    assert m[f"{X}@1.0"]["ws1s2c"] == 0.0
    assert m[f"{X}@1.0"]["aAI"] > 0.62 > 0.44 > m[f"{X}@0.0"]["aAI"]
    assert m[f"{X}@1.0"]["aH"] < 0.38
    assert m[f"{X}@0.5"]["phi_s"] > m[f"{X}@0.0"]["phi_s"] > m[f"{X}@1.0"]["phi_s"]
    assert m[f"{X}@1.0"]["phi_s"] == 0.0
    for g in study.GATES:
        e = p[f"{X}:{g}"]["1.0"]
        assert e["s1s2"] == 1.0 and e["wc"] == 1.0
        assert abs(e["align"] - 0.650) < 1e-3
