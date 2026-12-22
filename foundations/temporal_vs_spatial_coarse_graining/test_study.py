"""Fast verification tests for foundations/temporal_vs_spatial_coarse_graining."""
from __future__ import annotations

from foundations.temporal_vs_spatial_coarse_graining.study import summarize


def test_temporal_vs_spatial_coarse_graining() -> None:
    s = summarize()
    assert s["n_rows"] == 55
    assert s["oracy_zero_ci_all_tau"] is True
    assert s["bipartite_even_cadence_decoupling"] is True
    assert s["and_005_temporal_emergence_ratio"] > 2.4
    assert s["maj_005_temporal_emergence_ratio"] > 2.4
    assert s["xor_005_deadbeat_collapse_tau_ge_3"] is True
    assert s["xor_d1_n5_peak_macro_tau"] == 2
    assert s["sbs_vs_sbn_silent_marginalization_diff"] == 0.0
