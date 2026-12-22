import study


def test_census_audit_and_baseline():
    s = study.summarize()
    assert s["n_rows"] == 90
    assert s["n_issues"] == 0 and s["n_warnings"] == 0 and s["n_nonfinite"] == 0
    assert s["formalism"] == "IIT_4_0_2026"
    assert s["max_stationary_residual"] < 1e-12
    assert len(s["cm_flags"]) == 12 and all(f[3] == 0.0 for f in s["cm_flags"])
    assert s["d0_equal_across_architectures"]


def test_pipeline_handoff_zeroes_whole_triad_phi_s_and_makes_w_a_singleton():
    m = study.summarize()["means"]
    v = [m[f"{study.PIPE}@{d}"] for d in study.DS]
    phi = [x["phi_s"] for x in v]
    assert phi[1:] == sorted(phi[1:], reverse=True)
    assert v[-1]["phi_s"] == 0.0
    assert v[-1]["W"] == 1.0 and v[-1]["WC"] == 0.0 and v[-1]["WSC"] == 0.0
    assert v[-1]["aW"] > v[0]["aW"] and v[-1]["aC"] < v[0]["aC"]
    assert all(abs(R) < 1e-12 for R in [y["E_pi_phi_s"] for y in study.load_artifact()["rows"] if y["regime"] == study.PIPE and y["x"] == 1.0])


def test_ai_draft_human_approve_peaks_then_falls_and_shifts_share_to_c():
    m = study.summarize()["means"]
    v = [m[f"{study.DRAFT}@{d}"] for d in study.DS]
    phi = [x["phi_s"] for x in v]
    assert max(phi) == phi[3]
    assert v[-1]["aC"] > v[-1]["aW"]
    assert v[-1]["empty"] > 0.48


def test_parallel_silos_split_into_singleton_humans():
    m = study.summarize()["means"]
    v = [m[f"{study.SILOS}@{d}"] for d in study.DS]
    assert abs(v[-1]["W"] - v[-1]["C"]) < 1e-9 and v[-1]["W"] > 0.67
    assert v[-1]["WC"] == 0.0
    assert all(abs(x["aW"] - x["aC"]) < 1e-9 for x in v)
    assert v[-1]["empty"] == 0.0
