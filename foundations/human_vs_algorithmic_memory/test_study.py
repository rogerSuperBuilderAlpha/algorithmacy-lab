"""Checks for foundations/human_vs_algorithmic_memory."""
from __future__ import annotations

from foundations.human_vs_algorithmic_memory.study import GATES, GRID, load_artifact, summarize, systems, triangle_mean


def test_design_complete() -> None:
    d = load_artifact()
    assert len(d["systems"]) == 100
    assert {(s["gate"], s["m_H"], s["m_S"]) for s in d["systems"]} == {(g, h, s) for g in GATES for h in GRID for s in GRID}
    assert d["pyphi_audit"]["n_errors"] == 0
    assert max(x["stationary_residual"] for x in d["systems"]) < 1e-9
    for x in d["systems"]:
        assert len(x["states"]) == 8
        assert x["cm_mode"] == "minimal" and x["cm"] == x["cm_minimal"]
        assert abs(sum(x["alpha"].values()) - 1.0) < 1e-4
        assert abs(x["alpha"]["W"] - x["alpha"]["C"]) < 1e-9
        assert x["TRUE_MACRO_lenient"] >= x["TRUE_MACRO_strict"] - 1e-12


def test_upper_left_humans_always_dominate() -> None:
    sy = systems()
    for g in GATES:
        for h in GRID:
            for s in GRID:
                if h > s:
                    assert sy[(g, h, s)]["human_to_AI_causal_ratio"] > 1.0
    assert abs(triangle_mean(None, "human_to_AI_causal_ratio", True) - 2.2147) < 1e-3
    assert abs(triangle_mean(None, "human_to_AI_causal_ratio", False) - 0.9866) < 1e-3


def test_stateful_ai_ephemeral_humans_is_causal_trap_not_macro_trap() -> None:
    sy = systems()
    for g in GATES:
        corner = sy[(g, 0.0, 0.9)]
        assert corner["TRUE_MACRO_strict"] == 0.0
        assert corner["alpha"]["S"] > 0.62
        rows = [s for s in sy.values() if s["gate"] == g]
        assert max(rows, key=lambda s: s["alpha"]["S"]) is corner or max(s["alpha"]["S"] for s in rows) == corner["alpha"]["S"]
        assert corner["human_to_AI_causal_ratio"] < 0.6


def test_human_inertia_effect_depends_on_gate() -> None:
    sy = systems()
    # XOR: stateless macro at (0,0), collapsed by human inertia
    assert abs(sy[("XOR", 0.0, 0.0)]["TRUE_MACRO_strict"] - 0.905) < 1e-6
    assert sy[("XOR", 0.25, 0.0)]["TRUE_MACRO_strict"] < 0.06
    # AND, MAJ, LITERACY: moderate human inertia raises TRUE_MACRO along m_S = 0
    for g in ("AND", "MAJ", "LITERACY"):
        assert sy[(g, 0.75, 0.0)]["TRUE_MACRO_strict"] > sy[(g, 0.0, 0.0)]["TRUE_MACRO_strict"]
        assert sy[(g, 0.9, 0.0)]["TRUE_MACRO_strict"] < sy[(g, 0.75, 0.0)]["TRUE_MACRO_strict"]
    # ratio rises monotonically with m_H at m_S = 0 for every gate
    for g in GATES:
        r = [sy[(g, h, 0.0)]["human_to_AI_causal_ratio"] for h in GRID]
        assert all(b > a for a, b in zip(r, r[1:]))


def test_cm_audit_matches_known_overspecification_issue() -> None:
    s = summarize()
    assert s["cm_audit_boundary_points"] == 36
    assert s["cm_audit_differing"] == 5
    diff = {(r["gate"], r["m_H"], r["m_S"]) for r in load_artifact()["pyphi_audit"]["cm_ones_vs_minimal_boundary"] if r["differs"]}
    assert diff == {("XOR", 0.25, 0.0), ("XOR", 0.5, 0.0), ("XOR", 0.75, 0.0), ("XOR", 0.9, 0.0), ("MAJ", 0.0, 0.0)}
    for r in load_artifact()["pyphi_audit"]["cm_ones_vs_minimal_boundary"]:
        assert set(r["diffs"]) <= {"E_pi_Phi", "per_state_(n_D,n_R)"}
