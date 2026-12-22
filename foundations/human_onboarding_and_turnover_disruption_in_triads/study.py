"""Verify and summarize the Wave 202 human onboarding and turnover disruption study."""
from __future__ import annotations

import json
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
RESULTS = HERE / "results"
GATES = ("AND", "OR", "XOR", "XNOR", "MAJORITY")
TS = (0.0, 0.2, 0.4, 0.6, 0.8, 1.0)
UNAS, AIG, PEER = "UNASSISTED_TURNOVER_NOISE", "AI_GUIDED_ONBOARDING", "PEER_MENTORSHIP_ONBOARDING"
REGIMES = (UNAS, AIG, PEER)
KEYS = ("E_pi_phi_s", "E_pi_Phi", "P_W_eq_C", "actual_share_W", "actual_share_S", "actual_share_C", "stationary", "complex_mass")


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
        for t in TS:
            g = [R[(reg, k, t)] for k in GATES]
            f_ = lambda f: sum(f(y) for y in g) / len(g)
            out[(reg, t)] = {
                "aW": f_(lambda y: y["actual_share_W"]), "aS": f_(lambda y: y["actual_share_S"]),
                "aC": f_(lambda y: y["actual_share_C"]), "aH": f_(lambda y: y["actual_share_H"]),
                "P_WC": f_(lambda y: y["P_W_eq_C"]), "phi_s": f_(lambda y: y["E_pi_phi_s"]),
                "Phi": f_(lambda y: y["E_pi_Phi"]), "TM": f_(lambda y: y["mass_TRUE_MACRO_strict"]),
                "WC": f_(lambda y: cm_(y, "WC")), "WS": f_(lambda y: cm_(y, "WS")), "WSC": f_(lambda y: cm_(y, "WSC")),
                "W": f_(lambda y: cm_(y, "W")), "S": f_(lambda y: cm_(y, "S")), "C": f_(lambda y: cm_(y, "C")),
                "empty": f_(lambda y: cm_(y, "_empty")),
            }
    return out


def summarize() -> dict:
    d = load_artifact()
    R = index()
    rows = d["rows"]
    same = lambda a, b: all(a[k] == b[k] for k in KEYS)
    return {
        "formalism": d["formalism"], "n_rows": len(rows), "n_issues": len(d["issues"]),
        "n_warnings": len(d["warnings"]), "n_nonfinite": sum(r["n_nonfinite"] for r in rows),
        "max_stationary_residual": max(r["stationary_residual"] for r in rows),
        "cm_flags": [[f["regime"], f["gate"], f["x"], f["max_abs_delta_phi_s"], round(f["max_abs_delta_big_phi"], 4)] for f in d["full_cm_vs_minimal_cm_differences"]],
        "max_cm_delta_phi_s": max(r["full_cm_check"]["max_abs_delta_phi_s"] for r in rows),
        "max_cm_delta_Phi": max(r["full_cm_check"]["max_abs_delta_big_phi"] for r in rows),
        "t0_equal_across_regimes": all(same(R[(UNAS, g, 0.0)], R[(x, g, 0.0)]) for x in (AIG, PEER) for g in GATES),
        "phi_s_zero_at_t1": {reg: all(abs(R[(reg, g, 1.0)]["E_pi_phi_s"]) < 1e-12 for g in GATES) for reg in REGIMES},
        "means": {f"{k[0]}@{k[1]}": {kk: round(vv, 6) for kk, vv in v.items()} for k, v in means().items()},
    }


if __name__ == "__main__":
    print(json.dumps(summarize(), indent=2))
