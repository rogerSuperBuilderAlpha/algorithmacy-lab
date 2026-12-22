"""Fast verification tests for foundations/exhaustive_16_gate_mediator_taxonomy."""
from __future__ import annotations

from foundations.exhaustive_16_gate_mediator_taxonomy.study import summarize


def test_16_gate_taxonomy_and_exact_symmetries() -> None:
    s = summarize()
    assert s["n_total_rows"] == 48
    assert s["n_gates"] == 16
    assert s["symmetry"]["de_morgan_max_err_E_macro"] == 0.0
    assert s["symmetry"]["de_morgan_max_err_mass_TM"] == 0.0
    assert s["symmetry"]["swap_max_err_E_macro"] == 0.0
    assert s["symmetry"]["swap_max_err_E_Phi"] == 0.0
    assert s["peak_phi_gate_005"] == "AND"
    assert s["peak_macro_mass_005"] > 0.95
    assert len(s["zero_macro_gates_005"]) == 6
