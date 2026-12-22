"""Summarize the Wave 104 directed feedback reciprocity study from results/summary.json."""
from __future__ import annotations

import json
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
RESULTS = HERE / "results"


def load_artifact() -> dict:
    return json.loads((RESULTS / "summary.json").read_text(encoding="utf-8"))


def summarize() -> dict:
    d = load_artifact()
    sym = {(r["gate"], r["gamma_W"]): r for r in d["symmetric_dial"]}
    asym = {(r["gate"], r["gamma_W"], r["gamma_C"]): r for r in d["asymmetric"]}
    return {
        "n_symmetric": len(d["symmetric_dial"]),
        "n_asymmetric": len(d["asymmetric"]),
        "feedforward_phi_zero": all(sym[(g, 0.0)]["E_pi_Phi"] == 0.0 for g in ("AND", "OR", "XOR", "W_AND_NOT_C")),
        "and_tm_g01": sym[("AND", 0.1)]["mass_TRUE_MACRO"],
        "and_tm_g1": sym[("AND", 1.0)]["mass_TRUE_MACRO"],
        "xor_tm_mid": [sym[("XOR", g)]["mass_TRUE_MACRO"] for g in (0.5, 0.75, 0.9)],
        "xor_tm_g1": sym[("XOR", 1.0)]["mass_TRUE_MACRO"],
        "and_onesided_unit": asym[("AND", 1.0, 0.0)]["dominant_macro_unit"],
        "xor_onesided_tm": asym[("XOR", 1.0, 0.0)]["mass_TRUE_MACRO"],
        "veto_w_tm": asym[("W_AND_NOT_C", 1.0, 0.0)]["mass_TRUE_MACRO"],
        "veto_c_tm": asym[("W_AND_NOT_C", 0.0, 1.0)]["mass_TRUE_MACRO"],
        "xor_onesided_phi": [asym[("XOR", 1.0, 0.0)]["E_pi_Phi"], asym[("XOR", 0.0, 1.0)]["E_pi_Phi"]],
        "actual_errors": sum(a["n_account_errors"] for a in d["actual_causation_audit"]),
    }


if __name__ == "__main__":
    print(json.dumps(summarize(), indent=2))
