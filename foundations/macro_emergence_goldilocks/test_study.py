"""Fast verification tests for foundations/macro_emergence_goldilocks."""
from __future__ import annotations

from foundations.macro_emergence_goldilocks.study import load_artifact, summarize


def test_hierarchy_goldilocks_and_star_hub_obstruction() -> None:
    s = summarize()
    assert s["n_sweep_rows"] == 50
    assert s["hierarchy_n5_true_macro_count"] >= 4
    assert s["hierarchy_n5_max_ratio"] > 2.5
    assert s["star_hub_n4_true_macro_count"] == 0
    assert s["ats_triad_ratio"] > 1.85


def test_spatiotemporal_grain_immunity() -> None:
    data = load_artifact()
    assert data["spatiotemporal_grain2_and_grain3_immunity"]["wave70a_star_hub_n4_grain3_micro"] is True
