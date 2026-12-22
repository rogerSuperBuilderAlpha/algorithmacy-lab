"""Summarize the Wave 127 adversarial prompt injection study."""
from __future__ import annotations

import json
import pathlib

RESULTS = pathlib.Path(__file__).resolve().parent / "results"


def load_artifact() -> dict:
    return json.loads((RESULTS / "summary.json").read_text(encoding="utf-8"))


def summarize() -> dict:
    d = load_artifact()
    S = {(r["vector"], r["gate"], r["p_inj"]): r for r in d["systems"]}
    gates, ps = d["gates"], d["p_inj"]
    stealth = d["stealth"]
    missed = [(c["vector"], c["gate"], c["p_inj"]) for c in stealth["stealth_cells"] if not c["detected"]]
    return {
        "n_systems": len(d["systems"]),
        "n_errors": d["audit"]["n_errors"],
        "n_nonfinite": d["audit"]["n_nonfinite"],
        "p_W_eq_C_constant": len({r["P_pi_W_eq_C"] for r in d["systems"]}) == 1,
        "A_equals_B_for": [g for g in gates if all(S[("A", g, p)]["tpm"] == S[("B", g, p)]["tpm"] for p in ps)],
        "vector_A_full_override_identical": len({json.dumps(S[("A", g, 1.0)]["tpm"]) for g in gates}) == 1,
        "vector_C_half_coinflip_identical": len({json.dumps(S[("C", g, 0.5)]["tpm"]) for g in gates}) == 1,
        "vector_C_half_Phi_zero": all(S[("C", g, 0.5)]["E_pi_Phi"] == 0.0 for g in gates),
        "n_stealth": stealth["n_stealth"],
        "n_stealth_detected": stealth["n_stealth_detected"],
        "stealth_missed": missed,
        "maj_A_marginal_invariant": all(S[("A", "MAJ", p)]["P_pi_S1"] == 0.5 for p in ps),
        "maj_C_marginal_invariant": all(S[("C", "MAJ", p)]["P_pi_S1"] == 0.5 for p in ps),
        "asymmetry_monotone_A": all(
            all(S[("A", g, a)]["human_asymmetry_index"] <= S[("A", g, b)]["human_asymmetry_index"] + 1e-12 for a, b in zip(ps, ps[1:]))
            for g in gates),
        "vector_C_symmetric_humans": all(abs(S[("C", g, p)]["human_asymmetry_index"]) < 1e-9 for g in ("AND", "XOR", "MAJ") for p in ps),
    }


if __name__ == "__main__":
    print(json.dumps(summarize(), indent=2))
