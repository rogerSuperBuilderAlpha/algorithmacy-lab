"""Fast verification tests for foundations/mediator_protocol_switching."""
from __future__ import annotations

from foundations.mediator_protocol_switching.study import load_artifact, summarize


def test_mediator_protocol_switching() -> None:
    s = summarize()
    assert s["n_systems"] == 20
    assert s["n_errors"] == 0
    assert s["whole_substrate_phi_s_zero"] is True
    assert s["n4_complex_mass_zero"] is True
    assert s["R_alone_main_complex_all_states_at_0.70_0.85"] is True
    assert s["R_never_main_complex_at_0.50"] is True
    assert s["R_share_increases_with_persistence"] is True
    assert s["W_C_shares_symmetric"] is True
    assert s["static_veto_W_minus_C_share"] > 0.05
    assert s["frozen_P_R_in_MC_zero"] is True
    assert s["frozen_two_closed_classes"] is True
    assert s["macro_all_ran_within_20s"] is True


def test_headline_values() -> None:
    d = load_artifact()
    S = {(r["pair"], r["p_stay"]): r for r in d["systems"]}
    assert S[("hybrid_literacy_xor", 0.99)]["E_pi_Phi"] == 18.38685
    assert S[("rotating_veto", 0.5)]["complex_membership_mass"] == {"none": 1.0}
    assert S[("permissive_strict", 0.99)]["P_R_in_main_complex"] == 0.809108
    assert S[("rotating_veto", 0.99)]["actual_share"]["R"] == 0.330068
    assert d["static_baselines_n3"]["XOR"]["E_pi_phi_s"] == 0.200912
    lit = d["frozen_p_stay_1_n4"]["hybrid_literacy_xor"]["conditioned"]
    assert lit["R=1:XOR"]["complex_membership_mass"]["WSC"] == 0.905
