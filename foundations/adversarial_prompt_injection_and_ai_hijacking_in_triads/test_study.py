import study


def test_census_and_audit():
    s = study.summarize()
    assert s["n_rows"] == 90
    assert s["n_issues"] == 0 and s["n_warnings"] == 0 and s["n_nonfinite"] == 0
    assert s["formalism"] == "IIT_4_0_2026"
    assert s["max_stationary_residual"] < 1e-12
    assert s["cm_flags"] == [] and s["max_cm_delta"] < 1e-9
    assert s["h0_identical_across_regimes"]


def test_unilateral_capture_shifts_share_from_c_to_w_and_keeps_triad():
    s = study.summarize()
    m = s["means"]
    v = [m[f"{study.UNIL}@{h}"] for h in study.HS]
    assert v[-1]["aW"] > v[0]["aW"] and v[-1]["aC"] < v[0]["aC"]
    assert abs(v[-1]["aH"] - v[0]["aH"]) < 0.01
    assert v[-1]["phi_s"] > v[0]["phi_s"]
    assert s["unil_h1_all_gates_equal"]
    assert v[-1]["TM"] == 1.0


def test_external_constant_hijack_pushes_to_one_and_wc():
    s = study.summarize()
    m = s["means"]
    v = [m[f"{study.EXT}@{h}"] for h in study.HS]
    assert v[-1]["P_W1"] > 0.86 and v[-1]["phi_s"] == 0.0
    assert v[4]["WC"] == 1.0 and v[-1]["WC"] == 1.0
    assert v[-1]["aH"] > v[0]["aH"]
    assert s["ext_h1_all_gates_equal"]


def test_inversion_is_u_shaped_and_swaps_xor_xnor():
    s = study.summarize()
    m = s["means"]
    v = [m[f"{study.INV}@{h}"] for h in study.HS]
    assert v[3]["phi_s"] < v[2]["phi_s"] < v[0]["phi_s"]
    assert v[-1]["phi_s"] > v[3]["phi_s"]
    assert s["inv_xor_h1_equals_xnor_h0"] and s["inv_xnor_h1_equals_xor_h0"]
    assert all(x == 0.0 for x in s["inv_majority_phi_s_tail"])
