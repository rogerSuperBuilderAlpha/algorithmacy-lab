"""Summarize the Wave 165 human veto and kill-switch governance study."""
from __future__ import annotations

import json
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
RESULTS = HERE / "results"
REGIMES = ("UNILATERAL_HUMAN_VETO", "DUAL_HUMAN_SIGN_OFF", "EMERGENCY_KILL_SWITCH_FALLBACK")
GATES = ("LITERACY", "AND", "OR", "XOR", "MAJ")
VS = (0.0, 0.2, 0.4, 0.6, 0.8, 1.0)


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
