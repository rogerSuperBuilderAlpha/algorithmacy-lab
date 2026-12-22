import study

GATES = study.GATES


def test_census_and_audit():
    s = study.summarize()
    assert s["n_rows"] == 60
    assert s["n_issues"] == 0 and s["n_warnings"] == 0 and s["n_nonfinite"] == 0
    assert s["formalism"] == "IIT_4_0_2026"
    assert s["max_stationary_residual"] < 1e-12
    assert s["n_cm_checked"] == 60
    assert s["cm_flags_phi_s_unchanged"]
    assert len(s["cm_flags"]) == 17


def test_q1_faithful_rationale_lowers_S_share_and_raises_humans_with_small_WC():
    s = study.summarize()
    m, p = s["means"], s["per_gate"]
    a, b = m["FAITHFUL_RATIONALE_CHANNEL@0.0"], m["FAITHFUL_RATIONALE_CHANNEL@1.0"]
    assert b["aS"] < a["aS"] and b["aH"] > a["aH"]
    assert b["aR"] > a["aR"]
    assert b["aAI"] < a["aAI"]
    for g in GATES:
        k = p[f"FAITHFUL_RATIONALE_CHANNEL:{g}"]
        assert k["1.0"]["aS"] < k["0.0"]["aS"]
        assert k["1.0"]["aH"] > k["0.0"]["aH"]
        assert k["1.0"]["wc"] < 0.15
    assert a["wc"] == 0.0 and b["wc"] < 0.10


def test_q2_post_hoc_rationalization_raises_ai_share_and_empties_complexes():
    s = study.summarize()
    m, p = s["means"], s["per_gate"]
    a, b = m["POST_HOC_RATIONALIZATION@0.0"], m["POST_HOC_RATIONALIZATION@1.0"]
    assert b["aAI"] > a["aAI"] and b["aH"] < a["aH"]
    assert b["aS"] > a["aS"]
    assert b["wc"] < a["wc"]
    assert b["none"] > 0.70 > a["none"]
    for g in GATES:
        k = p[f"POST_HOC_RATIONALIZATION:{g}"]
        assert k["1.0"]["aAI"] > k["0.0"]["aAI"]
        assert k["1.0"]["none"] > k["0.0"]["none"]
    # XOR: partial post-hoc mixing (x = 0.33) maximises the {W, C} complex.
    x = p["POST_HOC_RATIONALIZATION:XOR"]
    assert x["0.33"]["wc"] > 0.5 and x["0.33"]["wc"] > x["0.0"]["wc"] and x["0.33"]["wc"] > x["1.0"]["wc"]


def test_q3_counterfactual_challenge_lowers_human_share():
    s = study.summarize()
    m, p = s["means"], s["per_gate"]
    a, b = m["COUNTERFACTUAL_CHALLENGE_EXPLANATION@0.0"], m["COUNTERFACTUAL_CHALLENGE_EXPLANATION@1.0"]
    assert b["aH"] < a["aH"] and b["aAI"] > a["aAI"]
    assert b["aS"] < a["aS"] and b["aR"] > a["aR"]
    for g in GATES:
        k = p[f"COUNTERFACTUAL_CHALLENGE_EXPLANATION:{g}"]
        assert k["1.0"]["aH"] < k["0.0"]["aH"]
        assert k["1.0"]["wc"] == 0.0
    for g in ("AND", "OR"):
        assert all(p[f"COUNTERFACTUAL_CHALLENGE_EXPLANATION:{g}"][x]["phi_s"] == 0.0 for x in ("0.0", "0.33", "0.67", "1.0"))
