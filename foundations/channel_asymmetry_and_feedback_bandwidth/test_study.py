import study

G = study.GATES


def test_census_and_audit():
    s = study.summarize()
    assert s["n_rows"] == 90
    assert s["n_issues"] == 0
    assert s["n_warnings"] == 0
    assert s["n_nonfinite"] == 0
    assert s["formalism"] == "IIT_4_0_2026"
    assert s["max_stationary_residual"] < 1e-12
    assert s["baseline_identical"]
    assert s["cm_flags_phi_s_unchanged"]
    assert len(s["cm_flag_systems"]) == 7


def test_q1_weak_steering_creates_macro_and_alpha_s_rises():
    s = study.summarize()
    assert all(v == 0.0 for v in (s["surv_TM"][g][0.0] for g in G))
    assert s["surv_onset"] == {"LITERACY": 0.2, "AND": 0.2, "OR": 0.2, "XOR": 0.4, "MAJ": 0.2}
    assert s["surv_aS_monotone"]
    assert all(0.2 < v < 0.31 for v in s["surv_aS_slopes"].values())
    assert s["surv_WC_max"] == 0.0
    m = s["means"]
    assert m[f"{study.SURV}@0.0"]["aS"] < 0.2 < 0.46 < m[f"{study.SURV}@1.0"]["aS"]


def test_q2_blind_telemetry_keeps_alpha_s_high():
    s = study.summarize()
    a = s["noisy_aS"]
    assert all(a[g][0.48] >= 0.489 for g in G)
    assert a["MAJ"][0.48] > 0.57
    assert all(abs(s["noisy_TM"]["XOR"][x] - 0.905) < 1e-6 for x in study.PARAMS[study.NOISY])
    assert all(abs(s["noisy_TM"]["LITERACY"][x] - 0.095) < 1e-6 for x in study.PARAMS[study.NOISY])
    m = s["means"]
    assert m[f"{study.NOISY}@0.48"]["aS"] > m[f"{study.NOISY}@0.0"]["aS"]
    assert m[f"{study.NOISY}@0.48"]["phi_s"] < 0.005
    assert m[f"{study.NOISY}@0.48"]["TM"] > 0.2


def test_q3_backchannel_cap_keeps_cooption():
    s = study.summarize()
    t, w = s["peer_TM_b1"], s["peer_WC_b1"]
    assert t["LITERACY"] == 0.0
    assert all(t[g] > 0.2 for g in ("AND", "OR", "XOR", "MAJ"))
    assert all(w[g] > 0.1 for g in G)
    m = s["means"]
    assert m[f"{study.PEER}@0.6"]["TM"] > 0.9
    assert m[f"{study.PEER}@1.0"]["S_in"] > 0.75
    assert m[f"{study.PEER}@1.0"]["aS"] > 0.34
