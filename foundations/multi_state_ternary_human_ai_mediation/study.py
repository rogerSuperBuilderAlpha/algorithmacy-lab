"""Verify and summarize the Wave 161 multi-state ternary human-AI mediation study."""
from __future__ import annotations

import json
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
RESULTS = HERE / "results"
TGATES = ("TERNARY_AVERAGE", "TERNARY_CONSENSUS_ABSTAIN", "TERNARY_MOD3_PARITY", "TERNARY_MAJORITY_WITH_SELF")
COUNTERPART = {"TERNARY_AVERAGE": "LITERACY", "TERNARY_CONSENSUS_ABSTAIN": "AND",
               "TERNARY_MOD3_PARITY": "XOR", "TERNARY_MAJORITY_WITH_SELF": "MAJ"}
MS = (0.0, 0.25, 0.5, 0.75, 1.0)


def load_artifact() -> dict:
    return json.loads((RESULTS / "summary.json").read_text(encoding="utf-8"))


def summarize() -> dict:
    d = load_artifact()
    R = {(r["kind"], r["gate"], r["m"]): r for r in d["rows"]}
    means = {}
    for kind, gates in (("ternary", TGATES), ("binary", tuple(COUNTERPART[g] for g in TGATES))):
        for mv in MS:
            g = [R[(kind, x, mv)] for x in gates]
            m = lambda f: round(sum(f(x) for x in g) / len(g), 6)
            means[f"{kind}@{mv}"] = {"aS": m(lambda x: x["actual_share_S"]), "phi_s": m(lambda x: x["E_pi_phi_s"]),
                                     "Phi": m(lambda x: x["E_pi_Phi"]), "full": m(lambda x: x["full_complex_mass"])}
    per_gate = {}
    for tg in TGATES:
        for kind, g in (("ternary", tg), ("binary", COUNTERPART[tg])):
            per_gate[f"{kind}:{g}"] = {str(mv): {"aS": R[(kind, g, mv)]["actual_share_S"],
                                                "phi_s": R[(kind, g, mv)]["E_pi_phi_s"],
                                                "Phi": R[(kind, g, mv)]["E_pi_Phi"],
                                                "full": R[(kind, g, mv)]["full_complex_mass"],
                                                "none": R[(kind, g, mv)]["complex_mass"].get("_empty", 0.0),
                                                "TM": R[(kind, g, mv)]["mass_TRUE_MACRO_strict"]} for mv in MS}
    return {
        "formalism": d["formalism"],
        "n_rows": len(d["rows"]),
        "n_ternary": sum(r["kind"] == "ternary" for r in d["rows"]),
        "n_binary": sum(r["kind"] == "binary" for r in d["rows"]),
        "n_issues": len(d["issues"]),
        "n_warnings": len(d["warnings"]),
        "n_nonfinite": sum(r["n_nonfinite"] for r in d["rows"]),
        "max_stationary_residual": max(r["stationary_residual"] for r in d["rows"]),
        "ternary_states_all_27": all(r["n_states"] == 27 for r in d["rows"] if r["kind"] == "ternary"),
        "binary_states_all_8": all(r["n_states"] == 8 for r in d["rows"] if r["kind"] == "binary"),
        "ternary_macro_unsupported": all((not r["macro_supported"]) and "must be binary" in (r["macro_error"] or "")
                                         for r in d["rows"] if r["kind"] == "ternary"),
        "ternary_true_macro_none": all(r["mass_TRUE_MACRO_strict"] is None for r in d["rows"] if r["kind"] == "ternary"),
        "cm_flags": [[f["kind"], f["gate"], f["m"]] for f in d["full_cm_vs_minimal_cm_differences"]],
        "cm_flags_phi_s_unchanged": all(f["max_abs_delta_phi_s"] == 0 for f in d["full_cm_vs_minimal_cm_differences"]),
        "means": means,
        "per_gate": per_gate,
    }


if __name__ == "__main__":
    print(json.dumps(summarize(), indent=2))
