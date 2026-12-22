"""Verify and summarize the Wave 179 constitutional rate limits and cooldown windows study."""
from __future__ import annotations

import json
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
RESULTS = HERE / "results"
GATES = ("LITERACY", "MAJORITY", "XOR", "OR", "AND")
RS = (0.0, 0.2, 0.4, 0.6, 0.8, 1.0)
AI, HUM, SYNC = "AI_OUTPUT_RATE_LIMIT", "HUMAN_DELIBERATION_COOLDOWN", "SYNCHRONIZED_COOLING_PERIOD"
REGIMES = (AI, HUM, SYNC)


def load_artifact() -> dict:
    return json.loads((RESULTS / "summary.json").read_text(encoding="utf-8"))


def index() -> dict:
    return {(r["regime"], r["gate"], r["x"]): r for r in load_artifact()["rows"]}


def cm_(r: dict, k: str) -> float:
    return r["complex_mass"].get(k, 0.0)


def means() -> dict:
    R = index()
    out = {}
    for reg in REGIMES:
        for x in RS:
            g = [R[(reg, k, x)] for k in GATES]
            f_ = lambda f: sum(f(y) for y in g) / len(g)
            out[(reg, x)] = {
                "aW": f_(lambda y: y["actual_share_W"]),
                "aS": f_(lambda y: y["actual_share_S"]),
                "aC": f_(lambda y: y["actual_share_C"]),
                "aH": f_(lambda y: y["actual_share_H"]),
                "P_WC": f_(lambda y: y["P_W_eq_C"]),
                "phi_s": f_(lambda y: y["E_pi_phi_s"]),
                "Phi": f_(lambda y: y["E_pi_Phi"]),
                "TM": f_(lambda y: y["mass_TRUE_MACRO_strict"]),
                "W": f_(lambda y: cm_(y, "W")),
                "S": f_(lambda y: cm_(y, "S")),
                "C": f_(lambda y: cm_(y, "C")),
                "WC": f_(lambda y: cm_(y, "WC")),
                "WSC": f_(lambda y: cm_(y, "WSC")),
            }
    return out


def summarize() -> dict:
    d = load_artifact()
    R = index()
    rows = d["rows"]
    M = means()
    return {
        "formalism": d["formalism"],
        "n_rows": len(rows),
        "n_issues": len(d["issues"]),
        "n_warnings": len(d["warnings"]),
        "n_nonfinite": sum(r["n_nonfinite"] for r in rows),
        "max_stationary_residual": max(r["stationary_residual"] for r in rows),
        "r0_identical_across_regimes": all(len({(R[(rg, g, 0.0)]["E_pi_Phi"], R[(rg, g, 0.0)]["actual_share_S"]) for rg in REGIMES}) == 1 for g in GATES),
        "cm_flags": [[f["regime"], f["gate"], f["x"]] for f in d["full_cm_vs_minimal_cm_differences"]],
        "ai_r1_identical_gates": len({(R[(AI, g, 1.0)]["E_pi_Phi"], R[(AI, g, 1.0)]["actual_share_S"]) for g in GATES}) == 1,
        "sync_r1_identical_gates": len({(R[(SYNC, g, 1.0)]["E_pi_Phi"], R[(SYNC, g, 1.0)]["actual_share_S"]) for g in GATES}) == 1,
        "means": {f"{k[0]}@{k[1]}": {kk: round(vv, 6) for kk, vv in v.items()} for k, v in M.items()},
    }


if __name__ == "__main__":
    print(json.dumps(summarize(), indent=2))
