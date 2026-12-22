"""Verify and summarize the Wave 91 Literacy -> Algorithmacy continuous transition dial."""
from __future__ import annotations

import json
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
RESULTS = HERE / "results"


def load_artifact() -> dict:
    return json.loads((RESULTS / "summary.json").read_text(encoding="utf-8"))


def summarize() -> dict:
    d = load_artifact()
    rows = d["n3_dial_rows"]
    by_ga = {(r["gate"], r["alpha"]): r for r in rows}
    return {
        "n3_dial_rows": len(rows),
        "n5_firm_rows": len(d["n5_firm_dial_rows"]),
        "onset_brackets": d["true_macro_onset_brackets"],
        "xor_jump_bracket": d.get("xor_first_order_jump_bracket"),
        "xor_a070_mass": by_ga[("XOR", 0.7)]["mass_TRUE_MACRO"],
        "maj_a095_mass": by_ga[("MAJ", 0.95)]["mass_TRUE_MACRO"],
        "and_s_share_drop": round(by_ga[("AND", 0.0)]["mediator_actual_share"] - by_ga[("AND", 1.0)]["mediator_actual_share"], 4),
    }


if __name__ == "__main__":
    print(json.dumps(summarize(), indent=2))
