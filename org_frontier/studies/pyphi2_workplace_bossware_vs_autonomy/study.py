#!/usr/bin/env python3
"""Parallel Wave 2B3 — Study 2:
Workplace Bossware Surveillance vs Autonomous Team Governance
(n = 6 Exact Micro/Macro/AC + n = 16, 20 Scaling).

6-unit workplace architecture:
  [0, 1] executive / HR-analytics controllers  (executives tier)
  [2, 3] middle managers / telemetry dashboards (managers tier)
  [4, 5] workers                               (workers tier)

Three governance regimes:
  1. invasive_bossware_lockin     : continuous surveillance + automated disciplinary triggers, zero upward voice
  2. kpi_dashboard_management     : downward metrics + nominal upward reporting filtered at middle management
  3. codetermined_autonomous_team : reciprocal worker-manager-executive deliberative cross-review

Measurements:
  - n = 6 exact under both IIT_4_0_2023 and IIT_4_0_2026:
      whole-system micro phi_s (aligned all-1 and single-worker dissent d=1),
      maximal_complex(), pyphi.macro.complexes() (overall winner and tier-respecting winner),
      pyphi.actual.account() directional asymmetry (executives -> workers vs workers -> executives
      and full 3-tier top-down vs bottom-up).
  - n = 16, 20 scaling with mip_search="UPPER_BOUND" under IIT_4_0_2026:
      phi_s, partition_score, and specified_state_certified on all-1 and d=1 dissent.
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
    "invasive_bossware_lockin",
    "kpi_dashboard_management",
    "codetermined_autonomous_team",
]


def _sigmoid(x: float) -> float:
    if x >= 0:
        return 1.0 / (1.0 + math.exp(-x))
    ex = math.exp(x)
    return ex / (1.0 + ex)


def _spin(bit: int) -> float:
    return 1.0 if bit == 1 else -1.0


def build_workplace_factors(
    n: int,
    regime: str,
    scale_3parent: bool = False,
) -> tuple[list[np.ndarray], list[list[int]], dict[str, list[int]]]:
    """Build FactoredTPM for a 3-tier workplace of size n."""
    assert regime in REGIMES, f"Unknown regime: {regime}"
    if n == 6:
        n_e, n_m, n_w = 2, 2, 2
    else:
        n_e = max(2, n // 4)
        n_m = max(2, n // 4)
        n_w = n - n_e - n_m

    tiers = {
        "executives": list(range(0, n_e)),
        "managers": list(range(n_e, n_e + n_m)),
        "workers": list(range(n_e + n_m, n)),
    }

    factors: list[np.ndarray] = []
    parents_list: list[list[int]] = []

    for u in range(n):
        if u < n_e:
            role = "E"
            local = u
            peer = (local + 1) % n_e
            mgr = n_e + (local % n_m)
            wrk = n_e + n_m + (local % n_w)
            if regime == "invasive_bossware_lockin":
                pars = sorted({u, peer})
            elif regime == "kpi_dashboard_management":
                # Nominal upward reporting filtered through middle managers; zero direct worker-to-executive channel
                pars = sorted({u, peer, mgr})
            else:  # codetermined_autonomous_team
                pars = sorted({u, mgr, wrk}) if scale_3parent else sorted({u, peer, mgr, wrk})

        elif u < n_e + n_m:
            role = "M"
            local = u - n_e
            peer = n_e + ((local + 1) % n_m)
            ex = local % n_e
            wrk = n_e + n_m + (local % n_w)
            if regime == "invasive_bossware_lockin":
                pars = sorted({u, ex, peer})
            else:
                pars = sorted({u, ex, wrk}) if scale_3parent else sorted({u, peer, ex, wrk})

        else:
            role = "W"
            local = u - n_e - n_m
            peer = n_e + n_m + ((local + 1) % n_w)
            mgr = n_e + (local % n_m)
            hr_eng = (1 if n_e >= 2 else 0) if (local % 2 == 1 or n == 6) else (local % n_e)
            if regime == "invasive_bossware_lockin":
                pars = sorted({u, mgr, hr_eng})
            elif regime == "kpi_dashboard_management":
                pars = sorted({u, peer, mgr}) if scale_3parent else sorted({u, mgr, hr_eng})
            else:  # codetermined_autonomous_team
                pars = sorted({u, peer, mgr}) if scale_3parent else sorted({u, peer, mgr, hr_eng})

        k = len(pars)
        f = np.zeros((2,) * k + (2,), dtype=np.float64)
        idx_map = {p: i for i, p in enumerate(pars)}

        for bits in np.ndindex((2,) * k):
            s_self = _spin(bits[idx_map[u]])
            if regime == "invasive_bossware_lockin":
                if role == "E":
                    s_peer = _spin(bits[idx_map[peer]])
                    p1 = _sigmoid(0.6 * s_self + 2.0 * s_peer)
                elif role == "M":
                    s_ex = _spin(bits[idx_map[ex]])
                    s_peer = _spin(bits[idx_map[peer]])
                    p1 = _sigmoid(0.4 * s_self + 2.2 * s_ex + 0.4 * s_peer)
                else:  # W
                    s_mgr = _spin(bits[idx_map[mgr]])
                    s_hr = _spin(bits[idx_map[hr_eng]])
                    p1 = _sigmoid(0.2 * s_self + 1.6 * s_mgr + 1.6 * s_hr)

            elif regime == "kpi_dashboard_management":
                # Filtered upward KPI reporting: managers absorb worker signals, send attenuated summary to executives
                if role == "E":
                    s_peer = _spin(bits[idx_map[peer]])
                    s_mgr = _spin(bits[idx_map[mgr]])
                    p1 = _sigmoid(0.6 * s_self + 1.75 * s_peer + 0.35 * s_mgr)
                elif role == "M":
                    s_ex = _spin(bits[idx_map[ex]])
                    s_wrk = _spin(bits[idx_map[wrk]])
                    peer_term = 0.3 * _spin(bits[idx_map[peer]]) if peer in idx_map else 0.0
                    p1 = _sigmoid(0.4 * s_self + 1.7 * s_ex + 0.65 * s_wrk + peer_term)
                else:  # W
                    s_mgr = _spin(bits[idx_map[mgr]])
                    hr_term = 1.4 * _spin(bits[idx_map[hr_eng]]) if hr_eng in idx_map else 0.0
                    peer_term = 0.55 * _spin(bits[idx_map[peer]]) if peer in idx_map else 0.0
                    p1 = _sigmoid(0.3 * s_self + 1.3 * s_mgr + hr_term + peer_term)

            else:  # codetermined_autonomous_team
                # Reciprocal worker-manager-executive deliberative cross-review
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
        "excludes_workers": bool(covered) and not bool(covered & {4, 5}),
        "executive_only": bool(covered) and covered.issubset({0, 1}),
        "tier_respecting_win_phi": round(tr_win_phi, 6),
        "tier_respecting_win_groups": tr_win_groups,
        "tier_respecting_unifies_all_tiers": bool(tr_covered & {0, 1}) and bool(tr_covered & {2, 3}) and bool(tr_covered & {4, 5}),
    }


def eval_regime_n6(regime: str) -> dict[str, Any]:
    factors, parents, tiers = build_workplace_factors(6, regime, scale_3parent=False)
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

    exec_to_wrk = 0.0
    wrk_to_exec = 0.0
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
            exec_to_wrk += a
        if (m_set & {4, 5}) and (p_set & {0, 1}):
            wrk_to_exec += a
        if min(_tier_of(u) for u in link.mechanism) < max(_tier_of(u) for u in link.purview):
            top_down += a
        if max(_tier_of(u) for u in link.mechanism) > min(_tier_of(u) for u in link.purview):
            bottom_up += a

    ew_asym = (exec_to_wrk - wrk_to_exec) / max(1e-12, exec_to_wrk + wrk_to_exec) if (exec_to_wrk + wrk_to_exec) > 0 else 0.0
    td_asym = (top_down - bottom_up) / max(1e-12, top_down + bottom_up) if (top_down + bottom_up) > 0 else 0.0

    return {
        "regime": regime,
        "tiers": tiers,
        "formalisms": by_formalism,
        "actual_causation": {
            "total_cause_alpha": round(total_cause, 6),
            "total_effect_alpha": round(total_effect, 6),
            "executives_to_workers_alpha": round(exec_to_wrk, 6),
            "workers_to_executives_alpha": round(wrk_to_exec, 6),
            "ew_asymmetry_index": round(ew_asym, 4),
            "top_down_alpha": round(top_down, 6),
            "bottom_up_alpha": round(bottom_up, 6),
            "td_asymmetry_index": round(td_asym, 4),
        },
    }


def run_large_n_scaling() -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    for n in (16, 20):
        st_all1 = (1,) * n
        st_d1 = (1,) * (n - 1) + (0,)
        for regime in REGIMES:
            factors, parents, tiers = build_workplace_factors(n, regime, scale_3parent=True)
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
                "tier_sizes": [len(tiers["executives"]), len(tiers["managers"]), len(tiers["workers"])],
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
    print("=== WORKPLACE BOSSWARE SURVEILLANCE VS AUTONOMOUS TEAM GOVERNANCE (n=6) ===", flush=True)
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
            f"(e->w={ac['executives_to_workers_alpha']:.2f}, w->e={ac['workers_to_executives_alpha']:.2f})",
            flush=True,
        )

    print("\n=== LARGE-N SCALING (n=16, 20, UPPER_BOUND, IIT_4_0_2026) ===", flush=True)
    part_b = run_large_n_scaling()

    out_dir = Path(__file__).resolve().parent / "results"
    out_dir.mkdir(parents=True, exist_ok=True)
    summary = {
        "study": "pyphi2_workplace_bossware_vs_autonomy",
        "pyphi_version": pyphi.__version__,
        "part_a_n6_exact": part_a,
        "part_b_large_n_scaling": part_b,
    }
    (out_dir / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")
    print(f"\nDone in {time.perf_counter() - t0:.2f}s. Saved {out_dir / 'summary.json'}", flush=True)


if __name__ == "__main__":
    main()
