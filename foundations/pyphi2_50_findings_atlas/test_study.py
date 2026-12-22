"""Fast verification tests for foundations/pyphi2_50_findings_atlas."""
from __future__ import annotations

from foundations.pyphi2_50_findings_atlas.study import load_artifact, summarize


def test_50_findings_atlas_integrity() -> None:
    s = summarize()
    assert s["n_findings_cataloged"] >= 45
    assert s["min_id"] == 1
    assert s["max_id"] == 50
    assert s["n_open_study_prs"] == 9
    assert len(load_artifact()["findings"]) == s["n_findings_cataloged"]
