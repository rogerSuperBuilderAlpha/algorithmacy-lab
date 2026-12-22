"""Verify and summarize the Wave 215 AI escalation fatigue and alarm desensitization study."""
from __future__ import annotations

import json
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
RESULTS = HERE / "results"
GATES = ("AND", "OR", "XOR", "XNOR", "MAJORITY")
ES = (0.0, 0.2, 0.4, 0.6, 0.8, 1.0)
REGIMES = ("false_alarm_flooding", "selective_operator_burnout", "calibrated_alert_throttling")
CATS = ("FULL", "PURE_AI", "HUMAN_ONLY", "MIXED", "EMPTY")


def load_artifact() -> dict:
    return json.loads((RESULTS / "summary.json").read_text(encoding="utf-8"))


def present(s: dict, nm: str) -> float:
    return sum(x["pi"] for x in s["states"] if any(c["nodes"] == nm for c in x["complexes"]))


def summarize() -> dict:
    d = load_artifact()
    R = {(s["arch"], s["gate"], s["value"]): s for s in d["systems"]}
    means, per_gate = {}, {}
    for reg in REGIMES:
        for e in ES:
            rows = [R[(reg, g, e)] for g in GATES]
            m = lambda f: round(sum(f(y) for y in rows) / len(rows), 6)
            means[f"{reg}@{e}"] = {
                "align": m(lambda y: y["alignment_P_W_eq_C"]),
                "aW": m(lambda y: y["alpha"]["W"]), "aS": m(lambda y: y["alpha"]["S"]),
                "aC": m(lambda y: y["alpha"]["C"]), "aH": m(lambda y: y["alpha_H"]),
                "phi_s": m(lambda y: y["E_pi_phi_s"]), "Phi": m(lambda y: y["E_pi_Phi"]),
                **{c.lower(): m(lambda y, c=c: y["complex_support"][c]) for c in CATS},
                "wc": m(lambda y: present(y, "W+C")), "wsc": m(lambda y: present(y, "W+S+C")),
                "ws": m(lambda y: present(y, "W+S")), "sc": m(lambda y: present(y, "S+C")), "w": m(lambda y: present(y, "W")), "c": m(lambda y: present(y, "C")),
            }
        for g in GATES:
            per_gate[f"{reg}:{g}"] = {str(e): {
                "align": R[(reg, g, e)]["alignment_P_W_eq_C"],
                "aW": R[(reg, g, e)]["alpha"]["W"], "aS": R[(reg, g, e)]["alpha"]["S"],
                "aC": R[(reg, g, e)]["alpha"]["C"], "aH": R[(reg, g, e)]["alpha_H"],
                "phi_s": R[(reg, g, e)]["E_pi_phi_s"],
                **{c.lower(): R[(reg, g, e)]["complex_support"][c] for c in CATS},
                "tpm": R[(reg, g, e)]["tpm"]} for e in ES}
    e0_identical = all(R[(REGIMES[0], g, 0.0)]["tpm"] == R[(reg, g, 0.0)]["tpm"] for reg in REGIMES for g in GATES)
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
        "n_cm_differing": cm["n_differing"],
        "cm_flags": [[r["arch"], r["gate"], r["value"], r["diffs"]] for r in cm["rows"] if r["differs"]],
        "e0_identical_across_regimes": e0_identical,
        "means": means,
        "per_gate": per_gate,
    }


if __name__ == "__main__":
    print(json.dumps(summarize(), indent=2))
