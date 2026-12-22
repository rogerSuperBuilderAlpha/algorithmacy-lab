"""Verify and summarize the Wave 175 memory persistence and stateful AI context accumulation study."""
from __future__ import annotations

import json
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
RESULTS = HERE / "results"
GATES = ("LITERACY", "MAJORITY", "XOR", "COOPTIVE")
MS = (0.0, 0.25, 0.5, 0.75, 1.0)
SELF, SHARED, HUMAN = "SELF_PERSISTING_AI_MEMORY", "SHARED_HUMAN_AI_CONTEXT_LOG", "HUMAN_OWNED_PRIVATE_MEMORY"
REGIMES = (SELF, SHARED, HUMAN)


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
        for m in MS:
            g = [R[(reg, k, m)] for k in GATES]
            f_ = lambda f: sum(f(y) for y in g) / len(g)
            out[(reg, m)] = {
                "aW": f_(lambda y: y["actual_share_W"]),
                "aS": f_(lambda y: y["actual_share_S"]),
                "aC": f_(lambda y: y["actual_share_C"]),
                "aM": f_(lambda y: y["actual_share_M"]),
                "aH": f_(lambda y: y["actual_share_H"]),
                "aSM": f_(lambda y: y["actual_share_S"] + y["actual_share_M"]),
                "P_WC": f_(lambda y: y["P_W_eq_C"]),
                "phi_s": f_(lambda y: y["E_pi_phi_s"]),
                "Phi": f_(lambda y: y["E_pi_Phi"]),
                "TM": f_(lambda y: y["mass_TRUE_MACRO_strict"]),
                "SM": f_(lambda y: cm_(y, "SM")),
                "WC": f_(lambda y: cm_(y, "WC")),
                "WSC": f_(lambda y: cm_(y, "WSC")),
                "WCM": f_(lambda y: cm_(y, "WCM")),
                "WSCM": f_(lambda y: cm_(y, "WSCM")),
                "M": f_(lambda y: cm_(y, "M")),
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
        "cm_ones_flags": [[f["regime"], f["gate"], f["x"]] for f in d["full_cm_vs_minimal_cm_differences"]],
        "cm_ones_phi_s_unchanged": all(f["max_abs_delta_phi_s"] == 0 for f in d["full_cm_vs_minimal_cm_differences"]),
        "cm_none_is_ones_everywhere": all(r["cm_none_check"]["cm_none"] == [[1] * 4] * 4 for r in rows),
        "cm_none_vs_ones_identical": all(r["cm_none_check"]["max_abs_delta_phi_s_vs_ones"] == 0 and r["cm_none_check"]["max_abs_delta_big_phi_vs_ones"] == 0 for r in rows),
        "wc_complex_max": max(cm_(r, "WC") for r in rows),
        "self_m1_identical_gates": len({(R[(SELF, g, 1.0)]["E_pi_Phi"], R[(SELF, g, 1.0)]["actual_share_M"]) for g in GATES}) == 1,
        "shared_human_m1_identical": all((R[(SHARED, g, 1.0)]["E_pi_Phi"], R[(SHARED, g, 1.0)]["actual_share_M"]) == (R[(HUMAN, g, 1.0)]["E_pi_Phi"], R[(HUMAN, g, 1.0)]["actual_share_M"]) for g in GATES),
        "means": {f"{k[0]}@{k[1]}": {kk: round(vv, 6) for kk, vv in v.items()} for k, v in M.items()},
    }


if __name__ == "__main__":
    print(json.dumps(summarize(), indent=2))
