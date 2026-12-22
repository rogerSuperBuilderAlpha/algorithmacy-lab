import study

U, K, M = study.REGIMES


def test_census_audit_and_baseline():
    s = study.summarize()
    assert s["n_rows"] == 90
    assert s["n_errors"] == 0 and s["n_warnings"] == 0 and s["n_nonunique_stationary"] == 0
    assert s["formalism"] == "IIT_4_0_2026"
    assert "929093f0" in s["pyphi_version"]
    assert s["max_stationary_residual"] < 1e-12
    assert s["n_cm_checked"] == 90
    assert s["v0_identical_across_regimes"]
    # Known cm over-specification (Bug #28): only E[Phi] changes, phi_s does not.
    assert len(s["cm_flags"]) == 4
    assert all(set(f[3]) == {"E_pi_Phi"} for f in s["cm_flags"])


def test_unanimous_veto_frees_WC_and_raises_human_share():
    s = study.summarize()
    m = s["means"]
    assert m[f"{U}@0.0"]["wc"] < 0.35 < 0.99 < m[f"{U}@1.0"]["wc"]
    assert m[f"{U}@0.8"]["wc"] == 1.0
    assert m[f"{U}@1.0"]["wsc"] == 0.0
    assert m[f"{U}@1.0"]["aH"] > 0.73 > 0.65 > m[f"{U}@0.0"]["aH"]
    assert m[f"{U}@0.0"]["aS"] > m[f"{U}@1.0"]["aS"]
    assert m[f"{U}@1.0"]["phi_s"] == 0.0
    assert m[f"{U}@1.0"]["align"] > 0.83 > m[f"{U}@0.0"]["align"]


def test_unilateral_kill_switch_keeps_triad_and_is_inert_for_AND():
    s = study.summarize()
    m, p = s["means"], s["per_gate"]
    assert m[f"{K}@1.0"]["wsc"] > 0.65
    assert m[f"{K}@1.0"]["aS"] > 0.33
    assert m[f"{K}@1.0"]["aH"] - m[f"{K}@0.0"]["aH"] < 0.02
    assert m[f"{K}@1.0"]["phi_s"] > 0.11
    for v in study.VS:
        assert p[f"{K}:AND"][str(v)]["tpm"] == p[f"{K}:AND"]["0.0"]["tpm"]
    assert p[f"{K}:XNOR"]["1.0"]["tpm"] == p[f"{K}:AND"]["0.0"]["tpm"]
    # Asymmetry: W gains share, C loses share.
    assert p[f"{K}:OR"]["1.0"]["aW"] > p[f"{K}:OR"]["0.0"]["aW"]
    assert p[f"{K}:OR"]["1.0"]["aC"] < p[f"{K}:OR"]["0.0"]["aC"]


def test_mutual_veto_gate_only_frees_WC_for_XOR():
    s = study.summarize()
    m, p = s["means"], s["per_gate"]
    for v in study.VS:
        assert p[f"{M}:AND"][str(v)]["tpm"] == p[f"{M}:AND"]["0.0"]["tpm"]
    for g in ("OR", "XNOR", "MAJORITY"):
        assert p[f"{M}:{g}"]["1.0"]["tpm"] == p[f"{M}:AND"]["0.0"]["tpm"]
    assert p[f"{M}:XOR"]["1.0"]["wc"] == 1.0
    assert p[f"{M}:XOR"]["1.0"]["phi_s"] == 0.0
    assert m[f"{M}@1.0"]["aH"] > m[f"{M}@0.0"]["aH"]
    for reg in study.REGIMES:
        for v in study.VS:
            assert m[f"{reg}@{v}"]["empty"] == 0.0
