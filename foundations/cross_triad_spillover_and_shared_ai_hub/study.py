"""Verify and summarize the Wave 163 cross-triad spillover and shared AI hub study."""
from __future__ import annotations

import json
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
RESULTS = HERE / "results"
GATES = ("LITERACY", "AND", "OR", "XOR", "MAJ")
PS = (0.0, 0.33, 0.67, 1.0)
SHARED, SILO, EXT = "SHARED_MODEL_CROSS_TRAINING", "SILOED_TEAM_VS_SHARED_AI_BRIDGE", "EXTERNAL_CAPTURE_VIA_SHARED_HUB"
REGIMES = (SHARED, SILO, EXT)


def load_artifact() -> dict:
    return json.loads((RESULTS / "summary.json").read_text(encoding="utf-8"))


def index() -> dict:
    return {(r["regime"], r["gate"], r["x"]): r for r in load_artifact()["rows"]}


def means() -> dict:
    R = index()
    out = {}
    for reg in REGIMES:
        for p in PS:
            g = [R[(reg, k, p)] for k in GATES]
            m = lambda f: sum(f(y) for y in g) / len(g)
            out[(reg, p)] = {
                "aW1": m(lambda y: y["actual_share_W1"]),
                "aC1": m(lambda y: y["actual_share_C1"]),
                "aS": m(lambda y: y["actual_share_S"]),
                "aW2": m(lambda y: y["actual_share_W2"]),
                "a_int": m(lambda y: y["actual_share_internal"]),
                "P_W1C1": m(lambda y: y["P_W1_eq_C1"]),
                "P_W1W2": m(lambda y: y["P_W1_eq_W2"]),
                "phi_s": m(lambda y: y["E_pi_phi_s"]),
                "Phi": m(lambda y: y["E_pi_Phi"]),
                "TM": m(lambda y: y["mass_TRUE_MACRO_strict"]),
                "W1C1": m(lambda y: y["complex_mass"].get("W1C1", 0.0)),
                "W1C1S": m(lambda y: y["complex_mass"].get("W1C1S", 0.0)),
                "SW2": m(lambda y: y["complex_mass"].get("SW2", 0.0)),
                "FULL": m(lambda y: y["complex_mass"].get("W1C1SW2", 0.0)),
            }
    return out


def summarize() -> dict:
    d = load_artifact()
    R = index()
    c = lambda reg, g, p, k: R[(reg, g, p)]["complex_mass"].get(k, 0.0)
    return {
        "formalism": d["formalism"],
        "n_rows": len(d["rows"]),
        "n_issues": len(d["issues"]),
        "n_warnings": len(d["warnings"]),
        "n_nonfinite": sum(r["n_nonfinite"] for r in d["rows"]),
        "max_stationary_residual": max(r["stationary_residual"] for r in d["rows"]),
        "p0_identical_SHARED_SILO": all((R[(SHARED, g, 0.0)]["E_pi_Phi"], R[(SHARED, g, 0.0)]["actual_share_S"]) == (R[(SILO, g, 0.0)]["E_pi_Phi"], R[(SILO, g, 0.0)]["actual_share_S"]) for g in GATES),
        "cm_flag_systems": [[f["regime"], f["gate"], f["x"]] for f in d["full_cm_vs_minimal_cm_differences"]],
        "cm_flags_phi_s_unchanged": all(f["max_abs_delta_phi_s"] == 0 for f in d["full_cm_vs_minimal_cm_differences"]),
        "shared_W1C1": {p: {g: c(SHARED, g, p, "W1C1") for g in GATES} for p in PS},
        "shared_FULL": {p: {g: c(SHARED, g, p, "W1C1SW2") for g in GATES} for p in PS},
        "silo_W1C1": {p: {g: c(SILO, g, p, "W1C1") for g in GATES} for p in PS},
        "ext_p1_identical_gates": len({(R[(EXT, g, 1.0)]["E_pi_Phi"], R[(EXT, g, 1.0)]["actual_share_W2"]) for g in GATES}) == 1,
        "ext_P_W1C1": {g: [R[(EXT, g, p)]["P_W1_eq_C1"] for p in PS] for g in GATES},
        "means": {f"{k[0]}@{k[1]}": {kk: round(vv, 6) for kk, vv in v.items()} for k, v in means().items()},
    }


if __name__ == "__main__":
    print(json.dumps(summarize(), indent=2))
