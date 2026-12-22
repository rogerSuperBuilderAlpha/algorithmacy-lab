import study

O, U, A = study.REGIMES


def test_census_and_audit():
    s = study.summarize()
    assert s["n_rows"] == 90
    assert s["n_issues"] == 0 and s["n_warnings"] == 0 and s["n_nonfinite"] == 0
    assert s["formalism"] == "IIT_4_0_2026"
    assert s["pyphi_sha"].startswith("929093f0")
    assert s["max_stationary_residual"] < 1e-12
    assert s["n_cm_checked"] == 90
    # Known cm over-specification (Bug #28): cm = ones changes Phi while phi_s is unchanged.
    assert [(f[0], f[1], f[2]) for f in s["cm_flags"]] == [
        (O, "MAJORITY", 1.0), (U, "XOR", 0.2), (U, "XOR", 0.4), (U, "XOR", 0.6), (U, "XOR", 0.8), (U, "XOR", 1.0)]
    assert all(f[3] == 0.0 for f in s["cm_flags"])
    assert s["k0_identical_across_regimes"]


def test_overconfident_ai_anchoring_hands_share_to_S():
    s = study.summarize()
    m, p = s["means"], s["per_gate"]
    aS = [m[f"{O}@{kv}"]["aS"] for kv in study.KS]
    assert all(b > a for a, b in zip(aS, aS[1:]))
    assert aS[0] < 0.35 and aS[-1] > 0.47
    assert m[f"{O}@1.0"]["aH"] < 0.53
    assert m[f"{O}@1.0"]["align"] > 0.90
    assert m[f"{O}@1.0"]["wc"] == 0.0
    assert m[f"{O}@1.0"]["none"] > 0.42
    for g in study.GATES:
        assert p[f"{O}:{g}"]["1.0"]["aS"] > p[f"{O}:{g}"]["0.0"]["aS"]
    for g in ("OR", "AND"):
        assert p[f"{O}:{g}"]["1.0"]["none"] > 0.7


def test_calibrated_abstention_raises_human_share_but_loses_agreement():
    s = study.summarize()
    m, p = s["means"], s["per_gate"]
    assert m[f"{U}@1.0"]["aH"] > 0.75 > m[f"{U}@0.0"]["aH"]
    assert m[f"{U}@1.0"]["aS"] < 0.25
    # {W, C} grows, but agreement P(W = C) falls sharply.
    assert m[f"{U}@1.0"]["wc"] > 0.70
    assert m[f"{U}@1.0"]["align"] < 0.36 < 0.76 < m[f"{U}@0.0"]["align"] + 0.01
    for g in study.GATES:
        k = p[f"{U}:{g}"]
        assert k["1.0"]["align"] < k["0.0"]["align"]
        assert k["1.0"]["aH"] > k["0.0"]["aH"]
        assert k["1.0"]["ws"] == 0.0 and k["1.0"]["sc"] == 0.0
    assert p[f"{U}:XOR"]["1.0"]["align"] < 0.30


def test_asymmetric_trust_pulls_C_toward_S():
    s = study.summarize()
    m, p = s["means"], s["per_gate"]
    assert m[f"{A}@1.0"]["aC"] > 0.43 and m[f"{A}@1.0"]["aW"] < 0.26
    assert m[f"{A}@1.0"]["wc"] == 0.0
    assert m[f"{A}@1.0"]["sc"] > 0.32
    assert m[f"{A}@1.0"]["align"] < 0.56
    lit = p[f"{A}:LITERACY"]["1.0"]
    assert lit["sc"] == 1.0 and lit["dom"] == "SC"
    assert p[f"{A}:XOR"]["1.0"]["wsc"] == 1.0
    for g in ("OR", "AND"):
        assert p[f"{A}:{g}"]["1.0"]["none"] > 0.65
