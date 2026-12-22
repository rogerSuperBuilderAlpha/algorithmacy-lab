"""Summarize the Wave 131 temporal coarse-graining (multi-step horizon) study."""
from __future__ import annotations

import json
import pathlib

RESULTS = pathlib.Path(__file__).resolve().parent / "results"


def load_artifact() -> dict:
    return json.loads((RESULTS / "summary.json").read_text(encoding="utf-8"))


def summarize() -> dict:
    d = load_artifact()
    S = {(r["triad"], r["k"]): r for r in d["systems"]}
    ks = d["k"]
    tests = d["tests"]
    nci = [r["nonci_substrate_test"] for r in d["systems"] if "nonci_substrate_test" in r]
    return {
        "n_systems": len(d["systems"]),
        "n_errors": d["audit"]["n_errors"],
        "n_nonfinite": d["audit"]["n_nonfinite"],
        "max_pi_Tk_vs_pi_T1": d["audit"]["max_pi_Tk_vs_pi_T1"],
        "k1_D_CI_zero": all(abs(S[(t, 1)]["D_CI"]) < 1e-12 for t in d["triads"]),
        "temporal_emergence_phi_s": [t for t in d["triads"] if tests[t]["temporal_emergence_phi_s"]],
        "temporal_emergence_Phi": [t for t in d["triads"] if tests[t]["temporal_emergence_Phi"]],
        "and_or_same_phi_s_and_TM": all(
            all(S[("AND", k)][m] == S[("OR", k)][m] for m in ("E_pi_phi_s", "mass_TRUE_MACRO_strict"))
            for k in ks),
        "xor_collapsed_from_k3": all(S[("XOR", k)]["E_pi_Phi"] == 0.0 and S[("XOR", k)]["EI_Tk"] < 1e-12 for k in (3, 4, 5, 8)),
        "w_and_not_c_collapsed_from_k3": all(S[("W_AND_NOT_C", k)]["E_pi_Phi"] == 0.0 for k in (3, 4, 5, 8)),
        "even_k_phi_s_zero_mediators": all(S[(t, k)]["E_pi_phi_s"] == 0.0 for t in ("AND", "OR", "XOR", "MAJ", "NAND") for k in (2, 4, 8)),
        "oracy_conditionally_independent_all_k": all(S[("ORACY", k)]["nonCI_max_abs_Tk_minus_ci"] < 1e-9 for k in ks),
        "literacy_tm_only_at_k5": [k for k in ks if S[("LITERACY", k)]["mass_TRUE_MACRO_strict"] > 0],
        "nonci_default_rejected": sum(1 for t in nci if t["default"].startswith("ConditionallyDependentError")),
        "nonci_override_silent_factorized": sum(
            1 for t in nci if t.get("override") == "accepted" and not t.get("override_warnings") and t.get("stored_tpm_type") == "FactoredTPM"),
    }


if __name__ == "__main__":
    print(json.dumps(summarize(), indent=2))
