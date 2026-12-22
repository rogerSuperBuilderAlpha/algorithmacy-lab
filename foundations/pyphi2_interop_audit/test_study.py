"""Fast verification tests for foundations/pyphi2_interop_audit."""
from __future__ import annotations

from foundations.pyphi2_interop_audit.study import load_artifact, summarize


def test_interop_benchmarks_and_symmetry() -> None:
    s = summarize()
    assert s["relations_roundtrip"] >= 1_200_000
    assert s["roundtrip_s"] < 2.0
    assert s["d0_to_d1_automorphisms"] == [10, 2]
    assert s["corpus_forms_audited"] == 25
    assert s["stationary_parity_rho"] > 0.99
    assert load_artifact()["serialization_benchmark"]["exact_equality_verified"] is True
