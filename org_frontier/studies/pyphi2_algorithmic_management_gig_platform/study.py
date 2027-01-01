#!/usr/bin/env python3
"""Parallel Stream B — Study 1:
Algorithmic Management on a Gig Platform (n = 6 Exact Micro/Macro/AC + n = 16, 20, 24 Scaling).

6-unit gig-platform architecture:
  [0]    dispatch algorithm          (controller tier)
  [1]    surge-pricing / rating ctrl (controller tier)
  [2, 3] regional/zone routers       (intermediary tier)
  [4, 5] drivers / workers           (worker tier)

Four governance regimes:
  1. opaque_deactivation_lock_in     : one-way rating/deactivation threat, zero worker appeal
  2. surge_pricing_manipulation      : state-dependent asymmetric surge incentives via opaque zone
                                       telemetry, zero driver transparency or appeal
  3. algorithmic_transparency_appeal : auditable dispatch + explicit worker appeal channel into controller
  4. cooperative_cogoverned_dispatch : symmetric bidirectional worker co-governance of dispatch & pricing

Measurements:
  - n = 6 exact under both IIT_4_0_2023 and IIT_4_0_2026:
      whole-system micro phi_s (unanimous all-1 and single-driver dissent d=1),
      maximal_complex(), pyphi.macro.complexes() (overall winner and tier-respecting winner),
      pyphi.actual.account() directional asymmetry (controllers -> workers vs workers -> controllers
      and full 3-tier top-down vs bottom-up).
  - n = 16, 20, 24 scaling with mip_search="UPPER_BOUND" under IIT_4_0_2026 (plus IIT_4_0_2023 at n=16):
      phi_s, partition_score, specified_state_certified, and runtime on all-1 and d=1 dissent.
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

REGIMES = [
    "opaque_deactivation_lock_in",
    "surge_pricing_manipulation",
    "algorithmic_transparency_appeal",
    "cooperative_cogoverned_dispatch",
]


def _sigmoid(x: float) -> float:
    if x >= 0:
        return 1.0 / (1.0 + math.exp(-x))
    ex = math.exp(x)
    return ex / (1.0 + ex)


def _spin(bit: int) -> float:
    return 1.0 if bit == 1 else -1.0


def build_gig_platform_factors(
    n: int,
    regime: str,
    scale_3parent: bool = False,
) -> tuple[list[np.ndarray], list[list[int]], dict[str, list[int]]]:
    """Build FactoredTPM for a 3-tier gig platform of size n."""
    assert regime in REGIMES, f"Unknown regime: {regime}"
    # Partition n units: controllers (~1/4, min 2), zone routers (~1/4, min 2), drivers (remaining, min 2)
    if n == 6:
        n_c, n_r, n_d = 2, 2, 2
    else:
        n_c = max(2, n // 4)
        n_r = max(2, n // 4)
        n_d = n - n_c - n_r

    tiers = {
        "controllers": list(range(0, n_c)),
        "routers": list(range(n_c, n_c + n_r)),
        "drivers": list(range(n_c + n_r, n)),
    }

    factors: list[np.ndarray] = []
    parents_list: list[list[int]] = []

    for u in range(n):
        if u < n_c:
            role = "C"
            local = u
            peer = (local + 1) % n_c
            router = n_c + (local % n_r)
            driver = n_c + n_r + (local % n_d)
            if regime == "opaque_deactivation_lock_in":
                pars = sorted({u, peer})
            elif regime == "surge_pricing_manipulation":
                # Pricing/rating controllers (odd indices, including [1]) tap zone router telemetry;
                # dispatch controllers (even indices, including [0]) stay locked to peer controller.
                if local % 2 == 1:
                    pars = sorted({u, peer, router})
                else:
                    pars = sorted({u, peer})
            elif regime == "algorithmic_transparency_appeal":
                if local % 2 == 1:
                    # Pricing/rating controller receives direct driver appeal
                    pars = sorted({u, peer, driver})
                else:
                    # Dispatch algorithm receives zone router audit
                    pars = sorted({u, peer, router})
            else:  # cooperative_cogoverned_dispatch
                pars = sorted({u, router, driver}) if scale_3parent else sorted({u, peer, router, driver})

        elif u < n_c + n_r:
            role = "R"
            local = u - n_c
            peer = n_c + ((local + 1) % n_r)
            ctrl = local % n_c
            driver = n_c + n_r + (local % n_d)
            if regime in ("opaque_deactivation_lock_in", "surge_pricing_manipulation"):
                pars = sorted({u, ctrl, peer})
            else:
                pars = sorted({u, ctrl, driver}) if scale_3parent else sorted({u, peer, ctrl, driver})

        else:
            role = "D"
            local = u - n_c - n_r
            peer = n_c + n_r + ((local + 1) % n_d)
            router = n_c + (local % n_r)
            # Direct link to pricing/rating controller (index 1 for n=6, odd controller for larger n)
            pricing_ctrl = (1 if n_c >= 2 else 0) if (local % 2 == 1 or n == 6) else (local % n_c)
            if regime == "opaque_deactivation_lock_in":
                pars = sorted({u, router, pricing_ctrl})
            elif regime == "surge_pricing_manipulation":
                pars = sorted({u, router, pricing_ctrl})
            elif regime == "algorithmic_transparency_appeal":
                pars = sorted({u, peer, router}) if scale_3parent else sorted({u, peer, router, pricing_ctrl})
            else:  # cooperative_cogoverned_dispatch
                pars = sorted({u, peer, router}) if scale_3parent else sorted({u, peer, router, pricing_ctrl})

        k = len(pars)
        f = np.zeros((2,) * k + (2,), dtype=np.float64)
        idx_map = {p: i for i, p in enumerate(pars)}

        for bits in np.ndindex((2,) * k):
            s_self = _spin(bits[idx_map[u]])
            if regime == "opaque_deactivation_lock_in":
                if role == "C":
                    s_peer = _spin(bits[idx_map[peer]])
                    p1 = _sigmoid(0.6 * s_self + 2.0 * s_peer)
                elif role == "R":
                    s_ctrl = _spin(bits[idx_map[ctrl]])
                    s_peer = _spin(bits[idx_map[peer]])
                    p1 = _sigmoid(0.4 * s_self + 2.2 * s_ctrl + 0.4 * s_peer)
                else:  # D
                    s_rtr = _spin(bits[idx_map[router]])
                    s_pc = _spin(bits[idx_map[pricing_ctrl]])
                    # Strong coercive rating/deactivation clamp
                    p1 = _sigmoid(0.2 * s_self + 1.6 * s_rtr + 1.6 * s_pc)

            elif regime == "surge_pricing_manipulation":
                if role == "C":
                    s_peer = _spin(bits[idx_map[peer]])
                    if local % 2 == 1:
                        # Opaque surge controller reads zone router state conditionally
                        r_bit = bits[idx_map[router]]
                        s_rtr = _spin(r_bit)
                        # Asymmetric surge response: sharper reaction when zone drops off
                        surge_term = 1.1 * s_rtr if r_bit == 1 else -1.5
                        p1 = _sigmoid(0.5 * s_self + 1.4 * s_peer + surge_term)
                    else:
                        p1 = _sigmoid(0.6 * s_self + 1.9 * s_peer)
                elif role == "R":
                    s_ctrl = _spin(bits[idx_map[ctrl]])
                    s_peer = _spin(bits[idx_map[peer]])
                    p1 = _sigmoid(0.4 * s_self + 1.9 * s_ctrl + 0.5 * s_peer)
                else:  # D
                    r_bit = bits[idx_map[router]]
                    pc_bit = bits[idx_map[pricing_ctrl]]
                    d_bit = bits[idx_map[u]]
                    # State-dependent asymmetric incentive: strong surge pull when idle (d=0) and
                    # pricing controller active (pc=1), weaker hold / clawback when active (d=1).
                    if d_bit == 0 and pc_bit == 1:
                        h = 2.4 + 0.9 * _spin(r_bit)
                    elif d_bit == 1 and pc_bit == 1:
                        h = 1.2 + 0.8 * _spin(r_bit)
                    else:
                        h = -1.6 + 0.6 * _spin(r_bit) + 0.3 * s_self
                    p1 = _sigmoid(h)

            elif regime == "algorithmic_transparency_appeal":
                if role == "C":
                    s_peer = _spin(bits[idx_map[peer]])
                    if local % 2 == 1:
                        s_drv = _spin(bits[idx_map[driver]])
                        p1 = _sigmoid(0.5 * s_self + 1.2 * s_peer + 1.0 * s_drv)
                    else:
                        s_rtr = _spin(bits[idx_map[router]])
                        p1 = _sigmoid(0.5 * s_self + 1.2 * s_peer + 1.0 * s_rtr)
                elif role == "R":
                    s_ctrl = _spin(bits[idx_map[ctrl]])
                    s_drv = _spin(bits[idx_map[driver]])
                    peer_term = 0.4 * _spin(bits[idx_map[peer]]) if peer in idx_map else 0.0
                    p1 = _sigmoid(0.4 * s_self + 1.3 * s_ctrl + 0.9 * s_drv + peer_term)
                else:  # D
                    s_rtr = _spin(bits[idx_map[router]])
                    pc_term = 0.8 * _spin(bits[idx_map[pricing_ctrl]]) if pricing_ctrl in idx_map else 0.0
                    peer_term = 0.4 * _spin(bits[idx_map[peer]]) if peer in idx_map else 0.0
                    p1 = _sigmoid(0.4 * s_self + 1.2 * s_rtr + pc_term + peer_term)

            else:  # cooperative_cogoverned_dispatch
                # Symmetric deliberative cross-check: parity of non-self inputs + gentle self-persistence
                # ensures strong irreducible integration and d=1 dissent survival without determinism.
                other_bits = [bits[idx_map[p]] for p in pars if p != u]
                parity = sum(other_bits) % 2
                # Deliberative rule: target is parity XOR self_bias? Use clean noisy-XOR / parity
                # with symmetric alignment blend so unanimous all-1 AND d=1 dissent both integrate.
                # Specifically: 70% deliberative parity (even parity -> 1 on 2-other-parent, odd -> 1 on 3-other)
                # Let's make target = 1 when sum(other_bits) % 2 == len(other_bits) % 2 so all-1 maps to 1!
                target_parity = 1 if (sum(other_bits) % 2 == len(other_bits) % 2) else 0
                p_par = 0.88 if target_parity == 1 else 0.12
                mean_spin = sum(_spin(b) for b in other_bits) / max(1, len(other_bits))
                p_align = _sigmoid(0.4 * s_self + 1.6 * mean_spin)
                p1 = 0.70 * p_par + 0.30 * p_align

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
        "excludes_drivers": bool(covered) and not bool(covered & {4, 5}),
        "controller_only": bool(covered) and covered.issubset({0, 1}),
        "tier_respecting_win_phi": round(tr_win_phi, 6),
        "tier_respecting_win_groups": tr_win_groups,
        "tier_respecting_unifies_all_tiers": bool(tr_covered & {0, 1}) and bool(tr_covered & {2, 3}) and bool(tr_covered & {4, 5}),
    }


def eval_regime_n6(regime: str) -> dict[str, Any]:
    factors, parents, tiers = build_gig_platform_factors(6, regime, scale_3parent=False)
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

    # Actual causation directional asymmetry (controllers=[0,1], routers=[2,3], drivers=[4,5])
    all6 = (0, 1, 2, 3, 4, 5)
    mechs = [(i,) for i in range(6)] + [(0, 1), (2, 3), (4, 5)]
    tr = actual.Transition(sub, st_all1, st_all1, all6, all6)
    acc = actual.account(tr, mechanisms=mechs)

    def _tier_of(u: int) -> int:
        return 0 if u < 2 else (1 if u < 4 else 2)

    ctrl_to_wrk = 0.0
    wrk_to_ctrl = 0.0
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
            ctrl_to_wrk += a
        if (m_set & {4, 5}) and (p_set & {0, 1}):
            wrk_to_ctrl += a
        if min(_tier_of(u) for u in link.mechanism) < max(_tier_of(u) for u in link.purview):
            top_down += a
        if max(_tier_of(u) for u in link.mechanism) > min(_tier_of(u) for u in link.purview):
            bottom_up += a

    cw_asym = (ctrl_to_wrk - wrk_to_ctrl) / max(1e-12, ctrl_to_wrk + wrk_to_ctrl) if (ctrl_to_wrk + wrk_to_ctrl) > 0 else 0.0
    td_asym = (top_down - bottom_up) / max(1e-12, top_down + bottom_up) if (top_down + bottom_up) > 0 else 0.0

    return {
        "regime": regime,
        "tiers": tiers,
        "formalisms": by_formalism,
        "actual_causation": {
            "total_cause_alpha": round(total_cause, 6),
            "total_effect_alpha": round(total_effect, 6),
            "controllers_to_workers_alpha": round(ctrl_to_wrk, 6),
            "workers_to_controllers_alpha": round(wrk_to_ctrl, 6),
            "cw_asymmetry_index": round(cw_asym, 4),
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
            factors, parents, tiers = build_gig_platform_factors(n, regime, scale_3parent=True)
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
                "tier_sizes": [len(tiers["controllers"]), len(tiers["routers"]), len(tiers["drivers"])],
                "phi_all1": round(float(sia1.phi), 6),
                "pscore_all1": round(float(sia1.partition_score or 0.0), 6),
                "certified_all1": bool(getattr(sia1, "specified_state_certified", False)),
                "phi_d1": round(float(siad.phi), 6),
                "certified_d1": bool(getattr(siad, "specified_state_certified", False)),
                "time_s": round(dt, 4),
            }
            rows.append(row)
            print(
                f"  [SCALE n={n:2d} {regime:32s}] phi1={row['phi_all1']:.4f} (cert={row['certified_all1']}) "
                f"phi_d1={row['phi_d1']:.4f} (cert={row['certified_d1']}) t={row['time_s']:.3f}s",
                flush=True,
            )
    return rows


def main() -> None:
    t0 = time.perf_counter()
    print("=== GIG-PLATFORM ALGORITHMIC MANAGEMENT (n=6) ===", flush=True)
    part_a = []
    for regime in REGIMES:
        r = eval_regime_n6(regime)
        part_a.append(r)
        f23 = r["formalisms"]["IIT_4_0_2023"]
        f26 = r["formalisms"]["IIT_4_0_2026"]
        ac = r["actual_causation"]
        print(
            f"  [{regime:32s}] 2023={f23['phi_all1']:.4f}(d1={f23['phi_d1']:.4f}) "
            f"2026={f26['phi_all1']:.4f}(d1={f26['phi_d1']:.4f}) | "
            f"mc26={f26['mc_phi']:.4f}{f26['mc_units']} | "
            f"macro26={f26['macro']['win_phi']:.4f}{f26['macro']['win_groups']} | "
            f"AC td={ac['top_down_alpha']:.2f} bu={ac['bottom_up_alpha']:.2f} asym={ac['td_asymmetry_index']:+.2f} "
            f"cw=({ac['controllers_to_workers_alpha']:.2f},{ac['workers_to_controllers_alpha']:.2f})",
            flush=True,
        )

    print("=== GIG-PLATFORM LARGE-N SCALING (n=16, 20, 24) ===", flush=True)
    part_b = run_large_n_scaling()

    out = {
        "study": "pyphi2_algorithmic_management_gig_platform",
        "pyphi_version": pyphi.__version__,
        "elapsed_s": round(time.perf_counter() - t0, 3),
        "part_a_n6_regimes": part_a,
        "part_b_large_n_scaling": part_b,
    }
    out_path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).parent / "results" / "summary.json"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(out, indent=2) + "\n", encoding="utf-8")
    print(f"GIG PLATFORM STUDY DONE elapsed_s={out['elapsed_s']}")


if __name__ == "__main__":
    main()
