"""Verify and summarize the Wave 115 channel bandwidth asymmetry study."""
from __future__ import annotations

import json
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
RESULTS = HERE / "results"


def load_artifact() -> dict:
    return json.loads((RESULTS / "summary.json").read_text(encoding="utf-8"))


def summarize() -> dict:
    d = load_artifact()
    R = {(r["regime"], r["architecture"]): r for r in d["rows"]}
    return {
        "formalism": d["formalism"],
        "n_rows": len(d["rows"]),
        "n_issues": len(d["issues"]),
        "regime_counts": {reg: sum(r["regime"] == reg for r in d["rows"]) for reg in ("222", "232", "323", "333")},
        "rich_mediator_exceeds_binary_and": R[("232", "sum_threshold_asym")]["E_pi_phi_s"] > 5 * R[("222", "AND")]["E_pi_phi_s"],
        "sym_strict_dual_equal": abs(R[("232", "sum_threshold_sym")]["E_pi_Phi"] - R[("232", "sum_threshold_strict")]["E_pi_Phi"]) < 1e-6,
        "veto_bottleneck_zero_phi": R[("323", "veto_bottleneck")]["E_pi_phi_s"] == 0.0,
        "parity_bottleneck_below_ternary_mod3": R[("323", "parity_bottleneck")]["E_pi_phi_s"] < R[("333", "mod3_sum")]["E_pi_phi_s"],
        "macro_binary_only": all("must be binary" in v for v in d["macro_probe"].values()),
        "actual_shares_sum_to_one": all(abs(r["actual_share_W"] + r["actual_share_S"] + r["actual_share_C"] - 1.0) < 2e-3 for r in d["rows"]),
    }


if __name__ == "__main__":
    print(json.dumps(summarize(), indent=2))
