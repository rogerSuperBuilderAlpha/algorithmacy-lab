#!/usr/bin/env python3
"""Parallel Wave 2A3 Study 1: Institutional Memory & Staff Turnover / Churn Collapse.

Models a 6-unit Mobius organization (leadership C=[0,1] with zero churn;
staff M=[2,3] & W=[4,5] with turnover p_churn in {0.0, 0.1, 0.25, 0.5, 0.75, 1.0},
resetting to 50/50 noise with probability p_churn) under:
  - conformist_ising (reciprocal ferromagnetic Ising)
  - deliberative_mobius (reciprocal noisy-parity XOR)

Evaluates exact phi_s (d=0, d=1), maximal_complex(), macro.complexes(), and
actual.account() directional asymmetry under IIT_4_0_2023 and IIT_4_0_2026,
plus n = 16, 20 UPPER_BOUND scaling.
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
from pyphi import actual, macro

pyphi.config.progress_bars = False

CHURN_GRID = [0.0, 0.10, 0.25, 0.50, 0.75, 1.0]


def _sigmoid(x: float) -> float:
    return 1.0 / (1.0 + math.exp(-x))


def build_n6_turnover(mode: str, p_churn: float, eps: float = 0.10) -> pyphi.Substrate:
    """6-unit Mobius org: C=[0,1] (no churn), M=[2,3] & W=[4,5] (churn=p_churn)."""
    factors, parents = [], []
    for u in range(6):
        if u < 2:
            pars = sorted({0, 1, u + 2, u + 4})
        elif u < 4:
            pars = sorted({u, u - 2, u + 2})
        else:
            pars = sorted({u, u - 2, 9 - u})

        pos = {p: idx for idx, p in enumerate(pars)}
        shape = (2,) * len(pars)
        arr = np.empty(shape + (2,), dtype=np.float64)
        churn_u = 0.0 if u < 2 else p_churn

        for tup in np.ndindex(shape):
            if mode == "conformist_ising":
                z = 0.5 * (2 * tup[pos[u]] - 1)
                for p_i in pars:
                    if p_i != u:
                        z += 1.0 * (2 * tup[pos[p_i]] - 1)
                p_base = _sigmoid(z)
            elif mode == "deliberative_mobius":
                p_base = (1.0 - eps) if (sum(tup) % 2 == 1) else eps
            else:
                raise ValueError(mode)

            p = (1.0 - churn_u) * p_base + churn_u * 0.5
            arr[tup + (0,)] = 1.0 - p
            arr[tup + (1,)] = p

        factors.append(arr)
        parents.append(pars)

    return pyphi.Substrate(pyphi.FactoredTPM.from_factors(factors, parents))


def build_large_turnover(n: int, p_churn: float) -> pyphi.Substrate:
    """Large-n Mobius org (4 leadership units with 0 churn + n-4 staff with p_churn)."""
    factors, parents = [], []
    for u in range(n):
        nxt = (u + 1) % n
        prv = (u - 1) % n
        cross = (u + n // 2) % n
        pars = sorted({u, nxt, prv, cross}) if u < 4 else sorted({u, nxt, prv})
        pos = {p: idx for idx, p in enumerate(pars)}
        shape = (2,) * len(pars)
        arr = np.empty(shape + (2,), dtype=np.float64)
        churn_u = 0.0 if u < 4 else p_churn

        for tup in np.ndindex(shape):
            z = (0.4 + 0.015 * u) * (2 * tup[pos[u]] - 1)
            for p_i in pars:
                if p_i != u:
                    z += (1.1 + 0.02 * ((u + p_i) % 5)) * (2 * tup[pos[p_i]] - 1)
            p_base = _sigmoid(z)
            p = (1.0 - churn_u) * p_base + churn_u * 0.5
            arr[tup + (0,)] = 1.0 - p
            arr[tup + (1,)] = p

        factors.append(arr)
        parents.append(pars)

    return pyphi.Substrate(pyphi.FactoredTPM.from_factors(factors, parents))


def eval_n6(mode: str, p_churn: float) -> dict[str, Any]:
    sub = build_n6_turnover(mode, p_churn)
    st_d0 = (1, 1, 1, 1, 1, 1)
    st_d1 = (1, 1, 1, 1, 1, 0)
    ctrl_set = {0, 1}
    row: dict[str, Any] = {"mode": mode, "p_churn": p_churn}

    for vname, preset in [("IIT_4_0_2023", pyphi.iit4_2023), ("IIT_4_0_2026", pyphi.iit4_2026)]:
        with pyphi.config.override(preset, mip_search="EXACT"):
            phi_d0 = round(float(sub.sia(st_d0).phi), 6)
            phi_d1 = round(float(sub.sia(st_d1).phi), 6)
            mc = sub.maximal_complex(st_d0)
            row[vname] = {
                "phi_d0": phi_d0,
                "phi_d1": phi_d1,
                "mc_units": list(mc.unit_indices) if mc is not None else [],
                "mc_phi": round(float(mc.phi), 6) if mc is not None else 0.0,
                "mc_leadership_only": bool(mc is not None and set(mc.unit_indices).issubset(ctrl_set)),
            }

    with pyphi.config.override(pyphi.iit4_2026, mip_search="EXACT"):
        mres = macro.complexes(
            sub, [st_d0], bounds=macro.SearchBounds(max_micro_units=3, max_update_grain=1)
        )
        mw = mres.maximal_complex
        row["macro_winner_units"] = list(mw.unit_indices) if mw is not None else []
        row["macro_winner_phi"] = round(float(mw.phi), 6) if mw is not None else 0.0

    # Actual causation asymmetry (leadership [0,1] vs staff [2..5])
    all_u = tuple(range(6))
    mechs = [(i,) for i in range(6)]
    tr = actual.Transition(sub, st_d0, st_d0, all_u, all_u)
    acc = actual.account(tr, mechanisms=mechs)
    td_a, bu_a = 0.0, 0.0
    for link in acc.irreducible_effects:
        a = float(link.alpha)
        sc = any(u in ctrl_set for u in link.mechanism)
        sw = any(u not in ctrl_set for u in link.mechanism)
        dc = any(u in ctrl_set for u in link.purview)
        dw = any(u not in ctrl_set for u in link.purview)
        if sc and dw:
            td_a += a
        if sw and dc:
            bu_a += a
    row["ac_asymmetry"] = round((td_a - bu_a) / max(1e-12, td_a + bu_a), 4)
    return row


def run() -> dict[str, Any]:
    t0 = time.perf_counter()
    n6_rows: list[dict[str, Any]] = []
    for mode in ("conformist_ising", "deliberative_mobius"):
        for pc in CHURN_GRID:
            n6_rows.append(eval_n6(mode, pc))

    large_rows: list[dict[str, Any]] = []
    with pyphi.config.override(pyphi.iit4_2026, mip_search="UPPER_BOUND"):
        for n in (16, 20):
            st_d0 = (1,) * n
            st_d1 = (1,) * (n - 1) + (0,)
            for pc in (0.0, 0.25, 0.50, 0.75, 1.0):
                sub = build_large_turnover(n, pc)
                sia0 = sub.sia(st_d0)
                sia1 = sub.sia(st_d1)
                large_rows.append({
                    "n": n,
                    "p_churn": pc,
                    "phi_d0": round(float(sia0.phi), 6),
                    "phi_d1": round(float(sia1.phi), 6),
                    "certified_d0": getattr(sia0, "specified_state_certified", None) is not False,
                })

    def first_collapse(mode: str, key: str) -> float | None:
        for r in n6_rows:
            if r["mode"] == mode and r["IIT_4_0_2026"][key] == 0.0:
                return r["p_churn"]
        return None

    def first_leadership_capture(mode: str) -> float | None:
        for r in n6_rows:
            if r["mode"] == mode and r["IIT_4_0_2026"]["mc_leadership_only"]:
                return r["p_churn"]
        return None

    headlines = {
        "n6_phi_d0_2026_by_mode": {
            m: {str(r["p_churn"]): r["IIT_4_0_2026"]["phi_d0"] for r in n6_rows if r["mode"] == m}
            for m in ("conformist_ising", "deliberative_mobius")
        },
        "n6_phi_d1_2026_by_mode": {
            m: {str(r["p_churn"]): r["IIT_4_0_2026"]["phi_d1"] for r in n6_rows if r["mode"] == m}
            for m in ("conformist_ising", "deliberative_mobius")
        },
        "first_zero_phi_d0": {
            m: first_collapse(m, "phi_d0") for m in ("conformist_ising", "deliberative_mobius")
        },
        "first_leadership_only_mc": {
            m: first_leadership_capture(m) for m in ("conformist_ising", "deliberative_mobius")
        },
        "n20_phi_d0_by_churn": {
            str(r["p_churn"]): r["phi_d0"] for r in large_rows if r["n"] == 20
        },
        "all_large_certified": all(r["certified_d0"] for r in large_rows),
    }

    return {
        "study": "pyphi2_institutional_memory_turnover",
        "pyphi_version": pyphi.__version__,
        "headlines": headlines,
        "n6_rows": n6_rows,
        "large_rows": large_rows,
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
