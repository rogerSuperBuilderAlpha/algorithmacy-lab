"""Fast verification tests for foundations/perceptual_order_hierarchy."""
from __future__ import annotations

from foundations.perceptual_order_hierarchy.study import load_artifacts, summarize


def test_linear_polarity_and_pareto_breakthrough() -> None:
    rescue, _ = load_artifacts()
    s = summarize()
    assert s["linear_polarity_min_r2"] == 1.0
    assert s["record_m_in_p0_015"] > 4.27
    assert len(rescue["and_doped_rescue_d0_to_d4"]) == 5


def test_perceptual_order_hierarchy_and_symmetry_collapse() -> None:
    s = summarize()
    assert s["d0_even_order_only"] is True
    assert s["ring_xor_all_order_blind"] is True
    assert s["aut_collapse"] == "10->2"
