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
    assert s["q0_identical_across_regimes"]
    assert s["cm_checked_all"]
    assert len(s["cm_flag_systems"]) == 4


def test_q1_unanimity_collapses_onto_000_and_empty_complexes():
    s = study.summarize()
    m = s["means"]
    p0 = [m[f"{study.UNA}@{q}"]["pi000"] for q in study.QS]
    assert p0 == sorted(p0) and p0[-1] > 0.81
    assert all(v > 0.775 for v in s["una_pi000_q1"].values())
    assert all(v > 0.90 for v in s["empty_q1"][study.UNA].values())
    assert all(v < 1e-4 for v in s["phi_q1"][study.UNA].values())
    wsc = [m[f"{study.UNA}@{q}"]["WSC"] for q in study.QS]
    assert wsc[-1] < 0.01 and max(wsc) == wsc[0]
    assert m[f"{study.UNA}@1.0"]["TM"] == 0.0


def test_q2_majority_rule_shifts_share_from_s_to_humans_and_wc():
    s = study.summarize()
    m = s["means"]
    aS = [m[f"{study.MAJR}@{q}"]["aS"] for q in study.QS]
    assert aS == sorted(aS, reverse=True) and aS[-1] < 0.30 < 1 / 3
    assert abs(s["maj_aS_q1_by_gate"]["MAJ"] - 1 / 3) < 1e-4
    assert m[f"{study.MAJR}@0.0"]["WSC"] > 0.63
    assert m[f"{study.MAJR}@0.8"]["WC"] > 0.80 and m[f"{study.MAJR}@0.8"]["WSC"] < 0.01
    assert m[f"{study.MAJR}@1.0"]["empty"] > 0.80
    assert all(v == 0.0 for v in s["phi_q1"][study.MAJR].values())


def test_q3_ai_veto_raises_alpha_s_only_vs_majority():
    s = study.summarize()
    m = s["means"]
    v = m[f"{study.VETO}@1.0"]["aS"]
    assert v > m[f"{study.MAJR}@1.0"]["aS"] + 0.04
    assert v < m[f"{study.UNA}@1.0"]["aS"]
    assert v < m[f"{study.VETO}@0.0"]["aS"]
    assert all(0.33 < m[f"{study.VETO}@{q}"]["aS"] < 0.35 for q in study.QS)
    assert m[f"{study.VETO}@1.0"]["empty"] > 0.82
