#!/usr/bin/env python3
"""Parallel Wave 2B — Study 1:
Algorithmic Supply-Chain & Procurement Governance
(n = 6 Exact Micro/Macro/AC + n = 16, 20, 24 Scaling).

6-unit supply-chain architecture:
  [0, 1] anchor buyer / platform procurement algorithms (buyers tier)
  [2, 3] tier-1 logistics routers                       (routers tier)
  [4, 5] tier-2 suppliers                               (suppliers tier)

Four governance regimes:
  1. monopsony_squeeze          : unilateral price/lead-time dictation, zero supplier feedback
  2. jit_unidirectional_forecast: just-in-time top-down demand push without upstream disruption feedback
  3. collaborative_visibility   : shared inventory/disruption alerts feeding back to routers & buyers
  4. cooperative_risk_sharing   : bidirectional multi-tier cross-checking & joint buffer governance

Measurements:
  - n = 6 exact under both IIT_4_0_2023 and IIT_4_0_2026:
      whole-system micro phi_s (baseline all-1 and single-supplier shock d=1),
      maximal_complex(), pyphi.macro.complexes() (overall winner and tier-respecting winner),
      pyphi.actual.account() directional asymmetry (buyers -> suppliers vs suppliers -> buyers
      and full 3-tier top-down vs bottom-up).
  - n = 16, 20, 24 scaling with mip_search="UPPER_BOUND" under IIT_4_0_2026:
      phi_s, partition_score, and specified_state_certified on all-1 and d=1 supply shock.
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
    "monopsony_squeeze",
    "jit_unidirectional_forecast",
    "collaborative_visibility",
    "cooperative_risk_sharing",
]


def _sigmoid(x: float) -> float:
    if x >= 0:
        return 1.0 / (1.0 + math.exp(-x))
    ex = math.exp(x)
    return ex / (1.0 + ex)


def _spin(bit: int) -> float:
    return 1.0 if bit == 1 else -1.0


def build_supply_chain_factors(
    n: int,
    regime: str,
    scale_3parent: bool = False,
) -> tuple[list[np.ndarray], list[list[int]], dict[str, list[int]]]:
    """Build FactoredTPM for a 3-tier algorithmic supply chain of size n."""
    assert regime in REGIMES, f"Unknown regime: {regime}"
    if n == 6:
        n_b, n_r, n_s = 2, 2, 2
    else:
        n_b = max(2, n // 4)
        n_r = max(2, n // 4)
        n_s = n - n_b - n_r

    tiers = {
        "buyers": list(range(0, n_b)),
        "routers": list(range(n_b, n_b + n_r)),
        "suppliers": list(range(n_b + n_r, n)),
    }

    factors: list[np.ndarray] = []
    parents_list: list[list[int]] = []

    for u in range(n):
        if u < n_b:
            role = "B"
            local = u
            peer = (local + 1) % n_b
            router = n_b + (local % n_r)
            supplier = n_b + n_r + (local % n_s)
            if regime == "monopsony_squeeze":
                pars = sorted({u, peer})
            elif regime == "jit_unidirectional_forecast":
                # Lead-time/allocation algorithm (odd buyers) reads JIT router throughput telemetry;
                # contract/price algorithm (even buyers) stays locked to peer buyer.
                # Neither receives upstream supplier disruption alerts.
                if local % 2 == 1:
                    pars = sorted({u, peer, router})
                else:
                    pars = sorted({u, peer})
            elif regime == "collaborative_visibility":
                if local % 2 == 1:
                    pars = sorted({u, peer, supplier})
                else:
                    pars = sorted({u, peer, router})
            else:  # cooperative_risk_sharing
                pars = sorted({u, router, supplier}) if scale_3parent else sorted({u, peer, router, supplier})

        elif u < n_b + n_r:
            role = "R"
            local = u - n_b
            peer = n_b + ((local + 1) % n_r)
            buyer = local % n_b
            supplier = n_b + n_r + (local % n_s)
            if regime in ("monopsony_squeeze", "jit_unidirectional_forecast"):
                pars = sorted({u, buyer, peer})
            else:
                pars = sorted({u, buyer, supplier}) if scale_3parent else sorted({u, peer, buyer, supplier})

        else:
            role = "S"
            local = u - n_b - n_r
            peer = n_b + n_r + ((local + 1) % n_s)
            router = n_b + (local % n_r)
            alloc_buyer = (1 if n_b >= 2 else 0) if (local % 2 == 1 or n == 6) else (local % n_b)
            if regime in ("monopsony_squeeze", "jit_unidirectional_forecast"):
                pars = sorted({u, router, alloc_buyer})
            else:
                pars = sorted({u, peer, router}) if scale_3parent else sorted({u, peer, router, alloc_buyer})

        k = len(pars)
        f = np.zeros((2,) * k + (2,), dtype=np.float64)
        idx_map = {p: i for i, p in enumerate(pars)}

        for bits in np.ndindex((2,) * k):
            s_self = _spin(bits[idx_map[u]])
            if regime == "monopsony_squeeze":
                if role == "B":
                    s_peer = _spin(bits[idx_map[peer]])
                    p1 = _sigmoid(0.6 * s_self + 2.0 * s_peer)
                elif role == "R":
                    s_buy = _spin(bits[idx_map[buyer]])
                    s_peer = _spin(bits[idx_map[peer]])
                    p1 = _sigmoid(0.4 * s_self + 2.2 * s_buy + 0.4 * s_peer)
                else:  # S
                    s_rtr = _spin(bits[idx_map[router]])
                    s_ab = _spin(bits[idx_map[alloc_buyer]])
                    # Unilateral price/lead-time clamp
                    p1 = _sigmoid(0.2 * s_self + 1.6 * s_rtr + 1.6 * s_ab)

            elif regime == "jit_unidirectional_forecast":
                if role == "B":
                    s_peer = _spin(bits[idx_map[peer]])
                    if local % 2 == 1:
                        r_bit = bits[idx_map[router]]
                        # Tight JIT pull reacts asymmetrically to router shortfall
                        jit_term = 1.0 * _spin(r_bit) if r_bit == 1 else -1.5
                        p1 = _sigmoid(0.5 * s_self + 1.5 * s_peer + jit_term)
                    else:
                        p1 = _sigmoid(0.6 * s_self + 1.9 * s_peer)
                elif role == "R":
                    s_buy = _spin(bits[idx_map[buyer]])
                    s_peer = _spin(bits[idx_map[peer]])
                    p1 = _sigmoid(0.4 * s_self + 2.0 * s_buy + 0.5 * s_peer)
                else:  # S
                    r_bit = bits[idx_map[router]]
                    ab_bit = bits[idx_map[alloc_buyer]]
                    s_bit = bits[idx_map[u]]
                    # Tight JIT replenishment push: strong pull when buffer low (s=0) and buyer orders (ab=1)
                    if s_bit == 0 and ab_bit == 1:
                        h = 2.3 + 0.9 * _spin(r_bit)
                    elif s_bit == 1 and ab_bit == 1:
                        h = 1.3 + 0.8 * _spin(r_bit)
                    else:
                        h = -1.6 + 0.6 * _spin(r_bit) + 0.3 * s_self
                    p1 = _sigmoid(h)

            elif regime == "collaborative_visibility":
                if role == "B":
                    s_peer = _spin(bits[idx_map[peer]])
                    if local % 2 == 1:
                        s_sup = _spin(bits[idx_map[supplier]])
                        p1 = _sigmoid(0.5 * s_self + 1.2 * s_peer + 1.0 * s_sup)
                    else:
                        s_rtr = _spin(bits[idx_map[router]])
                        p1 = _sigmoid(0.5 * s_self + 1.2 * s_peer + 1.0 * s_rtr)
                elif role == "R":
                    s_buy = _spin(bits[idx_map[buyer]])
                    s_sup = _spin(bits[idx_map[supplier]])
                    peer_term = 0.4 * _spin(bits[idx_map[peer]]) if peer in idx_map else 0.0
                    p1 = _sigmoid(0.4 * s_self + 1.3 * s_buy + 0.9 * s_sup + peer_term)
                else:  # S
                    s_rtr = _spin(bits[idx_map[router]])
                    ab_term = 0.8 * _spin(bits[idx_map[alloc_buyer]]) if alloc_buyer in idx_map else 0.0
                    peer_term = 0.4 * _spin(bits[idx_map[peer]]) if peer in idx_map else 0.0
                    p1 = _sigmoid(0.4 * s_self + 1.2 * s_rtr + ab_term + peer_term)

            else:  # cooperative_risk_sharing
                # Deliberative multi-tier cross-checking & joint buffer governance:
                # 72% noisy parity across non-self inputs + 28% symmetric alignment.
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
        "excludes_suppliers": bool(covered) and not bool(covered & {4, 5}),
        "buyer_only": bool(covered) and covered.issubset({0, 1}),
        "tier_respecting_win_phi": round(tr_win_phi, 6),
        "tier_respecting_win_groups": tr_win_groups,
        "tier_respecting_unifies_all_tiers": bool(tr_covered & {0, 1}) and bool(tr_covered & {2, 3}) and bool(tr_covered & {4, 5}),
    }


def eval_regime_n6(regime: str) -> dict[str, Any]:
    factors, parents, tiers = build_supply_chain_factors(6, regime, scale_3parent=False)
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

    buy_to_sup = 0.0
    sup_to_buy = 0.0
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
            buy_to_sup += a
        if (m_set & {4, 5}) and (p_set & {0, 1}):
            sup_to_buy += a
        if min(_tier_of(u) for u in link.mechanism) < max(_tier_of(u) for u in link.purview):
            top_down += a
        if max(_tier_of(u) for u in link.mechanism) > min(_tier_of(u) for u in link.purview):
            bottom_up += a

    bs_asym = (buy_to_sup - sup_to_buy) / max(1e-12, buy_to_sup + sup_to_buy) if (buy_to_sup + sup_to_buy) > 0 else 0.0
    td_asym = (top_down - bottom_up) / max(1e-12, top_down + bottom_up) if (top_down + bottom_up) > 0 else 0.0

    return {
        "regime": regime,
        "tiers": tiers,
        "formalisms": by_formalism,
        "actual_causation": {
            "total_cause_alpha": round(total_cause, 6),
            "total_effect_alpha": round(total_effect, 6),
            "buyers_to_suppliers_alpha": round(buy_to_sup, 6),
            "suppliers_to_buyers_alpha": round(sup_to_buy, 6),
            "bs_asymmetry_index": round(bs_asym, 4),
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
            factors, parents, tiers = build_supply_chain_factors(n, regime, scale_3parent=True)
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
                "tier_sizes": [len(tiers["buyers"]), len(tiers["routers"]), len(tiers["suppliers"])],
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
    print("=== ALGORITHMIC SUPPLY-CHAIN & PROCUREMENT GOVERNANCE (n=6) ===", flush=True)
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
            f"(b->s={ac['buyers_to_suppliers_alpha']:.2f}, s->b={ac['suppliers_to_buyers_alpha']:.2f})",
            flush=True,
        )

    print("\n=== LARGE-N SCALING (n=16, 20, 24, UPPER_BOUND, IIT_4_0_2026) ===", flush=True)
    part_b = run_large_n_scaling()

    out_dir = Path(__file__).resolve().parent / "results"
    out_dir.mkdir(parents=True, exist_ok=True)
    summary = {
        "study": "pyphi2_supply_chain_algorithmic_procurement",
        "pyphi_version": pyphi.__version__,
        "part_a_n6_exact": part_a,
        "part_b_large_n_scaling": part_b,
    }
    (out_dir / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")
    print(f"\nDone in {time.perf_counter() - t0:.2f}s. Saved {out_dir / 'summary.json'}", flush=True)


if __name__ == "__main__":
    main()
