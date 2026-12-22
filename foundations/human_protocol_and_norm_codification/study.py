"""Verify and summarize the Wave 151 human protocol and norm codification study."""
from __future__ import annotations

import json
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
RESULTS = HERE / "results"
GATES = ("LITERACY", "AND", "OR", "XOR", "MAJ")
RS = (0.0, 0.1, 0.25, 0.5, 0.75, 1.0)
REGIMES = ("CONSENSUS_VETO_PROTOCOL", "TURN_TAKING_ALTERNATION", "MAJORITY_CHARTER_RULE")


def load_artifact() -> dict:
    return json.loads((RESULTS / "summary.json").read_text(encoding="utf-8"))


def load_wc() -> dict:
    d = json.loads((RESULTS / "wc_complex_phi.json").read_text(encoding="utf-8"))
    return {(x["regime"], x["gate"], x["r"]): x for x in d["rows"]}


def means() -> dict:
    d = load_artifact()
    wc = load_wc()
    out = {}
    for reg in REGIMES:
        for rv in RS:
            g = [x for x in d["rows"] if x["regime"] == reg and x["r"] == rv]
            m = lambda f: sum(f(x) for x in g) / len(g)
            out[(reg, rv)] = {
                "aS": m(lambda x: x["actual_share_S"]),
                "aH": m(lambda x: x["actual_share_H"]),
                "phi_s": m(lambda x: x["E_pi_phi_s"]),
                "Phi": m(lambda x: x["E_pi_Phi"]),
                "phi_WC": m(lambda x: wc[(reg, x["gate"], rv)]["E_pi_phi_WC"]),
                "TM": m(lambda x: x["mass_TRUE_MACRO_strict"]),
                "WC": m(lambda x: x["complex_mass"].get("WC", 0.0)),
                "S_in": m(lambda x: x["complex_mass"].get("_S_in_some_complex", 0.0)),
            }
    return out


def summarize() -> dict:
    d = load_artifact()
    wc = load_wc()
    R = {(r["regime"], r["gate"], r["r"]): r for r in d["rows"]}
    M = means()
    turn_dom_r = {}
    for g in GATES:
        first = None
        for rv in RS:
            if R[("TURN_TAKING_ALTERNATION", g, rv)]["dominant_complex"][0] in ("WC", "S + WC"):
                first = rv
                break
        turn_dom_r[g] = first
    return {
        "formalism": d["formalism"],
        "n_rows": len(d["rows"]),
        "n_issues": len(d["issues"]),
        "n_warnings": len(d["warnings"]),
        "n_nonfinite": sum(r["n_nonfinite"] for r in d["rows"]),
        "max_stationary_residual": max(r["stationary_residual"] for r in d["rows"]),
        "r0_identical_across_regimes": all(
            len({(r["E_pi_phi_s"], r["actual_share_S"]) for r in d["rows"] if r["r"] == 0.0 and r["gate"] == g}) == 1 for g in GATES),
        "cm_flag_systems": [[f["regime"], f["gate"], f["r"]] for f in d["full_cm_vs_minimal_cm_differences"]],
        "cm_flags_phi_s_unchanged": all(f["max_abs_delta_phi_s"] == 0 for f in d["full_cm_vs_minimal_cm_differences"]),
        "cm_flags_at_r1": [[f["regime"], f["gate"]] for f in d["full_cm_vs_minimal_cm_differences"] if f["r"] == 1.0],
        "consensus_r1": {g: {"TM": R[("CONSENSUS_VETO_PROTOCOL", g, 1.0)]["mass_TRUE_MACRO_strict"],
                            "WC": R[("CONSENSUS_VETO_PROTOCOL", g, 1.0)]["complex_mass"].get("WC", 0.0),
                            "phi_s": R[("CONSENSUS_VETO_PROTOCOL", g, 1.0)]["E_pi_phi_s"],
                            "aH": R[("CONSENSUS_VETO_PROTOCOL", g, 1.0)]["actual_share_H"]} for g in GATES},
        "turn_r1": {g: {"WC": R[("TURN_TAKING_ALTERNATION", g, 1.0)]["complex_mass"].get("WC", 0.0),
                        "S_in": R[("TURN_TAKING_ALTERNATION", g, 1.0)]["complex_mass"].get("_S_in_some_complex", 0.0),
                        "phi_WC": wc[("TURN_TAKING_ALTERNATION", g, 1.0)]["E_pi_phi_WC"],
                        "phi_s": R[("TURN_TAKING_ALTERNATION", g, 1.0)]["E_pi_phi_s"],
                        "Phi": R[("TURN_TAKING_ALTERNATION", g, 1.0)]["E_pi_Phi"]} for g in GATES},
        "turn_WC_mass_all_gates_r075": min(R[("TURN_TAKING_ALTERNATION", g, 0.75)]["complex_mass"].get("WC", 0.0) for g in GATES),
        "turn_first_r_WC_dominant": turn_dom_r,
        "means": {f"{k[0]}@{k[1]}": {kk: round(vv, 6) for kk, vv in v.items()} for k, v in M.items()},
    }


if __name__ == "__main__":
    print(json.dumps(summarize(), indent=2))
