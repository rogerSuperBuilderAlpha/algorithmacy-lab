#!/usr/bin/env python3
"""Parallel Stream A4 Study 1: Non-Monotonicity & Integration Under Disagreement (n = 4, 5, 6).

Tests all 5 symmetric Boolean governance families across every Hamming weight w = 0..n
on n = 4, 5, 6 under both IIT_4_0_2023 and IIT_4_0_2026, comparing BOTH:
  - all_to_all (each unit reads all n units, including self)
  - leave_one_out (each unit reads all n - 1 peer units; genuine peer-voting assembly)

Five symmetric Boolean governance families (eps = 0.08):
  1. monotone_threshold: q = 1 .. k (increasing threshold sum >= q)
  2. antimonotone_threshold: q = 1 .. k (decreasing / contrarian sum < q)
  3. exact_weight_bandpass: target weight t = ceil(k/2) (non-monotone sum == t)
  4. parity_xor: maximally non-monotone (sum % 2 == 1)
  5. hybrid_majority_parity: (1 - lam) * simple_majority + lam * parity for lam in {0, 0.25, 0.5, 0.75, 1.0}
"""

from __future__ import annotations

import json
import math
import os
import sys
import time
from pathlib import Path
from typing import Any, Callable

os.environ.setdefault("PYPHI_WELCOME_OFF", "1")
import numpy as np
import pyphi

pyphi.config.progress_bars = False


def build_sym_substrate(
    n: int,
    prob_fn: Callable[[tuple[int, ...], int], float],
    *,
    leave_one_out: bool,
) -> pyphi.Substrate:
    factors: list[np.ndarray] = []
    parents: list[list[int]] = []
    for u in range(n):
        pars = [i for i in range(n) if i != u] if leave_one_out else list(range(n))
        k = len(pars)
        shape = (2,) * k
        arr = np.empty(shape + (2,), dtype=np.float64)
        for tup in np.ndindex(shape):
            p = float(np.clip(prob_fn(tup, k), 0.02, 0.98))
            arr[tup + (0,)] = 1.0 - p
            arr[tup + (1,)] = p
        factors.append(arr)
        parents.append(pars)
    return pyphi.Substrate(pyphi.FactoredTPM.from_factors(factors, parents))


def eval_rule(
    n: int,
    coupling: str,
    family: str,
    rule_name: str,
    prob_fn: Callable[[tuple[int, ...], int], float],
) -> list[dict[str, Any]]:
    sub = build_sym_substrate(n, prob_fn, leave_one_out=(coupling == "leave_one_out"))
    rows: list[dict[str, Any]] = []
    for vname, preset in [("IIT_4_0_2023", pyphi.iit4_2023), ("IIT_4_0_2026", pyphi.iit4_2026)]:
        with pyphi.config.override(preset, mip_search="EXACT"):
            phis = [round(float(sub.sia((1,) * w + (0,) * (n - w)).phi), 6) for w in range(n + 1)]
        mixed = phis[1:n]
        rows.append({
            "n": n,
            "coupling": coupling,
            "family": family,
            "rule": rule_name,
            "formalism": vname,
            "phi_by_w": phis,
            "n_mixed_states": len(mixed),
            "n_mixed_positive": sum(1 for v in mixed if v > 0.0),
            "frac_mixed_positive": round(sum(1 for v in mixed if v > 0.0) / len(mixed), 4),
            "mean_mixed_phi_s": round(float(np.mean(mixed)), 6),
            "max_mixed_phi_s": round(float(max(mixed)), 6),
            "all_states_positive": all(v > 0.0 for v in phis),
        })
    return rows


