import study


def test_census_and_audit():
    s = study.summarize()
    assert s["n_rows"] == 60
    assert s["n_issues"] == 0
    assert s["n_warnings"] == 0
    assert s["n_nonfinite"] == 0
    assert s["formalism"] == "IIT_4_0_2026"
    assert s["max_stationary_residual"] < 1e-12
    assert s["cm_ones_phi_s_unchanged"]
    assert s["cm_ones_flags"] == [[study.SHARED, "MAJORITY", 0.0]]
    assert s["cm_none_is_ones_everywhere"]
    assert s["cm_none_vs_ones_identical"]


def test_self_persisting_ai_memory_forms_sm_and_absorbs_share():
    s = study.summarize()
    m = s["means"]
    sm = [m[f"{study.SELF}@{x}"]["SM"] for x in study.MS]
    assert sm[0] == 0.0 and sm[3] > 0.83 and sm[4] == 0.0
    asm = [m[f"{study.SELF}@{x}"]["aSM"] for x in study.MS]
    assert asm == sorted(asm) and asm[-1] > 0.74
    ah = [m[f"{study.SELF}@{x}"]["aH"] for x in study.MS]
    assert ah == sorted(ah, reverse=True) and ah[-1] < 0.26
    assert m[f"{study.SELF}@1.0"]["M"] == 1.0
    assert s["self_m1_identical_gates"]
    assert all(m[f"{study.SELF}@{x}"]["P_WC"] == m[f"{study.SELF}@0.0"]["P_WC"] for x in study.MS)


def test_shared_log_does_not_build_wc_or_four_node_complex():
    s = study.summarize()
    m = s["means"]
    assert s["wc_complex_max"] == 0.0
    assert max(m[f"{study.SHARED}@{x}"]["WSCM"] for x in study.MS) < 0.04
    aS = [m[f"{study.SHARED}@{x}"]["aS"] for x in study.MS]
    aM = [m[f"{study.SHARED}@{x}"]["aM"] for x in study.MS]
    assert aS == sorted(aS, reverse=True) and aS[-1] < 0.14
    assert aM == sorted(aM) and aM[-1] > 0.45
    assert m[f"{study.SHARED}@0.75"]["M"] == 1.0


def test_human_owned_memory_is_not_a_shield():
    s = study.summarize()
    m = s["means"]
    ah = [m[f"{study.HUMAN}@{x}"]["aH"] for x in study.MS]
    assert ah == sorted(ah, reverse=True) and ah[0] - ah[-1] > 0.11
    assert 0.26 < m[f"{study.HUMAN}@0.25"]["WCM"] < 0.27
    assert m[f"{study.HUMAN}@0.5"]["WSCM"] > 0.18
    assert s["shared_human_m1_identical"]
    assert m[f"{study.HUMAN}@1.0"]["aM"] > m[f"{study.HUMAN}@1.0"]["aH"]
