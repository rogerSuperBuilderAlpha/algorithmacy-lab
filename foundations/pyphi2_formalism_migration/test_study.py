"""Fast verification tests for foundations/pyphi2_formalism_migration."""
from __future__ import annotations

import pathlib

from foundations.pyphi2_formalism_migration.study import load_artifacts, summarize

HERE = pathlib.Path(__file__).resolve().parent


def test_artifacts_exist_and_valid() -> None:
    inv, noise = load_artifacts()
    assert len(inv["rows"]) == 11
    assert len(noise["rows"]) >= 20
    fig = HERE / "figures" / "fig_noise_curve_big_phi.png"
    assert fig.exists() and fig.stat().st_size > 10_000


def test_formalism_invariance_zero_diff() -> None:
    summary = summarize()
    assert summary["n_invariance_forms"] == 11
    assert summary["max_big_phi_diff"] == 0.0
