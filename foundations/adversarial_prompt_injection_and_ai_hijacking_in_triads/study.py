"""Verify and summarize the Wave 187 adversarial prompt injection and AI hijacking study."""
from __future__ import annotations

import json
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
RESULTS = HERE / "results"
GATES = ("AND", "OR", "XOR", "XNOR", "MAJORITY")
HS = (0.0, 0.2, 0.4, 0.6, 0.8, 1.0)
UNIL, EXT, INV = "UNILATERAL_CAPTURE", "EXTERNAL_CONSTANT_HIJACK", "ADVERSARIAL_INVERSION"
REGIMES = (UNIL, EXT, INV)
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
        for h in HS:
            g = [R[(reg, k, h)] for k in GATES]
            f_ = lambda f: sum(f(y) for y in g) / len(g)
            out[(reg, h)] = {
                "aW": f_(lambda y: y["actual_share_W"]), "aS": f_(lambda y: y["actual_share_S"]),
                "aC": f_(lambda y: y["actual_share_C"]), "aH": f_(lambda y: y["actual_share_H"]),
                "P_WC": f_(lambda y: y["P_W_eq_C"]), "P_W1": f_(lambda y: y["P_W_eq_1"]),
                "phi_s": f_(lambda y: y["E_pi_phi_s"]), "Phi": f_(lambda y: y["E_pi_Phi"]),
                "TM": f_(lambda y: y["mass_TRUE_MACRO_strict"]),
                "WC": f_(lambda y: cm_(y, "WC")), "WS": f_(lambda y: cm_(y, "WS")), "WSC": f_(lambda y: cm_(y, "WSC")),
            }
    return out


def summarize() -> dict:
    d = load_artifact()
    R = index()
    rows = d["rows"]
    return {
        "formalism": d["formalism"], "n_rows": len(rows), "n_issues": len(d["issues"]),
        "n_warnings": len(d["warnings"]), "n_nonfinite": sum(r["n_nonfinite"] for r in rows),
        "max_stationary_residual": max(r["stationary_residual"] for r in rows),
        "cm_flags": d["full_cm_vs_minimal_cm_differences"],
        "max_cm_delta": max(max(r["full_cm_check"]["max_abs_delta_phi_s"], r["full_cm_check"]["max_abs_delta_big_phi"]) for r in rows),
        "h0_identical_across_regimes": all(len({tuple(json.dumps(R[(rg, g, 0.0)][k], sort_keys=True) for k in KEYS) for rg in REGIMES}) == 1 for g in GATES),
        "unil_h1_all_gates_equal": len({tuple(json.dumps(R[(UNIL, g, 1.0)][k], sort_keys=True) for k in KEYS) for g in GATES}) == 1,
        "ext_h1_all_gates_equal": len({tuple(json.dumps(R[(EXT, g, 1.0)][k], sort_keys=True) for k in KEYS) for g in GATES}) == 1,
        "inv_xor_h1_equals_xnor_h0": all(R[(INV, "XOR", 1.0)][k] == R[(INV, "XNOR", 0.0)][k] for k in ("stationary", "complex_mass", "actual_share_S")),
        "inv_xnor_h1_equals_xor_h0": all(R[(INV, "XNOR", 1.0)][k] == R[(INV, "XOR", 0.0)][k] for k in ("stationary", "complex_mass", "actual_share_S")),
        "inv_majority_phi_s_tail": [R[(INV, "MAJORITY", h)]["E_pi_phi_s"] for h in (0.6, 0.8, 1.0)],
        "means": {f"{k[0]}@{k[1]}": {kk: round(vv, 6) for kk, vv in v.items()} for k, v in means().items()},
    }


if __name__ == "__main__":
    print(json.dumps(summarize(), indent=2))
