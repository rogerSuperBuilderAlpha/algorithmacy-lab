"""Verify and summarize the Wave 158 temporal delay and asynchronous latency study."""
from __future__ import annotations

import json
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
RESULTS = HERE / "results"
GATES = ("LITERACY", "AND", "OR", "XOR", "MAJ")
QS = (0.0, 0.25, 0.5, 0.75, 1.0)
AI, HFL, FAST = "AI_LAG_BUFFER", "HUMAN_FEEDBACK_LAG", "FAST_AI_VS_SLOW_HUMAN_CHANNEL"
REGIMES = (AI, HFL, FAST)


def load_artifact() -> dict:
    return json.loads((RESULTS / "summary.json").read_text(encoding="utf-8"))


def index() -> dict:
    return {(r["regime"], r["gate"], r["x"]): r for r in load_artifact()["rows"]}


def cm_(reg, g, q, key) -> float:
    return index()[(reg, g, q)]["complex_mass"].get(key, 0.0)


def means() -> dict:
    R = index()
    out = {}
    for reg in REGIMES:
        for q in QS:
            g = [R[(reg, k, q)] for k in GATES]
            m = lambda f: sum(f(y) for y in g) / len(g)
            out[(reg, q)] = {
                "aW": m(lambda y: y["actual_share_W"]),
                "aS": m(lambda y: y["actual_share_S"]),
                "aD": m(lambda y: y["actual_share_D"]),
                "aC": m(lambda y: y["actual_share_C"]),
                "aH": m(lambda y: y["actual_share_H"]),
                "phi_s": m(lambda y: y["E_pi_phi_s"]),
                "Phi": m(lambda y: y["E_pi_Phi"]),
                "TM": m(lambda y: y["mass_TRUE_MACRO_strict"]),
                "WDC": m(lambda y: y["complex_mass"].get("WDC", 0.0)),
                "WSDC": m(lambda y: y["complex_mass"].get("WSDC", 0.0)),
                "SC": m(lambda y: y["complex_mass"].get("SC", 0.0)),
                "S_in": m(lambda y: y["complex_mass"].get("_S_in_some_complex", 0.0)),
            }
    return out


def summarize() -> dict:
    d = load_artifact()
    R = index()
    tm = lambda reg, g, q: R[(reg, g, q)]["mass_TRUE_MACRO_strict"]
    return {
        "formalism": d["formalism"],
        "n_rows": len(d["rows"]),
        "n_issues": len(d["issues"]),
        "n_warnings": len(d["warnings"]),
        "n_nonfinite": sum(r["n_nonfinite"] for r in d["rows"]),
        "max_stationary_residual": max(r["stationary_residual"] for r in d["rows"]),
        "q0_identical_HFL_FAST": all((R[(HFL, g, 0.0)]["E_pi_phi_s"], R[(HFL, g, 0.0)]["actual_share_S"]) == (R[(FAST, g, 0.0)]["E_pi_phi_s"], R[(FAST, g, 0.0)]["actual_share_S"]) for g in GATES),
        "cm_flag_systems": [[f["regime"], f["gate"], f["x"]] for f in d["full_cm_vs_minimal_cm_differences"]],
        "cm_flags_phi_s_unchanged": all(f["max_abs_delta_phi_s"] == 0 for f in d["full_cm_vs_minimal_cm_differences"]),
        "SD_complex_max": max(r["complex_mass"].get("SD", 0.0) for r in d["rows"]),
        "WC_complex_max": max(r["complex_mass"].get("WC", 0.0) for r in d["rows"]),
        "ai_TM": {g: {q: tm(AI, g, q) for q in QS} for g in GATES},
        "hfl_TM": {g: {q: tm(HFL, g, q) for q in QS} for g in GATES},
        "fast_TM_q1": {g: tm(FAST, g, 1.0) for g in GATES},
        "fast_WDC": {q: {g: cm_(FAST, g, q, "WDC") for g in GATES} for q in QS},
        "fast_CG_q1": {g: R[(FAST, g, 1.0)]["CG_star"] for g in GATES},
        "means": {f"{k[0]}@{k[1]}": {kk: round(vv, 6) for kk, vv in v.items()} for k, v in means().items()},
    }


if __name__ == "__main__":
    print(json.dumps(summarize(), indent=2))
