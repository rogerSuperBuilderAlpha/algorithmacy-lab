"""Fast verification tests for foundations/multi_human_hub_scaling."""
from __future__ import annotations

from foundations.multi_human_hub_scaling.study import summarize


def test_census_completeness() -> None:
    s = summarize()
    assert s["formalism"] == "IIT_4_0_2026"
    assert s["n_rows"] == 35
    assert s["n_star"] == 20 and s["n_ring"] == 15
    assert s["n_errors"] == 0


def test_star_scaling() -> None:
    s = summarize()
    assert s["xor_star_full_complex_above_75pct"] is True
    assert s["maj_star_no_full_complex_n_ge_4"] is True
    assert s["star_and_phi_grows_n3_to_n5"] is True
    assert s["star_xor_phi_shrinks_n3_to_n5"] is True


def test_peer_ring_effect() -> None:
    s = summarize()
    assert s["ring_n4_and_human_triad_dominates"] is True
    assert s["ring_excludes_S_more_than_star_n5_and"] is True

