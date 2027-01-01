#!/usr/bin/env python3
"""Parallel Wave 4C Study: Iterated Prisoner's Dilemma Governance Strategies.

Maps 4 classic Iterated Prisoner's Dilemma (IPD) strategies onto an n-agent
governance ring (state 1 = Cooperate, 0 = Defect; noise eps = 0.10):

  1. always_defect_coercive:
     Enforcers u < n // 2 locked in defection; subordinates u >= n // 2 forced
     to defect whenever their paired enforcer defects (one-way coercive trap).
  2. grim_trigger_fragile:
     Cooperate iff self and both ring neighbors cooperated (3-input AND;
     monotone unanimity-like fragile cooperation).
  3. tit_for_tat_reciprocal:
     Spatial pairwise reciprocal Tit-for-Tat over ring neighbors {left, right}:
     P(C) scales linearly with the fraction of cooperating neighbors.
  4. win_stay_lose_shift_pavlov:
     Nowak & Sigmund (1993) Pavlov / Win-Stay-Lose-Shift on {u, left, right}:
     cooperate iff the number of defections in the neighborhood is even
     (non-monotone XNOR / parity error correction: 3C -> C, 2C1D -> D,
     1C2D -> C mutual-defection recovery, 3D -> D).

Pre-registered question:
  Does Pavlov / Win-Stay-Lose-Shift (non-monotone XNOR) outperform both
  grim_trigger_fragile and tit_for_tat_reciprocal in whole-system phi_s and
  d = 1 single-defection shock resilience across n = 4, 6 (exact, 2023 & 2026,
  micro/macro/AC + big_phi at n = 4) and n = 16, 20 (UPPER_BOUND)?
"""

from __future__ import annotations

import json
import os
import sys
from pathlib import Path
from typing import Any

os.environ.setdefault("PYPHI_WELCOME_OFF", "1")
import numpy as np
import pyphi
from pyphi import actual, macro

pyphi.config.progress_bars = False

STRATEGIES: tuple[str, ...] = (
    "always_defect_coercive",
    "grim_trigger_fragile",
    "tit_for_tat_reciprocal",
    "win_stay_lose_shift_pavlov",
)


def build_ipd_substrate(
    n: int,
    strategy: str,
    eps: float = 0.10,
    break_3_div_n: bool = False,
    large_jitter: float = 0.0,
) -> pyphi.Substrate:
    """Build a FactoredTPM substrate for an n-agent IPD governance ring."""
    factors: list[np.ndarray] = []
    parents: list[list[int]] = []
    half = n // 2

    for u in range(n):
        left = (u - 1) % n
        right = (u + 2) % n if break_3_div_n else (u + 1) % n
        eps_u = eps + large_jitter * (u / max(1, n))

        if strategy == "always_defect_coercive":
            if u < half:
                pars = sorted({u, (u + 1) % half})
            else:
                pars = sorted({u, u - half})
        elif strategy == "grim_trigger_fragile":
            pars = sorted({u, left, right})
        elif strategy == "tit_for_tat_reciprocal":
            pars = sorted({left, right})
        elif strategy == "win_stay_lose_shift_pavlov":
            pars = sorted({u, left, right})
        else:
            raise ValueError(f"Unknown strategy: {strategy}")

        pos = {p: idx for idx, p in enumerate(pars)}
        shape = (2,) * len(pars)
        arr = np.empty(shape + (2,), dtype=np.float64)

        for tup in np.ndindex(shape):
            if strategy == "always_defect_coercive":
                if u < half:
                    p_c = (1.0 - eps_u) if all(v == 1 for v in tup) else eps_u
                else:
                    enf = u - half
                    p_c = (1.0 - eps_u) if tup[pos[enf]] == 1 else eps_u
            elif strategy == "grim_trigger_fragile":
                p_c = (1.0 - eps_u) if all(v == 1 for v in tup) else eps_u
            elif strategy == "tit_for_tat_reciprocal":
                frac_c = sum(tup) / len(tup)
                p_c = eps_u + (1.0 - 2.0 * eps_u) * frac_c
            elif strategy == "win_stay_lose_shift_pavlov":
                n_def = sum(1 - v for v in tup)
                p_c = (1.0 - eps_u) if (n_def % 2 == 0) else eps_u
            else:
                raise ValueError(strategy)

            arr[tup + (0,)] = 1.0 - p_c
            arr[tup + (1,)] = p_c

        factors.append(arr)
        parents.append(pars)

    return pyphi.Substrate(pyphi.FactoredTPM.from_factors(factors, parents))


