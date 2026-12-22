"""Verify and summarize the Wave 94A Heterogeneous Channel Opacity study."""
from __future__ import annotations

import json
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
RESULTS = HERE / "results"


def load_artifact() -> dict:
    return json.loads((RESULTS / "summary.json").read_text(encoding="utf-8"))


def summarize() -> dict:
    d = load_artifact()
    s_and = d["summaries"]["algorithmacy_mediator_and"]
    s_xor = d["summaries"]["algorithmacy_mediator_xor"]
    s_n5 = d["summaries"]["majority_ring_n5_xor_dopant"]

    xor_h01 = [r for r in d["system2_n3_xor"] if r["eps_H"] == 0.01]
    xor_h01_e_mac = {r["E_pi_macro"] for r in xor_h01}
    xor_h01_pi_tm = {r["mass_TRUE_MACRO"] for r in xor_h01}
    xor_h01_phis = [r["E_pi_big_phi"] for r in sorted(xor_h01, key=lambda r: r["eps_A"])]

    return {
        "n_cells_and": len(d["system1_n3_and"]),
        "n_cells_xor": len(d["system2_n3_xor"]),
        "n_cells_n5": len(d["system3_n5_xor_ring"]),
        "and_ratio_E_macro": s_and["asymmetry_ratios_opaque_over_noisy_human"]["E_pi_macro"],
        "and_ratio_pi_TM": s_and["asymmetry_ratios_opaque_over_noisy_human"]["mass_TRUE_MACRO"],
        "xor_ratio_E_macro": s_xor["asymmetry_ratios_opaque_over_noisy_human"]["E_pi_macro"],
        "xor_ratio_pi_TM": s_xor["asymmetry_ratios_opaque_over_noisy_human"]["mass_TRUE_MACRO"],
        "xor_h01_macro_invariant": len(xor_h01_e_mac) == 1 and len(xor_h01_pi_tm) == 1,
        "xor_h01_big_phi_strictly_decreasing": all(
            xor_h01_phis[i] > xor_h01_phis[i + 1] for i in range(len(xor_h01_phis) - 1)
        ),
        "n5_ratio_E_macro": s_n5["asymmetry_ratios_opaque_over_noisy_human"]["E_pi_macro"],
        "n5_ratio_pi_TM": s_n5["asymmetry_ratios_opaque_over_noisy_human"]["mass_TRUE_MACRO"],
        "n5_all_zero_micro": all(r["E_pi_micro"] == 0.0 for r in d["system3_n5_xor_ring"]),
        "peaks": {
            "and_E_macro": s_and["peak_E_pi_macro"],
            "xor_E_macro": s_xor["peak_E_pi_macro"],
            "n5_E_macro": s_n5["peak_E_pi_macro"],
        },
    }


if __name__ == "__main__":
    print(json.dumps(summarize(), indent=2))
