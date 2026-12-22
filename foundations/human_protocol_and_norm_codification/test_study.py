import study


def test_census_and_audit():
    s = study.summarize()
    assert s["n_rows"] == 90
    assert s["n_issues"] == 0
    assert s["n_warnings"] == 0
    assert s["n_nonfinite"] == 0
    assert s["formalism"] == "IIT_4_0_2026"
    assert s["max_stationary_residual"] < 1e-12
    assert s["r0_identical_across_regimes"]
    assert s["cm_flags_phi_s_unchanged"]


def test_consensus_veto_dissolves_macro_without_human_complex():
    c = study.summarize()["consensus_r1"]
    assert all(v["TM"] == 0.0 and v["WC"] == 0.0 and v["phi_s"] == 0.0 for v in c.values())
    assert all(v["aH"] > 0.69 for v in c.values())


def test_turn_taking_creates_human_only_complex():
    s = study.summarize()
    t = s["turn_r1"]
    assert all(v["WC"] == 1.0 and v["phi_WC"] > 0.14 and v["Phi"] > 1.0 for v in t.values())
    assert all(t[g]["S_in"] == 0.0 for g in ("LITERACY", "AND", "OR", "XOR"))
    assert t["MAJ"]["S_in"] == 0.5
    assert s["turn_WC_mass_all_gates_r075"] == 1.0
    assert s["turn_first_r_WC_dominant"] == {"LITERACY": 0.5, "AND": 0.1, "OR": 0.1, "XOR": 0.5, "MAJ": 0.1}


def test_majority_charter_inflates_phi_and_keeps_macro():
    m = study.summarize()["means"]
    base, ch = m["MAJORITY_CHARTER_RULE@0.0"], m["MAJORITY_CHARTER_RULE@1.0"]
    assert ch["Phi"] > 3 * base["Phi"]
    assert ch["aS"] < base["aS"]
    assert ch["TM"] > 0.1
    assert ch["WC"] < 0.05
