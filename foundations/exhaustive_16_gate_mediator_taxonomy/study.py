"""Verify and summarize the Wave 95 exhaustive 16-gate binary algorithmic mediator taxonomy."""
from __future__ import annotations

import json
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
RESULTS = HERE / "results"


def load_artifact() -> dict:
    return json.loads((RESULTS / "summary.json").read_text(encoding="utf-8"))


def summarize() -> dict:
    d = load_artifact()
    rows = d["rows"]
    r05 = {r["gate"]: r for r in rows if r["eps"] == 0.05}
    return {
        "n_total_rows": len(rows),
        "n_gates": len(r05),
        "symmetry": d["symmetry_verification"],
        "peak_phi_gate_005": max(r05.values(), key=lambda r: r["E_pi_Phi"])["gate"],
        "peak_macro_mass_005": max(r["mass_TRUE_MACRO"] for r in r05.values()),
        "zero_macro_gates_005": sorted(g for g, r in r05.items() if r["n_TRUE_MACRO"] == 0),
    }


if __name__ == "__main__":
    print(json.dumps(summarize(), indent=2))
