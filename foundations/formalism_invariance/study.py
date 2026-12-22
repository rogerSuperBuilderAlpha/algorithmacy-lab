"""Summarize the Wave 130 formalism and metric invariance study."""
from __future__ import annotations

import json
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
RESULTS = HERE / "results"


def load_artifact() -> dict:
    return json.loads((RESULTS / "summary.json").read_text(encoding="utf-8"))


def summarize() -> dict:
    d = load_artifact()
    return {
        "formalisms": d["formalisms"],
        "metric_labels": d["metric_labels"],
        "spearman": d["spearman"],
        "rankings": d["rankings"],
        "n_issues_in_reported_runs": len(d["issues"]),
    }


if __name__ == "__main__":
    print(json.dumps(summarize(), indent=2))
