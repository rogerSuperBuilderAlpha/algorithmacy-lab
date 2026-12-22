"""Verify and summarize the Wave 103A External Environment Matching vs Internal Macro Emergence study."""
from __future__ import annotations

import json
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
RESULTS = HERE / "results"


def load_artifact() -> dict:
    return json.loads((RESULTS / "summary.json").read_text(encoding="utf-8"))


def summarize() -> dict:
    d = load_artifact()
    by = {(r["triad"], r["eps"]): r for r in d["rows"]}
    return {
        "n_rows": len(d["rows"]),
        "pareto_005": d["pareto_frontier_eps005"],
        "pareto_010": d["pareto_frontier_eps010"],
        "maj_005_M_corr": by[("algorithmacy_mediator_maj", 0.05)]["M_corr_k2_tau1"],
        "maj_005_Phi_corr": by[("algorithmacy_mediator_maj", 0.05)]["E_Phi_corr_tau1"],
        "veto_005_M_corr": by[("algorithmacy_mediator_veto", 0.05)]["M_corr_k2_tau1"],
        "veto_005_M_bias": by[("algorithmacy_mediator_veto", 0.05)]["M_bias_k2_tau1"],
        "veto_005_phi_corr_lt_iid": (
            by[("algorithmacy_mediator_veto", 0.05)]["E_Phi_corr_tau1"]
            < by[("algorithmacy_mediator_veto", 0.05)]["E_Phi_iid_tau1"]
        ),
        "veto_005_int_pi_TM": by[("algorithmacy_mediator_veto", 0.05)]["internal_mass_TRUE_MACRO"],
        "veto_010_int_pi_TM": by[("algorithmacy_mediator_veto", 0.10)]["internal_mass_TRUE_MACRO"],
        "xor_005_M_corr_pos_and_bias_neg": (
            by[("algorithmacy_mediator_xor", 0.05)]["M_corr_k2_tau1"] > 0.0
            and by[("algorithmacy_mediator_xor", 0.05)]["M_bias_k2_tau1"] < 0.0
        ),
    }


if __name__ == "__main__":
    print(json.dumps(summarize(), indent=2))
