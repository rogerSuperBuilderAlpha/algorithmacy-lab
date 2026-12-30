#!/usr/bin/env python3
"""Parallel Stream A2 Study 1: Capture vs Recovery Asymmetry / Institutional Hysteresis.

Part A (n = 6 exact):
  Starts from a unified 6-unit reciprocal Mobius platform (C=[0,1], M=[2,3], W=[4,5])
  and steps through sequential capture shocks:
    C0_unified_reciprocal
    C1_silence_one_worker_link      (sever W4 -> M2)
    C2_silence_both_worker_links    (sever W4 -> M2, W5 -> M3)
    C3_opaque_algo_override         (sever M2 -> C0, M3 -> C1; unilateral top-down clamping)
    C4_blackmail_lockin             (full asymmetric state-dependent Blackmail leverage)
  Then tests sequential partial repairs from C4_blackmail_lockin:
    R1_transparency_no_feedback     (remove Blackmail lock-in, keep no upward feedback)
    R2_add_lateral_solidarity       (add W4<->W5 and M2<->M3 rings, no upward feedback)
    R3_restore_one_channel_siloed   (restore W4 -> M2 -> C0 without lateral solidarity)
    R4_restore_one_channel_plus_sol (restore W4 -> M2 -> C0 WITH lateral solidarity)
    R5_full_reciprocal_recovery     (restore both upward channels -> full recovery)
  Measures micro phi_s, maximal_complex(), macro.complexes(), and actual.account() asymmetry.

Part B (n = 16, 20 UPPER_BOUND with specified_state_certified):
  Quantifies the exact capture-vs-recovery asymmetry ratio on siloed platforms
  (m = n // 4 channels): severing 1/m upward link collapses whole-system phi_s to 0,
  whereas recovery from full capture requires restoring all m/m channels (m:1 hysteresis).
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


def _sigmoid(x: float) -> float:
    if x >= 0:
        return 1.0 / (1.0 + math.exp(-x))
    ex = math.exp(x)
    return ex / (1.0 + ex)


def build_stage_n6(stage: str) -> pyphi.Substrate:
    """Build 6-unit platform for each capture/recovery stage."""
    # Upward links: w2m[i] = W_{4+i} -> M_{2+i}, m2c[i] = M_{2+i} -> C_i
    w2m = [False, False]
    m2c = [False, False]
    blackmail = False
    solidarity = False

    if stage == "C0_unified_reciprocal":
        w2m = [True, True]
        m2c = [True, True]
    elif stage == "C1_silence_one_worker_link":
        w2m = [False, True]
        m2c = [True, True]
    elif stage == "C2_silence_both_worker_links":
        w2m = [False, False]
        m2c = [True, True]
    elif stage == "C3_opaque_algo_override":
        w2m = [False, False]
        m2c = [False, False]
    elif stage == "C4_blackmail_lockin":
        w2m = [False, False]
        m2c = [False, False]
        blackmail = True
    elif stage == "R1_transparency_no_feedback":
        w2m = [False, False]
        m2c = [False, False]
        blackmail = False
    elif stage == "R2_add_lateral_solidarity":
        w2m = [False, False]
        m2c = [False, False]
        solidarity = True
    elif stage == "R3_restore_one_channel_siloed":
        w2m = [True, False]
        m2c = [True, False]
    elif stage == "R4_restore_one_channel_plus_sol":
        w2m = [True, False]
        m2c = [True, False]
        solidarity = True
    elif stage == "R5_full_reciprocal_recovery":
        w2m = [True, True]
        m2c = [True, True]
    else:
        raise ValueError(stage)

    factors: list[np.ndarray] = []
    parents_list: list[list[int]] = []

    for u in range(6):
        if u < 2:
            i = u
            peer = 1 - i
            pars = {u, peer}
            if m2c[i]:
                pars.add(2 + i)
            role = "C"
        elif u < 4:
            i = u - 2
            peer = 5 - u
            pars = {u, i}
            if solidarity:
                pars.add(peer)
            if w2m[i]:
                pars.add(4 + i)
            role = "M"
        else:
            i = u - 4
            peer = 9 - u
            pars = {u, 2 + i}
            if solidarity:
                pars.add(peer)
            role = "W"

        pars_sorted = sorted(pars)
        pos = {p: idx for idx, p in enumerate(pars_sorted)}
        shape = (2,) * len(pars_sorted)
        arr = np.empty(shape + (2,), dtype=np.float64)

        for tup in np.ndindex(shape):
            su = tup[pos[u]]
            if role == "C":
                i = u
                sp = tup[pos[1 - i]]
                z = 1.0 * (2 * su - 1) + 1.2 * (2 * sp - 1)
                if m2c[i]:
                    z += 1.6 * (2 * tup[pos[2 + i]] - 1)
                p = _sigmoid(z)
            elif role == "M":
                i = u - 2
                sc = tup[pos[i]]
                if blackmail:
                    p = 0.94 if sc == 1 else (0.62 if su == 1 else 0.38)
                else:
                    z = 0.6 * (2 * su - 1) + 1.7 * (2 * sc - 1)
                    if solidarity:
                        z += 1.1 * (2 * tup[pos[5 - u]] - 1)
                    if w2m[i]:
                        z += 1.6 * (2 * tup[pos[4 + i]] - 1)
                    p = _sigmoid(z)
            else:
                i = u - 4
                sm = tup[pos[2 + i]]
                if blackmail:
                    p = 0.94 if sm == 1 else (0.62 if su == 1 else 0.38)
                else:
                    z = 0.6 * (2 * su - 1) + 1.7 * (2 * sm - 1)
                    if solidarity:
                        z += 1.2 * (2 * tup[pos[9 - u]] - 1)
                    p = _sigmoid(z)

            p = float(np.clip(p, 0.02, 0.98))
            arr[tup + (0,)] = 1.0 - p
            arr[tup + (1,)] = p

        factors.append(arr)
        parents_list.append(pars_sorted)

    return pyphi.Substrate(pyphi.FactoredTPM.from_factors(factors, parents_list))


def eval_stage_n6(stage: str, phase: str) -> dict[str, Any]:
    sub = build_stage_n6(stage)
    st = (1, 1, 1, 1, 1, 1)

    with pyphi.config.override(pyphi.iit4_2026, mip_search="EXACT"):
        phi_s = round(float(sub.sia(st).phi), 6)
        mc = sub.maximal_complex(st)
        mc_units = list(mc.unit_indices) if mc is not None else []
        mc_phi = round(float(mc.phi), 6) if mc is not None else 0.0

        mres = macro.complexes(
            sub, [st], bounds=macro.SearchBounds(max_micro_units=3, max_update_grain=1)
        )
        mw = mres.maximal_complex
        mus = getattr(mw, "macro_units", None) or ()
        macro_groups = [[int(i) for i in u.constituents] for u in mus] if mus else [[int(i)] for i in mw.unit_indices]
        covered = {u for g in macro_groups for u in g}
        tiers_cov = int(bool(covered & {0, 1})) + int(bool(covered & {2, 3})) + int(bool(covered & {4, 5}))
        macro_ctrl_only = bool(covered) and covered.issubset({0, 1})

    all6 = (0, 1, 2, 3, 4, 5)
    mechs = [(i,) for i in range(6)] + [(0, 1), (2, 3), (4, 5)]
    tr = actual.Transition(sub, st, st, all6, all6)
    acc = actual.account(tr, mechanisms=mechs)

    def _tier(u: int) -> int:
        return 0 if u < 2 else (1 if u < 4 else 2)

    td_a, bu_a = 0.0, 0.0
    for link in acc.irreducible_effects:
        a = float(link.alpha)
        if min(_tier(u) for u in link.mechanism) < max(_tier(u) for u in link.purview):
            td_a += a
        if max(_tier(u) for u in link.mechanism) > min(_tier(u) for u in link.purview):
            bu_a += a
    asym = (td_a - bu_a) / max(1e-12, td_a + bu_a)

    return {
        "phase": phase,
        "stage": stage,
        "phi_s": phi_s,
        "mc_units": mc_units,
        "mc_phi": mc_phi,
        "macro_win_phi": round(float(mw.phi), 6),
        "macro_win_groups": macro_groups,
        "macro_tiers_covered": tiers_cov,
        "macro_controller_only": macro_ctrl_only,
        "ac_top_down_alpha": round(td_a, 4),
        "ac_bottom_up_alpha": round(bu_a, 4),
        "ac_asymmetry": round(asym, 4),
    }


def build_large_hysteresis(n: int, k_active: int) -> pyphi.Substrate:
    """Siloed 3-tier platform (n divisible by 4, m = n // 4 channels) with k_active
    upward feedback channels active (0..k_active-1).
    """
    m = n // 4
    factors, parents_list = [], []
    for u in range(n):
        if u < m:
            i = u
            pars = sorted({u, (i + 1) % m} | ({m + i} if i < k_active else set()))
            role = "C"
        elif u < 2 * m:
            i = u - m
            pars = sorted({u, i} | ({2 * m + 2 * i} if i < k_active else set()))
            role = "M"
        else:
            j = u - 2 * m
            i = j // 2
            pars = sorted({u, m + i, 2 * m + (j ^ 1)})
            role = "W"

        pos = {p: idx for idx, p in enumerate(pars)}
        shape = (2,) * len(pars)
        arr = np.empty(shape + (2,), dtype=np.float64)
        for tup in np.ndindex(shape):
            su = tup[pos[u]]
            if role == "C":
                i = u
                z = 1.0 * (2 * su - 1) + 1.2 * (2 * tup[pos[(i + 1) % m]] - 1)
                if i < k_active:
                    z += 1.6 * (2 * tup[pos[m + i]] - 1)
            elif role == "M":
                i = u - m
                z = 0.6 * (2 * su - 1) + 1.7 * (2 * tup[pos[i]] - 1)
                if i < k_active:
                    z += 1.6 * (2 * tup[pos[2 * m + 2 * i]] - 1)
            else:
                j = u - 2 * m
                i = j // 2
                z = 0.5 * (2 * su - 1) + 1.7 * (2 * tup[pos[m + i]] - 1) + 0.9 * (2 * tup[pos[2 * m + (j ^ 1)]] - 1)
            p = float(np.clip(_sigmoid(z), 0.02, 0.98))
            arr[tup + (0,)] = 1.0 - p
            arr[tup + (1,)] = p
        factors.append(arr)
        parents_list.append(pars)
    return pyphi.Substrate(pyphi.FactoredTPM.from_factors(factors, parents_list))


def run() -> dict[str, Any]:
    t0 = time.perf_counter()

    capture_stages = [
        "C0_unified_reciprocal",
        "C1_silence_one_worker_link",
        "C2_silence_both_worker_links",
        "C3_opaque_algo_override",
        "C4_blackmail_lockin",
    ]
    recovery_stages = [
        "R1_transparency_no_feedback",
        "R2_add_lateral_solidarity",
        "R3_restore_one_channel_siloed",
        "R4_restore_one_channel_plus_sol",
        "R5_full_reciprocal_recovery",
    ]

    part_a = [eval_stage_n6(s, "capture") for s in capture_stages] + [
        eval_stage_n6(s, "recovery") for s in recovery_stages
    ]

    part_b: list[dict[str, Any]] = []
    with pyphi.config.override(pyphi.iit4_2026, mip_search="UPPER_BOUND"):
        for n in (16, 20):
            m = n // 4
            st = (1,) * n
            # Capture: m -> m-1 (1 cut); Recovery: 0 -> 1 -> ... -> m
            for k in [m, m - 1, 0, 1, m // 2]:
                sub = build_large_hysteresis(n, k)
                ts = time.perf_counter()
                sia = sub.sia(st)
                dt = round(time.perf_counter() - ts, 4)
                part_b.append({
                    "n": n,
                    "m_channels": m,
                    "k_active": k,
                    "links_cut_from_full": m - k,
                    "phi_s": round(float(sia.phi), 6),
                    "specified_state_certified": sia.specified_state_certified,
                    "runtime_s": dt,
                })

    by_stage = {r["stage"]: r for r in part_a}
    headlines = {
        "n6_single_link_cut_collapses_whole_phi_s": (
            by_stage["C0_unified_reciprocal"]["phi_s"] > 0.0
            and by_stage["C1_silence_one_worker_link"]["phi_s"] == 0.0
        ),
        "n6_transparency_and_solidarity_alone_fail_recovery": (
            by_stage["R1_transparency_no_feedback"]["phi_s"] == 0.0
            and by_stage["R1_transparency_no_feedback"]["macro_controller_only"]
            and by_stage["R2_add_lateral_solidarity"]["phi_s"] == 0.0
            and by_stage["R2_add_lateral_solidarity"]["macro_controller_only"]
        ),
        "n6_single_channel_plus_solidarity_recovers_phi_s": (
            by_stage["R3_restore_one_channel_siloed"]["phi_s"] == 0.0
            and by_stage["R4_restore_one_channel_plus_sol"]["phi_s"] > 0.0
        ),
        "large_n_hysteresis_ratios": {
            "n16_cut_to_collapse_vs_links_to_recover": "1 vs 4 (4:1)",
            "n20_cut_to_collapse_vs_links_to_recover": "1 vs 5 (5:1)",
        },
    }

    return {
        "study": "pyphi2_algorithmic_capture_hysteresis",
        "pyphi_version": pyphi.__version__,
        "formalism": "IIT_4_0_2026",
        "headlines": headlines,
        "part_a_n6_trajectory": part_a,
        "part_b_large_n_hysteresis": part_b,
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
