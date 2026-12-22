import study

G = study.GATES


def test_census_and_audit():
    s = study.summarize()
    assert s["n_rows"] == 60
    assert s["n_issues"] == 0
    assert s["n_warnings"] == 0
    assert s["n_nonfinite"] == 0
    assert s["formalism"] == "IIT_4_0_2026"
    assert s["max_stationary_residual"] < 1e-12
    assert s["p0_identical_SHARED_SILO"]
    assert s["cm_flags_phi_s_unchanged"]
    assert len(s["cm_flag_systems"]) == 5


def test_q1_shared_hub_shatters_internal_team_without_merging_all_four():
    s = study.summarize()
    assert all(v == 1.0 for v in s["shared_W1C1"][0.0].values())
    assert all(v == 0.0 for v in s["shared_W1C1"][1.0].values())
    assert all(v == 0.0 for p in (0.0, 0.33, 1.0) for v in s["shared_FULL"][p].values())
    assert s["shared_FULL"][0.67]["XOR"] > 0.45
    m = s["means"]
    assert m[f"{study.SHARED}@1.0"]["aC1"] < 0.13 < 0.2 < m[f"{study.SHARED}@1.0"]["aW1"]
    assert m[f"{study.SHARED}@1.0"]["aS"] > 0.46


def test_q2_bridge_aligns_but_transfers_share_to_S():
    s = study.summarize()
    m = s["means"]
    pw = [m[f"{study.SILO}@{p}"]["P_W1W2"] for p in study.PS]
    aS = [m[f"{study.SILO}@{p}"]["aS"] for p in study.PS]
    assert pw == sorted(pw) and pw[-1] > 0.9
    assert aS == sorted(aS) and aS[-1] > 0.46
    assert 0.4 < m[f"{study.SILO}@0.67"]["W1C1"] < 0.6
    assert all(v == 0.0 for v in s["silo_W1C1"][1.0].values())
    assert m[f"{study.SILO}@0.67"]["TM"] > 0.99


def test_q3_external_capture_thresholds():
    s = study.summarize()
    m = s["means"]
    e0, e33, e67, e1 = (m[f"{study.EXT}@{p}"] for p in study.PS)
    assert e0["aW2"] < e0["a_int"]
    assert e33["aW2"] > e33["aW1"] and e33["aW2"] < e33["a_int"]
    assert e1["aW2"] > e1["a_int"]
    assert all(0.36 < m[f"{study.EXT}@{p}"]["aS"] < 0.40 for p in study.PS)
    assert all(all(abs(v - 0.905) < 1e-6 for v in vals) for vals in s["ext_P_W1C1"].values())
    assert e1["P_W1W2"] < 0.905
    assert e1["SW2"] > 0.88 and e1["W1C1S"] == 0.0
    assert s["ext_p1_identical_gates"]
