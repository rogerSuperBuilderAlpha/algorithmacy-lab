"""Verify and summarize the Wave 178 human exit rights and opt-out thresholds study."""
from __future__ import annotations

import json
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
RESULTS = HERE / "results"
GATES = ("LITERACY", "MAJORITY", "XOR", "OR", "AND")
US = (0.0, 0.2, 0.4, 0.6, 0.8, 1.0)
UNI, BIL, CON = "UNILATERAL_HUMAN_OPT_OUT", "BILATERAL_SYMMETRIC_EXIT", "CONDITIONAL_DISAGREEMENT_EXIT"
REGIMES = (UNI, BIL, CON)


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
        for u in US:
            g = [R[(reg, k, u)] for k in GATES]
            f_ = lambda f: sum(f(y) for y in g) / len(g)
            out[(reg, u)] = {
                "aW": f_(lambda y: y["actual_share_W"]),
                "aS": f_(lambda y: y["actual_share_S"]),
                "aC": f_(lambda y: y["actual_share_C"]),
                "aH": f_(lambda y: y["actual_share_H"]),
                "P_WC": f_(lambda y: y["P_W_eq_C"]),
                "phi_s": f_(lambda y: y["E_pi_phi_s"]),
                "Phi": f_(lambda y: y["E_pi_Phi"]),
                "TM": f_(lambda y: y["mass_TRUE_MACRO_strict"]),
                "WC": f_(lambda y: cm_(y, "WC")),
                "WS": f_(lambda y: cm_(y, "WS")),
                "SC": f_(lambda y: cm_(y, "SC")),
                "WSC": f_(lambda y: cm_(y, "WSC")),
            }
    return out


def summarize() -> dict:
    d = load_artifact()
    R = index()
    rows = d["rows"]
    M = means()
    ustar = {}
    for reg in REGIMES:
        ustar[reg] = {}
        for g in GATES:
            hit = [u for u in US if cm_(R[(reg, g, u)], "WC") > cm_(R[(reg, g, u)], "WSC")]
            ustar[reg][g] = hit[0] if hit else None
    return {
        "formalism": d["formalism"],
        "n_rows": len(rows),
        "n_issues": len(d["issues"]),
        "n_warnings": len(d["warnings"]),
        "n_nonfinite": sum(r["n_nonfinite"] for r in rows),
        "max_stationary_residual": max(r["stationary_residual"] for r in rows),
        "u0_identical_across_regimes": all(len({(R[(rg, g, 0.0)]["E_pi_Phi"], R[(rg, g, 0.0)]["actual_share_S"]) for rg in REGIMES}) == 1 for g in GATES),
        "cm_flags": [[f["regime"], f["gate"], f["x"]] for f in d["full_cm_vs_minimal_cm_differences"]],
        "cm_flags_phi_s_unchanged": all(f["max_abs_delta_phi_s"] == 0 for f in d["full_cm_vs_minimal_cm_differences"]),
        "empty_max": max(cm_(r, "_empty") for r in rows),
        "u_star_WC_over_WSC": ustar,
        "bil_aS_u1": {g: R[(BIL, g, 1.0)]["actual_share_S"] for g in GATES},
        "means": {f"{k[0]}@{k[1]}": {kk: round(vv, 6) for kk, vv in v.items()} for k, v in M.items()},
    }


if __name__ == "__main__":
    print(json.dumps(summarize(), indent=2))
