"""Fast verification tests for foundations/asynchronous_vs_synchronous_schedules."""
from __future__ import annotations

from foundations.asynchronous_vs_synchronous_schedules.study import summarize


def test_asynchrony_and_clock_mismatch() -> None:
    s = summarize()
    assert s["n_part_a"] == 36
    assert s["n_part_b"] == 36
    assert s["n_errors"] == 0
    # Asynchrony resurrects macro emergence in dyadic forms
    assert s["oracy_sync_pi_TM"] == 0.0
    assert s["oracy_lazy_pi_TM"] > 0.90
    assert s["literacy_sync_pi_TM"] == 0.0
    assert s["literacy_lazy_pi_TM"] > 0.40
    # Asynchrony destroys XOR macro emergence
    assert s["xor_sync_pi_TM"] > 0.90
    assert s["xor_lazy_pi_TM_max_low_p"] == 0.0
    # Veto is robust
    assert s["veto_min_pi_TM"] > 0.75
    # Clock mismatch is gate-dependent
    assert s["fast_algo"]["AND"] > s["fast_humans"]["AND"]
    assert s["fast_algo"]["MAJ"] > s["fast_humans"]["MAJ"]
    assert s["fast_humans"]["XOR"] > 0.70
    assert s["fast_algo"]["XOR"] < 0.10
    assert s["fast_humans"]["W_AND_NOT_C"] > s["fast_algo"]["W_AND_NOT_C"]
