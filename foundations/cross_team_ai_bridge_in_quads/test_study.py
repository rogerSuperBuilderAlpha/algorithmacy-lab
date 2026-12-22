import study


def test_census_audit_and_baseline():
    s = study.summarize()
    assert s["n_rows"] == 60
    assert s["node_order"] == ["W", "S", "C", "D"]
    assert s["n_issues"] == 0 and s["n_warnings"] == 0 and s["n_nonfinite"] == 0
    assert s["formalism"] == "IIT_4_0_2026"
    assert s["max_stationary_residual"] < 1e-12
    assert s["cm_flags"] == [[study.HYB, "XOR", 0.75, 0.0, 2.2839]]
    assert s["max_cm_none_delta_phi_s"] == 0.0
    assert s["b0_equal_across_architectures"]
    assert s["no_four_node_complex"]


def test_baseline_has_isolated_d_and_zero_whole_system_phi_s():
    m = study.summarize()["means"]
    for reg in study.REGIMES:
        v = m[f"{reg}@0.0"]
        assert v["phi_s"] == 0.0 and v["D"] == 1.0 and v["P_WD"] == 0.5


def test_ai_only_bridge_pairs_s_with_d_and_raises_ai_share():
    m = study.summarize()["means"]
    v = [m[f"{study.AIO}@{b}"] for b in study.BS]
    assert v[-1]["phi_s"] > 0.03
    assert v[-1]["SD"] > 0.85 and v[-1]["D"] == 0.0
    aS = [x["aS"] for x in v]
    assert aS == sorted(aS)


def test_liaison_bridge_pairs_c_with_d_and_hybrid_gives_highest_phi_s_at_full_coupling():
    m = study.summarize()["means"]
    v = [m[f"{study.LIA}@{b}"] for b in study.BS]
    assert v[-1]["CD"] > 0.9 and v[-1]["WC"] == 0.0
    assert v[-1]["aC"] > v[0]["aC"]
    h = [m[f"{study.HYB}@{b}"] for b in study.BS]
    assert h[-1]["phi_s"] > max(m[f"{study.AIO}@1.0"]["phi_s"], m[f"{study.LIA}@1.0"]["phi_s"])
    assert h[-1]["SCD"] > 0.4
    pwd = [x["P_WD"] for x in h]
    assert pwd == sorted(pwd)
