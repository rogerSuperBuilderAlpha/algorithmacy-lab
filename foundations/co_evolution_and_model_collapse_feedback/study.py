"""Summarize the Wave 162 co-evolution and model collapse feedback study."""
from __future__ import annotations

import json
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
RESULTS = HERE / "results"
REGIMES = ("SYNTHETIC_SELF_TRAINING", "HUMAN_AI_CONVERGENCE_LOOP", "FRESH_HUMAN_ANCHOR_MIXING")
GATES = ("LITERACY", "AND", "OR", "XOR", "MAJ")
XS = (0.0, 0.2, 0.4, 0.6, 0.8, 1.0)


def load_artifact() -> dict:
    return json.loads((RESULTS / "summary.json").read_text(encoding="utf-8"))


def systems() -> dict:
    return {(s["arch"], s["gate"], s["value"]): s for s in load_artifact()["systems"]}


def summarize() -> dict:
    d = load_artifact()
    return {
        "n_systems": len(d["systems"]),
        "n_errors": d["pyphi_audit"]["n_errors"],
        "cm_sensitivity_differing": d["pyphi_audit"]["cm_sensitivity"]["n_differing"],
        "means": d["analysis"]["means"],
    }


if __name__ == "__main__":
    print(json.dumps(summarize(), indent=2))
