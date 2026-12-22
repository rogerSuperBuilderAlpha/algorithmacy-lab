"""Summarize the Wave 139 human rebellion threshold study."""
from __future__ import annotations

import json
import pathlib

RESULTS = pathlib.Path(__file__).resolve().parent / "results"


def load_artifact() -> dict:
    return json.loads((RESULTS / "summary.json").read_text(encoding="utf-8"))


def summarize() -> dict:
    d = load_artifact()
    q1 = d["questions"]["q1_unilateral_vs_collective"]
    q2 = d["questions"]["q2_contrarian_paradox"]
    S = {(r["gate"], r["mode"], r["d"]): r for r in d["systems"]}
    return {
        "n_systems": len(d["systems"]),
        "n_errors": d["audit"]["n_errors"],
        "n_nonfinite": d["audit"]["n_nonfinite"],
        "d_star_unilateral": {g: q1[g]["UNILATERAL_SELF_HOLD"]["d_star_TM_strict_zero"] for g in q1},
        "d_star_collective": {g: q1[g]["COLLECTIVE_PEER_PIVOT"]["d_star_TM_strict_zero"] for g in q1},
        "collective_d1_TM_zero_all": all(S[(g, "COLLECTIVE_PEER_PIVOT", 1.0)]["mass_TRUE_MACRO_strict"] == 0.0 for g in d["gates"]),
        "contrarian_strict_TM_d0_d1": {g: (q2[g]["mass_TRUE_MACRO_strict"][0], q2[g]["mass_TRUE_MACRO_strict"][-1]) for g in q2},
        "contrarian_Phi_lower_at_d1_all": all(q2[g]["E_pi_Phi"][-1] < q2[g]["E_pi_Phi"][0] for g in q2),
        "contrarian_dip_TM_at_half_all": all(q2[g]["dip_at_d_0.5"]["TM_strict"] for g in q2),
        "baseline_matches_prior": (
            S[("AND", "UNILATERAL_SELF_HOLD", 0.0)]["E_pi_Phi"] == 4.123011
            and S[("XOR", "UNILATERAL_SELF_HOLD", 0.0)]["E_pi_phi_s"] == 0.200912
            and S[("MAJ", "UNILATERAL_SELF_HOLD", 0.0)]["E_pi_Phi"] == 13.60165
        ),
    }


if __name__ == "__main__":
    print(json.dumps(summarize(), indent=2))
