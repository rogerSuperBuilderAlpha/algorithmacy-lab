import study


def test_census_and_audit():
    s = study.summarize()
    assert s["n_rows"] == 90
    assert s["n_issues"] == 0 and s["n_warnings"] == 0 and s["n_nonfinite"] == 0
    assert s["formalism"] == "IIT_4_0_2026"
    assert s["max_stationary_residual"] < 1e-12
    assert s["cm_flags"] == [] and s["max_cm_delta"] < 1e-9
    assert s["r0_identical_across_regimes"]


def test_consensus_seeking_converges_to_equal_shares_and_keeps_triad():
    s = study.summarize()
    m = s["means"]
    e = m[f"{study.CONS}@1.0"]
    assert s["r1_all_gates_equal"][study.CONS]
    assert all(abs(e[k] - 1 / 3) < 1e-3 for k in ("aW", "aS", "aC"))
    assert e["phi_s"] > m[f"{study.CONS}@0.0"]["phi_s"]
    assert e["WSC"] > 0.63 and e["WC"] < m[f"{study.CONS}@0.0"]["WC"]


def test_contrarian_rlhf_destroys_phi_s():
    s = study.summarize()
    m = s["means"]
    v = [m[f"{study.CONTR}@{r}"] for r in study.RS]
    assert all(x["phi_s"] == 0.0 for x in v[3:])
    assert v[3]["WC"] == 1.0
    assert v[-1]["Phi"] < 1.0
    assert s["r1_all_gates_equal"][study.CONTR]
    pw = [x["P_WC"] for x in v]
    assert pw == sorted(pw, reverse=True)


def test_abstention_equals_consensus_except_xor_xnor():
    s = study.summarize()
    eq = s["abstention_equals_consensus"]
    assert eq["AND"] and eq["OR"] and eq["MAJORITY"]
    assert not eq["XOR"] and not eq["XNOR"]
    m = s["means"]
    assert m[f"{study.ABST}@1.0"]["phi_s"] > m[f"{study.ABST}@0.0"]["phi_s"]
