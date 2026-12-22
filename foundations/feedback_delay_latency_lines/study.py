"""Summarize the Wave 138 feedback delay latency lines study."""
from __future__ import annotations

import json
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
RESULTS = HERE / "results"
ARCHS = ("ALGO_OUTPUT_DELAY", "ASYM_HUMAN_DELAY", "FAST_PEER_SLOW_AI", "BOTH_HUMANS_DELAYED")
GATES = ("LITERACY", "AND", "OR", "XOR", "MAJ")
BS = (0.0, 0.25, 0.5)


def load_artifact() -> dict:
    return json.loads((RESULTS / "summary.json").read_text(encoding="utf-8"))


def systems() -> dict:
    return {(s["arch"], s["gate"], s["b"]): s for s in load_artifact()["systems"]}


def baselines() -> dict:
    return {b["gate"]: b for b in load_artifact()["baseline_no_buffer"]}


def summarize() -> dict:
    d = load_artifact()
    return {
        "n_systems": len(d["systems"]),
        "n_errors": d["pyphi_audit"]["n_errors"],
        "five_node_full_Phi_computed": d["five_node_full_Phi"]["computed"],
        "means_over_gates": d["analysis"]["means_over_gates"],
    }


if __name__ == "__main__":
    print(json.dumps(summarize(), indent=2))
