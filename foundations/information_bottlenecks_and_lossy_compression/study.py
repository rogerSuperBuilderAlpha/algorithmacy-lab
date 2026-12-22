"""Summarize the Wave 170 information bottlenecks and lossy compression study."""
from __future__ import annotations

import json
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
RESULTS = HERE / "results"
REGIMES = ("PROMPT_COMPRESSION_BOTTLENECK", "OUTPUT_SUMMARIZATION_BOTTLENECK", "SYMMETRIC_INTERFACE_BOTTLENECK")
GATES = ("LITERACY", "AND", "OR", "XOR", "MAJ")
BS = (0.0, 0.2, 0.4, 0.6, 0.8, 1.0)


def load_artifact() -> dict:
    return json.loads((RESULTS / "summary.json").read_text(encoding="utf-8"))


def systems() -> dict:
    return {(s["arch"], s["gate"], s["value"]): s for s in load_artifact()["systems"]}


def wc_main_mass(s: dict) -> float:
    """Stationary mass of states whose main complex is exactly {W, C}."""
    return sum(x["pi"] for x in s["states"] if x["main_complex"] == "W+C")


def wc_present_mass(s: dict) -> float:
    return sum(x["pi"] for x in s["states"] if any(c["nodes"] == "W+C" for c in x["complexes"]))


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
