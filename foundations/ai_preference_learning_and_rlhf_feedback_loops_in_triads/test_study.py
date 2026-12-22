import json
import study

A, M, K = study.REGIMES


def test_census_audit_and_baseline():
    s = study.summarize()
    assert s["n_rows"] == 90
    assert s["n_errors"] == 0 and s["n_warnings"] == 0 and s["n_nonunique_stationary"] == 0
    assert s["formalism"] == "IIT_4_0_2026"
    assert "929093f0" in s["pyphi_version"]
    assert s["max_stationary_residual"] < 1e-12
    assert s["n_cm_checked"] == 90 and s["n_cm_differing"] == 0
    assert s["e0_identical_across_regimes"]


def test_single_annotator_shifts_share_to_W_and_keeps_triad():
    s = study.summarize()
    m, p = s["means"], s["per_gate"]
    assert m[f"{A}@1.0"]["aW"] > 0.39 > 0.33 > m[f"{A}@0.0"]["aW"]
    assert m[f"{A}@1.0"]["aC"] < 0.26 < 0.32 < m[f"{A}@0.0"]["aC"]
    assert abs(m[f"{A}@1.0"]["aH"] - m[f"{A}@0.0"]["aH"]) < 0.01
    assert m[f"{A}@1.0"]["full"] > 0.58
    assert m[f"{A}@0.8"]["ws"] > 0.26
    # At eta = 1, S copies W, so all gates give the same system.
    assert len({json.dumps(p[f"{A}:{g}"]["1.0"]["tpm"]) for g in study.GATES}) == 1


def test_majority_preference_converges_to_baseline_majority():
    s = study.summarize()
    m, p = s["means"], s["per_gate"]
    base = p[f"{M}:MAJORITY"]["0.0"]["tpm"]
    for g in study.GATES:
        assert p[f"{M}:{g}"]["1.0"]["tpm"] == base
    assert m[f"{M}@1.0"]["aS"] > 0.39 > m[f"{M}@0.0"]["aS"]
    assert m[f"{M}@1.0"]["aH"] < m[f"{M}@0.0"]["aH"]
    assert m[f"{M}@1.0"]["full"] > 0.73
    assert m[f"{M}@1.0"]["align"] > m[f"{M}@0.0"]["align"]


def test_contrarian_redteam_converges_to_baseline_xor():
    s = study.summarize()
    m, p = s["means"], s["per_gate"]
    base = p[f"{K}:XOR"]["0.0"]["tpm"]
    for g in study.GATES:
        assert p[f"{K}:{g}"]["1.0"]["tpm"] == base
    assert m[f"{K}@0.6"]["phi_s"] < 0.08 < m[f"{K}@0.0"]["phi_s"]
    assert m[f"{K}@0.4"]["wc"] > 0.63
    assert m[f"{K}@1.0"]["align"] < m[f"{K}@0.0"]["align"]
    for reg in study.REGIMES:
        for e in study.ES:
            assert m[f"{reg}@{e}"]["empty"] == 0.0
