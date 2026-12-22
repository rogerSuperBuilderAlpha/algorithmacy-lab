"""Fast verification tests for foundations/literacy_to_algorithmacy_transition."""
from __future__ import annotations

from foundations.literacy_to_algorithmacy_transition.study import summarize


def test_literacy_to_algorithmacy_dial() -> None:
    s = summarize()
    assert s["n3_dial_rows"] == 39
    assert s["n5_firm_rows"] == 5
    assert all(b[1] < 0.01 for b in s["onset_brackets"].values())
    assert s["xor_a070_mass"] == 1.0
    assert s["maj_a095_mass"] > 0.40
    assert s["and_s_share_drop"] > 0.12
