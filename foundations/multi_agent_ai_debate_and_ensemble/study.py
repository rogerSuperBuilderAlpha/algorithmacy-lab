"""Summarize the Wave 146 multi-AI debate and ensemble study."""
from __future__ import annotations

import json
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
RESULTS = HERE / "results"
ARCHS = ("INDEPENDENT_ENSEMBLE", "AI_DEBATE_CONSENSUS", "ADVERSARIAL_REDTEAM", "AI_JUDGE_FILTER")
GATES = ("LITERACY", "AND", "OR", "XOR", "MAJ")
KS = (0.2, 0.5, 0.8)


def load_artifact() -> dict:
    return json.loads((RESULTS / "summary.json").read_text(encoding="utf-8"))


def systems() -> dict:
    return {(s["arch"], s["gate"], s["k"]): s for s in load_artifact()["systems"]}


def summarize() -> dict:
    d = load_artifact()
    return {
        "n_systems": len(d["systems"]),
        "n_errors": d["pyphi_audit"]["n_errors"],
        "cm_sensitivity_differing": d["pyphi_audit"]["cm_sensitivity"]["n_differing"],
        "means_over_gates": d["analysis"]["means_over_gates"],
    }


if __name__ == "__main__":
    print(json.dumps(summarize(), indent=2))
