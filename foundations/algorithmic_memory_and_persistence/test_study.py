"""Fast verification tests for foundations/algorithmic_memory_and_persistence."""
from __future__ import annotations

from foundations.algorithmic_memory_and_persistence.study import load_artifact, summarize


def test_census_completeness_no_errors() -> None:
    d = load_artifact()
    assert d["formalism"] == "IIT_4_0_2026"
    assert len(d["part_a_discrete_gates"]) == 24
    assert len(d["part_b_persistence_dial"]) == 30
    for row in d["part_a_discrete_gates"] + d["part_b_persistence_dial"]:
        assert "errors" not in row
        assert 0.0 <= row["mass_TRUE_MACRO"] <= 1.0


def test_memory_rescue_and_persistence_cliff() -> None:
    s = summarize()
    assert s["parity3_rescues_xor_at_010"] is True
    assert s["veto_memory_peak_mass_002"] > 0.95
    assert s["xor_cliff_060_to_070"] is True
    assert s["veto_cliff_050_to_060"] is True
    assert s["all_zero_tm_at_090"] is True
    assert s["and_big_phi_peaks_at_050"] is True
    assert s["actual_causation_s_share_monotonic"] is True
