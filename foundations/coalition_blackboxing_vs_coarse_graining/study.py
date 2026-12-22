"""Summarize the Wave 105 coalition blackboxing vs coarse-graining study."""
from __future__ import annotations

import json
import pathlib

HERE = pathlib.Path(__file__).resolve().parent


def load_artifact() -> dict:
    return json.loads((HERE / "results" / "summary.json").read_text(encoding="utf-8"))


def summarize() -> dict:
    d = load_artifact()
    by = {r["architecture"]: r for r in d["rows"]}
    bb_better = ("algorithmacy_mediator_and", "algorithmacy_mediator_maj", "algorithmacy_mediator_w_and_not_c", "two_mediators_xor", "two_mediators_maj")
    return {
        "n_architectures": len(d["rows"]),
        "oracy_literacy_no_macro_winner": all(
            by[a]["TRUE_CG_mass"] == 0.0 and by[a]["TRUE_BB_mass"] == 0.0 for a in ("oracy_ring", "literacy_moderator")
        ),
        "blackbox_beats_coarse_grain_for_conjunctive": all(by[a]["E_pi_best_bb_incl"] > by[a]["E_pi_best_cg_incl"] for a in bb_better),
        "xor_coarse_grain_mass": by["algorithmacy_mediator_xor"]["TRUE_CG_mass"],
        "xor_blackbox_mass": by["algorithmacy_mediator_xor"]["TRUE_BB_mass"],
        "and_ties_hidden_macro_mass_gap": round(
            d["complexes_ties_audit"]["algorithmacy_mediator_and"]["macro_mass_including_ties"]
            - d["complexes_ties_audit"]["algorithmacy_mediator_and"]["complexes_listed_macro_mass"], 6),
        "n_pyphi_bugs": len(d["pyphi_bugs_found"]),
    }


if __name__ == "__main__":
    print(json.dumps(summarize(), indent=2))
