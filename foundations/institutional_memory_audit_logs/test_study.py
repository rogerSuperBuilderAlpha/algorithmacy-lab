"""Checks for foundations/institutional_memory_audit_logs."""
from __future__ import annotations

from foundations.institutional_memory_audit_logs.study import load_artifact, s_excluded_given_complex, summarize, systems


def test_design_complete() -> None:
    d = load_artifact()
    s = summarize()
    assert s["n_systems"] == 60
    assert s["n_states"] == 960
    assert s["n_errors"] == 0
    assert max(x["stationary_residual"] for x in d["systems"]) < 1e-12
    for x in d["systems"]:
        assert abs(sum(x["complex_size_mass"].values()) - 1.0) < 1e-5
        sh = x["causal_shares_stationary_to_successor"]
        assert abs(sum(sh[k] for k in ("W", "S", "C", "M")) - 1.0) < 1e-4


def test_audit_log_keeps_algorithm_in_main_complex() -> None:
    sy = systems()
    for gate in ("AND", "XOR", "MAJ", "W_AND_NOT_C"):
        for g in (0.0, 0.25, 0.5, 0.75, 1.0):
            assert s_excluded_given_complex(sy[(gate, "algo_audit_log", g)]) < 1e-9
        # audit log keeps alpha_S above the other two memory types at every gamma
        for g in (0.0, 0.25, 0.5, 0.75, 1.0):
            a = sy[(gate, "algo_audit_log", g)]["causal_shares_stationary_to_successor"]["S"]
            for mem in ("human_diary", "consensus_ledger"):
                assert a > sy[(gate, mem, g)]["causal_shares_stationary_to_successor"]["S"]


def test_diary_expels_algorithm_at_full_consultation() -> None:
    sy = systems()
    for gate in ("AND", "XOR", "MAJ", "W_AND_NOT_C"):
        s = sy[(gate, "human_diary", 1.0)]
        assert s["P_S_excluded_from_main_complex"] == 1.0
        assert s["P_M_in_main_complex"] == 1.0
        assert s["dominant_partition"] == "WM"


def test_and_ledger_swap_symmetry() -> None:
    sy = systems()
    for g in (0.0, 0.25):
        a = sy[("AND", "consensus_ledger", g)]
        b = sy[("AND", "consensus_ledger", 1.0 - g)]
        assert abs(a["E_pi_Phi"] - b["E_pi_Phi"]) < 1e-9
        assert abs(a["causal_shares_stationary_to_successor"]["S"] - b["causal_shares_stationary_to_successor"]["M"]) < 1e-9
        for k in a["complex_size_mass"]:
            assert abs(a["complex_size_mass"][k] - b["complex_size_mass"][k]) < 1e-9


def test_xor_audit_log_fuses_memory() -> None:
    sy = systems()
    assert abs(sy[("XOR", "algo_audit_log", 1.0)]["P_M_in_main_complex"] - 0.905) < 1e-6
    assert sy[("XOR", "algo_audit_log", 1.0)]["dominant_partition"] == "WSCM"
