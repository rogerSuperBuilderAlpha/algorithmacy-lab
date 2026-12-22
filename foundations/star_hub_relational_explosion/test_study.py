"""Fast verification tests for foundations/star_hub_relational_explosion."""
from __future__ import annotations

from foundations.star_hub_relational_explosion.study import load_artifacts, summarize, verify_combinatorial_law


def test_star_hub_combinatorial_law_exact_through_n7() -> None:
    law, _ = load_artifacts()
    assert len(law["verified_ladder"]) == 5
    assert verify_combinatorial_law(law)
    assert law["verified_ladder"][-1]["n_relations"] == 2**63


def test_four_metric_bandwidth_divergence() -> None:
    s = summarize()
    assert s["combinatorial_law_exact"] is True
    assert s["big_phi_fold_k8_vs_k2"] > 25.0
    assert s["alpha_fold_k8_vs_k2"] < 2.5
    assert s["peak_m_in_kh4"] > 0.32
