"""Fast verification tests for foundations/triadic_mediation_noise_and_causation."""
from __future__ import annotations

from foundations.triadic_mediation_noise_and_causation.study import load_artifact, summarize


def test_core_triadic_mediation_laws() -> None:
    s = summarize()
    assert s["asymmetric_max_ratio"] > 3.0
    assert s["stationary_rho_2023_2026_active18"] > 0.98
    assert s["o1_over_eps_ratio_0005"] > 37.0
    assert abs(s["actual_causation_rho_all25"]) < 0.10
    assert s["big_phi_rho_all25"] > 0.99
    assert s["ats_R_share"] > 0.55
    assert s["kS4_lossless_R_share"] < 0.50


def test_o1_over_eps_monotonicity() -> None:
    ratios = load_artifact()["o1_over_eps_mediation_separation"]["ats_over_gig_2026"]
    vals = [ratios[k] for k in ("0.005", "0.01", "0.02", "0.05", "0.10", "0.20")]
    assert vals == sorted(vals, reverse=True)
