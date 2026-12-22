"""Verify and summarize Findings 51 & 52 (ring-size scaling and dopant-gate universality)."""
from __future__ import annotations

import json
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
RESULTS = HERE / "results"


def load_artifact() -> dict:
    return json.loads((RESULTS / "summary.json").read_text(encoding="utf-8"))


def summarize() -> dict:
    d = load_artifact()
    f51 = {(r["n"], r["d"], r["eps"]): r for r in d["finding_51_ring_size_scaling_n4_to_n6"]}
    f52_m = {(r["gate"], r["eps"]): r for r in d["finding_52_dopant_gate_universality"]["macro_rows"]}
    f52_p = {r["gate"]: r for r in d["finding_52_dopant_gate_universality"]["matching_rows"]}
    return {
        "n_scaling_rows": len(d["finding_51_ring_size_scaling_n4_to_n6"]),
        "d1_beats_d0_all_n_eps": all(
            f51[(n, 1, e)]["E_pi_macro"] > f51[(n, 0, e)]["E_pi_macro"]
            for n in (4, 5, 6) for e in (0.05, 0.10)
        ),
        "de_morgan_errors": d["finding_52_dopant_gate_universality"]["de_morgan_check"],
        "xor_peak_mass_010": f52_m[("XOR", 0.10)]["mass_TRUE_MACRO"],
        "and_tau1_M_in": f52_p["AND"]["matching"]["p0_15_tau1"]["M_in"],
        "or_tau1_M_in": f52_p["OR"]["matching"]["p0_15_tau1"]["M_in"],
        "copy_tau1_M_in": f52_p["COPY"]["matching"]["p0_15_tau1"]["M_in"],
    }


if __name__ == "__main__":
    print(json.dumps(summarize(), indent=2))
