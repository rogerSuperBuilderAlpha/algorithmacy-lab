#!/usr/bin/env python3
"""Human-in-the-Loop vs Rubber-Stamp AI Oversight (n = 6 Micro/Macro/AC + n = 16, 20, 24 Scaling).

Models a 3-tier AI-human decision organization:
  - Tier 0 (AI models):                   [0, 1] at n=6 (or first ~1/3 at large n)
  - Tier 1 (Automated scoring/routing):   [2, 3] at n=6 (or middle ~1/3 at large n)
  - Tier 2 (Human overseers):             [4, 5] at n=6 (or final ~1/3 at large n)

Part A (n = 6): Sweeps human substantive override / feedback authority
  alpha_human in {0.0, 0.1, 0.25, 0.5, 0.75, 1.0}
from pure rubber-stamp automation bias (0.0) to full substantive co-governed
human-in-the-loop oversight (1.0), measuring:
  - Micro phi_s (unanimous all-1 and single-human-override d=1) under IIT_4_0_2023 and IIT_4_0_2026
  - maximal_complex() under IIT_4_0_2023 and IIT_4_0_2026
  - pyphi.macro.complexes() under IIT_4_0_2023 and IIT_4_0_2026
  - pyphi.actual.account() directional asymmetry (AI -> Human vs Human -> AI)

Part B (n = 16, 20, 24): Scales four regimes
  (rubber_stamp=0.0, weak_review=0.1, substantive_hitl=0.5, co_governed_ai=1.0)
under PR #187 mip_search="UPPER_BOUND", logging specified_state_certified on every run.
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


def build_oversight_factors(
    n: int,
    alpha_human: float,
    scale_3parent: bool = False,
) -> tuple[list[np.ndarray], list[list[int]], dict[str, list[int]]]:
    """Build FactoredTPM for an n-unit AI-Router-Human oversight organization.

    alpha_human in [0.0, 1.0] interpolates smoothly between:
      - alpha_human = 0.0 (rubber-stamp automation bias):
          AI models depend only on AI self + AI peer (no human feedback);
          Automated routing follows AI strongly (no human override);
          Human overseers rubber-stamp the automated router and AI output.
      - alpha_human = 1.0 (substantive co-governed human-in-the-loop oversight):
          Bidirectional deliberative cross-check coupling across AI, router,
          and human overseers (parity-sensitive oversight so overrides and
          audits propagate upward into routing and AI policy).
    """
    n_ai = max(2, n // 3)
    n_rt = max(2, (n - n_ai) // 2)
    n_hu = n - n_ai - n_rt
    tiers = {
        "ai_models": list(range(0, n_ai)),
        "auto_routing": list(range(n_ai, n_ai + n_rt)),
        "human_overseers": list(range(n_ai + n_rt, n)),
    }
    a = float(alpha_human)
    assert 0.0 <= a <= 1.0

    factors: list[np.ndarray] = []
    parents_list: list[list[int]] = []

    for u in range(n):
        if u < n_ai:
            peer = (u + 1) % n_ai
            rt = n_ai + (u % n_rt)
            hu = n_ai + n_rt + (u % n_hu)
            pars = sorted({u, peer, hu}) if scale_3parent else sorted({u, peer, rt, hu})
            role = "AI"
            ai_idx, rt_idx, hu_idx, peer_idx = u, rt, hu, peer
        elif u < n_ai + n_rt:
            local = u - n_ai
            peer = n_ai + ((local + 1) % n_rt)
            ai = local % n_ai
            hu = n_ai + n_rt + (local % n_hu)
            pars = sorted({u, ai, hu}) if scale_3parent else sorted({u, peer, ai, hu})
            role = "RT"
            ai_idx, rt_idx, hu_idx, peer_idx = ai, u, hu, peer
        else:
            local = u - n_ai - n_rt
            peer = n_ai + n_rt + ((local + 1) % n_hu)
            rt = n_ai + (local % n_rt)
            ai = local % n_ai
            pars = sorted({u, peer, rt}) if scale_3parent else sorted({u, peer, rt, ai})
            role = "HU"
            ai_idx, rt_idx, hu_idx, peer_idx = ai, rt, u, peer

        pos = {p: idx for idx, p in enumerate(pars)}
        shape = (2,) * len(pars)
        p_on = np.empty(shape, dtype=np.float64)
        rng_u = np.random.default_rng(47000 + 100 * n + u)
        jit = rng_u.uniform(-0.004, 0.004, size=shape) if scale_3parent else np.zeros(shape)

        for bits in np.ndindex(*shape):
            s_self = 1.0 if bits[pos[u]] else -1.0
            s_peer = (1.0 if bits[pos[peer_idx]] else -1.0) if peer_idx in pos else 0.0
            s_ai = (1.0 if bits[pos[ai_idx]] else -1.0) if ai_idx in pos else 0.0
            s_rt = (1.0 if bits[pos[rt_idx]] else -1.0) if rt_idx in pos else 0.0

            # Pure rubber-stamp automation bias (alpha_human = 0.0): strictly top-down AI -> RT -> HU
            if role == "AI":
                p_rubber = _sigmoid(1.5 * (s_self + s_peer))
            elif role == "RT":
                p_rubber = _sigmoid(2.2 * s_ai + 0.4 * s_self)
            else:
                p_rubber = _sigmoid(2.3 * s_rt + 0.7 * s_ai + 0.2 * s_self)

            # Full substantive human-in-the-loop oversight (alpha_human = 1.0):
            # bidirectional deliberative parity/cross-check across AI, router, and human overseers
            parity = sum(bits) % 2
            p_hitl = 0.85 if parity == 1 else 0.15

            p_val = (1.0 - a) * p_rubber + a * p_hitl + jit[bits]
            p_on[bits] = float(np.clip(p_val, 0.02, 0.98))

        factors.append(np.stack([1.0 - p_on, p_on], axis=-1))
        parents_list.append(pars)

    return factors, parents_list, tiers


def _eval_formalism_n6(
    sub: pyphi.Substrate,
    st_all1: tuple[int, ...],
    st_d1: tuple[int, ...],
    preset: Any,
) -> dict[str, Any]:
    with pyphi.config.override(preset, mip_search="EXACT"):
        phi_all1 = float(pyphi.System(sub, st_all1).sia().phi)
        phi_d1 = float(pyphi.System(sub, st_d1).sia().phi)
        mc = sub.maximal_complex(st_all1)
        mc_phi = float(mc.phi) if mc is not None else 0.0
        mc_units = [int(i) for i in mc.unit_indices] if mc is not None else []

        bounds = macro.SearchBounds(max_micro_units=3, max_update_grain=1, max_depth=1)
        mres = macro.complexes(sub, (st_all1,), bounds=bounds)
        macro_win_phi = 0.0
        macro_win_groups: list[list[int]] = []
        for cx in mres.complexes:
            if float(cx.phi) > macro_win_phi:
                macro_win_phi = float(cx.phi)
                mus = getattr(cx, "macro_units", None)
                if mus:
                    macro_win_groups = [
                        sorted(int(x) for x in (getattr(u, "micro_constituents", None) or u.constituents))
                        for u in mus
                    ]
                else:
                    macro_win_groups = [[int(i)] for i in cx.unit_indices]

    covered = {u for g in macro_win_groups for u in g}
    return {
        "phi_all1": round(phi_all1, 6),
        "phi_d1_human_override": round(phi_d1, 6),
        "mc_phi": round(mc_phi, 6),
        "mc_units": mc_units,
        "macro_win_phi": round(macro_win_phi, 6),
        "macro_win_groups": macro_win_groups,
        "macro_ai_only": bool(covered) and covered.issubset({0, 1}),
        "macro_includes_human": bool(covered & {4, 5}),
        "macro_unifies_all_tiers": (
            bool(covered & {0, 1}) and bool(covered & {2, 3}) and bool(covered & {4, 5})
        ),
    }


def eval_alpha_n6(alpha_human: float) -> dict[str, Any]:
    factors, parents, _ = build_oversight_factors(6, alpha_human, scale_3parent=False)
    sub = pyphi.Substrate.from_factors(factors, parents)
    st_all1 = (1, 1, 1, 1, 1, 1)
    st_d1 = (1, 1, 1, 1, 1, 0)  # single human overseer overrides / dissents

    r2026 = _eval_formalism_n6(sub, st_all1, st_d1, pyphi.iit4_2026)
    r2023 = _eval_formalism_n6(sub, st_all1, st_d1, pyphi.iit4_2023)

    # Actual causation (AC 2019) directional asymmetry: AI -> Human vs Human -> AI
    all6 = (0, 1, 2, 3, 4, 5)
    mechs = [(i,) for i in range(6)] + [(0, 1), (2, 3), (4, 5)]
    tr = actual.Transition(sub, st_all1, st_all1, all6, all6)
    acc = actual.account(tr, mechanisms=mechs)

    def _tier_of(u: int) -> int:
        return 0 if u < 2 else (1 if u < 4 else 2)

    ai_to_human_alpha = 0.0
    human_to_ai_alpha = 0.0
    total_effect_alpha = 0.0
    total_cause_alpha = float(sum(link.alpha for link in acc.irreducible_causes))
    for link in acc.irreducible_effects:
        a = float(link.alpha)
        total_effect_alpha += a
        if min(_tier_of(u) for u in link.mechanism) < max(_tier_of(u) for u in link.purview):
            ai_to_human_alpha += a
        if max(_tier_of(u) for u in link.mechanism) > min(_tier_of(u) for u in link.purview):
            human_to_ai_alpha += a

    asym_index = (ai_to_human_alpha - human_to_ai_alpha) / max(
        1e-12, ai_to_human_alpha + human_to_ai_alpha
    )

    return {
        "alpha_human": alpha_human,
        "iit4_2026": r2026,
        "iit4_2023": r2023,
        "ac_total_cause_alpha": round(total_cause_alpha, 6),
        "ac_total_effect_alpha": round(total_effect_alpha, 6),
        "ac_ai_to_human_alpha": round(ai_to_human_alpha, 6),
        "ac_human_to_ai_alpha": round(human_to_ai_alpha, 6),
        "ac_asymmetry_index": round(asym_index, 4),
    }


def run_large_n_scaling() -> list[dict[str, Any]]:
    regimes = [
        ("rubber_stamp", 0.0),
        ("weak_review", 0.1),
        ("substantive_hitl", 0.5),
        ("co_governed_ai", 1.0),
    ]
    rows: list[dict[str, Any]] = []
    for n in (16, 20, 24):
        st_all1 = (1,) * n
        st_d1 = (1,) * (n - 1) + (0,)
        for rname, alpha_h in regimes:
            factors, parents, tiers = build_oversight_factors(n, alpha_h, scale_3parent=True)
            sub = pyphi.Substrate.from_factors(factors, parents)
            t0 = time.perf_counter()
            with pyphi.config.override(pyphi.iit4_2026, mip_search="UPPER_BOUND"):
                sia1 = pyphi.System(sub, st_all1).sia()
                siad = pyphi.System(sub, st_d1).sia()
            dt = time.perf_counter() - t0
            row = {
                "n": n,
                "regime": rname,
                "alpha_human": alpha_h,
                "tier_sizes": [
                    len(tiers["ai_models"]),
                    len(tiers["auto_routing"]),
                    len(tiers["human_overseers"]),
                ],
                "phi_all1": round(float(sia1.phi), 6),
                "pscore_all1": round(float(sia1.partition_score or 0.0), 6),
                "specified_state_certified_all1": bool(
                    getattr(sia1, "specified_state_certified", False)
                ),
                "phi_d1_human_override": round(float(siad.phi), 6),
                "specified_state_certified_d1": bool(
                    getattr(siad, "specified_state_certified", False)
                ),
                "time_s": round(dt, 4),
            }
            rows.append(row)
            print(
                f"  [SCALE n={n:2d} {rname:16s} a={alpha_h:.2f}] "
                f"phi1={row['phi_all1']:.4f} (cert={row['specified_state_certified_all1']}) "
                f"phi_d1={row['phi_d1_human_override']:.4f} (cert={row['specified_state_certified_d1']}) "
                f"t={row['time_s']:.3f}s",
                flush=True,
            )
    return rows


def main() -> None:
    t0 = time.perf_counter()
    print("=== PART A: AI-HUMAN OVERSIGHT SWEEP (n=6, IIT 2023 & 2026) ===", flush=True)
    part_a = []
    for alpha_h in (0.0, 0.1, 0.25, 0.5, 0.75, 1.0):
        row = eval_alpha_n6(alpha_h)
        part_a.append(row)
        r26 = row["iit4_2026"]
        r23 = row["iit4_2023"]
        print(
            f"  [alpha={alpha_h:4.2f}] "
            f"2026: phi={r26['phi_all1']:.4f} d1={r26['phi_d1_human_override']:.4f} "
            f"mc={r26['mc_phi']:.4f}{r26['mc_units']} macro={r26['macro_win_phi']:.4f}{r26['macro_win_groups']} | "
            f"2023: phi={r23['phi_all1']:.4f} macro={r23['macro_win_phi']:.4f}{r23['macro_win_groups']} | "
            f"AC ai->hu={row['ac_ai_to_human_alpha']:.2f} hu->ai={row['ac_human_to_ai_alpha']:.2f} asym={row['ac_asymmetry_index']:+.2f}",
            flush=True,
        )

    print("=== PART B: LARGE-N OVERSIGHT SCALING (n=16, 20, 24, UPPER_BOUND) ===", flush=True)
    part_b = run_large_n_scaling()

    out = {
        "study": "pyphi2_ai_human_oversight_delegation",
        "pyphi_version": pyphi.__version__,
        "elapsed_s": round(time.perf_counter() - t0, 3),
        "part_a_n6_oversight_sweep": part_a,
        "part_b_large_n_scaling": part_b,
    }
    out_path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).parent / "results" / "summary.json"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(out, indent=2) + "\n", encoding="utf-8")
    print(f"STUDY DONE elapsed_s={out['elapsed_s']}")


if __name__ == "__main__":
    main()
