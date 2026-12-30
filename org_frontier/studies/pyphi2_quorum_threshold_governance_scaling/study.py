#!/usr/bin/env python3
"""Parallel Stream A2 Study 2: Quorum & Veto-Rule Integration Law.

Part A (n = 4, 5, 6 exact under both IIT_4_0_2023 and IIT_4_0_2026, plus big_phi at n=4
and CES distinctions at n=5):
  Sweeps q-of-n threshold voting rules:
    - single_trigger: q = 1 (OR)
    - simple_majority: q = ceil(n / 2)
    - supermajority: q = ceil(2n / 3)
    - unanimity: q = n (AND)
  Evaluates unanimous consensus d=0 ((1,)*n), single dissent d=1 ((1,)*(n-1)+(0,)),
  exact quorum-boundary pivotal state (q ones, n-q zeros), and veto-active state
  (0, 1, ..., 1), across three veto regimes:
    - none
    - unilateral_unaccountable_veto (controller 0 self-persists and vetoes all others)
    - reciprocal_council_veto (controller 0 follows quorum AND vetoes all others)

Part B (n = 14, 18, 22 under PR #187 UPPER_BOUND with specified_state_certified):
  Local 4-parent quorum council (k = 4, q in {1, 2, 3, 4}, with small deterministic
  0.004 tie-breaking jitter) evaluated at unanimous (1,)*n and with unilateral
  controller veto.
"""

from __future__ import annotations

import json
import math
import os
import sys
import time
from pathlib import Path
from typing import Any

os.environ.setdefault("PYPHI_WELCOME_OFF", "1")
import numpy as np
import pyphi

pyphi.config.progress_bars = False


def build_quorum_small(n: int, q: int, veto_mode: str = "none", eps: float = 0.08) -> pyphi.Substrate:
    """Build all-to-all n-unit quorum council (n = 4, 5, 6)."""
    factors: list[np.ndarray] = []
    parents_list: list[list[int]] = []
    all_units = list(range(n))

    for u in range(n):
        if veto_mode == "unilateral_unaccountable_veto" and u == 0:
            pars = [0]
            arr = np.array([[1.0 - eps, eps], [eps, 1.0 - eps]], dtype=np.float64)
        else:
            pars = all_units
            shape = (2,) * n
            arr = np.empty(shape + (2,), dtype=np.float64)
            for tup in np.ndindex(shape):
                votes = sum(tup)
                passes = votes >= q
                if veto_mode in ("unilateral_unaccountable_veto", "reciprocal_council_veto") and u != 0:
                    passes = passes and (tup[0] == 1)
                p = (1.0 - eps) if passes else eps
                arr[tup + (0,)] = 1.0 - p
                arr[tup + (1,)] = p
        factors.append(arr)
        parents_list.append(pars)

    return pyphi.Substrate(pyphi.FactoredTPM.from_factors(factors, parents_list))


def build_quorum_large(n: int, q: int, veto_mode: str = "none", eps: float = 0.08) -> pyphi.Substrate:
    """Build local 4-parent quorum council for n = 14, 18, 22 (k = 4 inputs per unit)."""
    factors: list[np.ndarray] = []
    parents_list: list[list[int]] = []
    for u in range(n):
        rng_u = np.random.default_rng(45200 + 100 * n + 10 * q + u)
        if veto_mode == "unilateral_unaccountable_veto" and u == 0:
            pars = [0]
            arr = np.array([[1.0 - eps, eps], [eps, 1.0 - eps]], dtype=np.float64)
        else:
            base_pars = {u, (u - 1) % n, (u + 1) % n, (u + 2) % n}
            if veto_mode in ("unilateral_unaccountable_veto", "reciprocal_council_veto") and u in (1, 2, 3):
                base_pars.add(0)
            pars = sorted(base_pars)
            pos = {p: idx for idx, p in enumerate(pars)}
            shape = (2,) * len(pars)
            jit = rng_u.uniform(-0.004, 0.004, size=shape)
            arr = np.empty(shape + (2,), dtype=np.float64)
            core_inputs = [u, (u - 1) % n, (u + 1) % n, (u + 2) % n]
            for tup in np.ndindex(shape):
                votes = sum(tup[pos[p]] for p in core_inputs)
                passes = votes >= q
                if veto_mode in ("unilateral_unaccountable_veto", "reciprocal_council_veto") and 0 in pos and u != 0:
                    passes = passes and (tup[pos[0]] == 1)
                p = float(np.clip(((1.0 - eps) if passes else eps) + jit[tup], 0.02, 0.98))
                arr[tup + (0,)] = 1.0 - p
                arr[tup + (1,)] = p
        factors.append(arr)
        parents_list.append(pars)
    return pyphi.Substrate(pyphi.FactoredTPM.from_factors(factors, parents_list))


