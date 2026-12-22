"""Summarize the Wave 113 algorithmic drift / model collapse study."""
from __future__ import annotations

import json
import pathlib

RESULTS = pathlib.Path(__file__).resolve().parent / "results"


def load_artifact() -> dict:
    return json.loads((RESULTS / "summary.json").read_text(encoding="utf-8"))


def summarize() -> dict:
    d = load_artifact()
    P = {(r["gate"], r["alpha_self"]): r for r in d["part_a_positive"]}
    N = {(r["gate"], r["alpha_self"]): r for r in d["part_b_negative"]}
    gates = ("AND", "OR", "MAJ", "XOR", "W_AND_NOT_C", "NAND")
    lim = [D[(g, 1.0)] for D in (P, N) for g in gates]
    keys = ("E_pi_micro", "E_pi_big_phi", "E_pi_macro", "mass_TRUE_MACRO_strict")
    return {
        "n_positive": len(d["part_a_positive"]),
        "n_negative": len(d["part_b_negative"]),
        "n_errors": d["audit"]["n_errors"],
        "limit_all_identical": all(all(r[k] == lim[0][k] for k in keys) for r in lim),
        "limit_pi_TM": lim[0]["mass_TRUE_MACRO_strict"],
        "limit_S_share": lim[0]["actual_share"]["S"],
        "S_share_increases_positive": all(
            P[(g, 0.0)]["actual_share"]["S"] < P[(g, 0.5)]["actual_share"]["S"] < P[(g, 1.0)]["actual_share"]["S"] for g in gates
        ),
        "xor_pos_pi_TM": {a: P[("XOR", a)]["mass_TRUE_MACRO_strict"] for a in (0.0, 0.5, 0.75)},
        "maj_neg_pi_TM": {a: N[("MAJ", a)]["mass_TRUE_MACRO_strict"] for a in (0.0, 0.5, 0.75)},
        "and_or_pos_identical_after_drift": all(
            P[("AND", a)]["E_pi_big_phi"] == P[("OR", a)]["E_pi_big_phi"] for a in (0.1, 0.25, 0.5, 0.75, 0.9)
        ),
    }


if __name__ == "__main__":
    print(json.dumps(summarize(), indent=2))
