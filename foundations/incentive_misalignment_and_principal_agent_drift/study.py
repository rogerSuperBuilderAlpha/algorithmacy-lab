"""Verify and summarize the Wave 169 incentive misalignment and principal-agent drift study."""
from __future__ import annotations

import json
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
RESULTS = HERE / "results"
GATES = ("LITERACY", "AND", "OR", "XOR", "MAJ")
DS = (0.0, 0.2, 0.4, 0.6, 0.8, 1.0)
BIAS, SYC, MIS = "AI_OBJECTIVE_BIAS_DRIFT", "AI_SYCOPHANCY_TOWARD_PRINCIPAL", "MISALIGNED_HUMAN_INCENTIVES_WITH_AI_MEDIATOR"
REGIMES = (BIAS, SYC, MIS)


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
            m = lambda f: sum(f(y) for y in g) / len(g)
            out[(reg, d)] = {
                "aW": m(lambda y: y["actual_share_W"]),
                "aS": m(lambda y: y["actual_share_S"]),
                "aC": m(lambda y: y["actual_share_C"]),
                "aH": m(lambda y: y["actual_share_H"]),
                "P_W1": m(lambda y: y["P_W_eq_1"]),
                "P_C1": m(lambda y: y["P_C_eq_1"]),
                "P_S1": m(lambda y: y["P_S_eq_1"]),
                "P_WC": m(lambda y: y["P_W_eq_C"]),
                "phi_s": m(lambda y: y["E_pi_phi_s"]),
                "Phi": m(lambda y: y["E_pi_Phi"]),
                "TM": m(lambda y: y["mass_TRUE_MACRO_strict"]),
                "WC": m(lambda y: cm_(y, "WC")),
                "WS": m(lambda y: cm_(y, "WS")),
                "SC": m(lambda y: cm_(y, "SC")),
                "WSC": m(lambda y: cm_(y, "WSC")),
                "S_in": m(lambda y: cm_(y, "_S_in_some_complex")),
                "empty": m(lambda y: cm_(y, "_empty")),
            }
    return out


def summarize() -> dict:
    d = load_artifact()
    R = index()
    M = means()
    return {
        "formalism": d["formalism"],
        "n_rows": len(d["rows"]),
        "n_issues": len(d["issues"]),
        "n_warnings": len(d["warnings"]),
        "n_nonfinite": sum(r["n_nonfinite"] for r in d["rows"]),
        "max_stationary_residual": max(r["stationary_residual"] for r in d["rows"]),
        "d0_identical_across_regimes": all(len({(R[(rg, g, 0.0)]["E_pi_Phi"], R[(rg, g, 0.0)]["actual_share_S"]) for rg in REGIMES}) == 1 for g in GATES),
        "cm_flag_systems": [[f["regime"], f["gate"], f["x"]] for f in d["full_cm_vs_minimal_cm_differences"]],
        "cm_checked_all": all("full_cm_check" in r for r in d["rows"]),
        "bias_d1_identical_gates": len({(R[(BIAS, g, 1.0)]["E_pi_Phi"], R[(BIAS, g, 1.0)]["actual_share_S"]) for g in GATES}) == 1,
        "bias_WC_d1": {g: cm_(R[(BIAS, g, 1.0)], "WC") for g in GATES},
        "bias_WC_d08": {g: cm_(R[(BIAS, g, 0.8)], "WC") for g in GATES},
        "bias_P_W1_by_gate": {g: [R[(BIAS, g, x)]["P_W_eq_1"] for x in DS] for g in GATES},
        "syc_d1_identical_gates": len({(R[(SYC, g, 1.0)]["E_pi_Phi"], R[(SYC, g, 1.0)]["actual_share_W"]) for g in GATES}) == 1,
        "syc_WSC_d1": {g: cm_(R[(SYC, g, 1.0)], "WSC") for g in GATES},
        "syc_WS_d1": {g: cm_(R[(SYC, g, 1.0)], "WS") for g in GATES},
        "syc_TM_d1": {g: R[(SYC, g, 1.0)]["mass_TRUE_MACRO_strict"] for g in GATES},
        "mis_phi_d1": {g: R[(MIS, g, 1.0)]["E_pi_phi_s"] for g in GATES},
        "means": {f"{k[0]}@{k[1]}": {kk: round(vv, 6) for kk, vv in v.items()} for k, v in M.items()},
    }


if __name__ == "__main__":
    print(json.dumps(summarize(), indent=2))
