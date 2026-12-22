"""Verify and summarize the 50-finding PyPhi 2.0 Foundations Atlas."""
from __future__ import annotations

import json
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
RESULTS = HERE / "results"


def load_artifact() -> dict:
    return json.loads((RESULTS / "foundations_50_findings_atlas.json").read_text(encoding="utf-8"))


def summarize() -> dict:
    d = load_artifact()
    ids = [f["id"] for f in d["findings"]]
    return {
        "n_findings_cataloged": d["n_findings_cataloged"],
        "min_id": min(ids),
        "max_id": max(ids),
        "n_open_study_prs": len(d["open_study_prs"]),
        "pyphi_sha": d["pyphi_sha"],
    }


if __name__ == "__main__":
    print(json.dumps(summarize(), indent=2))
