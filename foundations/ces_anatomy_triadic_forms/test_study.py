"""Checks for foundations/ces_anatomy_triadic_forms."""
from __future__ import annotations

from foundations.ces_anatomy_triadic_forms.study import summarize


def test_ces_anatomy() -> None:
    s = summarize()
    assert s["n_part_a"] == 8
    assert s["n_part_b"] == 15
    assert s["audit"]["n_states"] == 184
    assert s["audit"]["n_errors"] == 0
    assert s["audit"]["max_identity_err_incl_self"] < 1e-9
    assert s["oracy_order1_frac"] == 1.0
    assert s["literacy_s_anchored"] > 0.65
    assert s["maj_relation_frac"] > 0.70
    assert s["xor_relation_frac"] == 0.0
    assert s["xor_order2_frac_alpha1"] > 0.60
    assert s["xor_order3_peak_mid"] > 0.20
