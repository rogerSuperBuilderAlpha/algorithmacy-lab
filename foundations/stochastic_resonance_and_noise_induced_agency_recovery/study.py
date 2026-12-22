"""Summarize the Wave 173 stochastic resonance and noise-induced agency recovery study."""
from __future__ import annotations

import json
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
RESULTS = HERE / "results"
REGIMES = ("AI_TEMPERATURE_NOISE", "HUMAN_EXPLORATION_NOISE", "GLOBAL_THERMAL_NOISE")
GATES = ("LITERACY", "AND", "OR", "XOR", "MAJ")
EPS_GRID = (0.005, 0.02, 0.05, 0.10, 0.15, 0.20, 0.30, 0.40)


def load_artifact() -> dict:
    return json.loads((RESULTS / "summary.json").read_text(encoding="utf-8"))


def systems() -> dict:
    return {(s["arch"], s["gate"], s["value"]): s for s in load_artifact()["systems"]}


def wc_present_mass(s: dict) -> float:
    """Stationary mass of states where the joint complex {W, C} is present."""
    return sum(x["pi"] for x in s["states"] if any(c["nodes"] == "W+C" for c in x["complexes"]))


def peak_eps(values: list[float]) -> float:
    """Grid value of the maximum; the peak is interior if it is not at either end."""
    return EPS_GRID[max(range(len(values)), key=lambda i: values[i])]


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
