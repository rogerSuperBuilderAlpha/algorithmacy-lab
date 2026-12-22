"""Verify and summarize the Wave 189 human preference learning and RLHF sycophancy drift study."""
from __future__ import annotations

import json
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
RESULTS = HERE / "results"
GATES = ("AND", "OR", "XOR", "XNOR", "MAJORITY")
RS = (0.0, 0.2, 0.4, 0.6, 0.8, 1.0)
CONS, CONTR, ABST = "CONSENSUS_SEEKING_RLHF", "ENGAGEMENT_CONTRARIAN_RLHF", "DISAGREEMENT_ABSTENTION_RLHF"
REGIMES = (CONS, CONTR, ABST)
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
        for r in RS:
            g = [R[(reg, k, r)] for k in GATES]
            f_ = lambda f: sum(f(y) for y in g) / len(g)
            out[(reg, r)] = {
                "aW": f_(lambda y: y["actual_share_W"]), "aS": f_(lambda y: y["actual_share_S"]),
                "aC": f_(lambda y: y["actual_share_C"]), "aH": f_(lambda y: y["actual_share_H"]),
                "P_WC": f_(lambda y: y["P_W_eq_C"]), "phi_s": f_(lambda y: y["E_pi_phi_s"]),
                "Phi": f_(lambda y: y["E_pi_Phi"]), "TM": f_(lambda y: y["mass_TRUE_MACRO_strict"]),
                "WC": f_(lambda y: cm_(y, "WC")), "WS": f_(lambda y: cm_(y, "WS")), "WSC": f_(lambda y: cm_(y, "WSC")),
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
        "cm_flags": d["full_cm_vs_minimal_cm_differences"],
        "max_cm_delta": max(max(r["full_cm_check"]["max_abs_delta_phi_s"], r["full_cm_check"]["max_abs_delta_big_phi"]) for r in rows),
        "r0_identical_across_regimes": all(len({tuple(json.dumps(R[(rg, g, 0.0)][k], sort_keys=True) for k in KEYS) for rg in REGIMES}) == 1 for g in GATES),
        "abstention_equals_consensus": {g: all(same(R[(ABST, g, r)], R[(CONS, g, r)]) for r in RS) for g in GATES},
        "r1_all_gates_equal": {rg: len({tuple(json.dumps(R[(rg, g, 1.0)][k], sort_keys=True) for k in KEYS) for g in GATES}) == 1 for rg in (CONS, CONTR)},
        "means": {f"{k[0]}@{k[1]}": {kk: round(vv, 6) for kk, vv in v.items()} for k, v in means().items()},
    }


if __name__ == "__main__":
    print(json.dumps(summarize(), indent=2))
