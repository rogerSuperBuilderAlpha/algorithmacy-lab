"""Fast verification tests for foundations/xor_doping_phase_diagram."""
from __future__ import annotations

from foundations.xor_doping_phase_diagram.study import summarize


def test_xor_phase_diagram_and_opposite_geometry() -> None:
    s = summarize()
    assert s["n_cells"] == 30
    assert s["peak_mass_cell"] == "XOR_d3_spl"
    assert s["peak_mass"] > 0.73
    assert s["xor_d5_all_zero_macro"] is True
    assert s["xor_d2_sep_beats_adj_all_eps"] is True
    assert s["and_d2_adj_beats_sep_all_eps"] is True
    assert s["and_d2_adj_over_sep_010"] > 5.0
