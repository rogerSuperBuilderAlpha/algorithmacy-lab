"""Verify and summarize the Wave 96 Shock Transients & Spectral Mixing Times study."""
from __future__ import annotations

import json
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
RESULTS = HERE / "results"


def load_artifact() -> dict:
    return json.loads((RESULTS / "summary.json").read_text(encoding="utf-8"))


def summarize() -> dict:
    d = load_artifact()
    by_a = {r["name"]: r for r in d["family_a_n3"]}
    by_b = {(r["name"], r["eps"]): r for r in d["family_b_n5"]}

    tau_005 = [by_b[(nm, 0.05)]["tau_mix"] for nm in ("XOR_d0", "AND_d1", "XOR_d1", "XOR_d3_spl", "XOR_d5")]
    tau_010 = [by_b[(nm, 0.10)]["tau_mix"] for nm in ("XOR_d0", "AND_d1", "XOR_d1", "XOR_d3_spl", "XOR_d5")]

    return {
        "n_family_a": len(d["family_a_n3"]),
        "n_family_b": len(d["family_b_n5"]),
        "xor_triad_deadbeat_gap": by_a["algorithmacy_mediator_xor"]["spectral_gap"],
        "xor_triad_t95_000": by_a["algorithmacy_mediator_xor"]["shocks"]["all_zero"]["t95"],
        "and_triad_overshoot_tge1": by_a["algorithmacy_mediator_and"]["best_shock_tge1_overshoot"],
        "ring_tau_monotone_005": all(tau_005[i] > tau_005[i + 1] for i in range(len(tau_005) - 1)),
        "ring_tau_monotone_010": all(tau_010[i] > tau_010[i + 1] for i in range(len(tau_010) - 1)),
        "ring_tau_collapse_ratio_005": round(tau_005[0] / tau_005[-1], 2),
        "and_d1_005_overshoot_tge1": by_b[("AND_d1", 0.05)]["best_shock_tge1_overshoot"],
        "xor_d3_spl_005_peak_tge1": by_b[("XOR_d3_spl", 0.05)]["best_shock_tge1_peak_M_TM"],
        "n_dynamics_audit_cases": len(d["pyphi_dynamics_audit"]["cases"]),
        "n_pyphi_bugs_found": len(d["pyphi_dynamics_audit"]["bugs_found"]),
    }


if __name__ == "__main__":
    print(json.dumps(summarize(), indent=2))
