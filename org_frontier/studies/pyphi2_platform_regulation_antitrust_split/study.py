#!/usr/bin/env python3
"""Parallel Stream B2 — Study 2:
Antitrust Structural Separation vs Interoperability Mandates
(n = 6 Exact IIT_4_0_2023 & IIT_4_0_2026 + n = 16, 20 UPPER_BOUND Scaling).

Starts from a captured 6-unit platform monopoly:
  controllers    = [0, 1]
  intermediaries = [2, 3]
  workers        = [4, 5]

Compares four regulatory remedies:
  1. monopoly_capture             : status quo coercive lock-in, zero upward worker feedback
  2. horizontal_breakup           : two disconnected 3-unit competing silos ({0,2,4} and {1,3,5})
                                    with mild internal feedback inside each silo, zero interoperability
  3. interoperability_portability : cross-platform worker switching and shared interoperable protocol
                                    feedback uniting both competing platforms
  4. fiduciary_board_cogovernance : public-interest fiduciary oversight + symmetric worker representation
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

REMEDIES = [
    "monopoly_capture",
    "horizontal_breakup",
    "interoperability_portability",
    "fiduciary_board_cogovernance",
]


def _sigmoid(x: float) -> float:
    if x >= 0:
        return 1.0 / (1.0 + math.exp(-x))
    ex = math.exp(x)
    return ex / (1.0 + ex)


def _spin(bit: int) -> float:
    return 1.0 if bit == 1 else -1.0


def build_antitrust_factors(
    n: int,
    remedy: str,
    scale_3parent: bool = False,
) -> tuple[list[np.ndarray], list[list[int]], dict[str, list[int]]]:
    assert remedy in REMEDIES, f"Unknown remedy: {remedy}"
    if n == 6:
        n_c, n_m, n_w = 2, 2, 2
    else:
        n_c = max(2, n // 4)
        n_m = max(2, n // 4)
        n_w = n - n_c - n_m

    tiers = {
        "controllers": list(range(0, n_c)),
        "intermediaries": list(range(n_c, n_c + n_m)),
        "workers": list(range(n_c + n_m, n)),
    }

    factors: list[np.ndarray] = []
    parents_list: list[list[int]] = []

    for u in range(n):
        if u < n_c:
            role = "C"
            local = u
            side = local % 2  # Platform A (0) vs Platform B (1)
            peer = (local + 1) % n_c
            same_side_peer = ((local + 2) % n_c) if n_c >= 4 else local
            inter = n_c + (local % n_m)
            other_inter = n_c + ((local + 1) % n_m)
            wrk = n_c + n_m + (local % n_w)

            if remedy == "monopoly_capture":
                pars = sorted({u, peer})
            elif remedy == "horizontal_breakup":
                # Disconnected competing silos: controller only interacts with its own silo's intermediary
                pars = sorted({u, same_side_peer, inter})
            elif remedy == "interoperability_portability":
                # Competing controller responds to own intermediary AND cross-platform worker switching/portability
                pars = sorted({u, inter, wrk}) if scale_3parent else sorted({u, other_inter, inter, wrk})
            else:  # fiduciary_board_cogovernance
                pars = sorted({u, inter, wrk}) if scale_3parent else sorted({u, peer, inter, wrk})

        elif u < n_c + n_m:
            role = "M"
            local = u - n_c
            peer = n_c + ((local + 1) % n_m)
            same_side_peer = n_c + (((local + 2) % n_m) if n_m >= 4 else local)
            ctrl = local % n_c
            wrk = n_c + n_m + (local % n_w)

            if remedy == "monopoly_capture":
                pars = sorted({u, ctrl, peer})
            elif remedy == "horizontal_breakup":
                # Silo intermediary: strictly within own platform (ctrl + own worker, no cross-platform link)
                pars = sorted({u, ctrl, wrk})
            elif remedy == "interoperability_portability":
                # Shared interoperable protocol bridges intermediaries across platforms
                pars = sorted({u, ctrl, peer}) if scale_3parent else sorted({u, ctrl, peer, wrk})
            else:  # fiduciary_board_cogovernance
                pars = sorted({u, ctrl, wrk}) if scale_3parent else sorted({u, peer, ctrl, wrk})

        else:
            role = "W"
            local = u - n_c - n_m
            peer = n_c + n_m + ((local + 1) % n_w)
            inter = n_c + (local % n_m)
            ctrl = local % n_c

            if remedy == "monopoly_capture":
                pars = sorted({u, inter, ctrl})
            elif remedy == "horizontal_breakup":
                # Worker locked into own silo's controller & intermediary (no cross-platform switching)
                pars = sorted({u, inter, ctrl})
            elif remedy == "interoperability_portability":
                # Worker portability: workers coordinate/switch across platforms (peer) + respond to protocol (inter)
                pars = sorted({u, peer, inter}) if scale_3parent else sorted({u, peer, inter, ctrl})
            else:  # fiduciary_board_cogovernance
                pars = sorted({u, peer, inter}) if scale_3parent else sorted({u, peer, inter, ctrl})

        k = len(pars)
        f = np.zeros((2,) * k + (2,), dtype=np.float64)
        idx_map = {p: i for i, p in enumerate(pars)}

        for bits in np.ndindex((2,) * k):
            s_self = _spin(bits[idx_map[u]])
            if remedy == "monopoly_capture":
                if role == "C":
                    p1 = _sigmoid(0.6 * s_self + 2.0 * _spin(bits[idx_map[peer]]))
                elif role == "M":
                    p1 = _sigmoid(0.4 * s_self + 2.1 * _spin(bits[idx_map[ctrl]]) + 0.4 * _spin(bits[idx_map[peer]]))
                else:
                    p1 = _sigmoid(0.2 * s_self + 1.6 * _spin(bits[idx_map[inter]]) + 1.6 * _spin(bits[idx_map[ctrl]]))

            elif remedy == "horizontal_breakup":
                # Two isolated competing silos: mild internal feedback within each silo, zero cross-platform coupling
                if role == "C":
                    sp = 0.8 * _spin(bits[idx_map[same_side_peer]]) if same_side_peer != u else 0.0
                    p1 = _sigmoid(0.8 * s_self + sp + 0.9 * _spin(bits[idx_map[inter]]))
                elif role == "M":
                    p1 = _sigmoid(0.4 * s_self + 1.8 * _spin(bits[idx_map[ctrl]]) + 0.6 * _spin(bits[idx_map[wrk]]))
                else:
                    p1 = _sigmoid(0.3 * s_self + 1.5 * _spin(bits[idx_map[inter]]) + 1.4 * _spin(bits[idx_map[ctrl]]))

            elif remedy == "interoperability_portability":
                # Shared protocol + worker portability across competing platforms
                if role == "C":
                    oi = 0.7 * _spin(bits[idx_map[other_inter]]) if other_inter in idx_map else 0.0
                    p1 = _sigmoid(0.4 * s_self + 1.1 * _spin(bits[idx_map[inter]]) + 1.0 * _spin(bits[idx_map[wrk]]) + oi)
                elif role == "M":
                    wt = 0.8 * _spin(bits[idx_map[wrk]]) if wrk in idx_map else 0.0
                    p1 = _sigmoid(0.4 * s_self + 1.1 * _spin(bits[idx_map[ctrl]]) + 1.0 * _spin(bits[idx_map[peer]]) + wt)
                else:
                    ct = 0.7 * _spin(bits[idx_map[ctrl]]) if ctrl in idx_map else 0.0
                    p1 = _sigmoid(0.4 * s_self + 1.1 * _spin(bits[idx_map[peer]]) + 1.0 * _spin(bits[idx_map[inter]]) + ct)

            else:  # fiduciary_board_cogovernance
                # Symmetric deliberative parity + fiduciary cross-check across all tiers
                other_bits = [bits[idx_map[p]] for p in pars if p != u]
                target = 1 if (sum(other_bits) % 2 == len(other_bits) % 2) else 0
                p_par = 0.88 if target == 1 else 0.12
                mean_spin = sum(_spin(b) for b in other_bits) / max(1, len(other_bits))
                p_align = _sigmoid(0.4 * s_self + 1.6 * mean_spin)
                p1 = 0.75 * p_par + 0.25 * p_align

            f[bits + (0,)] = 1.0 - p1
            f[bits + (1,)] = p1

        factors.append(f)
        parents_list.append(pars)

    return factors, parents_list, tiers


def _extract_macro(sub: pyphi.Substrate, state: tuple[int, ...]) -> dict[str, Any]:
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

    win_phi, win_groups = 0.0, []
    tr_phi, tr_groups = 0.0, []
    for cx in mres.complexes:
        phi = float(cx.phi)
        groups = _groups_of(cx)
        if phi > win_phi:
            win_phi, win_groups = phi, groups
        if all(len({_tier_of(u) for u in g}) == 1 for g in groups) and phi > tr_phi:
            tr_phi, tr_groups = phi, groups

    covered = {u for g in win_groups for u in g}
    return {
        "win_phi": round(win_phi, 6),
        "win_groups": win_groups,
        "unifies_all_tiers": bool(covered & {0, 1}) and bool(covered & {2, 3}) and bool(covered & {4, 5}),
        "bridges_both_platforms": bool(covered & {0, 2, 4}) and bool(covered & {1, 3, 5}),
        "tier_respecting_win_phi": round(tr_phi, 6),
        "tier_respecting_win_groups": tr_groups,
    }


def eval_remedy_n6(remedy: str) -> dict[str, Any]:
    factors, parents, tiers = build_antitrust_factors(6, remedy, scale_3parent=False)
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
            macro_info = _extract_macro(sub, st_all1)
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

    cw, wc, td, bu = 0.0, 0.0, 0.0, 0.0
    total_cause = float(sum(link.alpha for link in acc.irreducible_causes))
    total_effect = 0.0
    for link in acc.irreducible_effects:
        a = float(link.alpha)
        total_effect += a
        ms, ps = set(link.mechanism), set(link.purview)
        if (ms & {0, 1}) and (ps & {4, 5}):
            cw += a
        if (ms & {4, 5}) and (ps & {0, 1}):
            wc += a
        if min(_tier_of(u) for u in link.mechanism) < max(_tier_of(u) for u in link.purview):
            td += a
        if max(_tier_of(u) for u in link.mechanism) > min(_tier_of(u) for u in link.purview):
            bu += a

    td_asym = (td - bu) / max(1e-12, td + bu) if (td + bu) > 0 else 0.0
    cw_asym = (cw - wc) / max(1e-12, cw + wc) if (cw + wc) > 0 else 0.0

    return {
        "remedy": remedy,
        "tiers": tiers,
        "formalisms": by_formalism,
        "actual_causation": {
            "total_cause_alpha": round(total_cause, 6),
            "total_effect_alpha": round(total_effect, 6),
            "controllers_to_workers_alpha": round(cw, 6),
            "workers_to_controllers_alpha": round(wc, 6),
            "cw_asymmetry_index": round(cw_asym, 4),
            "top_down_alpha": round(td, 6),
            "bottom_up_alpha": round(bu, 6),
            "td_asymmetry_index": round(td_asym, 4),
        },
    }


def run_large_n_scaling() -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    for n in (16, 20):
        st_all1 = (1,) * n
        st_d1 = (1,) * (n - 1) + (0,)
        for remedy in REMEDIES:
            factors, parents, tiers = build_antitrust_factors(n, remedy, scale_3parent=True)
            sub = pyphi.Substrate.from_factors(factors, parents)
            t0 = time.perf_counter()
            with pyphi.config.override(pyphi.iit4_2026, mip_search="UPPER_BOUND"):
                sia1 = pyphi.System(sub, st_all1).sia()
                siad = pyphi.System(sub, st_d1).sia()
            dt = time.perf_counter() - t0
            row = {
                "n": n,
                "remedy": remedy,
                "formalism": "IIT_4_0_2026",
                "tier_sizes": [len(tiers["controllers"]), len(tiers["intermediaries"]), len(tiers["workers"])],
                "phi_all1": round(float(sia1.phi), 6),
                "pscore_all1": round(float(sia1.partition_score or 0.0), 6),
                "certified_all1": bool(getattr(sia1, "specified_state_certified", False)),
                "phi_d1": round(float(siad.phi), 6),
                "certified_d1": bool(getattr(siad, "specified_state_certified", False)),
                "time_s": round(dt, 4),
            }
            rows.append(row)
            print(
                f"  [SCALE n={n:2d} {remedy:29s}] phi1={row['phi_all1']:.4f}(cert={row['certified_all1']}) "
                f"d1={row['phi_d1']:.4f}(cert={row['certified_d1']}) t={row['time_s']:.3f}s",
                flush=True,
            )
    return rows


def main() -> None:
    t0 = time.perf_counter()
    print("=== ANTITRUST SEPARATION VS INTEROPERABILITY (n=6) ===", flush=True)
    part_a = []
    for remedy in REMEDIES:
        r = eval_remedy_n6(remedy)
        part_a.append(r)
        f23 = r["formalisms"]["IIT_4_0_2023"]
        f26 = r["formalisms"]["IIT_4_0_2026"]
        ac = r["actual_causation"]
        print(
            f"  [{remedy:29s}] 2023={f23['phi_all1']:.4f}(d1={f23['phi_d1']:.4f}) "
            f"2026={f26['phi_all1']:.4f}(d1={f26['phi_d1']:.4f}) | "
            f"mc26={f26['mc_phi']:.4f}{f26['mc_units']} | "
            f"macro26={f26['macro']['win_phi']:.4f}{f26['macro']['win_groups']} | "
            f"AC td={ac['top_down_alpha']:.2f} bu={ac['bottom_up_alpha']:.2f} asym={ac['td_asymmetry_index']:+.2f} "
            f"cw=({ac['controllers_to_workers_alpha']:.2f},{ac['workers_to_controllers_alpha']:.2f})",
            flush=True,
        )

    print("=== ANTITRUST LARGE-N SCALING (n=16, 20) ===", flush=True)
    part_b = run_large_n_scaling()

    out = {
        "study": "pyphi2_platform_regulation_antitrust_split",
        "pyphi_version": pyphi.__version__,
        "elapsed_s": round(time.perf_counter() - t0, 3),
        "part_a_n6_remedies": part_a,
        "part_b_large_n_scaling": part_b,
    }
    out_path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).parent / "results" / "summary.json"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(out, indent=2) + "\n", encoding="utf-8")
    print(f"ANTITRUST STUDY DONE elapsed_s={out['elapsed_s']}")


if __name__ == "__main__":
    main()
