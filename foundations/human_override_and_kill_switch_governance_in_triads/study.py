"""Verify and summarize the Wave 196 human override and kill-switch governance study."""
from __future__ import annotations

import json
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
RESULTS = HERE / "results"
GATES = ("AND", "OR", "XOR", "XNOR", "MAJORITY")
VS = (0.0, 0.2, 0.4, 0.6, 0.8, 1.0)
REGIMES = ("unanimous_human_veto", "unilateral_kill_switch", "mutual_veto_gate")
NAMED = ("W+S+C", "W+C", "W+S", "S+C", "W", "S", "C")


def load_artifact() -> dict:
    return json.loads((RESULTS / "summary.json").read_text(encoding="utf-8"))


def present(s: dict, nm: str) -> float:
    return sum(x["pi"] for x in s["states"] if any(c["nodes"] == nm for c in x["complexes"]))


def summarize() -> dict:
    d = load_artifact()
    R = {(s["arch"], s["gate"], s["value"]): s for s in d["systems"]}
    means, per_gate = {}, {}
    for reg in REGIMES:
        for v in VS:
            rows = [R[(reg, g, v)] for g in GATES]
            m = lambda f: round(sum(f(y) for y in rows) / len(rows), 6)
            means[f"{reg}@{v}"] = {
                "align": m(lambda y: y["alignment_P_W_eq_C"]),
                "aW": m(lambda y: y["alpha"]["W"]), "aS": m(lambda y: y["alpha"]["S"]),
                "aC": m(lambda y: y["alpha"]["C"]), "aH": m(lambda y: y["alpha_H"]),
                "phi_s": m(lambda y: y["E_pi_phi_s"]), "Phi": m(lambda y: y["E_pi_Phi"]),
                **{nm.replace("+", "").lower(): m(lambda y, nm=nm: present(y, nm)) for nm in NAMED},
                "empty": m(lambda y: y["complex_support"]["EMPTY"]),
            }
        for g in GATES:
            per_gate[f"{reg}:{g}"] = {str(v): {
                "align": R[(reg, g, v)]["alignment_P_W_eq_C"],
                "aW": R[(reg, g, v)]["alpha"]["W"], "aS": R[(reg, g, v)]["alpha"]["S"],
                "aC": R[(reg, g, v)]["alpha"]["C"], "aH": R[(reg, g, v)]["alpha_H"],
                "phi_s": R[(reg, g, v)]["E_pi_phi_s"], "Phi": R[(reg, g, v)]["E_pi_Phi"],
                **{nm.replace("+", "").lower(): round(present(R[(reg, g, v)], nm), 6) for nm in NAMED},
                "empty": R[(reg, g, v)]["complex_support"]["EMPTY"],
                "dom": R[(reg, g, v)]["dominant_complex_set"],
                "tpm": R[(reg, g, v)]["tpm"]} for v in VS}
    v0_identical = all(R[(REGIMES[0], g, 0.0)]["tpm"] == R[(reg, g, 0.0)]["tpm"] for reg in REGIMES for g in GATES)
    au = d["pyphi_audit"]
    cm = au["cm_sensitivity"]
    return {
        "formalism": d["formalism"],
        "pyphi_version": d["pyphi_version"],
        "n_rows": len(d["systems"]),
        "n_errors": au["n_errors"],
        "n_warnings": len(au["warnings"]),
        "n_nonunique_stationary": len(au["systems_with_nonunique_stationary"]),
        "max_stationary_residual": au["max_stationary_residual"],
        "n_cm_checked": cm["n_checked"],
        "cm_flags": [[r["arch"], r["gate"], r["value"], r["diffs"]] for r in cm["rows"] if r["differs"]],
        "v0_identical_across_regimes": v0_identical,
        "means": means,
        "per_gate": per_gate,
    }


if __name__ == "__main__":
    print(json.dumps(summarize(), indent=2))
