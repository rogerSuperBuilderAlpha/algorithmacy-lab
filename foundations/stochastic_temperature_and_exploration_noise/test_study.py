import study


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
    assert all(f[1] == "MAJ" for f in s["cm_flags"])


def test_ai_temperature_dissolves_integration_not_share():
    m = study.summarize()["means"]
    base, hot = m["ALGO_TEMPERATURE_SWEEP@0.05"], m["ALGO_TEMPERATURE_SWEEP@0.48"]
    assert hot["phi_s"] < 0.1 * base["phi_s"]
    assert hot["Phi"] < 0.05 * base["Phi"]
    assert hot["aS"] > base["aS"]


def test_noisy_humans_do_not_raise_mean_share_and_S_detaches_only_for_MAJ():
    s = study.summarize()
    m = s["means"]
    assert m["HUMAN_NOISE_SWEEP@0.48"]["aS"] < m["HUMAN_NOISE_SWEEP@0.05"]["aS"]
    ss = s["human_sweep_S_singleton"]
    assert ss["MAJ"] > 0.49
    assert all(ss[g] == 0.0 for g in ("LITERACY", "AND", "OR", "XOR"))


def test_stochastic_resonance_peaks_in_phi_s():
    p = study.summarize()["peaks"]
    assert p["ALGO_TEMPERATURE_SWEEP|AND|E_pi_phi_s"] == 0.2
    assert p["ALGO_TEMPERATURE_SWEEP|XOR|E_pi_phi_s"] == 0.1
    assert p["HUMAN_NOISE_SWEEP|XOR|E_pi_phi_s"] == 0.1
    assert p["SYMMETRIC_TEMPERATURE_SWEEP|MAJ|E_pi_phi_s"] == 0.2
