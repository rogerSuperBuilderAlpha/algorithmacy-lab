"""Checks for foundations/feedback_delay_latency_lines."""
from __future__ import annotations

from foundations.feedback_delay_latency_lines.study import ARCHS, BS, GATES, baselines, load_artifact, summarize, systems


def test_design_complete() -> None:
    d = load_artifact()
    assert len(d["systems"]) == 60
    assert {(s["arch"], s["gate"], s["b"]) for s in d["systems"]} == {(a, g, b) for a in ARCHS for g in GATES for b in BS}
    assert sum(1 for s in d["systems"] if s["n_nodes"] == 5) == 15
    assert summarize()["n_errors"] == 0
    assert d["five_node_full_Phi"]["computed"] is True
    for s in d["systems"]:
        assert s["stationary_residual"] < 1e-9
        assert len(s["states"]) == 1 << s["n_nodes"]
        assert abs(sum(s["alpha"].values()) - 1.0) < 1e-4
        assert abs(s["alpha_infra"] - (s["alpha_S"] + s["alpha_D"])) < 1e-5
        assert abs(sum(s["complex_support"].values()) - 1.0) < 1e-5


def test_mandatory_cooling_off_adds_infrastructure_share_vs_no_buffer() -> None:
    sy, base = systems(), baselines()
    for g in GATES:
        s0 = sy[("ALGO_OUTPUT_DELAY", g, 0.0)]
        assert s0["alpha_infra"] > base[g]["alpha_S"] + 0.1
        assert s0["alpha_D"] > s0["alpha_S"]
        # within the architecture, more bypass raises infrastructure share
        assert s0["alpha_infra"] < sy[("ALGO_OUTPUT_DELAY", g, 0.5)]["alpha_infra"]
        assert s0["E_pi_phi_s"] > sy[("ALGO_OUTPUT_DELAY", g, 0.5)]["E_pi_phi_s"]


def test_slow_human_does_not_lose_share() -> None:
    sy = systems()
    for g in GATES:
        for b in BS:
            al = sy[("ASYM_HUMAN_DELAY", g, b)]["alpha"]
            assert al["W"] > al["C"]
        ws = [sy[("ASYM_HUMAN_DELAY", g, b)]["alpha"]["W"] for b in BS]
        assert ws[0] < ws[1] < ws[2]


def test_fast_peer_reclaims_complex_only_for_xor_at_mandatory_delay() -> None:
    sy = systems()
    assert sy[("FAST_PEER_SLOW_AI", "XOR", 0.0)]["dominant_complex_set"] == "W+C"
    for g in ("LITERACY", "AND", "OR", "MAJ"):
        assert sy[("FAST_PEER_SLOW_AI", g, 0.0)]["dominant_complex_set"] == "W+S+D_S+C"
    for g in GATES:
        assert sy[("FAST_PEER_SLOW_AI", g, 0.25)]["dominant_complex_set"] == "W+C"


def test_and_or_duality() -> None:
    sy = systems()
    for a in ARCHS:
        for b in BS:
            x, y = sy[(a, "AND", b)], sy[(a, "OR", b)]
            assert x["alpha"] == y["alpha"]
            assert x["E_pi_phi_s"] == y["E_pi_phi_s"]
            assert x["complex_support"] == y["complex_support"]
