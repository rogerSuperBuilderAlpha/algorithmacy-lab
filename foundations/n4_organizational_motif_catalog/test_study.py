"""Checks for foundations/n4_organizational_motif_catalog."""
from __future__ import annotations

from foundations.n4_organizational_motif_catalog.study import summarize


def test_n4_motif_catalog() -> None:
    s = summarize()
    assert s["n_cells"] == 24
    assert s["errors"] == 0
    assert s["iso_pairs_identical"]
    assert len(s["triadic_cells"]) == 7
    assert s["xor_n4_mass_min"] > 0.80
    assert s["maj_phi_explosion"] > 300
    assert s["serial_tm"] == 0.0
