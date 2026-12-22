import study

F, B, T = study.REGIMES


def test_census_audit_and_baseline():
    s = study.summarize()
    assert s["n_rows"] == 90
    assert s["n_errors"] == 0 and s["n_warnings"] == 0 and s["n_nonunique_stationary"] == 0
    assert s["formalism"] == "IIT_4_0_2026"
    assert "929093f0" in s["pyphi_version"]
    assert s["max_stationary_residual"] < 1e-12
    assert s["n_cm_checked"] == 90 and s["n_cm_differing"] == 5
    # Every cm=ones difference is confined to E_pi_Phi (known cm over-specification behaviour).
    for flag in s["cm_flags"]:
        assert set(flag[3]) == {"E_pi_Phi"}
    assert s["e0_identical_across_regimes"]


def test_false_alarm_flooding_disconnects_ai_and_splits_humans():
    s = study.summarize()
    m, p = s["means"], s["per_gate"]
    assert m[f"{F}@0.6"]["full"] == 0.0 and m[f"{F}@0.6"]["human_only"] == 1.0
    assert m[f"{F}@1.0"]["aS"] == 0.0 and m[f"{F}@1.0"]["aH"] == 1.0
    assert m[f"{F}@1.0"]["phi_s"] == 0.0 and m[f"{F}@1.0"]["align"] == 0.5
    assert m[f"{F}@1.0"]["w"] == 1.0 and m[f"{F}@1.0"]["c"] == 1.0
    assert m[f"{F}@1.0"]["wc"] == 0.0
    assert m[f"{F}@0.0"]["phi_s"] > m[f"{F}@0.6"]["phi_s"] > m[f"{F}@1.0"]["phi_s"]
    # At f = 1 every gate gives the same system (S is stuck on, humans copy themselves).
    assert len({str(p[f"{F}:{g}"]["1.0"]["tpm"]) for g in study.GATES}) == 1


def test_selective_operator_burnout_depends_on_gate():
    s = study.summarize()
    m, p = s["means"], s["per_gate"]
    assert m[f"{B}@0.6"]["phi_s"] > 0.18 > m[f"{B}@0.0"]["phi_s"]
    assert m[f"{B}@1.0"]["aC"] > 0.39 > 0.33 > m[f"{B}@1.0"]["aW"]
    assert m[f"{B}@1.0"]["empty"] > 0.48
    for g in ("AND", "OR"):
        assert p[f"{B}:{g}"]["1.0"]["empty"] > 0.84
        assert p[f"{B}:{g}"]["1.0"]["phi_s"] < 0.005
    assert p[f"{B}:MAJORITY"]["1.0"]["empty"] > 0.74
    for g in ("XOR", "XNOR"):
        assert p[f"{B}:{g}"]["1.0"]["full"] == 1.0
        assert p[f"{B}:{g}"]["0.6"]["phi_s"] > 0.35
        assert p[f"{B}:{g}"]["1.0"]["align"] == 0.5


def test_calibrated_throttling_converges_to_baseline_and():
    s = study.summarize()
    m, p = s["means"], s["per_gate"]
    base = p[f"{T}:AND"]["0.0"]["tpm"]
    for g in study.GATES:
        assert p[f"{T}:{g}"]["1.0"]["tpm"] == base
    for e in study.ES:
        assert p[f"{T}:AND"][str(e)]["tpm"] == base
    assert m[f"{T}@1.0"]["align"] > m[f"{T}@0.0"]["align"]
    assert m[f"{T}@1.0"]["full"] > 0.71
    assert m[f"{T}@1.0"]["aH"] > m[f"{T}@0.0"]["aH"]
    for reg in study.REGIMES:
        if reg != B:
            for e in study.ES:
                assert m[f"{reg}@{e}"]["empty"] == 0.0
