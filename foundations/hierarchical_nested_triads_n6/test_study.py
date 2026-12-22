"""Fast verification tests for foundations/hierarchical_nested_triads_n6."""
from __future__ import annotations

from foundations.hierarchical_nested_triads_n6.study import summarize


def test_hierarchical_nested_triads_n6_regimes() -> None:
    s = summarize()
    assert s["n_rows"] == 10
    # 1. Separability baseline: strictly modular, zero unified n=6 fusion
    assert s["isolated_005_zero_unified"] is True
    assert s["isolated_005_modular_mass"] > 0.95
    # 2. Human MAJ bridge: massive micro Phi explosion and macro/micro lift
    assert s["human_bridge_005_big_phi"] > 150.0
    assert s["human_bridge_010_lift"] > 35.0
    # 3. Algo XOR bridge vs Algo MAJ bridge: XOR achieves unified n=6 macro fusion, MAJ stays strictly modular
    assert s["algo_xor_005_unified_mass"] > 0.25
    assert s["algo_xor_005_pi_TM"] > 0.80
    assert s["algo_maj_zero_unified"] is True
    # 4. Nested 3-tier XOR meta-triad: dominant unified n=6 micro fusion, zero TRUE_MACRO
    assert s["nested_005_unified_mass"] > 0.80
    assert s["nested_010_unified_mass"] > 0.70
    assert s["nested_005_pi_TM"] == 0.0
