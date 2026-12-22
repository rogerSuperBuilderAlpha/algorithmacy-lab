"""Verify and summarize the Wave 111 Byzantine defection study."""
from __future__ import annotations

import json
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
RESULTS = HERE / "results"


def load_artifact() -> dict:
    return json.loads((RESULTS / "summary.json").read_text(encoding="utf-8"))


def summarize() -> dict:
    d = load_artifact()
    S = {(r["triad"], r["beta_C"]): r for r in d["single_defection"]}
    M = {(r["triad"], r["beta_W"]): r for r in d["mutual_defection"]}
    meds = ("AND", "OR", "MAJ", "XOR", "W_AND_NOT_C", "NAND")
    beta05_edges_cut = all(
        "S->C" not in r["cm_edges"] for r in d["single_defection"] if r["beta_C"] == 0.5
    ) and all("S->C" not in r["cm_edges"] and "S->W" not in r["cm_edges"] for r in d["mutual_defection"] if r["beta_W"] == 0.5)
    return {
        "formalism": d["formalism"],
        "n_single": len(d["single_defection"]),
        "n_mutual": len(d["mutual_defection"]),
        "n_issues": len(d["issues"]),
        "single_contrarian_amplifies_consensus": all(
            S[(t, 1.0)]["mass_TRUE_MACRO_strict"] > S[(t, 0.0)]["mass_TRUE_MACRO_strict"] for t in ("AND", "OR", "MAJ", "NAND")
        ),
        "single_contrarian_reduces_asymmetric": S[("W_AND_NOT_C", 1.0)]["mass_TRUE_MACRO_strict"] < S[("W_AND_NOT_C", 0.0)]["mass_TRUE_MACRO_strict"],
        "xor_single_partial_defection_zero": all(S[("XOR", b)]["mass_TRUE_MACRO_strict"] == 0.0 for b in (0.25, 0.5, 0.75)),
        "mutual_ignoring_zero_all_mediators": all(M[(t, 0.5)]["mass_TRUE_MACRO_tie_incl"] == 0.0 for t in meds),
        "mutual_contrarian_restores_xor": abs(M[("XOR", 1.0)]["mass_TRUE_MACRO_strict"] - M[("XOR", 0.0)]["mass_TRUE_MACRO_strict"]) < 1e-9,
        "beta_half_minimal_cm_cuts_decoupled_edges": beta05_edges_cut,
        "actual_shares_sum_to_one": all(
            abs(r["actual_share_W"] + r["actual_share_S"] + r["actual_share_C"] - 1.0) < 2e-3
            for r in d["single_defection"] + d["mutual_defection"] if "actual_share_W" in r
        ),
    }


if __name__ == "__main__":
    print(json.dumps(summarize(), indent=2))