def run() -> dict[str, Any]:
    t0 = time.perf_counter()

    part_a: list[dict[str, Any]] = []
    for n in (4, 5, 6):
        quorums = [
            ("single_trigger", 1),
            ("simple_majority", math.ceil(n / 2)),
            ("supermajority", math.ceil(2 * n / 3)),
            ("unanimity", n),
        ]
        st_d0 = (1,) * n
        st_d1 = (1,) * (n - 1) + (0,)
        st_veto0 = (0,) + (1,) * (n - 1)

        for qname, q in quorums:
            st_piv = (1,) * q + (0,) * (n - q)
            for veto_mode in ("none", "unilateral_unaccountable_veto", "reciprocal_council_veto"):
                sub = build_quorum_small(n, q, veto_mode=veto_mode)
                for vname, preset in [("IIT_4_0_2023", pyphi.iit4_2023), ("IIT_4_0_2026", pyphi.iit4_2026)]:
                    with pyphi.config.override(preset, mip_search="EXACT"):
                        phi_d0 = round(float(sub.sia(st_d0).phi), 6)
                        phi_d1 = round(float(sub.sia(st_d1).phi), 6)
                        phi_piv = round(float(sub.sia(st_piv).phi), 6)
                        phi_v0 = round(float(sub.sia(st_veto0).phi), 6)
                        rec: dict[str, Any] = {
                            "n": n,
                            "quorum_rule": qname,
                            "q": q,
                            "veto_mode": veto_mode,
                            "formalism": vname,
                            "phi_s_d0": phi_d0,
                            "phi_s_d1": phi_d1,
                            "phi_s_pivotal": phi_piv,
                            "phi_s_veto_active": phi_v0,
                        }
                        if n == 4 and veto_mode == "none" and vname == "IIT_4_0_2026":
                            # Evaluate big_phi at the highest-phi_s state (d0 or pivotal)
                            best_st = st_d0 if phi_d0 >= phi_piv else st_piv
                            best_phi = max(phi_d0, phi_piv)
                            if best_phi > 0.0:
                                an = pyphi.analyze(sub, best_st)
                                rec["big_phi_best"] = round(float(an.big_phi), 6)
                                rec["n_distinctions_best"] = len(an.distinctions)
                            else:
                                rec["big_phi_best"] = 0.0
                                rec["n_distinctions_best"] = 0
                        elif n == 5 and veto_mode == "none" and vname == "IIT_4_0_2026":
                            best_st = st_d0 if phi_d0 >= phi_piv else st_piv
                            best_phi = max(phi_d0, phi_piv)
                            if best_phi > 0.0:
                                an = pyphi.analyze(sub, best_st, compute="ces")
                                rec["n_distinctions_best"] = len(an.distinctions)
                                rec["ces_phi_sum_best"] = round(float(sum(d.phi for d in an.distinctions)), 6)
                            else:
                                rec["n_distinctions_best"] = 0
                                rec["ces_phi_sum_best"] = 0.0
                        part_a.append(rec)

    part_b: list[dict[str, Any]] = []
    with pyphi.config.override(pyphi.iit4_2026, mip_search="UPPER_BOUND"):
        for n in (14, 18, 22):
            st = (1,) * n
            for qname, q in [("single_trigger", 1), ("simple_majority", 2), ("supermajority", 3), ("unanimity", 4)]:
                for veto_mode in ("none", "unilateral_unaccountable_veto"):
                    sub = build_quorum_large(n, q, veto_mode=veto_mode)
                    ts = time.perf_counter()
                    sia = sub.sia(st)
                    dt = round(time.perf_counter() - ts, 4)
                    part_b.append({
                        "n": n,
                        "quorum_rule": qname,
                        "q": q,
                        "veto_mode": veto_mode,
                        "phi_s_d0": round(float(sia.phi), 6),
                        "specified_state_certified": sia.specified_state_certified,
                        "runtime_s": dt,
                    })

    unilateral_collapses_all_small = all(
        r["phi_s_d0"] == 0.0 and r["phi_s_d1"] == 0.0 and r["phi_s_pivotal"] == 0.0 and r["phi_s_veto_active"] == 0.0
        for r in part_a
        if r["veto_mode"] == "unilateral_unaccountable_veto"
    )
    unilateral_collapses_all_large = all(
        r["phi_s_d0"] == 0.0
        for r in part_b
        if r["veto_mode"] == "unilateral_unaccountable_veto"
    )

    small_summary: dict[str, Any] = {}
    for n in (4, 5, 6):
        cands = [r for r in part_a if r["n"] == n and r["veto_mode"] == "none" and r["formalism"] == "IIT_4_0_2026"]
        small_summary[f"n{n}"] = {
            r["quorum_rule"]: {
                "q": r["q"],
                "phi_d0": r["phi_s_d0"],
                "phi_d1": r["phi_s_d1"],
                "phi_piv": r["phi_s_pivotal"],
            }
            for r in cands
        }

    large_summary: dict[str, Any] = {}
    for n in (14, 18, 22):
        cands = [r for r in part_b if r["n"] == n and r["veto_mode"] == "none"]
        large_summary[f"n{n}"] = {
            r["quorum_rule"]: {"phi_d0": r["phi_s_d0"], "cert": r["specified_state_certified"]}
            for r in cands
        }

    headlines = {
        "unilateral_veto_collapses_100pct_small_n": unilateral_collapses_all_small,
        "unilateral_veto_collapses_100pct_large_n": unilateral_collapses_all_large,
        "small_n_2026_summary": small_summary,
        "large_n_2026_summary": large_summary,
        "n_small_evals": len(part_a),
        "n_large_evals": len(part_b),
    }

    return {
        "study": "pyphi2_quorum_threshold_governance_scaling",
        "pyphi_version": pyphi.__version__,
        "headlines": headlines,
        "part_a_small_n": part_a,
        "part_b_large_n": part_b,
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
