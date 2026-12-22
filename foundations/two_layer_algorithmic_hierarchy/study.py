"""Summarize the Wave 132 two-layer algorithmic hierarchy study."""
from __future__ import annotations

import json
import pathlib

HERE = pathlib.Path(__file__).resolve().parent


def load_artifact() -> dict:
    return json.loads((HERE / "results" / "summary.json").read_text(encoding="utf-8"))


def summarize() -> dict:
    d = load_artifact()
    rows = {(r["architecture"], r["gate"], r["lam"]): r for r in d["systems"]}
    pure = [k for k, r in rows.items() if r["P_pure_ai_A1A2"] > 0.01]
    return {
        "n_systems": len(rows),
        "n_issues": len(d["issues"]),
        "systems_with_pure_ai_above_1pct": len(pure),
        "paired_xor_05_pure_ai": rows[("PAIRED_COPILOTS", "XOR", 0.5)]["P_pure_ai_A1A2"],
        "paired_and_025_hc_dyad": rows[("PAIRED_COPILOTS", "AND", 0.25)]["P_human_copilot_dyad"],
        "paired_xor_10_full4": rows[("PAIRED_COPILOTS", "XOR", 1.0)]["P_full4"],
        "serial_and_025_triad3": rows[("SERIAL_PIPELINE", "AND", 0.25)]["P_triad3"],
        "supervisor_pure_ai_max": d["by_architecture"]["SUPERVISOR_AI"]["max_pure_ai"],
        "alpha_AI_min": min(r["alpha_AI"] for r in rows.values()),
        "alpha_AI_max": max(r["alpha_AI"] for r in rows.values()),
    }


if __name__ == "__main__":
    print(json.dumps(summarize(), indent=2))
