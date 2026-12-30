#!/usr/bin/env python3
"""Algorithmic Pricing Collusion vs Regulated Competition (n = 6 Micro/Macro/AC + n = 16, 20 Scaling).

Models a 3-tier algorithmic market:
  - Tier 0 (Competing algorithmic pricers / firms): [0, 1] at n=6 (~1/3 at large n)
  - Tier 1 (Platform ranking / price-feed routers): [2, 3] at n=6 (~1/3 at large n)
  - Tier 2 (Consumers):                             [4, 5] at n=6 (~1/3 at large n)

Compares three market regimes:
  1. competitive_independent: firms respond to consumer demand & router, zero firm-to-firm price lock
  2. tacit_algo_collusion: strong firm-to-firm algorithmic price-matching lock, consumer demand ignored
  3. consumer_responsive_co_market: reciprocal price-and-demand parity feedback across all 3 tiers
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


def build_market_factors(
    n: int,
    regime: str,
    scale_3parent: bool = False,
) -> tuple[list[np.ndarray], list[list[int]], dict[str, list[int]]]:
    n_f = max(2, n // 3)
    n_r = max(2, (n - n_f) // 2)
    n_c = n - n_f - n_r
    tiers = {
        "firms": list(range(0, n_f)),
        "routers": list(range(n_f, n_f + n_r)),
        "consumers": list(range(n_f + n_r, n)),
    }

    factors: list[np.ndarray] = []
    parents_list: list[list[int]] = []

    for u in range(n):
        if u < n_f:
            peer = (u + 1) % n_f
            rt = n_f + (u % n_r)
            cn = n_f + n_r + (u % n_c)
            if regime == "competitive_independent":
                # No firm-to-firm price-matching lock; firm reacts to self, router, consumer
                pars = sorted({u, rt, cn})
            else:
                pars = sorted({u, peer, cn}) if scale_3parent else sorted({u, peer, rt, cn})
            role = "F"
            f_idx, r_idx, c_idx, peer_idx = u, rt, cn, peer
        elif u < n_f + n_r:
            local = u - n_f
            peer = n_f + ((local + 1) % n_r)
            fm = local % n_f
            cn = n_f + n_r + (local % n_c)
            pars = sorted({u, fm, cn}) if scale_3parent else sorted({u, peer, fm, cn})
            role = "R"
            f_idx, r_idx, c_idx, peer_idx = fm, u, cn, peer
        else:
            local = u - n_f - n_r
            peer = n_f + n_r + ((local + 1) % n_c)
            rt = n_f + (local % n_r)
            fm = local % n_f
            pars = sorted({u, peer, rt}) if scale_3parent else sorted({u, peer, rt, fm})
            role = "C"
            f_idx, r_idx, c_idx, peer_idx = fm, rt, u, peer

        pos = {q: idx for idx, q in enumerate(pars)}
        shape = (2,) * len(pars)
        p_on = np.empty(shape, dtype=np.float64)
        rng_u = np.random.default_rng(49000 + 100 * n + u)
        jit = rng_u.uniform(-0.004, 0.004, size=shape) if scale_3parent else np.zeros(shape)

        for bits in np.ndindex(*shape):
            s_self = 1.0 if bits[pos[u]] else -1.0
            s_peer = (1.0 if bits[pos[peer_idx]] else -1.0) if peer_idx in pos else 0.0
            s_f = (1.0 if bits[pos[f_idx]] else -1.0) if f_idx in pos else 0.0
            s_r = (1.0 if bits[pos[r_idx]] else -1.0) if r_idx in pos else 0.0
            s_c = (1.0 if bits[pos[c_idx]] else -1.0) if c_idx in pos else 0.0

            if regime == "competitive_independent":
                if role == "F":
                    p_val = _sigmoid(0.4 * s_self + 1.0 * s_r + 1.2 * s_c)
                elif role == "R":
                    p_val = _sigmoid(0.3 * s_self + 1.1 * s_f + 1.1 * s_c)
                else:
                    p_val = _sigmoid(0.5 * s_self + 1.1 * s_r + 0.9 * s_f)
            elif regime == "tacit_algo_collusion":
                if role == "F":
                    # Strong firm-to-firm price-matching lock, consumer demand ignored
                    p_val = _sigmoid(1.8 * s_self + 1.8 * s_peer)
                elif role == "R":
                    # Router propagates cartel price feed top-down
                    p_val = _sigmoid(2.3 * s_f + 0.4 * s_self)
                else:
                    # Consumers clamped as price-takers
                    p_val = _sigmoid(2.3 * s_r + 0.7 * s_f + 0.2 * s_self)
            elif regime == "consumer_responsive_co_market":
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
        "phi_d1_consumer_boycott": round(phi_d1, 6),
        "mc_phi": round(mc_phi, 6),
        "mc_units": mc_units,
        "macro_win_phi": round(macro_win_phi, 6),
        "macro_win_groups": macro_win_groups,
        "macro_firm_cartel_only": bool(covered) and covered.issubset({0, 1}),
        "macro_includes_consumers": bool(covered & {4, 5}),
        "macro_unifies_all_tiers": bool(covered & {0, 1}) and bool(covered & {2, 3}) and bool(covered & {4, 5}),
    }


def eval_regime_n6(regime: str) -> dict[str, Any]:
    factors, parents, _ = build_market_factors(6, regime, scale_3parent=False)
    sub = pyphi.Substrate.from_factors(factors, parents)
    st_all1 = (1, 1, 1, 1, 1, 1)
    st_d1 = (1, 1, 1, 1, 1, 0)  # single consumer boycotts / shifts demand

    r2026 = _eval_formalism_n6(sub, st_all1, st_d1, pyphi.iit4_2026)
    r2023 = _eval_formalism_n6(sub, st_all1, st_d1, pyphi.iit4_2023)

    all6 = (0, 1, 2, 3, 4, 5)
    mechs = [(i,) for i in range(6)] + [(0, 1), (2, 3), (4, 5)]
    tr = actual.Transition(sub, st_all1, st_all1, all6, all6)
    acc = actual.account(tr, mechanisms=mechs)

    def _tier_of(u: int) -> int:
        return 0 if u < 2 else (1 if u < 4 else 2)

    f2c = 0.0
    c2f = 0.0
    tot_eff = 0.0
    tot_cau = float(sum(link.alpha for link in acc.irreducible_causes))
    for link in acc.irreducible_effects:
        a = float(link.alpha)
        tot_eff += a
        if min(_tier_of(u) for u in link.mechanism) < max(_tier_of(u) for u in link.purview):
            f2c += a
        if max(_tier_of(u) for u in link.mechanism) > min(_tier_of(u) for u in link.purview):
            c2f += a

    asym = (f2c - c2f) / max(1e-12, f2c + c2f)
    return {
        "regime": regime,
        "iit4_2026": r2026,
        "iit4_2023": r2023,
        "ac_total_cause_alpha": round(tot_cau, 6),
        "ac_total_effect_alpha": round(tot_eff, 6),
        "ac_firm_to_consumer_alpha": round(f2c, 6),
        "ac_consumer_to_firm_alpha": round(c2f, 6),
        "ac_asymmetry_index": round(asym, 4),
    }


def run_large_n() -> list[dict[str, Any]]:
    rows = []
    for n in (16, 20):
        st_all1 = (1,) * n
        st_d1 = (1,) * (n - 1) + (0,)
        for regime in ("competitive_independent", "tacit_algo_collusion", "consumer_responsive_co_market"):
            factors, parents, tiers = build_market_factors(n, regime, scale_3parent=True)
            sub = pyphi.Substrate.from_factors(factors, parents)
            t0 = time.perf_counter()
            with pyphi.config.override(pyphi.iit4_2026, mip_search="UPPER_BOUND"):
                sia1 = pyphi.System(sub, st_all1).sia()
                siad = pyphi.System(sub, st_d1).sia()
            dt = time.perf_counter() - t0
            row = {
                "n": n,
                "regime": regime,
                "tier_sizes": [len(tiers["firms"]), len(tiers["routers"]), len(tiers["consumers"])],
                "phi_all1": round(float(sia1.phi), 6),
                "specified_state_certified_all1": bool(getattr(sia1, "specified_state_certified", False)),
                "phi_d1_consumer_boycott": round(float(siad.phi), 6),
                "specified_state_certified_d1": bool(getattr(siad, "specified_state_certified", False)),
                "time_s": round(dt, 4),
            }
            rows.append(row)
            print(
                f"  [COL n={n:2d} {regime:30s}] phi1={row['phi_all1']:.4f} (cert={row['specified_state_certified_all1']}) "
                f"d1={row['phi_d1_consumer_boycott']:.4f} (cert={row['specified_state_certified_d1']}) t={row['time_s']:.3f}s",
                flush=True,
            )
    return rows


def main() -> None:
    t0 = time.perf_counter()
    print("=== ALGORITHMIC COLLUSION PART A (n=6) ===", flush=True)
    part_a = []
    for regime in ("competitive_independent", "tacit_algo_collusion", "consumer_responsive_co_market"):
        r = eval_regime_n6(regime)
        part_a.append(r)
        r26, r23 = r["iit4_2026"], r["iit4_2023"]
        print(
            f"  [{regime:30s}] 2026: phi={r26['phi_all1']:.4f} mc={r26['mc_phi']:.4f}{r26['mc_units']} "
            f"macro={r26['macro_win_phi']:.4f}{r26['macro_win_groups']} | "
            f"2023: phi={r23['phi_all1']:.4f} macro={r23['macro_win_phi']:.4f}{r23['macro_win_groups']} | "
            f"AC f->c={r['ac_firm_to_consumer_alpha']:.2f} c->f={r['ac_consumer_to_firm_alpha']:.2f} asym={r['ac_asymmetry_index']:+.2f}",
            flush=True,
        )

    print("=== ALGORITHMIC COLLUSION PART B (n=16, 20) ===", flush=True)
    part_b = run_large_n()

    out = {
        "study": "pyphi2_algorithmic_collusion_cartel",
        "pyphi_version": pyphi.__version__,
        "elapsed_s": round(time.perf_counter() - t0, 3),
        "part_a_n6_regimes": part_a,
        "part_b_large_n_scaling": part_b,
    }
    out_path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).parent / "results" / "summary.json"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(out, indent=2) + "\n", encoding="utf-8")
    print(f"COL DONE elapsed_s={out['elapsed_s']}")


if __name__ == "__main__":
    main()
