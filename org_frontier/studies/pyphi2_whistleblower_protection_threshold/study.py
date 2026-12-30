#!/usr/bin/env python3
"""Whistleblower Protection & Retaliation-Risk Threshold (n = 6 Micro/Macro/AC + n = 16, 20, 24 Scaling).

Models a 3-tier organization under coercive suppression with a whistleblower channel:
  - Tier 0 (Executive/board controllers):  [0, 1] at n=6 (~1/3 at large n)
  - Tier 1 (Compliance/intermediaries):    [2, 3] at n=6 (~1/3 at large n)
  - Tier 2 (Frontline workers):            [4, 5] at n=6 (~1/3 at large n)

Sweeps non-retaliation / effective transmission probability
  p_protect in {0.0, 0.25, 0.50, 0.75, 1.0}
(retaliation suppresses the channel with probability 1 - p_protect).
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


def build_whistleblower_factors(
    n: int,
    p_protect: float,
    scale_3parent: bool = False,
) -> tuple[list[np.ndarray], list[list[int]], dict[str, list[int]]]:
    n_ex = max(2, n // 3)
    n_co = max(2, (n - n_ex) // 2)
    n_wk = n - n_ex - n_co
    tiers = {
        "executives": list(range(0, n_ex)),
        "compliance": list(range(n_ex, n_ex + n_co)),
        "workers": list(range(n_ex + n_co, n)),
    }
    p = float(p_protect)
    assert 0.0 <= p <= 1.0

    factors: list[np.ndarray] = []
    parents_list: list[list[int]] = []

    for u in range(n):
        if u < n_ex:
            peer = (u + 1) % n_ex
            co = n_ex + (u % n_co)
            wk = n_ex + n_co + (u % n_wk)
            pars = sorted({u, peer, wk}) if scale_3parent else sorted({u, peer, co, wk})
            role = "EX"
            ex_idx, co_idx, wk_idx, peer_idx = u, co, wk, peer
        elif u < n_ex + n_co:
            local = u - n_ex
            peer = n_ex + ((local + 1) % n_co)
            ex = local % n_ex
            wk = n_ex + n_co + (local % n_wk)
            pars = sorted({u, ex, wk}) if scale_3parent else sorted({u, peer, ex, wk})
            role = "CO"
            ex_idx, co_idx, wk_idx, peer_idx = ex, u, wk, peer
        else:
            local = u - n_ex - n_co
            peer = n_ex + n_co + ((local + 1) % n_wk)
            co = n_ex + (local % n_co)
            ex = local % n_ex
            pars = sorted({u, peer, co}) if scale_3parent else sorted({u, peer, co, ex})
            role = "WK"
            ex_idx, co_idx, wk_idx, peer_idx = ex, co, u, peer

        pos = {q: idx for idx, q in enumerate(pars)}
        shape = (2,) * len(pars)
        p_on = np.empty(shape, dtype=np.float64)
        rng_u = np.random.default_rng(48000 + 100 * n + u)
        jit = rng_u.uniform(-0.004, 0.004, size=shape) if scale_3parent else np.zeros(shape)

        for bits in np.ndindex(*shape):
            s_self = 1.0 if bits[pos[u]] else -1.0
            s_peer = (1.0 if bits[pos[peer_idx]] else -1.0) if peer_idx in pos else 0.0
            s_ex = (1.0 if bits[pos[ex_idx]] else -1.0) if ex_idx in pos else 0.0
            s_co = (1.0 if bits[pos[co_idx]] else -1.0) if co_idx in pos else 0.0

            # Retaliatory suppression (1 - p_protect): strictly top-down Exec -> Compliance -> Worker
            if role == "EX":
                p_suppress = _sigmoid(1.5 * (s_self + s_peer))
            elif role == "CO":
                p_suppress = _sigmoid(2.2 * s_ex + 0.4 * s_self)
            else:
                p_suppress = _sigmoid(2.3 * s_co + 0.7 * s_ex + 0.2 * s_self)

            # Protected whistleblower transmission (p_protect):
            # independent cross-tier audit & upward accountability parity channel
            parity = sum(bits) % 2
            p_whistle = 0.85 if parity == 1 else 0.15

            p_val = (1.0 - p) * p_suppress + p * p_whistle + jit[bits]
            p_on[bits] = float(np.clip(p_val, 0.02, 0.98))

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
        "phi_d1_whistleblower": round(phi_d1, 6),
        "mc_phi": round(mc_phi, 6),
        "mc_units": mc_units,
        "macro_win_phi": round(macro_win_phi, 6),
        "macro_win_groups": macro_win_groups,
        "macro_exec_only": bool(covered) and covered.issubset({0, 1}),
        "macro_includes_workers": bool(covered & {4, 5}),
        "macro_unifies_all_tiers": bool(covered & {0, 1}) and bool(covered & {2, 3}) and bool(covered & {4, 5}),
    }


def eval_p_n6(p_protect: float) -> dict[str, Any]:
    factors, parents, _ = build_whistleblower_factors(6, p_protect, scale_3parent=False)
    sub = pyphi.Substrate.from_factors(factors, parents)
    st_all1 = (1, 1, 1, 1, 1, 1)
    st_d1 = (1, 1, 1, 1, 1, 0)  # single frontline whistleblower dissents

    r2026 = _eval_formalism_n6(sub, st_all1, st_d1, pyphi.iit4_2026)
    r2023 = _eval_formalism_n6(sub, st_all1, st_d1, pyphi.iit4_2023)

    all6 = (0, 1, 2, 3, 4, 5)
    mechs = [(i,) for i in range(6)] + [(0, 1), (2, 3), (4, 5)]
    tr = actual.Transition(sub, st_all1, st_all1, all6, all6)
    acc = actual.account(tr, mechanisms=mechs)

    def _tier_of(u: int) -> int:
        return 0 if u < 2 else (1 if u < 4 else 2)

    td_alpha = 0.0
    bu_alpha = 0.0
    tot_eff = 0.0
    tot_cau = float(sum(link.alpha for link in acc.irreducible_causes))
    for link in acc.irreducible_effects:
        a = float(link.alpha)
        tot_eff += a
        if min(_tier_of(u) for u in link.mechanism) < max(_tier_of(u) for u in link.purview):
            td_alpha += a
        if max(_tier_of(u) for u in link.mechanism) > min(_tier_of(u) for u in link.purview):
            bu_alpha += a

    asym = (td_alpha - bu_alpha) / max(1e-12, td_alpha + bu_alpha)
    return {
        "p_protect": p_protect,
        "retaliation_risk": round(1.0 - p_protect, 4),
        "iit4_2026": r2026,
        "iit4_2023": r2023,
        "ac_total_cause_alpha": round(tot_cau, 6),
        "ac_total_effect_alpha": round(tot_eff, 6),
        "ac_top_down_alpha": round(td_alpha, 6),
        "ac_bottom_up_alpha": round(bu_alpha, 6),
        "ac_asymmetry_index": round(asym, 4),
    }


def run_large_n() -> list[dict[str, Any]]:
    rows = []
    for n in (16, 20, 24):
        st_all1 = (1,) * n
        st_d1 = (1,) * (n - 1) + (0,)
        for p_prot in (0.0, 0.25, 0.50, 0.75, 1.0):
            factors, parents, tiers = build_whistleblower_factors(n, p_prot, scale_3parent=True)
            sub = pyphi.Substrate.from_factors(factors, parents)
            t0 = time.perf_counter()
            with pyphi.config.override(pyphi.iit4_2026, mip_search="UPPER_BOUND"):
                sia1 = pyphi.System(sub, st_all1).sia()
                siad = pyphi.System(sub, st_d1).sia()
            dt = time.perf_counter() - t0
            row = {
                "n": n,
                "p_protect": p_prot,
                "tier_sizes": [len(tiers["executives"]), len(tiers["compliance"]), len(tiers["workers"])],
                "phi_all1": round(float(sia1.phi), 6),
                "specified_state_certified_all1": bool(getattr(sia1, "specified_state_certified", False)),
                "phi_d1_whistleblower": round(float(siad.phi), 6),
                "specified_state_certified_d1": bool(getattr(siad, "specified_state_certified", False)),
                "time_s": round(dt, 4),
            }
            rows.append(row)
            print(
                f"  [WB n={n:2d} p={p_prot:.2f}] phi1={row['phi_all1']:.4f} (cert={row['specified_state_certified_all1']}) "
                f"d1={row['phi_d1_whistleblower']:.4f} (cert={row['specified_state_certified_d1']}) t={row['time_s']:.3f}s",
                flush=True,
            )
    return rows


def main() -> None:
    t0 = time.perf_counter()
    print("=== WHISTLEBLOWER PROTECTION PART A (n=6) ===", flush=True)
    part_a = []
    for p_prot in (0.0, 0.25, 0.50, 0.75, 1.0):
        r = eval_p_n6(p_prot)
        part_a.append(r)
        r26, r23 = r["iit4_2026"], r["iit4_2023"]
        print(
            f"  [p={p_prot:.2f}] 2026: phi={r26['phi_all1']:.4f} mc={r26['mc_phi']:.4f}{r26['mc_units']} "
            f"macro={r26['macro_win_phi']:.4f}{r26['macro_win_groups']} | "
            f"2023: phi={r23['phi_all1']:.4f} macro={r23['macro_win_phi']:.4f}{r23['macro_win_groups']} | "
            f"AC td={r['ac_top_down_alpha']:.2f} bu={r['ac_bottom_up_alpha']:.2f} asym={r['ac_asymmetry_index']:+.2f}",
            flush=True,
        )

    print("=== WHISTLEBLOWER PROTECTION PART B (n=16, 20, 24) ===", flush=True)
    part_b = run_large_n()

    out = {
        "study": "pyphi2_whistleblower_protection_threshold",
        "pyphi_version": pyphi.__version__,
        "elapsed_s": round(time.perf_counter() - t0, 3),
        "part_a_n6_sweep": part_a,
        "part_b_large_n_scaling": part_b,
    }
    out_path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).parent / "results" / "summary.json"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(out, indent=2) + "\n", encoding="utf-8")
    print(f"WB DONE elapsed_s={out['elapsed_s']}")


if __name__ == "__main__":
    main()
