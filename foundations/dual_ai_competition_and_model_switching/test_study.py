import study

GATES = study.GATES


def test_census_and_audit():
    s = study.summarize()
    assert s["n_rows"] == 60
    assert s["n_issues"] == 0 and s["n_warnings"] == 0 and s["n_nonfinite"] == 0
    assert s["formalism"] == "IIT_4_0_2026"
    assert s["max_stationary_residual"] < 1e-12
    assert s["n_cm_checked"] == 60
    assert s["p0_same_noncompetitive"]
    assert s["cm_flags_phi_s_unchanged"]
    assert len(s["cm_flags"]) == 11


def test_q1_homogeneous_duopoly_raises_total_ai_share():
    s = study.summarize()
    m, p = s["means"], s["per_gate"]
    assert m["HOMOGENEOUS_DUOPOLY@1.0"]["aAI"] > m["HOMOGENEOUS_DUOPOLY@0.0"]["aAI"]
    assert m["HOMOGENEOUS_DUOPOLY@1.0"]["aH"] < m["HOMOGENEOUS_DUOPOLY@0.0"]["aH"]
    for g in GATES:
        k = p[f"HOMOGENEOUS_DUOPOLY:{g}"]
        assert k["1.0"]["aAI"] > k["0.0"]["aAI"]
        assert abs(k["1.0"]["aS1"] - k["1.0"]["aS2"]) < 1e-9
    # S2 has no outgoing edge at p = 0 yet still carries causal share (as an effect of W, C).
    assert m["HOMOGENEOUS_DUOPOLY@0.0"]["aS2"] > 0.10
    # Identical AIs raise integration and, for LITERACY and XOR, merge into the full 4-node complex.
    assert m["HOMOGENEOUS_DUOPOLY@1.0"]["phi_s"] > m["HOMOGENEOUS_DUOPOLY@0.0"]["phi_s"]
    for g in ("LITERACY", "XOR"):
        assert p[f"HOMOGENEOUS_DUOPOLY:{g}"]["1.0"]["full"] > 0.7


def test_q2_factional_alignment_is_gate_dependent():
    p = study.summarize()["per_gate"]
    lit = p["FACTIONAL_AI_ALIGNMENT:LITERACY"]["1.0"]["dec"]
    assert lit["WS1S2C"] > 0.5 and lit["S2C + WS1"] > 0.3
    assert p["FACTIONAL_AI_ALIGNMENT:XOR"]["1.0"]["dec"]["WS1S2C"] > 0.9
    for g in ("AND", "OR"):
        dec = p[f"FACTIONAL_AI_ALIGNMENT:{g}"]["1.0"]["dec"]
        assert dec["none"] > 0.75
        assert dec.get("S2C + WS1", 0) < 0.1
    maj = p["FACTIONAL_AI_ALIGNMENT:MAJ"]["1.0"]["dec"]
    assert maj["none"] > 0.6


def test_q3_competitive_disagreement_zeroes_phi_s_without_restoring_humans():
    s = study.summarize()
    m, p = s["means"], s["per_gate"]
    assert s["competitive_phi_s_all_zero"]
    assert m["COMPETITIVE_DISAGREEMENT_AND_ARBITRATION@0.5"]["Phi"] < m["COMPETITIVE_DISAGREEMENT_AND_ARBITRATION@0.0"]["Phi"]
    assert m["COMPETITIVE_DISAGREEMENT_AND_ARBITRATION@0.5"]["aH"] < m["COMPETITIVE_DISAGREEMENT_AND_ARBITRATION@0.0"]["aH"]
    for g in GATES:
        k = p[f"COMPETITIVE_DISAGREEMENT_AND_ARBITRATION:{g}"]
        assert k["0.5"]["aH"] <= k["0.0"]["aH"] + 1e-9
        assert k["0.5"]["full"] == 0.0
        assert k["0.5"]["Phi"] < k["0.0"]["Phi"]
