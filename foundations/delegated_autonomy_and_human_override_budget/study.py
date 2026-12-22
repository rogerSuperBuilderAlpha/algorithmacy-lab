"""Verify and summarize the Wave 154 delegated autonomy and human override budget study."""
from __future__ import annotations

import json
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
RESULTS = HERE / "results"
GATES = ("LITERACY", "AND", "OR", "XOR", "MAJ")
US = (0.0, 0.1, 0.25, 0.5, 0.75, 1.0)
HOTL, ASYM, VETO = "HUMAN_ON_THE_LOOP_OVERRIDE", "ASYMMETRIC_SINGLE_APPROVER", "VETO_ONLY_OVERRIDE"
REGIMES = (HOTL, ASYM, VETO)


def load_artifact() -> dict:
    return json.loads((RESULTS / "summary.json").read_text(encoding="utf-8"))


def index() -> dict:
    return {(r["regime"], r["gate"], r["u"]): r for r in load_artifact()["rows"]}


def means() -> dict:
    R = index()
    out = {}
    for reg in REGIMES:
        for u in US:
            g = [R[(reg, x, u)] for x in GATES]
            m = lambda f: sum(f(x) for x in g) / len(g)
            out[(reg, u)] = {
                "aW": m(lambda x: x["actual_share_W"]),
                "aS": m(lambda x: x["actual_share_S"]),
                "aC": m(lambda x: x["actual_share_C"]),
                "aH": m(lambda x: x["actual_share_H"]),
                "phi_s": m(lambda x: x["E_pi_phi_s"]),
                "Phi": m(lambda x: x["E_pi_Phi"]),
                "phi_WC": m(lambda x: x["E_pi_phi_WC"]),
                "TM": m(lambda x: x["mass_TRUE_MACRO_strict"]),
                "WC": m(lambda x: x["complex_mass"].get("WC", 0.0)),
                "SC": m(lambda x: x["complex_mass"].get("SC", 0.0)),
                "WS": m(lambda x: x["complex_mass"].get("WS", 0.0)),
                "S_in": m(lambda x: x["complex_mass"].get("_S_in_some_complex", 0.0)),
                "empty": m(lambda x: x["complex_mass"].get("_empty", 0.0)),
            }
    return out


def summarize() -> dict:
    d = load_artifact()
    R = index()
    M = means()
    # Q1: smallest grid u at which strict TM is 0 in every gate and mean alpha_H > 0.5 (and stays so for larger u)
    ustar = None
    for i, u in enumerate(US):
        if all(all(R[(HOTL, gg, uu)]["mass_TRUE_MACRO_strict"] == 0.0 for gg in GATES) and M[(HOTL, uu)]["aH"] > 0.5 for uu in US[i:]):
            ustar = u
            break
    return {
        "formalism": d["formalism"],
        "n_rows": len(d["rows"]),
        "n_issues": len(d["issues"]),
        "n_warnings": len(d["warnings"]),
        "n_nonfinite": sum(r["n_nonfinite"] for r in d["rows"]),
        "max_stationary_residual": max(r["stationary_residual"] for r in d["rows"]),
        "u0_identical_across_regimes": all(
            len({(R[(reg, g, 0.0)]["E_pi_phi_s"], R[(reg, g, 0.0)]["actual_share_S"]) for reg in REGIMES}) == 1 for g in GATES),
        "cm_flag_systems": [[f["regime"], f["gate"], f["u"]] for f in d["full_cm_vs_minimal_cm_differences"]],
        "cm_flags_phi_s_unchanged": all(f["max_abs_delta_phi_s"] == 0 for f in d["full_cm_vs_minimal_cm_differences"]),
        "q1_ustar": ustar,
        "hotl_min_aH": min(R[(HOTL, g, u)]["actual_share_H"] for g in GATES for u in US),
        "hotl_TM_by_u": {u: {g: R[(HOTL, g, u)]["mass_TRUE_MACRO_strict"] for g in GATES} for u in US},
        "hotl_u1": {g: {"WC": R[(HOTL, g, 1.0)]["complex_mass"].get("WC", 0.0), "phi_s": R[(HOTL, g, 1.0)]["E_pi_phi_s"],
                       "aH": R[(HOTL, g, 1.0)]["actual_share_H"]} for g in GATES},
        "asym_WC_max": max(R[(ASYM, g, u)]["complex_mass"].get("WC", 0.0) for g in GATES for u in US),
        "asym_u1": {g: {"aW": R[(ASYM, g, 1.0)]["actual_share_W"], "aC": R[(ASYM, g, 1.0)]["actual_share_C"],
                       "TM": R[(ASYM, g, 1.0)]["mass_TRUE_MACRO_strict"]} for g in GATES},
        "asym_literacy_TM_min_u_pos": min(R[(ASYM, "LITERACY", u)]["mass_TRUE_MACRO_strict"] for u in US[1:]),
        "veto_WC_max": max(R[(VETO, g, u)]["complex_mass"].get("WC", 0.0) for g in GATES for u in US),
        "veto_TM": {g: {u: R[(VETO, g, u)]["mass_TRUE_MACRO_strict"] for u in US} for g in GATES},
        "veto_u1": {g: {"TM": R[(VETO, g, 1.0)]["mass_TRUE_MACRO_strict"], "aS": R[(VETO, g, 1.0)]["actual_share_S"],
                       "aH": R[(VETO, g, 1.0)]["actual_share_H"], "Phi": R[(VETO, g, 1.0)]["E_pi_Phi"],
                       "empty": R[(VETO, g, 1.0)]["complex_mass"].get("_empty", 0.0)} for g in GATES},
        "means": {f"{k[0]}@{k[1]}": {kk: round(vv, 6) for kk, vv in v.items()} for k, v in M.items()},
    }


if __name__ == "__main__":
    print(json.dumps(summarize(), indent=2))
