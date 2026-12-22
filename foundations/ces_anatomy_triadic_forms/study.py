"""Summarize the Wave 114 CES anatomy study."""
from __future__ import annotations

import json
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
RESULTS = HERE / "results"


def load_artifact() -> dict:
    return json.loads((RESULTS / "summary.json").read_text(encoding="utf-8"))


def summarize() -> dict:
    d = load_artifact()
    a = {r["label"]: r for r in d["part_a"]}
    b = {(r["gate"], r["alpha"]): r for r in d["part_b"]}
    return {
        "n_part_a": len(d["part_a"]),
        "n_part_b": len(d["part_b"]),
        "audit": d["accounting_audit"],
        "oracy_order1_frac": a["oracy_ring"]["order_spectrum"]["1"]["frac_phi_d"],
        "literacy_s_anchored": a["literacy_moderator"]["s_anchored_frac_phi_d"],
        "maj_relation_frac": a["MAJ"]["frac_phi_r"],
        "xor_relation_frac": a["XOR"]["frac_phi_r"],
        "xor_order2_frac_alpha1": b[("XOR", 1.0)]["order_spectrum"]["2"]["frac_phi_d"],
        "xor_order3_peak_mid": max(b[("XOR", x)]["order_spectrum"]["3"]["frac_phi_d"] for x in (0.25, 0.5, 0.75)),
    }


if __name__ == "__main__":
    print(json.dumps(summarize(), indent=2))
