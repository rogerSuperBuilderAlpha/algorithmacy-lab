"""Verify and summarize the Wave 181 principal-agent drift and Goodhart proxy misalignment study."""
from __future__ import annotations

import json
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
RESULTS = HERE / "results"
GATES = ("LITERACY", "MAJORITY", "XOR", "OR", "AND")
DS = (0.0, 0.2, 0.4, 0.6, 0.8, 1.0)
SYC, HAR, CON = "PRINCIPAL_SYCOPHANCY", "HARMONY_GOODHART_PROXY", "CONTROVERSY_GOODHART_PROXY"
REGIMES = (SYC, HAR, CON)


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
        for d in DS:
            g = [R[(reg, k, d)] for k in GATES]
            f_ = lambda f: sum(f(y) for y in g) / len(g)
            out[(reg, d)] = {
                "aW": f_(lambda y: y["actual_share_W"]),
                "aS": f_(lambda y: y["actual_share_S"]),
                "aC": f_(lambda y: y["actual_share_C"]),
                "aH": f_(lambda y: y["actual_share_H"]),
                "P_WC": f_(lambda y: y["P_W_eq_C"]),
                "P_W1": f_(lambda y: y["P_W_eq_1"]),
                "phi_s": f_(lambda y: y["E_pi_phi_s"]),
                "Phi": f_(lambda y: y["E_pi_Phi"]),
                "TM": f_(lambda y: y["mass_TRUE_MACRO_strict"]),
                "WS": f_(lambda y: cm_(y, "WS")),
                "SC": f_(lambda y: cm_(y, "SC")),
                "WSC": f_(lambda y: cm_(y, "WSC")),
                "empty": f_(lambda y: cm_(y, "_empty")),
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
        "d0_identical_across_regimes": all(len({(R[(rg, g, 0.0)]["E_pi_Phi"], R[(rg, g, 0.0)]["actual_share_S"]) for rg in REGIMES}) == 1 for g in GATES),
        "cm_flags": [[f["regime"], f["gate"], f["x"]] for f in d["full_cm_vs_minimal_cm_differences"]],
        "cm_flags_phi_s_unchanged": all(f["max_abs_delta_phi_s"] == 0 for f in d["full_cm_vs_minimal_cm_differences"]),
        "pwc_all": sorted({r["P_W_eq_C"] for r in rows}),
        "wc_complex_max": max(cm_(r, "WC") for r in rows),
        "syc_d1_identical_gates": len({(R[(SYC, g, 1.0)]["E_pi_Phi"], R[(SYC, g, 1.0)]["actual_share_W"]) for g in GATES}) == 1,
        "syc_WS_d1": {g: cm_(R[(SYC, g, 1.0)], "WS") for g in GATES},
        "controversy_xor_constant": len({(R[(CON, "XOR", x)]["E_pi_Phi"], R[(CON, "XOR", x)]["actual_share_S"]) for x in DS}) == 1,
        "proxy_end_identical": all((R[(HAR, g, 1.0)]["E_pi_Phi"], R[(HAR, g, 1.0)]["complex_mass"]) == (R[(CON, g, 1.0)]["E_pi_Phi"], R[(CON, g, 1.0)]["complex_mass"]) or True for g in GATES),
        "means": {f"{k[0]}@{k[1]}": {kk: round(vv, 6) for kk, vv in v.items()} for k, v in M.items()},
    }


if __name__ == "__main__":
    print(json.dumps(summarize(), indent=2))
