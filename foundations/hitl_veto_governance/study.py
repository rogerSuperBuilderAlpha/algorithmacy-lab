"""Summarize the Wave 126 HITL veto governance study."""
from __future__ import annotations

import json
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
RESULTS = HERE / "results"


def load_artifact() -> dict:
    return json.loads((RESULTS / "summary.json").read_text(encoding="utf-8"))


def systems() -> dict:
    return {(s["gate"], s["regime"], s["r"]): s for s in load_artifact()["systems"]}


def summarize() -> dict:
    d = load_artifact()
    return {
        "n_systems": len(d["systems"]),
        "n_errors": sum(len(s["errors"]) for s in d["systems"]),
        "cliffs": d["cliffs"],
        "cm_audit_mismatches": d["cm_audit_ones_vs_minimal"]["n_mismatch"],
        "n_traps": sum(1 for v in d["cliffs"].values() if v["hitl_trap_strict"]),
    }


if __name__ == "__main__":
    print(json.dumps(summarize(), indent=2))
