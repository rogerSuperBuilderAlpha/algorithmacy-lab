"""Fast verification tests for foundations/hierarchy_stationary_macro_resurrection."""
from __future__ import annotations

from foundations.hierarchy_stationary_macro_resurrection.study import summarize


def test_critical_threshold_duality_and_atlas() -> None:
    s = summarize()
    assert s["eps_c_bracket"] == [0.0887, 0.0893]
    assert s["hierarchy_de_morgan_exact_005"] is True
    assert s["hierarchy_ratio_005"] > 400.0
    assert s["star_hub_resurrections_005"] == 8
    assert s["majority_ring_tm_005_to_010"] == [0, 10]
