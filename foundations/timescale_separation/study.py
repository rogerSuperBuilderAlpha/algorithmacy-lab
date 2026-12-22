"""Verify and summarize the Wave 121 timescale separation study."""
from __future__ import annotations

import json
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
RESULTS = HERE / "results"


def load_artifact() -> dict:
    return json.loads((RESULTS / "summary.json").read_text(encoding="utf-8"))


def summarize() -> dict:
    d = load_artifact()
    R = {(r["triad"], r["regime"][0], r["tau"]): r for r in d["rows"]}
    return {
        "formalism": d["formalism"],
        "n_rows": len(d["rows"]),
        "n_issues": len(d["issues"]),
        "tau0_consistent": d["tau0_consistent_across_regimes"],
        "all_TM_zero_at_tau_095": all(r["mass_TRUE_MACRO_strict"] == 0.0 for r in d["rows"] if r["tau"] == 0.95),
        "alpha_S_falls_in_A": all(R[(t, "A", 0.95)]["actual_share_S"] < R[(t, "A", 0.0)]["actual_share_S"] for t in ("ORACY", "LITERACY", "AND", "XOR", "MAJ", "W_AND_NOT_C")),
        "alpha_S_rises_in_B_except_literacy": all(R[(t, "B", 0.95)]["actual_share_S"] > R[(t, "B", 0.0)]["actual_share_S"] for t in ("ORACY", "AND", "XOR", "MAJ", "W_AND_NOT_C")),
        "literacy_B_noop": all(R[("LITERACY", "B", tau)]["E_pi_Phi"] == R[("LITERACY", "B", 0.0)]["E_pi_Phi"] for tau in (0.25, 0.5, 0.75, 0.9, 0.95)),
        "xor_A_TM_collapses_at_025": R[("XOR", "A", 0.25)]["mass_TRUE_MACRO_strict"] < 0.1 < R[("XOR", "A", 0.0)]["mass_TRUE_MACRO_strict"],
        "oracy_resonance_phi_s_at_025": all(R[("ORACY", g, 0.25)]["E_pi_phi_s"] > R[("ORACY", g, 0.0)]["E_pi_phi_s"] for g in "ABC"),
        "literacy_inertia_creates_TM": R[("LITERACY", "A", 0.5)]["mass_TRUE_MACRO_strict"] > 0.3,
        "n_full_cm_differences": len(d["full_cm_vs_minimal_cm_differences"]),
    }


if __name__ == "__main__":
    print(json.dumps(summarize(), indent=2))
