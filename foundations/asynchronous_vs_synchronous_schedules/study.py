"""Summarize the Wave 106 asynchronous vs synchronous schedules study."""
from __future__ import annotations

import json
import pathlib

RESULTS = pathlib.Path(__file__).resolve().parent / "results"


def load_artifact() -> dict:
    return json.loads((RESULTS / "summary.json").read_text(encoding="utf-8"))


def summarize() -> dict:
    d = load_artifact()
    a = {(r["triad"], r["p_update"]): r for r in d["part_a_symmetric_dial"]}
    b = {(r["triad"], r["p_H"], r["p_S"]): r for r in d["part_b_clock_grid"]}
    return {
        "n_part_a": len(d["part_a_symmetric_dial"]),
        "n_part_b": len(d["part_b_clock_grid"]),
        "n_errors": len(d["errors"]),
        "oracy_sync_pi_TM": a[("oracy_ring", 1.0)]["mass_TRUE_MACRO"],
        "oracy_lazy_pi_TM": a[("oracy_ring", 0.2)]["mass_TRUE_MACRO"],
        "literacy_sync_pi_TM": a[("literacy_moderator", 1.0)]["mass_TRUE_MACRO"],
        "literacy_lazy_pi_TM": a[("literacy_moderator", 0.2)]["mass_TRUE_MACRO"],
        "xor_sync_pi_TM": a[("XOR", 1.0)]["mass_TRUE_MACRO"],
        "xor_lazy_pi_TM_max_low_p": max(a[("XOR", p)]["mass_TRUE_MACRO"] for p in (0.2, 0.333, 0.5)),
        "veto_min_pi_TM": min(a[("W_AND_NOT_C", p)]["mass_TRUE_MACRO"] for p in d["part_a_symmetric_dial"] and (0.2, 0.333, 0.5, 0.7, 0.85, 1.0)),
        "fast_algo": {t: b[(t, 0.25, 1.0)]["mass_TRUE_MACRO"] for t in ("AND", "MAJ", "XOR", "W_AND_NOT_C")},
        "fast_humans": {t: b[(t, 1.0, 0.25)]["mass_TRUE_MACRO"] for t in ("AND", "MAJ", "XOR", "W_AND_NOT_C")},
    }


if __name__ == "__main__":
    print(json.dumps(summarize(), indent=2))
