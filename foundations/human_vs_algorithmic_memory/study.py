"""Summarize the Wave 134 human inertia vs algorithmic persistence study."""
from __future__ import annotations

import json
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
RESULTS = HERE / "results"
GATES = ("AND", "XOR", "MAJ", "LITERACY")
GRID = (0.0, 0.25, 0.5, 0.75, 0.9)


def load_artifact() -> dict:
    return json.loads((RESULTS / "summary.json").read_text(encoding="utf-8"))


def systems() -> dict:
    return {(s["gate"], s["m_H"], s["m_S"]): s for s in load_artifact()["systems"]}


def triangle_mean(gate: str | None, metric: str, upper: bool) -> float:
    rows = [s for s in load_artifact()["systems"] if gate is None or s["gate"] == gate]
    sel = [s for s in rows if (s["m_H"] > s["m_S"] if upper else s["m_S"] > s["m_H"])]
    vals = [s["alpha"]["S"] if metric == "alpha_S" else s[metric] for s in sel]
    return sum(vals) / len(vals)


def summarize() -> dict:
    d = load_artifact()
    return {
        "n_systems": len(d["systems"]),
        "n_errors": d["pyphi_audit"]["n_errors"],
        "cm_audit_boundary_points": d["pyphi_audit"]["n_boundary_points"],
        "cm_audit_differing": d["pyphi_audit"]["n_boundary_differing"],
        "pooled_upper_left_ratio": round(triangle_mean(None, "human_to_AI_causal_ratio", True), 6),
        "pooled_lower_right_ratio": round(triangle_mean(None, "human_to_AI_causal_ratio", False), 6),
    }


if __name__ == "__main__":
    print(json.dumps(summarize(), indent=2))
