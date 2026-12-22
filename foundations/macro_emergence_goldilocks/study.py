"""Verify and summarize n=3..5 macro-emergence Goldilocks study artifacts."""
from __future__ import annotations

import json
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
RESULTS = HERE / "results"


def load_artifact() -> dict:
    return json.loads((RESULTS / "macro_emergence_goldilocks_n3_to_n5.json").read_text(encoding="utf-8"))


def summarize() -> dict:
    data = load_artifact()
    rows = data["n4_n5_goldilocks_sweep"]
    hier_macro = [r for r in rows if r["form"] == "hierarchy_and_n5" and r["class"] == "TRUE_MACRO"]
    star_macro = [r for r in rows if r["form"] == "star_hub_and_n4" and r["class"] == "TRUE_MACRO"]
    return {
        "n_sweep_rows": len(rows),
        "hierarchy_n5_true_macro_count": len(hier_macro),
        "hierarchy_n5_max_ratio": max((float(r["ratio"]) for r in hier_macro), default=0.0),
        "star_hub_n4_true_macro_count": len(star_macro),
        "ats_triad_ratio": data["n3_triad_emergence"]["ats_triad_mediator_eps005_families"]["ratio"],
    }


if __name__ == "__main__":
    print(json.dumps(summarize(), indent=2))