def run() -> dict[str, Any]:
    t0 = time.perf_counter()
    eps = 0.08
    records: list[dict[str, Any]] = []

    for n in (4, 5, 6):
        for coupling in ("all_to_all", "leave_one_out"):
            k = (n - 1) if coupling == "leave_one_out" else n
            q_maj = math.ceil(k / 2)

            # 1. Monotone increasing thresholds
            for q in range(1, k + 1):
                records.extend(eval_rule(
                    n, coupling, "monotone_threshold", f"mono_q{q}",
                    lambda tup, kk, qq=q: (1.0 - eps) if sum(tup) >= qq else eps,
                ))

            # 2. Monotone decreasing (anti-majority / contrarian)
            for q in range(1, k + 1):
                records.extend(eval_rule(
                    n, coupling, "antimonotone_threshold", f"anti_q{q}",
                    lambda tup, kk, qq=q: (1.0 - eps) if sum(tup) < qq else eps,
                ))

            # 3. Exact-weight / band-pass (non-monotone)
            t_mid = math.ceil(k / 2)
            records.extend(eval_rule(
                n, coupling, "exact_weight_bandpass", f"exact_w{t_mid}",
                lambda tup, kk, tt=t_mid: (1.0 - eps) if sum(tup) == tt else eps,
            ))

            # 4. Parity / XOR (maximally non-monotone)
            records.extend(eval_rule(
                n, coupling, "parity_xor", "parity_xor",
                lambda tup, kk: (1.0 - eps) if (sum(tup) % 2 == 1) else eps,
            ))

            # 5. Hybrid majority + parity blend
            for lam in (0.0, 0.25, 0.50, 0.75, 1.0):
                records.extend(eval_rule(
                    n, coupling, "hybrid_majority_parity", f"hybrid_lam_{lam:.2f}",
                    lambda tup, kk, ll=lam, qm=q_maj: (
                        (1.0 - ll) * ((1.0 - eps) if sum(tup) >= qm else eps)
                        + ll * ((1.0 - eps) if (sum(tup) % 2 == 1) else eps)
                    ),
                ))

    # Summarize by coupling & family under IIT_4_0_2026
    fam_summary: dict[str, Any] = {}
    for coupling in ("all_to_all", "leave_one_out"):
        fam_summary[coupling] = {}
        for fam in ("monotone_threshold", "antimonotone_threshold", "exact_weight_bandpass", "parity_xor", "hybrid_majority_parity"):
            sub_r = [r for r in records if r["coupling"] == coupling and r["family"] == fam and r["formalism"] == "IIT_4_0_2026"]
            fam_summary[coupling][fam] = {
                "n_rules": len(sub_r),
                "mean_frac_mixed_positive": round(float(np.mean([r["frac_mixed_positive"] for r in sub_r])), 4),
                "max_frac_mixed_positive": round(float(max(r["frac_mixed_positive"] for r in sub_r)), 4),
                "max_mixed_phi_s": round(float(max(r["max_mixed_phi_s"] for r in sub_r)), 6),
            }

    all_to_all_mono_zero_mixed = all(
        r["n_mixed_positive"] == 0
        for r in records
        if r["coupling"] == "all_to_all" and r["family"] in ("monotone_threshold", "antimonotone_threshold")
    )

    headlines = {
        "all_to_all_monotone_and_antimonotone_zero_on_100pct_mixed": all_to_all_mono_zero_mixed,
        "family_summary_2026": fam_summary,
        "n_rule_evaluations": len(records),
    }

    return {
        "study": "pyphi2_nonmonotone_disagreement_theorem",
        "pyphi_version": pyphi.__version__,
        "headlines": headlines,
        "records": records,
        "elapsed_s": round(time.perf_counter() - t0, 3),
    }


def main() -> int:
    out_dir = Path(__file__).resolve().parent / "results"
    out_dir.mkdir(parents=True, exist_ok=True)
    res = run()
    out_path = out_dir / "summary.json"
    out_path.write_text(json.dumps(res, indent=2) + "\n")
    print(json.dumps(res["headlines"], indent=2))
    print(f"Wrote {out_path} in {res['elapsed_s']}s")
    return 0


if __name__ == "__main__":
    sys.exit(main())
