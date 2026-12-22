import study

MS = ("0.0", "0.25", "0.5", "0.75", "1.0")


def test_census_and_audit():
    s = study.summarize()
    assert s["n_rows"] == 40 and s["n_ternary"] == 20 and s["n_binary"] == 20
    assert s["n_issues"] == 0 and s["n_warnings"] == 0 and s["n_nonfinite"] == 0
    assert s["formalism"] == "IIT_4_0_2026"
    assert s["max_stationary_residual"] < 1e-12
    assert s["ternary_states_all_27"] and s["binary_states_all_8"]
    assert s["cm_flags_phi_s_unchanged"]
    assert sorted(s["cm_flags"]) == sorted([["ternary", "TERNARY_MAJORITY_WITH_SELF", 0.75],
                                            ["ternary", "TERNARY_MAJORITY_WITH_SELF", 1.0],
                                            ["binary", "MAJ", 1.0]])


def test_pyphi2_macro_is_binary_only_known_limitation():
    s = study.summarize()
    assert s["ternary_macro_unsupported"] and s["ternary_true_macro_none"]


def test_q1_cooption_curve_shape_preserved_integration_gate_dependent():
    s = study.summarize()
    m, p = s["means"], s["per_gate"]
    # alpha_S rises monotonically with m for both alphabets, and the mean curves nearly coincide.
    for kind in ("ternary", "binary"):
        vals = [m[f"{kind}@{mv}"]["aS"] for mv in (0.0, 0.25, 0.5, 0.75, 1.0)]
        assert all(b > a for a, b in zip(vals, vals[1:]))
    for mv in (0.0, 0.25, 0.5, 0.75, 1.0):
        assert abs(m[f"ternary@{mv}"]["aS"] - m[f"binary@{mv}"]["aS"]) < 0.01
    # At m = 0 the humans copy each other: S is outside every complex and phi_s = 0 in every gate.
    assert all(p[k]["0.0"]["phi_s"] == 0.0 for k in p)
    # Ternary lifts phi_s for AVERAGE and MAJORITY, but lowers it for CONSENSUS_ABSTAIN (m = 0.25..0.75).
    for mv in ("0.25", "0.5", "0.75", "1.0"):
        assert p["ternary:TERNARY_AVERAGE"][mv]["phi_s"] > p["binary:LITERACY"][mv]["phi_s"]
        assert p["ternary:TERNARY_MAJORITY_WITH_SELF"][mv]["phi_s"] > p["binary:MAJ"][mv]["phi_s"]
    for mv in ("0.25", "0.5", "0.75"):
        assert p["ternary:TERNARY_CONSENSUS_ABSTAIN"][mv]["phi_s"] < p["binary:AND"][mv]["phi_s"]


def test_q2_consensus_abstain_suppresses_full_complex_not_alpha_s():
    p = study.summarize()["per_gate"]
    ca = p["ternary:TERNARY_CONSENSUS_ABSTAIN"]
    for other in ("ternary:TERNARY_AVERAGE", "ternary:TERNARY_MOD3_PARITY"):
        for mv in ("0.5", "0.75", "1.0"):
            assert ca[mv]["full"] < p[other][mv]["full"]
            assert ca[mv]["phi_s"] < p[other][mv]["phi_s"]
    assert ca["1.0"]["none"] > 0.6
    # But S's causal share is not suppressed relative to TERNARY_AVERAGE at m = 1.
    assert abs(ca["1.0"]["aS"] - p["ternary:TERNARY_AVERAGE"]["1.0"]["aS"]) < 0.01
    assert ca["1.0"]["aS"] < p["ternary:TERNARY_MOD3_PARITY"]["1.0"]["aS"]


def test_q3_side_by_side_consensus_and_majority_full_complex_at_m1():
    p = study.summarize()["per_gate"]
    assert p["ternary:TERNARY_CONSENSUS_ABSTAIN"]["1.0"]["full"] > p["binary:AND"]["1.0"]["full"]
    assert p["ternary:TERNARY_MAJORITY_WITH_SELF"]["1.0"]["full"] > p["binary:MAJ"]["1.0"]["full"]
    assert abs(p["ternary:TERNARY_MOD3_PARITY"]["1.0"]["phi_s"] - p["ternary:TERNARY_AVERAGE"]["1.0"]["phi_s"]) < 1e-9
    assert abs(p["binary:XOR"]["1.0"]["phi_s"] - p["binary:LITERACY"]["1.0"]["phi_s"]) < 1e-9
