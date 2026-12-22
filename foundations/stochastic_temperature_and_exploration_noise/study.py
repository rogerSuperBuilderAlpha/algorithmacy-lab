"""Verify and summarize the Wave 153 stochastic temperature and exploration noise study."""
from __future__ import annotations

import json
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
RESULTS = HERE / "results"
GATES = ("LITERACY", "AND", "OR", "XOR", "MAJ")
ES = (0.01, 0.05, 0.10, 0.20, 0.35, 0.48)
REGIMES = ("ALGO_TEMPERATURE_SWEEP", "HUMAN_NOISE_SWEEP", "SYMMETRIC_TEMPERATURE_SWEEP")


def load_artifact() -> dict:
    return json.loads((RESULTS / "summary.json").read_text(encoding="utf-8"))


def _peak(vals: list[float]) -> float | None:
    """Interior grid value where the series has a strict local maximum, else None."""
    for i in range(1, len(vals) - 1):
        if vals[i] > vals[i - 1] and vals[i] > vals[i + 1]:
            return ES[i]
    return None


def summarize() -> dict:
    d = load_artifact()
    R = {(r["regime"], r["gate"], r["eps"]): r for r in d["rows"]}
    series = lambda reg, gate, key: [R[(reg, gate, e)][key] for e in ES]
    means = {}
    for reg in REGIMES:
        for e in ES:
            g = [R[(reg, x, e)] for x in GATES]
            means[f"{reg}@{e}"] = {
                "aS": round(sum(x["actual_share_S"] for x in g) / 5, 6),
                "phi_s": round(sum(x["E_pi_phi_s"] for x in g) / 5, 6),
                "Phi": round(sum(x["E_pi_Phi"] for x in g) / 5, 6),
                "TM": round(sum(x["mass_TRUE_MACRO_strict"] for x in g) / 5, 6),
                "S_singleton": round(sum(x["complex_mass"].get("S", 0.0) for x in g) / 5, 6),
            }
    peaks = {f"{reg}|{gate}|{key}": _peak(series(reg, gate, key))
             for reg in REGIMES for gate in GATES for key in ("E_pi_phi_s", "E_pi_Phi", "mass_TRUE_MACRO_strict")}
    return {
        "formalism": d["formalism"],
        "n_rows": len(d["rows"]),
        "n_issues": len(d["issues"]),
        "n_warnings": len(d["warnings"]),
        "n_nonfinite": sum(r["n_nonfinite"] for r in d["rows"]),
        "max_stationary_residual": max(r["stationary_residual"] for r in d["rows"]),
        "baseline_identical": all(len({(R[(reg, g, 0.05)]["E_pi_phi_s"], R[(reg, g, 0.05)]["actual_share_S"]) for reg in REGIMES}) == 1 for g in GATES),
        "cm_flags": [[f["regime"], f["gate"], f.get("eps", f.get("r"))] for f in d["full_cm_vs_minimal_cm_differences"]],
        "cm_flags_phi_s_unchanged": all(f["max_abs_delta_phi_s"] == 0 for f in d["full_cm_vs_minimal_cm_differences"]),
        "means": means,
        "peaks": peaks,
        "human_sweep_S_singleton": {g: R[("HUMAN_NOISE_SWEEP", g, 0.48)]["complex_mass"].get("S", 0.0) for g in GATES},
    }


if __name__ == "__main__":
    print(json.dumps(summarize(), indent=2))
