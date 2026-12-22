import study

GATES = study.GATES


def test_census_and_audit():
    s = study.summarize()
    assert s["n_rows"] == 90
    assert s["n_issues"] == 0
    assert s["n_warnings"] == 0
    assert s["n_nonfinite"] == 0
    assert s["formalism"] == "IIT_4_0_2026"
    assert s["max_stationary_residual"] < 1e-12
    assert s["u0_identical_across_regimes"]
    assert s["cm_flags_phi_s_unchanged"]
    assert all(f[1] == "MAJ" for f in s["cm_flag_systems"])


def test_q1_hotl_needs_full_override_budget():
    s = study.summarize()
    assert s["q1_ustar"] == 1.0
    assert s["hotl_min_aH"] > 0.5
    assert all(v == 0.0 for v in s["hotl_TM_by_u"][1.0].values())
    assert min(s["hotl_TM_by_u"][0.75].values()) > 0.6
    assert all(v["WC"] == 1.0 and v["phi_s"] == 0.0 and v["aH"] > 0.72 for v in s["hotl_u1"].values())
    m = s["means"]
    assert m[f"{study.HOTL}@0.25"]["TM"] > 0.9  # partial override strengthens strict macro co-option


def test_q2_single_approver_never_builds_human_complex_and_marginalizes_approver():
    s = study.summarize()
    assert s["asym_WC_max"] == 0.0
    a = s["asym_u1"]
    assert all(v["aW"] > v["aC"] for v in a.values())
    assert a["LITERACY"]["TM"] == 1.0 and s["asym_literacy_TM_min_u_pos"] == 1.0
    assert a["XOR"]["TM"] > 0.6
    assert s["means"][f"{study.ASYM}@1.0"]["TM"] > 0.4


def test_q3_veto_only_gate_divergence_and_collapse():
    s = study.summarize()
    assert s["veto_WC_max"] == 0.0
    t = s["veto_TM"]
    assert max(t["AND"][u] for u in (0.1, 0.25, 0.5, 0.75)) < 0.13
    assert t["OR"][0.75] > 0.75
    assert min(t["XOR"][u] for u in (0.1, 0.25, 0.5, 0.75)) > 0.65
    assert t["LITERACY"][0.5] > 0.8
    v = s["veto_u1"]
    assert all(x["TM"] == 0.0 for x in v.values())
    assert v["XOR"]["aS"] >= 0.5 and v["MAJ"]["aH"] < 0.5
    assert s["means"][f"{study.VETO}@1.0"]["empty"] > 0.95
