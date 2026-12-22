import study


def test_census_and_audit():
    s = study.summarize()
    assert s["n_rows"] == 90
    assert s["n_issues"] == 0 and s["n_warnings"] == 0 and s["n_nonfinite"] == 0
    assert s["formalism"] == "IIT_4_0_2026"
    assert s["max_stationary_residual"] < 1e-12
    assert s["n_cm_checked"] == 90
    assert s["cm_flags"] == []
    assert s["s0_identical_deskill_expert"]


def test_q1_deskilling_raises_S_share_but_complex_control_is_gate_dependent():
    s = study.summarize()
    m, p = s["means"], s["per_gate"]
    a, b = m["DESKILLING_ASYMMETRIC_NOISE@0.0"], m["DESKILLING_ASYMMETRIC_NOISE@1.0"]
    assert b["aS"] > a["aS"] and b["aH"] < a["aH"]
    for g in study.GATES:
        k = p[f"DESKILLING_ASYMMETRIC_NOISE:{g}"]
        assert k["1.0"]["aS"] > k["0.0"]["aS"]
    # LITERACY and XOR: {W, S, C} gains; AND/OR and MAJ: {W, C} gains then partly gives way to {W, S}/{S, C}.
    assert p["DESKILLING_ASYMMETRIC_NOISE:XOR"]["1.0"]["wsc"] > p["DESKILLING_ASYMMETRIC_NOISE:XOR"]["0.0"]["wsc"]
    assert p["DESKILLING_ASYMMETRIC_NOISE:AND"]["0.6"]["wc"] > 0.85
    assert p["DESKILLING_ASYMMETRIC_NOISE:MAJ"]["1.0"]["ws"] > 0.15


def test_q2_expert_novice_gap_is_asymmetric_and_gate_dependent():
    p = study.summarize()["per_gate"]
    for g in study.GATES:
        k = p[f"EXPERT_NOVICE_SKILL_GAP:{g}"]
        assert k["1.0"]["aW"] < k["0.0"]["aW"]
        assert k["1.0"]["aS"] > k["0.0"]["aS"]
    lit = p["EXPERT_NOVICE_SKILL_GAP:LITERACY"]["1.0"]
    assert lit["ws"] > 0.3 and lit["ws"] > 3 * lit["sc"]
    xor = p["EXPERT_NOVICE_SKILL_GAP:XOR"]["1.0"]
    assert xor["ws"] > 0.3 and xor["ws"] > 3 * xor["sc"]
    for g in ("AND", "OR", "MAJ"):
        assert p[f"EXPERT_NOVICE_SKILL_GAP:{g}"]["1.0"]["none"] > 0.7


def test_q3_manual_drill_restores_humans_and_WC():
    s = study.summarize()
    assert s["drill_first_s_aH_above_0_65"] == {"LITERACY": 0.6, "AND": 0.6, "OR": 0.6, "XOR": 0.8, "MAJ": 1.0}
    assert s["drill_mean_first_s_aH_above_0_65"] == 0.8
    p = s["per_gate"]
    lit = p["MANUAL_DRILL_RECOVERY:LITERACY"]
    assert lit["0.6"]["dom"] == "WSC" and lit["0.8"]["dom"] == "WC" and lit["0.8"]["wc"] == 1.0
    xor = p["MANUAL_DRILL_RECOVERY:XOR"]
    assert xor["0.4"]["dom"] == "WSC" and xor["0.6"]["dom"] == "WC"
    m = s["means"]
    assert m["MANUAL_DRILL_RECOVERY@1.0"]["wc"] > 0.9 and m["MANUAL_DRILL_RECOVERY@1.0"]["aH"] > 0.74
