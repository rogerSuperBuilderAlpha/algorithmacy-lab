"""Verify and summarize the Wave 102 algorithmic memory & self-loop persistence study."""
from __future__ import annotations

import json
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
RESULTS = HERE / "results"


def load_artifact() -> dict:
    return json.loads((RESULTS / "summary.json").read_text(encoding="utf-8"))


def summarize() -> dict:
    d = load_artifact()
    by_a = {(r["gate"], r["eps"]): r for r in d["part_a_discrete_gates"]}
    by_b = {(r["base_gate"], r["p_keep"]): r for r in d["part_b_persistence_dial"]}

    s_monotonic = {}
    for bg in ("AND", "XOR", "W_AND_NOT_C"):
        shares = [by_b[(bg, pk)]["mediator_actual_share"] for pk in (0.0, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9)]
        s_monotonic[bg] = all(shares[i] <= shares[i + 1] for i in range(len(shares) - 1))

    return {
        "n_part_a_rows": len(d["part_a_discrete_gates"]),
        "n_part_b_rows": len(d["part_b_persistence_dial"]),
        "formalism": d["formalism"],
        "parity3_rescues_xor_at_010": (
            by_a[("stateless_xor", 0.10)]["mass_TRUE_MACRO"] == 0.0
            and by_a[("stateful_parity_3", 0.10)]["mass_TRUE_MACRO"] > 0.80
        ),
        "veto_memory_peak_mass_002": by_a[("stateful_veto_memory", 0.02)]["mass_TRUE_MACRO"],
        "xor_cliff_060_to_070": (
            by_b[("XOR", 0.6)]["mass_TRUE_MACRO"] > 0.70
            and by_b[("XOR", 0.7)]["mass_TRUE_MACRO"] < 0.10
        ),
        "veto_cliff_050_to_060": (
            by_b[("W_AND_NOT_C", 0.5)]["mass_TRUE_MACRO"] > 0.80
            and by_b[("W_AND_NOT_C", 0.6)]["mass_TRUE_MACRO"] < 0.10
        ),
        "all_zero_tm_at_090": all(by_b[(bg, 0.9)]["mass_TRUE_MACRO"] == 0.0 for bg in ("AND", "XOR", "W_AND_NOT_C")),
        "and_big_phi_peaks_at_050": (
            by_b[("AND", 0.5)]["E_pi_big_phi"]
            == max(by_b[("AND", pk)]["E_pi_big_phi"] for pk in (0.0, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9))
        ),
        "actual_causation_s_share_monotonic": all(s_monotonic.values()),
    }


if __name__ == "__main__":
    print(json.dumps(summarize(), indent=2))
