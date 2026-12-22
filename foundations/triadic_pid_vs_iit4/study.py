"""Summarize the Wave 108 PID / O-information / TE vs IIT 4.0 study."""
from __future__ import annotations

import json
import pathlib

HERE = pathlib.Path(__file__).resolve().parent


def load_artifact() -> dict:
    return json.loads((HERE / "results" / "summary.json").read_text(encoding="utf-8"))


def summarize() -> dict:
    d = load_artifact()
    a = {r["gate"]: r for r in d["part_a_16_gates"]}
    b = {(r["gate"], r["alpha"]): r for r in d["part_b_dial"]}
    c = d["correlations"]
    return {
        "n_gates": len(d["part_a_16_gates"]),
        "n_dial_rows": len(d["part_b_dial"]),
        "omega_zero_all_gates": all(abs(r["O_information"]) < 1e-9 for r in d["part_a_16_gates"]),
        "spearman_synergy_micro": c["PID_synergy"]["E_pi_phi_micro"]["spearman"],
        "spearman_synergy_tm": c["PID_synergy"]["pi_TM_valid_systems"]["spearman"],
        "spearman_te_tm": c["TE_WC_to_S"]["pi_TM_valid_systems"]["spearman"],
        "proj_vs_not_phi_gap": round(a["PROJ_W"]["E_pi_CES_Phi"] - a["NOT_W"]["E_pi_CES_Phi"], 6),
        "xor_tm_jump_025_050": round(b[("XOR", 0.5)]["pi_TM_valid_systems"] - b[("XOR", 0.25)]["pi_TM_valid_systems"], 6),
        "wandnotc_tm_jump_025_050": round(b[("W_AND_NOT_C", 0.5)]["pi_TM_valid_systems"] - b[("W_AND_NOT_C", 0.25)]["pi_TM_valid_systems"], 6),
        "literacy_tm_alpha0": b[("AND", 0.0)]["pi_TM_valid_systems"],
    }


if __name__ == "__main__":
    print(json.dumps(summarize(), indent=2))
