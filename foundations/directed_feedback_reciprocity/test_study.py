"""Checks for foundations/directed_feedback_reciprocity."""
from __future__ import annotations

from foundations.directed_feedback_reciprocity.study import summarize


def test_directed_feedback_reciprocity() -> None:
    s = summarize()
    assert s["n_symmetric"] == 28
    assert s["n_asymmetric"] == 24
    assert s["feedforward_phi_zero"]
    assert s["and_tm_g01"] > 2.5 * s["and_tm_g1"]
    assert all(v == 0.0 for v in s["xor_tm_mid"])
    assert s["xor_tm_g1"] > 0.90
    assert s["and_onesided_unit"] == "WS"
    assert s["xor_onesided_tm"] == 0.0
    assert s["veto_w_tm"] > 3 * s["veto_c_tm"]
    assert abs(s["xor_onesided_phi"][0] - s["xor_onesided_phi"][1]) > 0.1
    assert s["actual_errors"] == 0