def eval_exact(n: int, strategy: str, break_3_div_n: bool = False) -> dict[str, Any]:
    sub = build_ipd_substrate(n, strategy, eps=0.10, break_3_div_n=break_3_div_n)
    st_all_c = (1,) * n
    st_d1 = (0,) + (1,) * (n - 1)
    st_all_d = (0,) * n
    half_set = set(range(n // 2))

    row: dict[str, Any] = {
        "n": n,
        "strategy": strategy,
        "break_3_div_n": break_3_div_n,
    }

    for vname, preset in [("IIT_4_0_2023", pyphi.iit4_2023), ("IIT_4_0_2026", pyphi.iit4_2026)]:
        with pyphi.config.override(preset, mip_search="EXACT"):
            phi_c = round(float(sub.sia(st_all_c).phi), 6)
            phi_d1 = round(float(sub.sia(st_d1).phi), 6)
            phi_d = round(float(sub.sia(st_all_d).phi), 6)
            mc_c = sub.maximal_complex(st_all_c)
            mc_d1 = sub.maximal_complex(st_d1)
            entry: dict[str, Any] = {
                "phi_all_c": phi_c,
                "phi_d1_defection": phi_d1,
                "phi_all_d": phi_d,
                "mc_all_c_units": list(mc_c.unit_indices) if mc_c is not None else [],
                "mc_all_c_phi": round(float(mc_c.phi), 6) if mc_c is not None else 0.0,
                "mc_d1_units": list(mc_d1.unit_indices) if mc_d1 is not None else [],
                "mc_d1_phi": round(float(mc_d1.phi), 6) if mc_d1 is not None else 0.0,
            }
            if n == 4:
                an_c = pyphi.analyze(sub, st_all_c)
                an_d1 = pyphi.analyze(sub, st_d1)
                entry["big_phi_all_c"] = round(float(an_c.big_phi), 6)
                entry["n_distinctions_all_c"] = len(an_c.distinctions)
                entry["sum_relation_phi_all_c"] = round(float(an_c.relations.sum_phi()), 6)
                entry["big_phi_d1"] = round(float(an_d1.big_phi), 6)
                entry["n_distinctions_d1"] = len(an_d1.distinctions)
                entry["sum_relation_phi_d1"] = round(float(an_d1.relations.sum_phi()), 6)
            row[vname] = entry

    # Macro complexes under IIT_4_0_2026 at mutual cooperation
    with pyphi.config.override(pyphi.iit4_2026, mip_search="EXACT"):
        max_micro = 2 if n == 4 else 3
        mres = macro.complexes(
            sub,
            [st_all_c],
            bounds=macro.SearchBounds(max_micro_units=max_micro, max_update_grain=1),
        )
        mc_m = mres.maximal_complex
        row["macro_all_c_2026"] = {
            "phi": round(float(mc_m.phi), 6) if mc_m is not None else 0.0,
            "units": list(mc_m.unit_indices) if mc_m is not None else [],
            "n_records": len(mres.records),
        }

    # Actual causation directional asymmetry between half A [0..n/2-1] and half B [n/2..n-1]
    all_u = tuple(range(n))
    mechs = [(i,) for i in range(n)]
    tr = actual.Transition(sub, st_all_c, st_all_c, all_u, all_u)
    acc = actual.account(tr, mechanisms=mechs)
    a_to_b, b_to_a = 0.0, 0.0
    for link in acc.irreducible_effects:
        a = float(link.alpha)
        src_a = any(u in half_set for u in link.mechanism)
        src_b = any(u not in half_set for u in link.mechanism)
        dst_a = any(u in half_set for u in link.purview)
        dst_b = any(u not in half_set for u in link.purview)
        if src_a and dst_b:
            a_to_b += a
        if src_b and dst_a:
            b_to_a += a
    row["ac_a_to_b"] = round(a_to_b, 4)
    row["ac_b_to_a"] = round(b_to_a, 4)
    row["ac_asymmetry"] = round((a_to_b - b_to_a) / max(1e-12, a_to_b + b_to_a), 4)
    return row


def eval_large(n: int, strategy: str) -> dict[str, Any]:
    sub = build_ipd_substrate(n, strategy, eps=0.10, large_jitter=1e-4)
    st_all_c = (1,) * n
    st_d1 = (0,) + (1,) * (n - 1)
    with pyphi.config.override(pyphi.iit4_2026, mip_search="UPPER_BOUND"):
        sia_c = sub.sia(st_all_c)
        sia_d1 = sub.sia(st_d1)
    return {
        "n": n,
        "strategy": strategy,
        "phi_all_c_2026": round(float(sia_c.phi), 6),
        "certified_all_c": bool(getattr(sia_c, "specified_state_certified", None) is not False),
        "phi_d1_defection_2026": round(float(sia_d1.phi), 6),
        "certified_d1": bool(getattr(sia_d1, "specified_state_certified", None) is not False),
    }


def run() -> dict[str, Any]:
    exact_rows: list[dict[str, Any]] = []
    for n in (4, 6):
        for strat in STRATEGIES:
            exact_rows.append(eval_exact(n, strat, break_3_div_n=False))
    # Diagnostic: break the 3 | 6 circulant algebraic singularity for Pavlov on n = 6
    pavlov_n6_nonresonant = eval_exact(6, "win_stay_lose_shift_pavlov", break_3_div_n=True)

    large_rows: list[dict[str, Any]] = []
    for n in (16, 20):
        for strat in STRATEGIES:
            large_rows.append(eval_large(n, strat))

    by_ex = {(r["n"], r["strategy"]): r for r in exact_rows}
    by_lg = {(r["n"], r["strategy"]): r for r in large_rows}

    pav4_26 = by_ex[(4, "win_stay_lose_shift_pavlov")]["IIT_4_0_2026"]
    tft4_26 = by_ex[(4, "tit_for_tat_reciprocal")]["IIT_4_0_2026"]
    grim4_26 = by_ex[(4, "grim_trigger_fragile")]["IIT_4_0_2026"]

    pav4_23 = by_ex[(4, "win_stay_lose_shift_pavlov")]["IIT_4_0_2023"]
    tft4_23 = by_ex[(4, "tit_for_tat_reciprocal")]["IIT_4_0_2023"]

    headlines = {
        "n4_phi_all_c_2026": {s: by_ex[(4, s)]["IIT_4_0_2026"]["phi_all_c"] for s in STRATEGIES},
        "n4_phi_d1_2026": {s: by_ex[(4, s)]["IIT_4_0_2026"]["phi_d1_defection"] for s in STRATEGIES},
        "n4_phi_all_c_2023": {s: by_ex[(4, s)]["IIT_4_0_2023"]["phi_all_c"] for s in STRATEGIES},
        "n4_big_phi_all_c_2026": {s: by_ex[(4, s)]["IIT_4_0_2026"]["big_phi_all_c"] for s in STRATEGIES},
        "n4_big_phi_d1_2026": {s: by_ex[(4, s)]["IIT_4_0_2026"]["big_phi_d1"] for s in STRATEGIES},
        "n6_phi_all_c_2026": {s: by_ex[(6, s)]["IIT_4_0_2026"]["phi_all_c"] for s in STRATEGIES},
        "n6_phi_d1_2026": {s: by_ex[(6, s)]["IIT_4_0_2026"]["phi_d1_defection"] for s in STRATEGIES},
        "n6_pavlov_nonresonant_phi_d1_2026": pavlov_n6_nonresonant["IIT_4_0_2026"]["phi_d1_defection"],
        "n16_phi_all_c_2026": {s: by_lg[(16, s)]["phi_all_c_2026"] for s in STRATEGIES},
        "n16_phi_d1_2026": {s: by_lg[(16, s)]["phi_d1_defection_2026"] for s in STRATEGIES},
        "n20_phi_all_c_2026": {s: by_lg[(20, s)]["phi_all_c_2026"] for s in STRATEGIES},
        "n20_phi_d1_2026": {s: by_lg[(20, s)]["phi_d1_defection_2026"] for s in STRATEGIES},
        "pavlov_only_d1_survivor_at_n4_n16_n20": (
            pav4_26["phi_d1_defection"] > 0
            and tft4_26["phi_d1_defection"] == 0
            and grim4_26["phi_d1_defection"] == 0
            and by_lg[(16, "win_stay_lose_shift_pavlov")]["phi_d1_defection_2026"] > 0
            and by_lg[(16, "tit_for_tat_reciprocal")]["phi_d1_defection_2026"] == 0
            and by_lg[(20, "win_stay_lose_shift_pavlov")]["phi_d1_defection_2026"] > 0
            and by_lg[(20, "tit_for_tat_reciprocal")]["phi_d1_defection_2026"] == 0
        ),
        "pavlov_beats_tft_at_d0_n4_2023_ratio": round(
            pav4_23["phi_all_c"] / max(1e-12, tft4_23["phi_all_c"]), 4
        ),
        "all_large_certified": all(
            r["certified_all_c"] and r["certified_d1"] for r in large_rows
        ),
    }

    return {
        "study": "pyphi2_iterated_prisoners_dilemma_strategies",
        "pyphi_version": pyphi.__version__,
        "eps": 0.10,
        "headlines": headlines,
        "exact_rows": exact_rows,
        "pavlov_n6_nonresonant_diagnostic": pavlov_n6_nonresonant,
        "large_rows": large_rows,
    }


def main() -> int:
    out_dir = Path(__file__).resolve().parent / "results"
    out_dir.mkdir(parents=True, exist_ok=True)
    res = run()
    out_path = out_dir / "summary.json"
    out_path.write_text(json.dumps(res, indent=2) + "\n")
    print(json.dumps(res["headlines"], indent=2))
    print(f"Wrote {out_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
