"""Fast verification tests for foundations/shock_transients_and_mixing_times."""
from __future__ import annotations

from foundations.shock_transients_and_mixing_times.study import summarize


def test_shock_transients_and_mixing_times() -> None:
    s = summarize()
    assert s["n_family_a"] == 5
    assert s["n_family_b"] == 10
    assert s["xor_triad_deadbeat_gap"] == 1.0
    assert s["xor_triad_t95_000"] == 3
    assert s["and_triad_overshoot_tge1"] > 5.0
    assert s["ring_tau_monotone_005"] is True
    assert s["ring_tau_monotone_010"] is True
    assert s["ring_tau_collapse_ratio_005"] > 20.0
    assert s["and_d1_005_overshoot_tge1"] > 8.0
    assert s["xor_d3_spl_005_peak_tge1"] > 0.95
    assert s["n_dynamics_audit_cases"] == 4
    assert s["n_pyphi_bugs_found"] == 2
