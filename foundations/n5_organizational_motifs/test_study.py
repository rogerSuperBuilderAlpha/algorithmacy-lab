"""Checks for foundations/n5_organizational_motifs."""
from __future__ import annotations

from foundations.n5_organizational_motifs.study import cells, load_artifact, summarize


def test_design() -> None:
    d = load_artifact()
    s = summarize()
    assert s["n_cells"] == 18
    assert s["all_directed_non_isomorphic"] is True
    assert len(d["isomorphism_audit"]["pairs"]) == 15
    assert all(len(c["states"]) == 32 for c in d["cells"])
    assert s["n_errors"] == 0
    assert max(c["stationary_residual"] for c in d["cells"]) < 1e-12


def test_masses_normalized() -> None:
    for c in load_artifact()["cells"]:
        assert abs(sum(c["max_complex_size_mass"].values()) - 1.0) < 1e-5
        assert abs(sum(s["pi"] for s in c["states"]) - 1.0) < 1e-4


def test_triadic_decomposition_is_rare() -> None:
    c = cells()
    assert summarize()["max_triadic_largest_mass"] < 0.03
    assert abs(c[("two_triads_shared_human", "MAJ")]["max_complex_size_mass"]["3"] - 0.024145) < 1e-5
    assert c[("two_triads_shared_human", "MAJ")]["triadic_complex_membership_mass"]["S1H2S2"] > 0.011


def test_xor_and_serial_chain_fuse() -> None:
    c = cells()
    for m in ("star_1algo_4humans", "two_triads_shared_human", "bipartite_k23", "ring_5_bidirectional", "hierarchy_1_2_2_loop"):
        assert c[(m, "XOR")]["max_complex_size_mass"]["5"] > 0.75
        assert c[(m, "AND")]["max_complex_size_mass"]["5"] < 0.05
    for lg in ("AND", "MAJ", "XOR"):
        assert c[("serial_chain_5_closed", lg)]["max_complex_size_mass"]["5"] == 1.0
        assert abs(c[("serial_chain_5_closed", lg)]["E_pi_phi_max_complex"] - 0.370003) < 1e-5


def test_ring_and_hierarchy_xor_sia_agree_ces_differs() -> None:
    c = cells()
    r = c[("ring_5_bidirectional", "XOR")]["states"]
    h = c[("hierarchy_1_2_2_loop", "XOR")]["states"]
    assert all(a["full_system_sia_phi"] == b["full_system_sia_phi"] for a, b in zip(r, h))
    assert r[0]["big_phi"] > 100 * h[0]["big_phi"]
