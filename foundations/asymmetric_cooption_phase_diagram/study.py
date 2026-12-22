"""Verify and summarize the Wave 92 Asymmetric Cooption & Power-Imbalance Phase Diagram study."""
from __future__ import annotations

import json
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
RESULTS = HERE / "results"


def load_artifact() -> dict:
    return json.loads((RESULTS / "summary.json").read_text(encoding="utf-8"))


def summarize() -> dict:
    d = load_artifact()
    rows = d["rows"]
    by = {(r["gate"], r["alpha_W"], r["alpha_C"]): r for r in rows}

    unilateral_rows = [r for r in rows if r["alpha_W"] == 0.0 or r["alpha_C"] == 0.0]
    and_rows = [r for r in rows if r["gate"] == "AND"]
    xor_rows = [r for r in rows if r["gate"] == "XOR"]

    return {
        "n_rows": len(rows),
        "n_and": len(and_rows),
        "n_xor": len(xor_rows),
        "max_mirror_symmetry_error": d["max_mirror_symmetry_error"],
        "unilateral_zero_micro_and_zero_triadic_macro": all(
            r["E_pi_phi_s_micro"] == 0.0 and r["macro_triad_WSC_mass"] == 0.0
            for r in unilateral_rows
        ),
        "employer_mid_capture_100pct_macro_dyad_SC": (
            by[("AND", 0.0, 0.5)]["dominant_complex_regime"] == "macro_dyad_SC"
            and by[("AND", 0.0, 0.5)]["pi_TM"] == 1.0
        ),
        "employer_full_capture_micro_dyad_SC": (
            by[("AND", 0.0, 1.0)]["dominant_complex_regime"] == "micro_dyad_SC"
            and by[("AND", 0.0, 1.0)]["pi_TM"] == 0.0
        ),
        "and_offdiag_peak_pi_TM": by[("AND", 0.75, 1.0)]["pi_TM"],
        "and_diag_11_pi_TM": by[("AND", 1.0, 1.0)]["pi_TM"],
        "xor_offdiag_peak_triad_mass": by[("XOR", 0.5, 1.0)]["macro_triad_WSC_mass"],
        "xor_diag_11_triad_mass": by[("XOR", 1.0, 1.0)]["macro_triad_WSC_mass"],
        "employer_full_capture_actual_shift_pp": round(
            by[("AND", 0.0, 1.0)]["actual_C_pct"] - by[("AND", 0.0, 1.0)]["actual_W_pct"], 2
        ),
    }


if __name__ == "__main__":
    print(json.dumps(summarize(), indent=2))
