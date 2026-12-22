"""Fast verification tests for foundations/human_rebellion_threshold."""
from __future__ import annotations

from foundations.human_rebellion_threshold.study import load_artifact, summarize


def test_human_rebellion_threshold() -> None:
    s = summarize()
    assert s["n_systems"] == 90
    assert s["n_errors"] == 0
    assert s["n_nonfinite"] == 0
    assert s["baseline_matches_prior"] is True
    assert s["collective_d1_TM_zero_all"] is True
    assert s["d_star_unilateral"]["LITERACY"] is None
    assert s["d_star_unilateral"]["MAJ"] is None
    assert s["d_star_unilateral"]["AND"] == 1.0
    assert s["d_star_collective"]["LITERACY"] == 0.5


def test_contrarian_paradox() -> None:
    s = summarize()
    assert s["contrarian_Phi_lower_at_d1_all"] is True
    assert s["contrarian_dip_TM_at_half_all"] is True
    tm = s["contrarian_strict_TM_d0_d1"]
    assert tm["XOR"] == (0.905, 0.905)
    assert tm["AND"][1] > tm["AND"][0]
    d = load_artifact()
    q2 = d["questions"]["q2_contrarian_paradox"]
    assert q2["LITERACY"]["symmetry"]["mass_TRUE_MACRO_strict"]["symmetric"] is True
    assert q2["MAJ"]["E_pi_phi_s"][-1] == 0.0
