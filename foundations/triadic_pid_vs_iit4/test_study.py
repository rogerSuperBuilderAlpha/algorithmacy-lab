"""Verification tests for foundations/triadic_pid_vs_iit4."""
from __future__ import annotations

from foundations.triadic_pid_vs_iit4.study import summarize


def test_triadic_pid_vs_iit4() -> None:
    s = summarize()
    assert s["n_gates"] == 16
    assert s["n_dial_rows"] == 27
    assert s["omega_zero_all_gates"] is True
    assert s["spearman_synergy_micro"] > 0.85
    assert s["spearman_synergy_tm"] < 0.70
    assert s["spearman_te_tm"] < 0.0
    assert s["proj_vs_not_phi_gap"] > 1.2
    assert s["xor_tm_jump_025_050"] > 0.60
    assert s["wandnotc_tm_jump_025_050"] > 0.60
    assert s["literacy_tm_alpha0"] == 0.0
