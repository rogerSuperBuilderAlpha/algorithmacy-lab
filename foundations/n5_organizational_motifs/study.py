"""Summarize the Wave 116 n=5 organizational motifs study."""
from __future__ import annotations

import json
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
RESULTS = HERE / "results"


def load_artifact() -> dict:
    return json.loads((RESULTS / "summary.json").read_text(encoding="utf-8"))


def cells() -> dict:
    return {(c["motif"], c["logic"]): c for c in load_artifact()["cells"]}


def summarize() -> dict:
    d = load_artifact()
    c = cells()
    return {
        "n_cells": len(d["cells"]),
        "all_directed_non_isomorphic": d["isomorphism_audit"]["all_directed_non_isomorphic"],
        "max_triadic_largest_mass": max(x["max_complex_size_mass"]["3"] for x in d["cells"]),
        "xor_fusion_mass": {m: c[(m, "XOR")]["max_complex_size_mass"]["5"] for m in d["motifs"]},
        "serial_chain_fusion_mass": {lg: c[("serial_chain_5_closed", lg)]["max_complex_size_mass"]["5"] for lg in ("AND", "MAJ", "XOR")},
        "n_errors": sum(len(x["errors"]) for x in d["cells"]),
    }


if __name__ == "__main__":
    print(json.dumps(summarize(), indent=2))
