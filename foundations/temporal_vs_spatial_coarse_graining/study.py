"""Verify and summarize the Wave 100 Spatial vs. Temporal Coarse-Graining Duality study."""
from __future__ import annotations

import json
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
RESULTS = HERE / "results"


def load_artifact() -> dict:
    return json.loads((RESULTS / "summary.json").read_text(encoding="utf-8"))


def summarize() -> dict:
    d = load_artifact()
    by = {(r["architecture"], r["eps"], r["tau"]): r for r in d["rows"]}
    opt = {(o["architecture"], o["eps"]): o for o in d["optimal_cadence_summary"]}

    return {
        "n_rows": len(d["rows"]),
        "oracy_zero_ci_all_tau": all(
            by[("oracy_direct_dyad", 0.05, t)]["ci_residual_max_abs"] == 0.0 for t in (1, 2, 3, 4, 5)
        ),
        "bipartite_even_cadence_decoupling": all(
            by[(arch, 0.05, t)]["E_pi_micro"] == 0.0
            for arch in ("algorithmacy_mediator_and", "algorithmacy_mediator_maj", "algorithmacy_mediator_xor")
            for t in (2, 4)
        ),
        "and_005_temporal_emergence_ratio": opt[("algorithmacy_mediator_and", 0.05)]["temporal_emergence_ratio_micro"],
        "maj_005_temporal_emergence_ratio": opt[("algorithmacy_mediator_maj", 0.05)]["temporal_emergence_ratio_micro"],
        "xor_005_deadbeat_collapse_tau_ge_3": all(
            by[("algorithmacy_mediator_xor", 0.05, t)]["E_pi_macro"] == 0.0
            and by[("algorithmacy_mediator_xor", 0.05, t)]["E_pi_CES_Phi"] == 0.0
            for t in (3, 4, 5)
        ),
        "xor_d1_n5_peak_macro_tau": opt[("XOR_d1_majority_ring_n5", 0.05)]["tau_star_macro"],
        "sbs_vs_sbn_silent_marginalization_diff": d["api_audit"]["sbs_vs_sbn_tpm_diff_under_validate_ci_false"],
    }


if __name__ == "__main__":
    print(json.dumps(summarize(), indent=2))
