"""Summarize the Wave 140 algorithmic drift and retraining study."""
from __future__ import annotations

import json
import pathlib

HERE = pathlib.Path(__file__).resolve().parent


def load_artifact() -> dict:
    return json.loads((HERE / "results" / "summary.json").read_text(encoding="utf-8"))


def series(rows, gate, regime, metric):
    rr = sorted([r for r in rows if r["gate"] == gate and r["regime"] == regime], key=lambda r: r["g"])
    return [r[metric] for r in rr]


def summarize() -> dict:
    d = load_artifact()
    rows = d["systems"]
    return {
        "n_systems": len(rows),
        "n_issues": len(d["issues"]),
        "alignment_all_0905": all(abs(r["human_alignment_P_W_eq_C"] - 0.905) < 1e-6 for r in rows),
        "xor_self_phi": series(rows, "XOR", "SELF_DISTILL", "E_pi_phi_s"),
        "xor_self_tm": series(rows, "XOR", "SELF_DISTILL", "pi_TM_strict"),
        "xor_syc_tm": series(rows, "XOR", "SYCOPHANCY_RLHF", "pi_TM_strict"),
        "lit_contrast_tm": series(rows, "LITERACY", "CONTRAST_ENGAGEMENT", "pi_TM_strict"),
        "and_contrast_tm": series(rows, "AND", "CONTRAST_ENGAGEMENT", "pi_TM_strict"),
        "syc_g8_tm": {g: series(rows, g, "SYCOPHANCY_RLHF", "pi_TM_strict")[-1] for g in d["gates"]},
    }


if __name__ == "__main__":
    print(json.dumps(summarize(), indent=2))
