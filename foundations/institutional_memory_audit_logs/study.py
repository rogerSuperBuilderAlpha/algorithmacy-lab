"""Summarize the Wave 123 institutional memory and audit logs study."""
from __future__ import annotations

import json
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
RESULTS = HERE / "results"


def load_artifact() -> dict:
    return json.loads((RESULTS / "summary.json").read_text(encoding="utf-8"))


def systems() -> dict:
    return {(s["gate"], s["memory"], s["gamma"]): s for s in load_artifact()["systems"]}


def s_excluded_given_complex(s: dict) -> float:
    """Stationary mass where a main complex exists and excludes S."""
    return sum(st["pi"] * st["S_excluded_main"] for st in s["states"] if st["main_complex_size"] > 0)


def summarize() -> dict:
    d = load_artifact()
    sy = systems()
    gates = d["design"]["gates"]
    out = {
        "n_systems": len(d["systems"]),
        "n_states": sum(len(s["states"]) for s in d["systems"]),
        "n_errors": sum(len(s["errors"]) for s in d["systems"]),
        "alpha_S_gamma1": {},
        "P_M_in_MC_gamma1": {},
        "P_S_excluded_gamma1": {},
        "P_S_excluded_given_complex_gamma1": {},
    }
    for gate in gates:
        for mem in d["design"]["memory_types"]:
            s = sy[(gate, mem, 1.0)]
            k = f"{gate}|{mem}"
            out["alpha_S_gamma1"][k] = s["causal_shares_stationary_to_successor"]["S"]
            out["P_M_in_MC_gamma1"][k] = s["P_M_in_main_complex"]
            out["P_S_excluded_gamma1"][k] = s["P_S_excluded_from_main_complex"]
            out["P_S_excluded_given_complex_gamma1"][k] = round(s_excluded_given_complex(s), 6)
    return out


if __name__ == "__main__":
    print(json.dumps(summarize(), indent=2))
