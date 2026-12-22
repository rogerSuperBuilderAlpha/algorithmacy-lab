"""Fast verification tests for foundations/majority_ring_macro_phase_diagram."""
from __future__ import annotations

from foundations.majority_ring_macro_phase_diagram.study import summarize


def test_closed_island_and_universal_d1_optimum() -> None:
    s = summarize()
    assert s["n_grid_cells"] == 18
    assert s["d0_lower_bracket"] == [0.0635, 0.0638]
    assert s["d0_upper_bracket"] == [0.1040, 0.1048]
    assert s["peak_d_by_eps"] == {"0.05": 1, "0.1": 1, "0.15": 1}
    assert s["record_mass_cell"]["d"] == 1
    assert s["record_mass_cell"]["mass_TRUE_MACRO"] > 0.20
