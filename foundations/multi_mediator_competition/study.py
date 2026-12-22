"""Verify and summarize the Wave 93 multi-mediator competition & n=5 chains study."""
from __future__ import annotations

import json
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
RESULTS = HERE / "results"


def load_artifact() -> dict:
    return json.loads((RESULTS / "summary.json").read_text(encoding="utf-8"))


def summarize() -> dict:
    d = load_artifact()
    by_key = {(r["architecture"], r["eps"]): r for r in d["rows"]}

    n4_archs = (
        "dual_mediators_independent",
        "dual_mediators_cooperative_maj",
        "dual_mediators_adversarial_xor",
        "dual_mediators_asymmetric_and_xor",
    )
    tm_rank_005 = sorted(
        n4_archs,
        key=lambda a: by_key[(a, 0.05)]["mass_TRUE_MACRO"],
        reverse=True,
    )
    phi_rank_005 = sorted(
        n4_archs,
        key=lambda a: by_key[(a, 0.05)]["E_pi_big_phi"],
        reverse=True,
    )

    return {
        "n_rows": len(d["rows"]),
        "formalism": d["formalism"],
        "n4_tm_ranking_005": tm_rank_005,
        "n4_big_phi_ranking_005": phi_rank_005,
        "adversarial_xor_tm_005": by_key[("dual_mediators_adversarial_xor", 0.05)]["mass_TRUE_MACRO"],
        "cooperative_maj_tm_005": by_key[("dual_mediators_cooperative_maj", 0.05)]["mass_TRUE_MACRO"],
        "independent_and_tm_005": by_key[("dual_mediators_independent", 0.05)]["mass_TRUE_MACRO"],
        "asymmetric_and_xor_goldilocks_peak": (
            by_key[("dual_mediators_asymmetric_and_xor", 0.10)]["mass_TRUE_MACRO"]
            > by_key[("dual_mediators_asymmetric_and_xor", 0.05)]["mass_TRUE_MACRO"]
            and by_key[("dual_mediators_asymmetric_and_xor", 0.10)]["mass_TRUE_MACRO"]
            > by_key[("dual_mediators_asymmetric_and_xor", 0.15)]["mass_TRUE_MACRO"]
        ),
        "pareto_inversion_adversarial_vs_cooperative": (
            by_key[("dual_mediators_adversarial_xor", 0.05)]["mass_TRUE_MACRO"]
            > by_key[("dual_mediators_cooperative_maj", 0.05)]["mass_TRUE_MACRO"]
            and by_key[("dual_mediators_cooperative_maj", 0.05)]["E_pi_big_phi"]
            > by_key[("dual_mediators_adversarial_xor", 0.05)]["E_pi_big_phi"]
        ),
        "n5_chain_tm_005": by_key[("mediated_chain_n5", 0.05)]["mass_TRUE_MACRO"],
        "n5_ring_tm_005": by_key[("alternating_triadic_ring_n5", 0.05)]["mass_TRUE_MACRO"],
        "n5_ring_big_phi_005": by_key[("alternating_triadic_ring_n5", 0.05)]["E_pi_big_phi"],
        "n5_chain_big_phi_005": by_key[("mediated_chain_n5", 0.05)]["E_pi_big_phi"],
        "n5_ring_over_chain_big_phi_ratio": round(
            by_key[("alternating_triadic_ring_n5", 0.05)]["E_pi_big_phi"]
            / by_key[("mediated_chain_n5", 0.05)]["E_pi_big_phi"],
            2,
        ),
    }


if __name__ == "__main__":
    print(json.dumps(summarize(), indent=2))
