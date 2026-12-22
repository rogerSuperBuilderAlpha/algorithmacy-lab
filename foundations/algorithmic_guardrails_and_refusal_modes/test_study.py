"""Fast verification tests for foundations/algorithmic_guardrails_and_refusal_modes."""
from __future__ import annotations

from foundations.algorithmic_guardrails_and_refusal_modes.study import load_artifact, summarize


def test_guardrails_study() -> None:
    s = summarize()
    assert s["n_systems"] == 120
    assert s["n_errors"] == 0
    assert s["n_nonfinite"] == 0
    assert s["baseline_matches_prior"] is True
    assert s["clamp_q1"]["XOR"][0] == 0.0
    assert s["clamp_q1"]["AND"][0] == s["clamp_q1"]["MAJ"][0] == 0.16375
    assert all(s["sticky_q1_Phi"][g] == 13.60165 for g in ("LITERACY", "AND", "OR", "MAJ"))


def test_escalation_and_cm() -> None:
    s = summarize()
    assert s["escalate_alpha_H_above_all"] is True
    assert s["escalate_TM_below_all"]["XOR"] is False
    assert s["escalate_TM_below_all"]["MAJ"] is True
    assert s["cm_boundary_differences"] == [["AND", "STICKY_HOLD_ON_CONFLICT"], ["LITERACY", "STICKY_HOLD_ON_CONFLICT"], ["MAJ", "STICKY_HOLD_ON_CONFLICT"], ["OR", "STICKY_HOLD_ON_CONFLICT"]]
    d = load_artifact()
    assert all(c["diffs_full_minus_minimal"]["E_pi_phi_s"] == 0.0 for c in d["cm_boundary_check_r1"])
