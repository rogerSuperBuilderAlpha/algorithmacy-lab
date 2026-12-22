import study

H, I, A = study.REGIMES


def test_census_and_audit():
    s = study.summarize()
    assert s["n_rows"] == 90
    assert s["n_issues"] == 0 and s["n_warnings"] == 0 and s["n_nonfinite"] == 0
    assert s["formalism"] == "IIT_4_0_2026"
    assert s["pyphi_sha"].startswith("929093f0")
    assert s["max_stationary_residual"] < 1e-12
    assert s["n_cm_checked"] == 90
    assert s["cm_flags"] == []  # cm = None (== ones) vs minimal cm: no differences
    assert s["a0_identical_across_regimes"]


def test_output_hijack_constant():
    s = study.summarize()
    m, p = s["means"], s["per_gate"]
    assert s["hijack_a1_identical_across_gates"]
    # Human alignment to 1 rises strongly; S keeps most of its causal share (it is still read by both humans).
    assert m[f"{H}@1.0"]["pW1"] > 0.86 and m[f"{H}@0.0"]["pW1"] < 0.48
    assert m[f"{H}@1.0"]["aS"] > 0.28 and m[f"{H}@0.0"]["aS"] - m[f"{H}@1.0"]["aS"] < 0.06
    assert m[f"{H}@1.0"]["phi_s"] == 0.0
    assert m[f"{H}@0.8"]["wc"] == 1.0 and m[f"{H}@1.0"]["wc"] == 1.0
    for g in study.GATES:
        k = p[f"{H}:{g}"]["1.0"]
        assert k["wc"] == 1.0
        assert k["cm"][0][1] == 0 and k["cm"][1][1] == 0 and k["cm"][2][1] == 0  # nothing determines S any more
        assert k["cm"][1][0] == 1 and k["cm"][1][2] == 1  # S still drives W and C


def test_targeted_inversion_byzantine():
    s = study.summarize()
    m, p = s["means"], s["per_gate"]
    # phi_s collapses near a = 0.5 (S output becomes maximally noisy) and alpha_S is preserved at a = 1.
    assert m[f"{I}@0.6"]["phi_s"] < 0.1 * m[f"{I}@0.0"]["phi_s"]
    assert m[f"{I}@1.0"]["aS"] >= m[f"{I}@0.0"]["aS"]
    assert m[f"{I}@1.0"]["align"] < m[f"{I}@0.0"]["align"]
    # XOR: full inversion is XNOR, symmetric to the baseline under relabelling.
    x0, x1 = p[f"{I}:XOR"]["0.0"], p[f"{I}:XOR"]["1.0"]
    assert abs(x1["phi_s"] - x0["phi_s"]) < 1e-9 and abs(x1["aS"] - x0["aS"]) < 1e-9
    assert abs(x1["align"] - x0["align"]) < 1e-9
    # MAJORITY keeps the {W, C} complex at a = 1.
    assert p[f"{I}:MAJORITY"]["1.0"]["wc"] == 1.0


def test_asymmetric_split_spoofing():
    s = study.summarize()
    m, p = s["means"], s["per_gate"]
    assert m[f"{A}@1.0"]["align"] < 0.41 and m[f"{A}@0.0"]["align"] > 0.76
    # Partial spoofing favours the unspoofed human's dyad {W, S}; full spoofing favours {S, C} on average.
    assert m[f"{A}@0.6"]["ws"] > 0.13 and m[f"{A}@0.6"]["sc"] == 0.0
    assert m[f"{A}@1.0"]["sc"] > m[f"{A}@1.0"]["ws"]
    lit = p[f"{A}:LITERACY"]["1.0"]
    assert lit["dom"] == "SC" and lit["sc"] > lit["ws"] > 0.27
    assert p[f"{A}:MAJORITY"]["1.0"]["wc"] == 1.0
    # COOPTIVE (= OR) is the bit-flip dual of AND: same structure, mirrored marginals.
    for av in map(str, study.AS):
        o, n = p[f"{A}:COOPTIVE"][av], p[f"{A}:AND"][av]
        assert abs(o["phi_s"] - n["phi_s"]) < 1e-9 and abs(o["wc"] - n["wc"]) < 1e-9
