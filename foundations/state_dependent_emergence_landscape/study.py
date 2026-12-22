"""Summarize the Wave 117 state-by-state emergence landscape study."""
from __future__ import annotations

import json
import pathlib

HERE = pathlib.Path(__file__).resolve().parent


def load_artifact() -> dict:
    return json.loads((HERE / "results" / "summary.json").read_text(encoding="utf-8"))


def summarize() -> dict:
    d = load_artifact()
    a = d["aggregate"]
    w = a["within_system"]
    sw = a["coarse_graining_switching"]
    return {
        "n_states": len(d["states"]),
        "n_systems": len(w),
        "n_tm_states": a["n_tm_states_144"],
        "pooled_spearman_pi_tm": a["all_144"]["pi_vs_tm_valid"]["spearman"],
        "and_spearman_pi_tm": w["AND"]["pi_vs_tm_valid"]["spearman"],
        "xor_spearman_pi_tm": w["XOR"]["pi_vs_tm_valid"]["spearman"],
        "xor_tm_mass": w["XOR"]["pi_mass_tm_valid"],
        "and_tm_mass": w["AND"]["pi_mass_tm_valid"],
        "consensus_fraction_tm": a["semantics_16_gates"]["human_consensus"]["fraction_tm"],
        "disagreement_fraction_tm": a["semantics_16_gates"]["human_disagreement"]["fraction_tm"],
        "n_switching_systems": sum(1 for s in sw.values() if s["switches_within_triad"]),
        "xor_switches": sw["XOR"]["switches_within_triad"],
        "self_S_share_spearman_tm": a["actual_causation"]["actual_self"]["S_share_vs_tm_valid"]["spearman"],
        "self_accounts_defined": a["actual_causation"]["actual_self"]["n_defined"],
    }


if __name__ == "__main__":
    print(json.dumps(summarize(), indent=2))
