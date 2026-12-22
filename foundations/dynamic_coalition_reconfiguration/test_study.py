import study


def test_census_and_audit():
    s = study.summarize()
    assert s["n_rows"] == 60
    assert s["n_issues"] == 0
    assert s["n_cm_flags"] == 0
    assert s["formalism"] == "IIT_4_0_2026"
    assert s["max_stationary_residual"] < 1e-12
    assert s["c0_architectures_identical"]


def test_coalition_2v1():
    c = study.summarize()["coalition_2v1"]
    assert c["AND"]["0.7"]["W1W2"] > 0.99
    assert c["AND"]["0.7"]["S_in"] < 0.06
    assert c["AND"]["0.7"]["W3_in"] < 0.05
    assert c["PASSIVE"]["0.7"]["S_in"] > 0.99
    assert c["XOR"]["0.3"]["full4"] > 0.70


def test_gate_minority():
    g = study.summarize()["gate_avg_c_positive"]
    assert max(g, key=lambda k: g[k]["mean_W3_in_complex"]) == "XOR"
    assert max(g, key=lambda k: g[k]["mean_alpha_W3"]) == "MAJ"
    assert study.summarize()["gatekeeper_xor_c07_W3_in"] == 0.0
