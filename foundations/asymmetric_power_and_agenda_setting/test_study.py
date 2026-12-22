"""Verification tests for foundations/asymmetric_power_and_agenda_setting."""
from __future__ import annotations

from foundations.asymmetric_power_and_agenda_setting.study import summarize


def test_asymmetric_power_and_agenda_setting() -> None:
    s = summarize()
    assert s["n_systems"] == 75
    assert s["n_issues"] == 0
    assert all(v == 0.0 for v in s["input_bias_p1_tm"].values())
    aM, aS, aW = s["input_bias_p1_alpha"]
    assert aS > aM > aW
    assert abs(aS - 0.494) < 2e-3
    assert s["input_bias_p025_tm"]["LITERACY"] > 0.99
    assert s["compliance_p1_tm"]["LITERACY"] > 0.99
    assert s["compliance_p1_tm"]["XOR"] == 0.0
    assert all(v[-1] == 0.0 for v in s["dual_tm"].values())
    assert s["dual_tm"]["LITERACY"][3] > 0.9
    assert all(c == "M" for c in s["dual_p1_complex"].values())
    assert s["cm_phi_s_changed"] == 0
    assert s["cm_Phi_changed"] == 3
