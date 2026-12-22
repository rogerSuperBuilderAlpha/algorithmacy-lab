import study

A, G, D = study.REGIMES


def test_census_and_audit():
    s = study.summarize()
    assert s["n_rows"] == 60
    assert s["node_order"] == ["W", "S", "M", "C"]
    assert s["n_issues"] == 0 and s["n_warnings"] == 0 and s["n_nonfinite"] == 0
    assert s["formalism"] == "IIT_4_0_2026"
    assert s["pyphi_sha"].startswith("929093f0")
    assert s["max_stationary_residual"] < 1e-12
    assert s["n_cm_checked"] == 60
    # Known cm over-specification (Bug #28): cm = ones changes Phi while phi_s is unchanged (within 1e-12).
    assert len(s["cm_flags"]) == 23
    assert all(f[3] < 1e-12 for f in s["cm_flags"])
    assert s["k0_identical_across_regimes"]


def test_human_authored_artifact_replaces_S_with_M():
    s = study.summarize()
    m = s["means"]
    assert m[f"{A}@0.0"]["wsc"] > 0.64 and m[f"{A}@0.0"]["wmc"] == 0.0
    assert m[f"{A}@1.0"]["wsc"] == 0.0
    assert abs(m[f"{A}@1.0"]["wmc"] - 0.636943) < 1e-5
    assert m[f"{A}@1.0"]["aS"] < 0.15 < 0.26 < m[f"{A}@0.0"]["aS"]
    assert m[f"{A}@1.0"]["aM"] > 0.24 > 0.13 > m[f"{A}@0.0"]["aM"]
    assert abs(m[f"{A}@1.0"]["aH"] - m[f"{A}@0.0"]["aH"]) < 0.01  # human share barely moves
    assert m[f"{A}@0.5"]["phi_s"] > m[f"{A}@0.25"]["phi_s"] > m[f"{A}@0.0"]["phi_s"]
    assert m[f"{A}@1.0"]["phi_s"] == 0.0
    for g in study.GATES:
        assert s["per_gate"][f"{A}:{g}"]["1.0"]["dom"] == "WMC"


def test_rag_grounded_ai_ties_record_into_full_complex():
    s = study.summarize()
    m, p = s["means"], s["per_gate"]
    assert m[f"{G}@0.25"]["wc"] > 0.75
    assert m[f"{G}@1.0"]["wsmc"] > 0.41
    assert m[f"{G}@0.0"]["wsmc"] == 0.0
    assert m[f"{G}@1.0"]["wmc"] == 0.0
    assert m[f"{G}@1.0"]["aH"] < 0.53 < 0.61 < m[f"{G}@0.0"]["aH"]
    assert m[f"{G}@0.75"]["phi_s"] > m[f"{G}@1.0"]["phi_s"] > 0.12
    for g in study.GATES:
        assert p[f"{G}:{g}"]["1.0"]["dom"] == "WSMC"
    # At k = 1 the AI copies M, so all gates give the same system.
    assert len({round(p[f"{G}:{g}"]["1.0"]["align"], 6) for g in study.GATES}) == 1


def test_ai_authored_documentation_lowers_human_share():
    s = study.summarize()
    m, p = s["means"], s["per_gate"]
    assert m[f"{D}@1.0"]["aH"] < 0.52 < 0.61 < m[f"{D}@0.0"]["aH"]
    assert m[f"{D}@1.0"]["aM"] > 0.25
    assert m[f"{D}@0.75"]["wc"] > 0.87
    assert m[f"{D}@1.0"]["wsmc"] > 0.49
    assert m[f"{D}@1.0"]["wmc"] == 0.0
    for k in study.KS:
        assert m[f"{D}@{k}"]["sm"] == 0.0
        assert m[f"{D}@{k}"]["none"] == 0.0
    assert p[f"{D}:XOR"]["1.0"]["dom"] == "WC"
    assert p[f"{D}:MAJORITY"]["1.0"]["dom"] == "WSMC"
