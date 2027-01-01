#!/usr/bin/env python3
"""Parallel Wave 2B2 — Study 1:
Financial Clearinghouse & Algorithmic Trading Contagion
(n = 6 Exact Micro/Macro/AC + n = 16, 20, 24 Scaling).

6-unit market infrastructure:
  [0, 1] clearinghouse / exchange engines (matching [0], margin/collateral [1])
  [2, 3] algorithmic market-makers        (intermediary tier)
  [4, 5] institutional participants       (participant tier)

Four governance regimes:
  1. opaque_margin_cascade     : one-way forced liquidation cascade, zero participant feedback
  2. hft_herd_momentum         : conformist momentum alignment fragile to d=1 flash-crash shock
  3. circuit_breaker_decoupled : halted cross-tier feedback during stress (isolated tiers)
  4. multilateral_risk_clearing: reciprocal cross-checking clearinghouse governance

Measurements:
  - n = 6 exact under both IIT_4_0_2023 and IIT_4_0_2026:
      whole-system micro phi_s (calm all-1 and single-participant flash-crash shock d=1),
      maximal_complex(), pyphi.macro.complexes() (overall winner and tier-respecting winner),
      pyphi.actual.account() directional asymmetry (clearinghouse -> participants vs
      participants -> clearinghouse, and full 3-tier top-down vs bottom-up).
  - n = 16, 20, 24 scaling with mip_search="UPPER_BOUND" under IIT_4_0_2026:
      phi_s, partition_score, and specified_state_certified on all-1 and d=1 shock.
"""

from __future__ import annotations

import json
import math
import os
import time
from pathlib import Path
from typing import Any

os.environ.setdefault("PYPHI_WELCOME_OFF", "1")
import numpy as np
import pyphi
from pyphi import actual, macro

pyphi.config.progress_bars = False

REGIMES = [
    "opaque_margin_cascade",
    "hft_herd_momentum",
    "circuit_breaker_decoupled",
    "multilateral_risk_clearing",
]


def _sigmoid(x: float) -> float:
    if x >= 0:
        return 1.0 / (1.0 + math.exp(-x))
    ex = math.exp(x)
    return ex / (1.0 + ex)


def _spin(bit: int) -> float:
    return 1.0 if bit == 1 else -1.0


