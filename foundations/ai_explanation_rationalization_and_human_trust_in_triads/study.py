"""Summarize the Wave 207 AI explanation, rationalization and human trust in triads study."""
from __future__ import annotations

import json
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
RESULTS = HERE / "results"
REGIMES = ("faithful_mechanistic_explanation", "post_hoc_persuasive_rationalization", "asymmetric_expert_explanation")
GATES = ("AND", "OR", "XOR", "XNOR", "MAJORITY")
ES = (0.0, 0.2, 0.4, 0.6, 0.8, 1.0)


def load_artifact() -> dict:
    return json.loads((RESULTS / "summary.json").read_text(encoding="utf-8"))


def systems() -> dict:
    return {(s["arch"], s["gate"], s["value"]): s for s in load_artifact()["systems"]}


def present_mass(s: dict, label: str) -> float:
    """Stationary mass of states in which the named complex appears in Substrate.complexes."""
    return sum(x["pi"] for x in s["states"] if any(c["nodes"] == label for c in x["complexes"]))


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
