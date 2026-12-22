"""Verify and summarize the Wave 172 consensus protocols and quorum thresholds in triads study."""
from __future__ import annotations

import json
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
RESULTS = HERE / "results"
GATES = ("LITERACY", "AND", "OR", "XOR", "MAJ")
QS = (0.0, 0.2, 0.4, 0.6, 0.8, 1.0)
UNA, MAJR, VETO = "UNANIMOUS_CONSENSUS_GATE", "TRIADIC_MAJORITY_RULE", "AI_VETO_SUPERMAJORITY"
REGIMES = (UNA, MAJR, VETO)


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
        for d in QS:
            g = [R[(reg, k, d)] for k in GATES]
            m = lambda f: sum(f(y) for y in g) / len(g)
            out[(reg, d)] = {
                "aW": m(lambda y: y["actual_share_W"]),
                "aS": m(lambda y: y["actual_share_S"]),
                "aC": m(lambda y: y["actual_share_C"]),
                "aH": m(lambda y: y["actual_share_H"]),
                "pi000": m(lambda y: y["pi_000"]),
                "pi111": m(lambda y: y["pi_111"]),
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
        "q0_identical_across_regimes": all(len({(R[(rg, g, 0.0)]["E_pi_Phi"], R[(rg, g, 0.0)]["actual_share_S"]) for rg in REGIMES}) == 1 for g in GATES),
        "cm_flag_systems": [[f["regime"], f["gate"], f["x"]] for f in d["full_cm_vs_minimal_cm_differences"]],
        "cm_checked_all": all("full_cm_check" in r for r in d["rows"]),
        "una_pi000_q1": {g: R[(UNA, g, 1.0)]["pi_000"] for g in GATES},
        "empty_q1": {rg: {g: cm_(R[(rg, g, 1.0)], "_empty") for g in GATES} for rg in REGIMES},
        "phi_q1": {rg: {g: R[(rg, g, 1.0)]["E_pi_phi_s"] for g in GATES} for rg in REGIMES},
        "maj_aS_q1_by_gate": {g: R[(MAJR, g, 1.0)]["actual_share_S"] for g in GATES},
        "pwc_q1": {rg: {g: R[(rg, g, 1.0)]["P_W_eq_C"] for g in GATES} for rg in REGIMES},
        "means": {f"{k[0]}@{k[1]}": {kk: round(vv, 6) for kk, vv in v.items()} for k, v in M.items()},
    }


if __name__ == "__main__":
    print(json.dumps(summarize(), indent=2))