def build_clearinghouse_factors(
    n: int,
    regime: str,
    scale_3parent: bool = False,
) -> tuple[list[np.ndarray], list[list[int]], dict[str, list[int]]]:
    """Build FactoredTPM for a 3-tier financial clearinghouse market of size n."""
    assert regime in REGIMES, f"Unknown regime: {regime}"
    if n == 6:
        n_c, n_m, n_p = 2, 2, 2
    else:
        n_c = max(2, n // 4)
        n_m = max(2, n // 4)
        n_p = n - n_c - n_m

    tiers = {
        "clearinghouse": list(range(0, n_c)),
        "market_makers": list(range(n_c, n_c + n_m)),
        "participants": list(range(n_c + n_m, n)),
    }

    factors: list[np.ndarray] = []
    parents_list: list[list[int]] = []

    for u in range(n):
        if u < n_c:
            role = "C"
            local = u
            peer = (local + 1) % n_c
            mm = n_c + (local % n_m)
            part = n_c + n_m + (local % n_p)
            if regime in ("opaque_margin_cascade", "circuit_breaker_decoupled"):
                pars = sorted({u, peer})
            elif regime == "hft_herd_momentum":
                if local % 2 == 1:
                    pars = sorted({u, peer, part})
                else:
                    pars = sorted({u, peer, mm})
            else:  # multilateral_risk_clearing
                pars = sorted({u, mm, part}) if scale_3parent else sorted({u, peer, mm, part})

        elif u < n_c + n_m:
            role = "M"
            local = u - n_c
            peer = n_c + ((local + 1) % n_m)
            ch = local % n_c
            part = n_c + n_m + (local % n_p)
            if regime == "opaque_margin_cascade":
                pars = sorted({u, ch, peer})
            elif regime == "circuit_breaker_decoupled":
                # Trading halt: market-makers only couple to peer market-makers, decoupled from clearinghouse & participants
                pars = sorted({u, peer})
            else:
                pars = sorted({u, ch, part}) if scale_3parent else sorted({u, peer, ch, part})

        else:
            role = "P"
            local = u - n_c - n_m
            peer = n_c + n_m + ((local + 1) % n_p)
            mm = n_c + (local % n_m)
            margin_eng = (1 if n_c >= 2 else 0) if (local % 2 == 1 or n == 6) else (local % n_c)
            if regime == "opaque_margin_cascade":
                pars = sorted({u, mm, margin_eng})
            elif regime == "circuit_breaker_decoupled":
                # Halted books: institutional participants only couple to peer participants
                pars = sorted({u, peer})
            else:
                pars = sorted({u, peer, mm}) if scale_3parent else sorted({u, peer, mm, margin_eng})

        k = len(pars)
        f = np.zeros((2,) * k + (2,), dtype=np.float64)
        idx_map = {p: i for i, p in enumerate(pars)}

        for bits in np.ndindex((2,) * k):
            s_self = _spin(bits[idx_map[u]])
            if regime == "opaque_margin_cascade":
                if role == "C":
                    s_peer = _spin(bits[idx_map[peer]])
                    p1 = _sigmoid(0.6 * s_self + 2.0 * s_peer)
                elif role == "M":
                    s_ch = _spin(bits[idx_map[ch]])
                    s_peer = _spin(bits[idx_map[peer]])
                    p1 = _sigmoid(0.4 * s_self + 2.2 * s_ch + 0.4 * s_peer)
                else:  # P
                    s_mm = _spin(bits[idx_map[mm]])
                    s_me = _spin(bits[idx_map[margin_eng]])
                    p1 = _sigmoid(0.2 * s_self + 1.6 * s_mm + 1.6 * s_me)

            elif regime == "circuit_breaker_decoupled":
                # Isolated tier-internal holding dynamics during trading halt
                s_peer = _spin(bits[idx_map[peer]])
                if role == "C":
                    p1 = _sigmoid(0.7 * s_self + 1.8 * s_peer)
                elif role == "M":
                    p1 = _sigmoid(0.8 * s_self + 1.4 * s_peer)
                else:
                    p1 = _sigmoid(0.8 * s_self + 1.2 * s_peer)

            elif regime == "hft_herd_momentum":
                # Conformist Ising-style momentum herding across all tiers:
                # integrates in calm unanimous markets (all-1), shatters to 0 under d=1 flash-crash shock.
                if role == "C":
                    s_peer = _spin(bits[idx_map[peer]])
                    if local % 2 == 1:
                        s_pt = _spin(bits[idx_map[part]])
                        p1 = _sigmoid(0.4 * s_self + 1.3 * s_peer + 1.2 * s_pt)
                    else:
                        s_mm = _spin(bits[idx_map[mm]])
                        p1 = _sigmoid(0.4 * s_self + 1.3 * s_peer + 1.2 * s_mm)
                elif role == "M":
                    s_ch = _spin(bits[idx_map[ch]])
                    s_pt = _spin(bits[idx_map[part]])
                    peer_term = 0.5 * _spin(bits[idx_map[peer]]) if peer in idx_map else 0.0
                    p1 = _sigmoid(0.3 * s_self + 1.4 * s_ch + 1.2 * s_pt + peer_term)
                else:  # P
                    s_mm = _spin(bits[idx_map[mm]])
                    me_term = 0.9 * _spin(bits[idx_map[margin_eng]]) if margin_eng in idx_map else 0.0
                    peer_term = 0.6 * _spin(bits[idx_map[peer]]) if peer in idx_map else 0.0
                    p1 = _sigmoid(0.3 * s_self + 1.3 * s_mm + me_term + peer_term)

            else:  # multilateral_risk_clearing
                # Reciprocal deliberative risk-committee cross-checking across clearinghouse, MMs, and participants
                other_bits = [bits[idx_map[p]] for p in pars if p != u]
                target_parity = 1 if (sum(other_bits) % 2 == len(other_bits) % 2) else 0
                p_par = 0.88 if target_parity == 1 else 0.12
                mean_spin = sum(_spin(b) for b in other_bits) / max(1, len(other_bits))
                p_align = _sigmoid(0.4 * s_self + 1.5 * mean_spin)
                p1 = 0.72 * p_par + 0.28 * p_align

            f[bits + (0,)] = 1.0 - p1
            f[bits + (1,)] = p1

        factors.append(f)
        parents_list.append(pars)

    return factors, parents_list, tiers


def _extract_macro_results(sub: pyphi.Substrate, state: tuple[int, ...]) -> dict[str, Any]:
    bounds = macro.SearchBounds(max_micro_units=3, max_update_grain=1, max_depth=1)
    mres = macro.complexes(sub, (state,), bounds=bounds)

    def _groups_of(cx: Any) -> list[list[int]]:
        mus = getattr(cx, "macro_units", None)
        if mus:
            return [
                sorted(int(x) for x in (getattr(u, "micro_constituents", None) or u.constituents))
                for u in mus
            ]
        return [[int(i)] for i in cx.unit_indices]

    def _tier_of(u: int) -> int:
        return 0 if u < 2 else (1 if u < 4 else 2)

    def _is_tier_respecting(groups: list[list[int]]) -> bool:
        return all(len({_tier_of(u) for u in g}) == 1 for g in groups)

    win_phi = 0.0
    win_groups: list[list[int]] = []
    tr_win_phi = 0.0
    tr_win_groups: list[list[int]] = []

    for cx in mres.complexes:
        phi = float(cx.phi)
        groups = _groups_of(cx)
        if phi > win_phi:
            win_phi = phi
            win_groups = groups
        if _is_tier_respecting(groups) and phi > tr_win_phi:
            tr_win_phi = phi
            tr_win_groups = groups

    covered = {u for g in win_groups for u in g}
    tr_covered = {u for g in tr_win_groups for u in g}
    return {
        "win_phi": round(win_phi, 6),
        "win_groups": win_groups,
        "unifies_all_tiers": bool(covered & {0, 1}) and bool(covered & {2, 3}) and bool(covered & {4, 5}),
        "excludes_participants": bool(covered) and not bool(covered & {4, 5}),
        "clearinghouse_only": bool(covered) and covered.issubset({0, 1}),
        "tier_respecting_win_phi": round(tr_win_phi, 6),
        "tier_respecting_win_groups": tr_win_groups,
        "tier_respecting_unifies_all_tiers": bool(tr_covered & {0, 1}) and bool(tr_covered & {2, 3}) and bool(tr_covered & {4, 5}),
    }


def eval_regime_n6(regime: str) -> dict[str, Any]:
    factors, parents, tiers = build_clearinghouse_factors(6, regime, scale_3parent=False)
    sub = pyphi.Substrate.from_factors(factors, parents)
    st_all1 = (1, 1, 1, 1, 1, 1)
    st_d1 = (1, 1, 1, 1, 1, 0)

    by_formalism: dict[str, Any] = {}
    for fname, preset in (("IIT_4_0_2023", pyphi.iit4_2023), ("IIT_4_0_2026", pyphi.iit4_2026)):
        with pyphi.config.override(preset, mip_search="EXACT"):
            phi_all1 = float(pyphi.System(sub, st_all1).sia().phi)
            phi_d1 = float(pyphi.System(sub, st_d1).sia().phi)
            mc = sub.maximal_complex(st_all1)
            mc_phi = float(mc.phi) if mc is not None else 0.0
            mc_units = [int(i) for i in mc.unit_indices] if mc is not None else []
            macro_info = _extract_macro_results(sub, st_all1)
        by_formalism[fname] = {
            "phi_all1": round(phi_all1, 6),
            "phi_d1": round(phi_d1, 6),
            "mc_phi": round(mc_phi, 6),
            "mc_units": mc_units,
            "macro": macro_info,
        }

    all6 = (0, 1, 2, 3, 4, 5)
    mechs = [(i,) for i in range(6)] + [(0, 1), (2, 3), (4, 5)]
    tr = actual.Transition(sub, st_all1, st_all1, all6, all6)
    acc = actual.account(tr, mechanisms=mechs)

    def _tier_of(u: int) -> int:
        return 0 if u < 2 else (1 if u < 4 else 2)

    ch_to_part = 0.0
    part_to_ch = 0.0
    top_down = 0.0
    bottom_up = 0.0
    total_cause = float(sum(link.alpha for link in acc.irreducible_causes))
    total_effect = 0.0

    for link in acc.irreducible_effects:
        a = float(link.alpha)
        total_effect += a
        m_set = set(link.mechanism)
        p_set = set(link.purview)
        if (m_set & {0, 1}) and (p_set & {4, 5}):
            ch_to_part += a
        if (m_set & {4, 5}) and (p_set & {0, 1}):
            part_to_ch += a
        if min(_tier_of(u) for u in link.mechanism) < max(_tier_of(u) for u in link.purview):
            top_down += a
        if max(_tier_of(u) for u in link.mechanism) > min(_tier_of(u) for u in link.purview):
            bottom_up += a

    cp_asym = (ch_to_part - part_to_ch) / max(1e-12, ch_to_part + part_to_ch) if (ch_to_part + part_to_ch) > 0 else 0.0
    td_asym = (top_down - bottom_up) / max(1e-12, top_down + bottom_up) if (top_down + bottom_up) > 0 else 0.0

    return {
        "regime": regime,
        "tiers": tiers,
        "formalisms": by_formalism,
        "actual_causation": {
            "total_cause_alpha": round(total_cause, 6),
            "total_effect_alpha": round(total_effect, 6),
            "clearinghouse_to_participants_alpha": round(ch_to_part, 6),
            "participants_to_clearinghouse_alpha": round(part_to_ch, 6),
            "cp_asymmetry_index": round(cp_asym, 4),
            "top_down_alpha": round(top_down, 6),
            "bottom_up_alpha": round(bottom_up, 6),
            "td_asymmetry_index": round(td_asym, 4),
        },
    }


def run_large_n_scaling() -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    for n in (16, 20, 24):
        st_all1 = (1,) * n
        st_d1 = (1,) * (n - 1) + (0,)
        for regime in REGIMES:
            factors, parents, tiers = build_clearinghouse_factors(n, regime, scale_3parent=True)
            sub = pyphi.Substrate.from_factors(factors, parents)
            t0 = time.perf_counter()
            with pyphi.config.override(pyphi.iit4_2026, mip_search="UPPER_BOUND"):
                sia1 = pyphi.System(sub, st_all1).sia()
                siad = pyphi.System(sub, st_d1).sia()
            dt = time.perf_counter() - t0
            row = {
                "n": n,
                "regime": regime,
                "formalism": "IIT_4_0_2026",
                "tier_sizes": [len(tiers["clearinghouse"]), len(tiers["market_makers"]), len(tiers["participants"])],
                "phi_all1": round(float(sia1.phi), 6),
                "pscore_all1": round(float(sia1.partition_score or 0.0), 6),
                "certified_all1": bool(getattr(sia1, "specified_state_certified", False)),
                "phi_d1": round(float(siad.phi), 6),
                "pscore_d1": round(float(siad.partition_score or 0.0), 6),
                "certified_d1": bool(getattr(siad, "specified_state_certified", False)),
            }
            rows.append(row)
            print(
                f"  [SCALE n={n:2d} {regime:28s}] phi1={row['phi_all1']:.4f} (cert={row['certified_all1']}) "
                f"phi_d1={row['phi_d1']:.4f} (cert={row['certified_d1']}) t={dt:.3f}s",
                flush=True,
            )
    return rows


def main() -> None:
    t0 = time.perf_counter()
    print("=== FINANCIAL CLEARINGHOUSE & ALGORITHMIC TRADING CONTAGION (n=6) ===", flush=True)
    part_a = []
    for regime in REGIMES:
        r = eval_regime_n6(regime)
        part_a.append(r)
        f23 = r["formalisms"]["IIT_4_0_2023"]
        f26 = r["formalisms"]["IIT_4_0_2026"]
        ac = r["actual_causation"]
        print(
            f"  [{regime:28s}] 2023: phi1={f23['phi_all1']:.4f} d1={f23['phi_d1']:.4f} "
            f"mc={f23['mc_phi']:.4f}{f23['mc_units']} macro={f23['macro']['win_phi']:.4f}{f23['macro']['win_groups']} | "
            f"2026: phi1={f26['phi_all1']:.4f} d1={f26['phi_d1']:.4f} "
            f"mc={f26['mc_phi']:.4f}{f26['mc_units']} macro={f26['macro']['win_phi']:.4f}{f26['macro']['win_groups']} | "
            f"AC td={ac['top_down_alpha']:.2f} bu={ac['bottom_up_alpha']:.2f} asym={ac['td_asymmetry_index']:+.2f} "
            f"(c->p={ac['clearinghouse_to_participants_alpha']:.2f}, p->c={ac['participants_to_clearinghouse_alpha']:.2f})",
            flush=True,
        )

    print("\n=== LARGE-N SCALING (n=16, 20, 24, UPPER_BOUND, IIT_4_0_2026) ===", flush=True)
    part_b = run_large_n_scaling()

    out_dir = Path(__file__).resolve().parent / "results"
    out_dir.mkdir(parents=True, exist_ok=True)
    summary = {
        "study": "pyphi2_financial_clearinghouse_contagion",
        "pyphi_version": pyphi.__version__,
        "part_a_n6_exact": part_a,
        "part_b_large_n_scaling": part_b,
    }
    (out_dir / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")
    print(f"\nDone in {time.perf_counter() - t0:.2f}s. Saved {out_dir / 'summary.json'}", flush=True)


if __name__ == "__main__":
    main()
