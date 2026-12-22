"""Summarize the Wave 109 n=4 organizational motif catalog."""
from __future__ import annotations

import json
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
RESULTS = HERE / "results"


def load_artifact() -> dict:
    return json.loads((RESULTS / "summary.json").read_text(encoding="utf-8"))


def summarize() -> dict:
    d = load_artifact()
    cells = {(c["motif"], c["logic"]): c for c in d["cells"]}
    keys = ("E_pi_micro", "E_pi_Phi", "mass_TRUE_MACRO", "micro_complex_size_mass")
    iso_pairs = [
        (("dual_mediators_parallel", lg), ("ring_4_bidirectional", lg)) for lg in ("AND", "MAJ", "XOR")
    ] + [
        (("hierarchical_tree_3level", lg), ("feedforward_diamond_with_return", lg)) for lg in ("AND", "MAJ", "XOR")
    ]
    triadic = sorted(f"{m}/{lg}" for (m, lg), c in cells.items() if c["micro_complex_size_mass"]["3"] > 0.01)
    return {
        "n_cells": len(d["cells"]),
        "errors": sum(len(c["errors"]) for c in d["cells"]),
        "iso_pairs_identical": all(all(cells[a][k] == cells[b][k] for k in keys) for a, b in iso_pairs),
        "triadic_cells": triadic,
        "xor_n4_mass_min": min(c["micro_complex_size_mass"]["4"] for c in d["cells"] if c["logic"] == "XOR"),
        "maj_phi_explosion": cells[("complete_k4_all_to_all", "MAJ")]["E_pi_Phi"],
        "serial_tm": cells[("serial_chain_closed", "AND")]["mass_TRUE_MACRO"],
    }


if __name__ == "__main__":
    print(json.dumps(summarize(), indent=2))
