"""Verify and summarize the Wave 133 platform competition study."""
from __future__ import annotations

import json
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
RESULTS = HERE / "results"


def load_artifact() -> dict:
    return json.loads((RESULTS / "summary.json").read_text(encoding="utf-8"))


def summarize() -> dict:
    d = load_artifact()
    R = {(r["matchup"], r["market"], r["q"]): r for r in d["rows"]}
    ms = list(dict.fromkeys(r["matchup"] for r in d["rows"]))
    mult = {m: {"phi_q1": R[(m, "MULTI_HOMING", 1.0)]["E_pi_phi_s"], "phi_q05": R[(m, "MULTI_HOMING", 0.5)]["E_pi_phi_s"],
                "ai_q1": R[(m, "MULTI_HOMING", 1.0)]["actual_share_AI"], "ai_q05": R[(m, "MULTI_HOMING", 0.5)]["actual_share_AI"]}
            for m in ms}
    polar = {m: {"align": R[(m, "POLARIZED_SILOS", 1.0)]["P_human_alignment_W_eq_C"],
                 "full4": R[(m, "POLARIZED_SILOS", 1.0)]["complex_mass"]["full4"],
                 "dyad": R[(m, "POLARIZED_SILOS", 1.0)]["complex_mass"]["dyad"]} for m in ms}
    fine = d["fine_sweep_XOR_vs_PASSIVE_MULTI_HOMING"]
    xor_dom = [q for q, mm in fine if mm["tS1"] > mm["full4"] and mm["full4"] == 0]
    return {
        "formalism": d["formalism"],
        "n_rows": len(d["rows"]),
        "n_issues": len(d["issues"]),
        "max_stationary_residual": max(r["stationary_residual"] for r in d["rows"]),
        "pure_AI_complex_mass_max": max(r["complex_mass"]["pure_AI_S1S2"] for r in d["rows"]),
        "cm_flag_systems": [[f["matchup"], f["market"], f["q"]] for f in d["full_cm_vs_minimal_cm_differences"]],
        "cm_flags_only_phi_s_zero": all(f["max_abs_delta_phi_s"] == 0 for f in d["full_cm_vs_minimal_cm_differences"]),
        "multi_homing_phi_increases_all": all(v["phi_q05"] > v["phi_q1"] for v in mult.values()),
        "multi_homing_ai_share_increases_all": all(v["ai_q05"] > v["ai_q1"] for v in mult.values()),
        "multi_homing": mult,
        "polarized": polar,
        "xor_dominance_min_q_in_fine_sweep": min(xor_dom),
    }


if __name__ == "__main__":
    print(json.dumps(summarize(), indent=2))
