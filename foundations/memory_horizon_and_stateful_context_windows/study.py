"""Summarize the Wave 152 memory horizon and stateful context windows study."""
from __future__ import annotations

import json
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
RESULTS = HERE / "results"
REGIMES3 = ("ALGO_MEMORY_ASYMMETRY", "HUMAN_MEMORY_ASYMMETRY", "SYMMETRIC_MEMORY")
ARCHS4 = ("PRIVATE_AI_CONTEXT_REGISTER", "SHARED_INSTITUTIONAL_MEMORY")
GATES = ("LITERACY", "AND", "OR", "XOR", "MAJ")
MS = (0.0, 0.25, 0.5, 0.75, 0.9)
RS = (0.1, 0.4, 0.7, 0.9)


def load_artifact() -> dict:
    return json.loads((RESULTS / "summary.json").read_text(encoding="utf-8"))


def systems3() -> dict:
    return {(s["arch"], s["gate"], s["value"]): s for s in load_artifact()["systems_3node"]}


def systems4() -> dict:
    return {(s["arch"], s["gate"], s["value"]): s for s in load_artifact()["systems_4node"]}


def joint_mass(s: dict, label: str = "S+M") -> float:
    return sum(x["pi"] for x in s["states"] if any(c["nodes"] == label for c in x["complexes"]))


def summarize() -> dict:
    d = load_artifact()
    return {
        "n_systems_3node": len(d["systems_3node"]),
        "n_systems_4node": len(d["systems_4node"]),
        "n_errors": d["pyphi_audit"]["n_errors"],
        "cm_sensitivity_differing": d["pyphi_audit"]["cm_sensitivity"]["n_differing"],
        "means_3node": d["analysis"]["means_3node"],
        "means_4node": d["analysis"]["means_4node"],
    }


if __name__ == "__main__":
    print(json.dumps(summarize(), indent=2))
