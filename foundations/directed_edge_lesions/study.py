"""Verify and summarize the Wave 119 directed-edge lesions study."""
from __future__ import annotations

import json
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
RESULTS = HERE / "results"


def load_artifact() -> dict:
    return json.loads((RESULTS / "summary.json").read_text(encoding="utf-8"))


def summarize() -> dict:
    d = load_artifact()
    R = {(r["triad"], r["condition"]): r for r in d["rows"]}
    singles = [r for r in d["rows"] if r["condition"].startswith("cut_")]
    return {
        "formalism": d["formalism"],
        "n_rows": len(d["rows"]),
        "n_issues": len(d["issues"]),
        "triads": sorted({r["triad"] for r in d["rows"]}),
        "all_single_cuts_zero_phi_s": all(r["E_pi_phi_s"] == 0.0 for r in singles),
        "and_input_cut_raises_TM_to_100": R[("AND", "cut_W->S")]["mass_TRUE_MACRO_strict"] == 1.0,
        "maj_input_cut_raises_TM_to_100": R[("MAJ", "cut_C->S")]["mass_TRUE_MACRO_strict"] == 1.0,
        "literacy_output_cut_creates_TM": R[("LITERACY", "intact")]["mass_TRUE_MACRO_strict"] == 0.0
        and R[("LITERACY", "cut_S->W")]["mass_TRUE_MACRO_strict"] == 0.5,
        "xor_any_single_cut_eliminates_TM": all(r["mass_TRUE_MACRO_strict"] == 0.0 for r in singles if r["triad"] == "XOR"),
        "oracy_any_single_cut_eliminates_TM": all(r["mass_TRUE_MACRO_strict"] == 0.0 for r in singles if r["triad"] == "ORACY"),
        "xor_mirror_phi_gap": round(R[("XOR", "cut_S->C")]["E_pi_Phi"] - R[("XOR", "cut_S->W")]["E_pi_Phi"], 4),
        "n_full_cm_differences": len(d["full_cm_vs_minimal_cm_differences"]),
    }


if __name__ == "__main__":
    print(json.dumps(summarize(), indent=2))
