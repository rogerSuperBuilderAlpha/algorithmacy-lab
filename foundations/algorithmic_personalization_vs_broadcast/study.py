"""Summarize the Wave 149 algorithmic personalization vs broadcast study."""
from __future__ import annotations

import json
import pathlib

RESULTS = pathlib.Path(__file__).resolve().parent / "results"


def load_artifact() -> dict:
    return json.loads((RESULTS / "summary.json").read_text(encoding="utf-8"))


def summarize() -> dict:
    d = load_artifact()
    sw = d["questions"]["sweeps"]
    return {
        "n_systems": len(d["systems"]),
        "n_errors": d["audit"]["n_errors"],
        "n_nonfinite": d["audit"]["n_nonfinite"],
        "echo_gamma1_both_echo": {g: sw["ECHO_PERSONALIZATION"][g]["split_echo_dyads_both"][-1] for g in d["gates"]},
        "cross_gamma1_full4": {g: sw["CROSS_SURVEILLANCE"][g]["full4"][-1] for g in d["gates"]},
        "backbone_gamma1_full4": {g: sw["SHARED_BACKBONE_WRAPPER"][g]["full4"][-1] for g in d["gates"]},
        "echo_gamma_star_majority": {g: sw["ECHO_PERSONALIZATION"][g]["gamma_star_both_echo_majority"] for g in d["gates"]},
        "max_mass_WC_is_a_complex": d["questions"]["q3_human_dyad"]["max_mass_WC_is_a_complex"],
        "alignment_gamma1": sorted({r["P_pi_W_eq_C"] for r in d["systems"] if r["gamma"] == 1.0}),
        "backbone_MAJ_Phi": sw["SHARED_BACKBONE_WRAPPER"]["MAJ"]["Phi"],
        "cm_differences": sum(c["any_difference"] for c in d["cm_check_gamma1"]),
    }


if __name__ == "__main__":
    print(json.dumps(summarize(), indent=2))
