"""Fast verification tests for foundations/heterogeneous_channel_opacity."""
from __future__ import annotations

from foundations.heterogeneous_channel_opacity.study import summarize


def test_heterogeneous_channel_opacity_asymmetry() -> None:
    s = summarize()
    assert s["n_cells_and"] == 25
    assert s["n_cells_xor"] == 25
    assert s["n_cells_n5"] == 16

    # System 1 (AND): noisy humans + deterministic algorithm beats opaque algorithm + reliable humans
    assert s["and_ratio_E_macro"] < 0.85
    assert s["and_ratio_pi_TM"] < 0.05

    # System 2 (XOR): opposite asymmetry + exact eps_A-invariance at eps_H=0.01 while micro Phi drops
    assert s["xor_ratio_E_macro"] > 1.30
    assert s["xor_ratio_pi_TM"] == "inf"
    assert s["xor_h01_macro_invariant"] is True
    assert s["xor_h01_big_phi_strictly_decreasing"] is True

    # System 3 (n=5 XOR-doped MAJ ring): pure macro regime, noisy humans + deterministic dopant dominates
    assert s["n5_all_zero_micro"] is True
    assert s["n5_ratio_E_macro"] < 0.20
    assert s["n5_ratio_pi_TM"] < 0.20
    assert s["peaks"]["n5_E_macro"]["eps_H"] == 0.20
    assert s["peaks"]["n5_E_macro"]["eps_A"] == 0.01
