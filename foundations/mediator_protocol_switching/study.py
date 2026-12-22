"""Summarize the Wave 118 regime-switching (mediator protocol switching) study."""
from __future__ import annotations

import json
import pathlib

RESULTS = pathlib.Path(__file__).resolve().parent / "results"
PAIRS = ("hybrid_literacy_xor", "consensus_parity_ab", "rotating_veto", "permissive_strict")
P_STAY = (0.5, 0.7, 0.85, 0.95, 0.99)


def load_artifact() -> dict:
    return json.loads((RESULTS / "summary.json").read_text(encoding="utf-8"))


def summarize() -> dict:
    d = load_artifact()
    S = {(r["pair"], r["p_stay"]): r for r in d["systems"]}
    F = d["frozen_p_stay_1_n4"]
    return {
        "n_systems": len(d["systems"]),
        "n_errors": d["audit"]["n_errors"],
        "whole_substrate_phi_s_zero": all(r["E_pi_phi_s"] == 0.0 for r in d["systems"]),
        "n4_complex_mass_zero": all(r["complex_size_mass"].get("4", 0) == 0 for r in d["systems"]),
        "R_alone_main_complex_all_states_at_0.70_0.85": all(
            S[(p, ps)]["complex_membership_mass"] == {"R": 1.0} for p in PAIRS for ps in (0.7, 0.85)
        ),
        "R_never_main_complex_at_0.50": all(S[(p, 0.5)]["P_R_in_main_complex"] == 0.0 for p in PAIRS),
        "P_R_in_MC": {p: [S[(p, ps)]["P_R_in_main_complex"] for ps in P_STAY] for p in PAIRS},
        "R_share_increases_with_persistence": all(
            all(S[(p, a)]["actual_share"]["R"] < S[(p, b)]["actual_share"]["R"] for a, b in zip(P_STAY, P_STAY[1:]))
            for p in PAIRS
        ),
        "R_share": {p: [S[(p, ps)]["actual_share"]["R"] for ps in P_STAY] for p in PAIRS},
        "W_C_shares_symmetric": all(
            abs(r["actual_share"]["W"] - r["actual_share"]["C"]) < 1e-9 for r in d["systems"]
        ),
        "static_veto_W_minus_C_share": round(
            d["static_baselines_n3"]["W_AND_NOT_C"]["actual_share"]["W"]
            - d["static_baselines_n3"]["W_AND_NOT_C"]["actual_share"]["C"], 6),
        "frozen_P_R_in_MC_zero": all(v["mixture"]["P_R_in_main_complex"] == 0.0 for v in F.values()),
        "frozen_two_closed_classes": all(v["mixture"]["n_unit_eigenvalues"] == 2 for v in F.values()),
        "macro_all_ran_within_20s": all(
            r["macro_res"]["ran"] and not r["macro_res"]["timed_out"] and r["macro_res"]["elapsed_s"] <= 20
            for r in d["systems"]
        ),
        "Phi": {p: [S[(p, ps)]["E_pi_Phi"] for ps in P_STAY] for p in PAIRS},
    }


if __name__ == "__main__":
    print(json.dumps(summarize(), indent=2))
