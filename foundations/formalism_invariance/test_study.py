"""Checks for foundations/formalism_invariance."""
from __future__ import annotations

from foundations.formalism_invariance.study import load_artifact, summarize


def test_registry_and_runs() -> None:
    d = load_artifact()
    assert d["formalisms"] == ["IIT_3_0", "IIT_4_0_2023", "IIT_4_0_2026"]
    assert len(d["triads"]) == 8
    assert all(len(d["axis1_by_formalism"][f]) == 8 for f in d["formalisms"])
    assert summarize()["n_issues_in_reported_runs"] == 0
    assert len(d["metric_labels"]) == 15


def test_phi_s_ranking_formalism_dependence() -> None:
    d = load_artifact()
    r = d["rankings"]["axis1_phi_s"]
    for f in ("IIT_4_0_2023", "IIT_4_0_2026"):
        top = r[f]
        assert top.index("XOR") < top.index("MAJ") < top.index("AND") < top.index("literacy_moderator")
    assert r["IIT_3_0"].index("MAJ") < r["IIT_3_0"].index("XOR")
    assert d["spearman"]["axis1_phi_s"]["IIT_4_0_2023"]["IIT_4_0_2026"] == 1.0
    assert d["spearman"]["axis1_phi_s"]["IIT_3_0"]["IIT_4_0_2026"] < 1.0


def test_oracy_baseline_zero_everywhere() -> None:
    d = load_artifact()
    for f in d["formalisms"]:
        assert d["axis1_by_formalism"][f]["oracy_ring"]["E_pi_phi_s"] == 0.0
        assert d["axis1_by_formalism"][f]["literacy_moderator"]["E_pi_phi_s"] == 0.0
    for m in d["metric_labels"]:
        assert d["axis2_by_metric"][m]["oracy_ring"]["E_pi_phi_s"] == 0.0


def test_true_macro_changes_between_iit4_versions() -> None:
    d = load_artifact()
    a = d["axis1_by_formalism"]
    assert a["IIT_3_0"]["XOR"]["TRUE_MACRO_strict"] is None
    assert abs(a["IIT_4_0_2026"]["XOR"]["TRUE_MACRO_strict"] - 0.905) < 1e-6
    assert abs(a["IIT_4_0_2023"]["XOR"]["TRUE_MACRO_strict"] - 0.905) < 1e-6
    assert a["IIT_4_0_2023"]["MAJ"]["TRUE_MACRO_strict"] == 0.0
    assert a["IIT_4_0_2026"]["MAJ"]["TRUE_MACRO_strict"] > 0.09
    assert d["rankings"]["axis1_TRUE_MACRO_strict"]["IIT_4_0_2026"][0] == "W_AND_NOT_C"
    assert d["rankings"]["axis1_TRUE_MACRO_strict"]["IIT_4_0_2023"][0] == "XOR"


def test_specification_measure_invariant_and_metric_sensitive() -> None:
    d = load_artifact()
    B = d["axis2_by_metric"]
    specs = [m for m in d["metric_labels"] if m.startswith("2026/")]
    base = [B[specs[0]][t]["E_pi_phi_s"] for t in d["triads"]]
    for m in specs[1:]:
        assert [B[m][t]["E_pi_phi_s"] for t in d["triads"]] == base
    # under IIT 3.0, XOR falls below AND for several measures
    below = [m for m in d["metric_labels"] if m.startswith("IIT3/")
             and B[m]["XOR"]["E_pi_phi_s"] < B[m]["AND"]["E_pi_phi_s"]]
    assert len(below) >= 5
