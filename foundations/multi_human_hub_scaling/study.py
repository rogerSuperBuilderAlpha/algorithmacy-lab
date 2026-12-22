"""Verify and summarize the Wave 125 multi-human hub scaling study."""
from __future__ import annotations

import json
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
RESULTS = HERE / "results"


def load_artifact() -> dict:
    return json.loads((RESULTS / "summary.json").read_text(encoding="utf-8"))


def summarize() -> dict:
    d = load_artifact()
    R = {(r["topology"], r["n"], r["rule"]): r for r in d["rows"]}
    return {
        "formalism": d["formalism"],
        "n_rows": len(d["rows"]),
        "n_star": sum(r["topology"] == "star" for r in d["rows"]),
        "n_ring": sum(r["topology"] == "ring" for r in d["rows"]),
        "n_errors": len(d["errors"]),
        "xor_star_full_complex_above_75pct": all(R[("star", n, "XOR")]["mass_full_n_complex"] > 0.75 for n in (3, 4, 5, 6)),
        "maj_star_no_full_complex_n_ge_4": all(R[("star", n, "MAJ")]["mass_full_n_complex"] == 0.0 for n in (4, 5, 6)),
        "ring_n4_and_human_triad_dominates": R[("ring", 4, "AND")]["partition_mass_top"][0][0] == "H1H2H3",
        "ring_excludes_S_more_than_star_n5_and": R[("ring", 5, "AND")]["mass_S_in_some_complex"] < R[("star", 5, "AND")]["mass_S_in_some_complex"],
        "star_and_phi_grows_n3_to_n5": R[("star", 5, "AND")]["E_pi_Phi"] > R[("star", 3, "AND")]["E_pi_Phi"],
        "star_xor_phi_shrinks_n3_to_n5": R[("star", 5, "XOR")]["E_pi_Phi"] < R[("star", 3, "XOR")]["E_pi_Phi"],
    }


if __name__ == "__main__":
    print(json.dumps(summarize(), indent=2))

