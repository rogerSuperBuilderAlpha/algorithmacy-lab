"""Verify and summarize the Wave 90 Oracy/Literacy/Algorithmacy macro emergence & actual causation study."""
from __future__ import annotations

import json
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
RESULTS = HERE / "results"


def load_artifact() -> dict:
    return json.loads((RESULTS / "summary.json").read_text(encoding="utf-8"))


def summarize() -> dict:
    d = load_artifact()
    by3 = {(r["archetype"], r["eps"]): r for r in d["part_a_n3_spectrum"]}
    by5 = {(r["firm"], r["eps"]): r for r in d["part_b_n5_firms"]}
    return {
        "n3_rows": len(d["part_a_n3_spectrum"]),
        "n5_rows": len(d["part_b_n5_firms"]),
        "oracy_and_literacy_zero_macro": all(
            by3[(a, e)]["n_TRUE_MACRO"] == 0
            for a in ("oracy_direct_dyad", "literacy_moderated_dyad")
            for e in (0.02, 0.05, 0.10, 0.15)
        ),
        "literacy_exceeds_and_mediator_actual_share": (
            by3[("literacy_moderated_dyad", 0.05)]["mediator_actual_share"]
            > by3[("algorithmacy_mediator_and", 0.05)]["mediator_actual_share"]
        ),
        "xor_triad_peak_mass_002": by3[("algorithmacy_mediator_xor", 0.02)]["mass_TRUE_MACRO"],
        "n5_xor_firm_peak_mass_005": by5[("shared_mediator_hub_xor", 0.05)]["mass_TRUE_MACRO"],
        "n5_indep_dyads_zero_macro": all(by5[("independent_dyads_observer", e)]["n_TRUE_MACRO"] == 0 for e in (0.05, 0.10, 0.15)),
    }


if __name__ == "__main__":
    print(json.dumps(summarize(), indent=2))
