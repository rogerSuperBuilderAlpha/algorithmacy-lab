#!/usr/bin/env python3
"""Platform Content Moderation & Appeals Governance (n = 6 Micro/Macro/AC + n = 16, 20 Scaling).

Models a 3-tier moderation stack:
  - Tier 0 (Policy / Trust & Safety controllers): [0, 1] at n=6 (~1/3 at large n)
  - Tier 1 (Automated classifiers / rankers):     [2, 3] at n=6 (~1/3 at large n)
  - Tier 2 (Creators / users):                    [4, 5] at n=6 (~1/3 at large n)

Compares four governance regimes:
  1. opaque_shadowbanning: one-way classifier throttling, zero user notice/appeal
  2. rubber_stamp_appeal_bot: nominal appeal form with zero policy-update feedback
  3. binding_oversight_board: independent appeal reversal feeding back to policy controllers
  4. deliberative_community_notes: cross-perspective creator/user bridging feedback into classifiers and policy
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


def build_moderation_factors(
    n: int,
    regime: str,
    scale_3parent: bool = False,
) -> tuple[list[np.ndarray], list[list[int]], dict[str, list[int]]]:
    n_p = max(2, n // 3)
    n_c = max(2, (n - n_p) // 2)
    n_u = n - n_p - n_c
    tiers = {
        "policy": list(range(0, n_p)),
        "classifiers": list(range(n_p, n_p + n_c)),
        "creators": list(range(n_p + n_c, n)),
    }

    factors: list[np.ndarray] = []
    parents_list: list[list[int]] = []

    for u in range(n):
        if u < n_p:
            peer = (u + 1) % n_p
            cl = n_p + (u % n_c)
            cr = n_p + n_c + (u % n_u)
            pars = sorted({u, peer, cr}) if scale_3parent else sorted({u, peer, cl, cr})
            role = "P"
            p_idx, c_idx, u_idx, peer_idx = u, cl, cr, peer
        elif u < n_p + n_c:
            local = u - n_p
            peer = n_p + ((local + 1) % n_c)
            pl = local % n_p
            cr = n_p + n_c + (local % n_u)
            pars = sorted({u, pl, cr}) if scale_3parent else sorted({u, peer, pl, cr})
            role = "C"
            p_idx, c_idx, u_idx, peer_idx = pl, u, cr, peer
        else:
            local = u - n_p - n_c
            peer = n_p + n_c + ((local + 1) % n_u)
            cl = n_p + (local % n_c)
            pl = local % n_p
            pars = sorted({u, peer, cl}) if scale_3parent else sorted({u, peer, cl, pl})
            role = "U"
            p_idx, c_idx, u_idx, peer_idx = pl, cl, u, peer

        pos = {q: idx for idx, q in enumerate(pars)}
        shape = (2,) * len(pars)
        p_on = np.empty(shape, dtype=np.float64)
        rng_u = np.random.default_rng(50000 + 100 * n + u)
        jit = rng_u.uniform(-0.004, 0.004, size=shape) if scale_3parent else np.zeros(shape)

        for bits in np.ndindex(*shape):
            s_self = 1.0 if bits[pos[u]] else -1.0
            s_peer = (1.0 if bits[pos[peer_idx]] else -1.0) if peer_idx in pos else 0.0
            s_p = (1.0 if bits[pos[p_idx]] else -1.0) if p_idx in pos else 0.0
            s_c = (1.0 if bits[pos[c_idx]] else -1.0) if c_idx in pos else 0.0
            s_u = (1.0 if bits[pos[u_idx]] else -1.0) if u_idx in pos else 0.0

            if regime == "opaque_shadowbanning":
                if role == "P":
                    p_val = _sigmoid(1.5 * (s_self + s_peer))
                elif role == "C":
                    p_val = _sigmoid(2.3 * s_p + 0.4 * s_self)
                else:
                    p_val = _sigmoid(2.4 * s_c + 0.6 * s_p + 0.2 * s_self)
            elif regime == "rubber_stamp_appeal_bot":
                if role == "P":
                    # Policy ignores appeals completely
                    p_val = _sigmoid(1.5 * (s_self + s_peer))
                elif role == "C":
                    # Classifier logs nominal appeal weakly, dominated by policy
                    p_val = _sigmoid(2.0 * s_p + 0.35 * s_u + 0.3 * s_self)
                else:
                    p_val = _sigmoid(1.8 * s_c + 0.5 * s_peer + 0.3 * s_self)
            elif regime == "binding_oversight_board":
                if role == "P":
                    # Binding appeal reversal feeds back into policy controllers
                    p_val = _sigmoid(0.7 * s_self + 0.6 * s_peer + 1.0 * s_c + 1.1 * s_u)
                elif role == "C":
                    p_val = _sigmoid(0.4 * s_self + 1.0 * s_p + 1.1 * s_u)
                else:
                    p_val = _sigmoid(0.4 * s_self + 0.5 * s_peer + 0.9 * s_c + 0.7 * s_p)
            elif regime == "deliberative_community_notes":
                parity = sum(bits) % 2
                p_val = 0.85 if parity == 1 else 0.15
            else:
                raise ValueError(f"Unknown regime: {regime}")

            p_on[bits] = float(np.clip(p_val + jit[bits], 0.02, 0.98))

        factors.append(np.stack([1.0 - p_on, p_on], axis=-1))
        parents_list.append(pars)

    return factors, parents_list, tiers


def _eval_formalism_n6(sub: pyphi.Substrate, st_all1: tuple[int, ...], st_d1: tuple[int, ...], preset: Any) -> dict[str, Any]:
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
        "phi_d1_creator_appeal": round(phi_d1, 6),
        "mc_phi": round(mc_phi, 6),
        "mc_units": mc_units,
        "macro_win_phi": round(macro_win_phi, 6),
        "macro_win_groups": macro_win_groups,
        "macro_policy_only": bool(covered) and covered.issubset({0, 1}),
        "macro_includes_creators": bool(covered & {4, 5}),
        "macro_unifies_all_tiers": bool(covered & {0, 1}) and bool(covered & {2, 3}) and bool(covered & {4, 5}),
    }


def eval_regime_n6(regime: str) -> dict[str, Any]:
    factors, parents, _ = build_moderation_factors(6, regime, scale_3parent=False)
    sub = pyphi.Substrate.from_factors(factors, parents)
    st_all1 = (1, 1, 1, 1, 1, 1)
    st_d1 = (1, 1, 1, 1, 1, 0)

    r2026 = _eval_formalism_n6(sub, st_all1, st_d1, pyphi.iit4_2026)
    r2023 = _eval_formalism_n6(sub, st_all1, st_d1, pyphi.iit4_2023)

    all6 = (0, 1, 2, 3, 4, 5)
    mechs = [(i,) for i in range(6)] + [(0, 1), (2, 3), (4, 5)]
    tr = actual.Transition(sub, st_all1, st_all1, all6, all6)
    acc = actual.account(tr, mechanisms=mechs)

    def _tier_of(u: int) -> int:
        return 0 if u < 2 else (1 if u < 4 else 2)

    td, bu, tot_eff = 0.0, 0.0, 0.0
    tot_cau = float(sum(link.alpha for link in acc.irreducible_causes))
    for link in acc.irreducible_effects:
        a = float(link.alpha)
        tot_eff += a
        if min(_tier_of(u) for u in link.mechanism) < max(_tier_of(u) for u in link.purview):
            td += a
        if max(_tier_of(u) for u in link.mechanism) > min(_tier_of(u) for u in link.purview):
            bu += a

    asym = (td - bu) / max(1e-12, td + bu)
    return {
        "regime": regime,
        "iit4_2026": r2026,
        "iit4_2023": r2023,
        "ac_total_cause_alpha": round(tot_cau, 6),
        "ac_total_effect_alpha": round(tot_eff, 6),
        "ac_top_down_alpha": round(td, 6),
        "ac_bottom_up_alpha": round(bu, 6),
        "ac_asymmetry_index": round(asym, 4),
    }


def run_large_n() -> list[dict[str, Any]]:
    rows = []
    regimes = (
        "opaque_shadowbanning",
        "rubber_stamp_appeal_bot",
        "binding_oversight_board",
        "deliberative_community_notes",
    )
    for n in (16, 20):
        st_all1 = (1,) * n
        st_d1 = (1,) * (n - 1) + (0,)
        for regime in regimes:
            factors, parents, tiers = build_moderation_factors(n, regime, scale_3parent=True)
            sub = pyphi.Substrate.from_factors(factors, parents)
            t0 = time.perf_counter()
            with pyphi.config.override(pyphi.iit4_2026, mip_search="UPPER_BOUND"):
                sia1 = pyphi.System(sub, st_all1).sia()
                siad = pyphi.System(sub, st_d1).sia()
            dt = time.perf_counter() - t0
            row = {
                "n": n,
                "regime": regime,
                "tier_sizes": [len(tiers["policy"]), len(tiers["classifiers"]), len(tiers["creators"])],
                "phi_all1": round(float(sia1.phi), 6),
                "specified_state_certified_all1": bool(getattr(sia1, "specified_state_certified", False)),
                "phi_d1_creator_appeal": round(float(siad.phi), 6),
                "specified_state_certified_d1": bool(getattr(siad, "specified_state_certified", False)),
                "time_s": round(dt, 4),
            }
            rows.append(row)
            print(
                f"  [MOD n={n:2d} {regime:29s}] phi1={row['phi_all1']:.4f} (cert={row['specified_state_certified_all1']}) "
                f"d1={row['phi_d1_creator_appeal']:.4f} (cert={row['specified_state_certified_d1']}) t={row['time_s']:.3f}s",
                flush=True,
            )
    return rows


def main() -> None:
    t0 = time.perf_counter()
    print("=== CONTENT MODERATION PART A (n=6) ===", flush=True)
    part_a = []
    for regime in (
        "opaque_shadowbanning",
        "rubber_stamp_appeal_bot",
        "binding_oversight_board",
        "deliberative_community_notes",
    ):
        r = eval_regime_n6(regime)
        part_a.append(r)
        r26, r23 = r["iit4_2026"], r["iit4_2023"]
        print(
            f"  [{regime:29s}] 2026: phi={r26['phi_all1']:.4f} d1={r26['phi_d1_creator_appeal']:.4f} "
            f"mc={r26['mc_phi']:.4f}{r26['mc_units']} macro={r26['macro_win_phi']:.4f}{r26['macro_win_groups']} | "
            f"2023: phi={r23['phi_all1']:.4f} macro={r23['macro_win_phi']:.4f}{r23['macro_win_groups']} | "
            f"AC td={r['ac_top_down_alpha']:.2f} bu={r['ac_bottom_up_alpha']:.2f} asym={r['ac_asymmetry_index']:+.2f}",
            flush=True,
        )

    print("=== CONTENT MODERATION PART B (n=16, 20) ===", flush=True)
    part_b = run_large_n()

    out = {
        "study": "pyphi2_content_moderation_appeal_governance",
        "pyphi_version": pyphi.__version__,
        "elapsed_s": round(time.perf_counter() - t0, 3),
        "part_a_n6_regimes": part_a,
        "part_b_large_n_scaling": part_b,
    }
    out_path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).parent / "results" / "summary.json"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(out, indent=2) + "\n", encoding="utf-8")
    print(f"MOD DONE elapsed_s={out['elapsed_s']}")


if __name__ == "__main__":
    main()
