import study

E, P, B = study.REGIMES


def test_census_and_audit():
    s = study.summarize()
    assert s["n_rows"] == 90
    assert s["n_issues"] == 0 and s["n_warnings"] == 0 and s["n_nonfinite"] == 0
    assert s["formalism"] == "IIT_4_0_2026"
    assert s["pyphi_sha"].startswith("929093f0")
    assert s["max_stationary_residual"] < 1e-12
    assert s["n_cm_checked"] == 90
    # Known cm over-specification (Bug #28): cm = ones changes Phi while phi_s is unchanged.
    assert s["cm_flags"] == [[E, "XOR", 0.2]]
    assert s["p0_identical_across_regimes"]


def test_q1_echo_chamber_keeps_and_grows_WC():
    s = study.summarize()
    m, p = s["means"], s["per_gate"]
    wc = [m[f"{E}@{pv}"]["wc"] for pv in study.PS]
    assert wc[-1] > 0.8 and wc[-1] > 2.5 * wc[0]
    assert m[f"{E}@1.0"]["w"] < 0.2 and m[f"{E}@1.0"]["c"] < 0.2
    assert m[f"{E}@1.0"]["align"] > m[f"{E}@0.0"]["align"]
    for g in study.GATES:
        k = p[f"{E}:{g}"]["1.0"]
        assert abs(k["wc"] - 0.840336) < 1e-5
        assert k["cm"][1][0] == 0 and k["cm"][1][2] == 0  # S no longer read by W or C


def test_q2_polarizing_bubble_collapses_only_at_p_star_1():
    s = study.summarize()
    m, p = s["means"], s["per_gate"]
    assert s["polarizing_first_p_align_near_half"] == 1.0
    assert s["polarizing_first_p_singletons_dominate"] == 1.0
    assert m[f"{P}@0.8"]["align"] > 0.7 and m[f"{P}@0.8"]["wc"] > 0.6
    assert m[f"{P}@1.0"]["align"] == 0.5 and m[f"{P}@1.0"]["wc"] == 0.0
    for g in study.GATES:
        k = p[f"{P}:{g}"]["1.0"]
        assert k["w"] == 1.0 and k["c"] == 1.0 and k["wc"] == 0.0 and k["align"] == 0.5
        assert k["cm"][0][2] == 0 and k["cm"][2][0] == 0  # peer links gone


def test_q3_bifurcated_push_isolates_WC_dyad():
    s = study.summarize()
    m, p = s["means"], s["per_gate"]
    assert m[f"{B}@1.0"]["align"] < 0.5 < m[f"{B}@0.0"]["align"]
    assert abs(m[f"{B}@1.0"]["align"] - 0.451843) < 1e-5
    for pv in (0.6, 0.8, 1.0):
        assert m[f"{B}@{pv}"]["wc"] == 1.0
        assert m[f"{B}@{pv}"]["w"] == 0.0 and m[f"{B}@{pv}"]["c"] == 0.0
    for g in study.GATES:
        k = p[f"{B}:{g}"]["1.0"]
        assert k["wc"] == 1.0 and k["cm"][1][0] == 0 and k["cm"][1][2] == 0
        assert k["cm"][0][2] == 1 and k["cm"][2][0] == 1  # peer links kept
