import study


def test_census_and_audit():
    s = study.summarize()
    assert s["n_rows"] == 60
    assert s["n_issues"] == 0
    assert s["formalism"] == "IIT_4_0_2026"
    assert s["max_stationary_residual"] < 1e-12
    assert s["cm_flags_phi_s_unchanged"]


def test_legibility_fallacy():
    m = study.summarize()["means"]
    assert m["PASSIVE_EXPLAINER|0.7"]["alpha_S_plus_E"] > m["PASSIVE_EXPLAINER|0.0"]["alpha_S_plus_E"]
    assert m["PASSIVE_EXPLAINER|0.7"]["alpha_H"] < m["PASSIVE_EXPLAINER|0.0"]["alpha_H"]
    assert m["PASSIVE_EXPLAINER|0.7"]["S_in_complex"] >= m["PASSIVE_EXPLAINER|0.0"]["S_in_complex"]


def test_human_share_ranking_and_no_human_only_complex():
    s = study.summarize()
    m = s["means"]
    h = {iv: m[f"{iv}|0.7"]["alpha_H"] for iv in study.INTERV}
    assert h["PEER_TRANSPARENCY"] > h["DISAGREEMENT_AUDITOR"] > h["OVERRIDE_ON_CONFLICT"] > h["PASSIVE_EXPLAINER"]
    assert s["max_human_only_WC_mass"] == 0.0
    assert m["PEER_TRANSPARENCY|0.7"]["WEC"] > 0.9
