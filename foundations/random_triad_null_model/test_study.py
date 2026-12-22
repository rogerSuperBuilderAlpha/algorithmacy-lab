"""Verification tests for foundations/random_triad_null_model."""
from __future__ import annotations

from foundations.random_triad_null_model.study import summarize


def test_random_triad_null_model() -> None:
    s = summarize()
    assert s["n_systems"] == 128
    assert s["n_random"] == 120
    assert s["n_issues"] == 0
    assert s["seed"] == 20261222
    assert s["star_pct_tm_positive"] == 100.0
    assert s["star_mean_tm"] > 0.75
    assert 0.46 < s["star_mean_alpha_S"] < 0.49
    assert 0.31 < s["uniform_mean_alpha_S"] < 0.35
    assert s["xor_tm_rank_star"] < 70
    assert s["xor_tm_rank_sharp_dense"] >= 95
    assert s["xor_phi_rank_uniform"] == 100.0
    assert s["maj_Phi_rank_star"] == 100.0
