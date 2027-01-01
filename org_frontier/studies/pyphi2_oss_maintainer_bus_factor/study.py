#!/usr/bin/env python3
"""Parallel Stream B3 — Study 1:
Open-Source Governance & Bus-Factor Capture
(n = 6 Exact IIT_4_0_2023 & IIT_4_0_2026 + Bus-Factor-1 Loss + n = 16, 20 UPPER_BOUND Scaling).

6-unit open-source project architecture:
  [0]    lead / BDFL or corporate sponsor  (maintainer tier)
  [1]    co-maintainer / CI gate           (maintainer tier)
  [2, 3] core reviewers                    (reviewer tier)
  [4, 5] community contributors            (contributor tier)

Four governance regimes:
  1. corporate_captured_oss   : sponsor controls merge/CI, zero contributor feedback
  2. bdfl_bottleneck          : single maintainer hub [0] with bidirectional feedback only through [0]
  3. maintainer_council       : shared merge authority across [0, 1] + reviewer feedback + contributor->reviewer
  4. federated_rfc_governance : cross-cutting Mobius-like RFC + deliberative contributor review feedback

Includes Bus-Factor-1 loss test: freezing unit [0] as background condition (subset=(1..n-1))
at n = 6, 16, 20 to compare surviving integration after losing the lead/BDFL.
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
    "corporate_captured_oss",
    "bdfl_bottleneck",
    "maintainer_council",
    "federated_rfc_governance",
]


def _sigmoid(x: float) -> float:
    if x >= 0:
        return 1.0 / (1.0 + math.exp(-x))
    ex = math.exp(x)
    return ex / (1.0 + ex)


def _spin(bit: int) -> float:
    return 1.0 if bit == 1 else -1.0


def build_oss_factors(
    n: int,
    regime: str,
    scale_3parent: bool = False,
) -> tuple[list[np.ndarray], list[list[int]], dict[str, list[int]]]:
    assert regime in REGIMES, f"Unknown regime: {regime}"
    if n == 6:
        n_m, n_r, n_c = 2, 2, 2
    else:
        n_m = max(2, n // 4)
        n_r = max(2, n // 4)
        n_c = n - n_m - n_r

    tiers = {
        "maintainers": list(range(0, n_m)),
        "reviewers": list(range(n_m, n_m + n_r)),
        "contributors": list(range(n_m + n_r, n)),
    }

    factors: list[np.ndarray] = []
    parents_list: list[list[int]] = []

    for u in range(n):
        if regime == "bdfl_bottleneck":
            # All feedback routes exclusively through BDFL [0] (at n>=16, 2-level star through [0] and 4 lieutenants)
            if n <= 8:
                if u == 0:
                    pars = list(range(n))
                else:
                    pars = sorted({0, u})
            else:
                n_lt = 4
                if u == 0:
                    pars = [0] + list(range(1, 1 + n_lt))
                elif u <= n_lt:
                    # Lieutenant connects to BDFL [0] and its assigned contributors (<= 4)
                    my_subs = [w for w in range(1 + n_lt, n) if 1 + ((w - 1 - n_lt) % n_lt) == u]
                    pars = sorted({0, u, *my_subs[:3]})
                else:
                    lt = 1 + ((u - 1 - n_lt) % n_lt)
                    pars = sorted({lt, u})

            k = len(pars)
            f = np.zeros((2,) * k + (2,), dtype=np.float64)
            idx_map = {p: i for i, p in enumerate(pars)}
            nbrs = [p for p in pars if p != u]
            deg = len(nbrs)
            for bits in np.ndindex((2,) * k):
                h = 0.5 * _spin(bits[idx_map[u]])
                if deg > 0:
                    w = 2.0 / deg
                    h += sum(w * _spin(bits[idx_map[v]]) for v in nbrs)
                p1 = _sigmoid(h)
                f[bits + (0,)] = 1.0 - p1
                f[bits + (1,)] = p1
            factors.append(f)
            parents_list.append(pars)
            continue

        if u < n_m:
            role = "M"
            local = u
            peer = (local + 1) % n_m
            rev = n_m + (local % n_r)
            con = n_m + n_r + (local % n_c)
            if regime == "corporate_captured_oss":
                pars = sorted({u, peer})
            elif regime == "maintainer_council":
                pars = sorted({u, peer, rev})
            else:  # federated_rfc_governance
                pars = sorted({u, peer, rev, con}) if not scale_3parent else sorted({u, rev, con})

        elif u < n_m + n_r:
            role = "R"
            local = u - n_m
            peer = n_m + ((local + 1) % n_r)
            mnt = local % n_m
            con = n_m + n_r + (local % n_c)
            if regime == "corporate_captured_oss":
                pars = sorted({u, mnt, peer})
            elif regime == "maintainer_council":
                pars = sorted({u, mnt, con}) if scale_3parent else sorted({u, peer, mnt, con})
            else:  # federated_rfc_governance
                pars = sorted({u, peer, mnt, con}) if not scale_3parent else sorted({u, mnt, con})

        else:
            role = "C"
            local = u - n_m - n_r
            peer = n_m + n_r + ((local + 1) % n_c)
            rev = n_m + (local % n_r)
            ci_gate = 1 if n_m >= 2 else 0
            if regime == "corporate_captured_oss":
                pars = sorted({u, rev, ci_gate})
            elif regime == "maintainer_council":
                pars = sorted({u, peer, rev}) if scale_3parent else sorted({u, peer, rev, ci_gate})
            else:  # federated_rfc_governance
                pars = sorted({u, peer, rev, (local % n_m)}) if not scale_3parent else sorted({u, peer, rev})

        k = len(pars)
        f = np.zeros((2,) * k + (2,), dtype=np.float64)
        idx_map = {p: i for i, p in enumerate(pars)}

        for bits in np.ndindex((2,) * k):
            s_self = _spin(bits[idx_map[u]])
            if regime == "corporate_captured_oss":
                if role == "M":
                    p1 = _sigmoid(0.6 * s_self + 2.0 * _spin(bits[idx_map[peer]]))
                elif role == "R":
                    p1 = _sigmoid(0.4 * s_self + 2.1 * _spin(bits[idx_map[mnt]]) + 0.4 * _spin(bits[idx_map[peer]]))
                else:
                    p1 = _sigmoid(0.2 * s_self + 1.6 * _spin(bits[idx_map[rev]]) + 1.6 * _spin(bits[idx_map[ci_gate]]))

            elif regime == "maintainer_council":
                if role == "M":
                    p1 = _sigmoid(0.5 * s_self + 1.2 * _spin(bits[idx_map[peer]]) + 1.0 * _spin(bits[idx_map[rev]]))
                elif role == "R":
                    pt = 0.4 * _spin(bits[idx_map[peer]]) if peer in idx_map else 0.0
                    p1 = _sigmoid(0.4 * s_self + 1.2 * _spin(bits[idx_map[mnt]]) + 0.9 * _spin(bits[idx_map[con]]) + pt)
                else:
                    ct = 0.6 * _spin(bits[idx_map[ci_gate]]) if ci_gate in idx_map else 0.0
                    p1 = _sigmoid(0.4 * s_self + 1.1 * _spin(bits[idx_map[rev]]) + 0.7 * _spin(bits[idx_map[peer]]) + ct)

            else:  # federated_rfc_governance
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
    win_phi, win_groups = 0.0, []
    for cx in mres.complexes:
        phi = float(cx.phi)
        if phi > win_phi:
            win_phi = phi
            mus = getattr(cx, "macro_units", None)
            if mus:
                win_groups = [
                    sorted(int(x) for x in (getattr(u, "micro_constituents", None) or u.constituents))
                    for u in mus
                ]
            else:
                win_groups = [[int(i)] for i in cx.unit_indices]
    covered = {u for g in win_groups for u in g}
    return {
        "win_phi": round(win_phi, 6),
        "win_groups": win_groups,
        "unifies_all_tiers": bool(covered & {0, 1}) and bool(covered & {2, 3}) and bool(covered & {4, 5}),
    }


def eval_regime_n6(regime: str) -> dict[str, Any]:
    factors, parents, tiers = build_oss_factors(6, regime, scale_3parent=False)
    sub = pyphi.Substrate.from_factors(factors, parents)
    st_all1 = (1, 1, 1, 1, 1, 1)
    st_d1 = (1, 1, 1, 1, 1, 0)
    surviving_bf1 = (1, 2, 3, 4, 5)

    by_formalism: dict[str, Any] = {}
    for fname, preset in (("IIT_4_0_2023", pyphi.iit4_2023), ("IIT_4_0_2026", pyphi.iit4_2026)):
        with pyphi.config.override(preset, mip_search="EXACT"):
            phi_all1 = float(pyphi.System(sub, st_all1).sia().phi)
            phi_d1 = float(pyphi.System(sub, st_d1).sia().phi)
            phi_bf1 = float(pyphi.System(sub, st_all1, subset=surviving_bf1).sia().phi)
            mc = sub.maximal_complex(st_all1)
            mc_phi = float(mc.phi) if mc is not None else 0.0
            mc_units = [int(i) for i in mc.unit_indices] if mc is not None else []
            macro_info = _extract_macro(sub, st_all1)
        by_formalism[fname] = {
            "phi_all1": round(phi_all1, 6),
            "phi_d1": round(phi_d1, 6),
            "phi_bus_factor_1_surviving": round(phi_bf1, 6),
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

    td, bu, mc_a, cm_a = 0.0, 0.0, 0.0, 0.0
    total_cause = float(sum(link.alpha for link in acc.irreducible_causes))
    total_effect = 0.0
    for link in acc.irreducible_effects:
        a = float(link.alpha)
        total_effect += a
        ms, ps = set(link.mechanism), set(link.purview)
        if (ms & {0, 1}) and (ps & {4, 5}):
            mc_a += a
        if (ms & {4, 5}) and (ps & {0, 1}):
            cm_a += a
        if min(_tier_of(u) for u in link.mechanism) < max(_tier_of(u) for u in link.purview):
            td += a
        if max(_tier_of(u) for u in link.mechanism) > min(_tier_of(u) for u in link.purview):
            bu += a

    td_asym = (td - bu) / max(1e-12, td + bu) if (td + bu) > 0 else 0.0
    return {
        "regime": regime,
        "tiers": tiers,
        "formalisms": by_formalism,
        "actual_causation": {
            "total_cause_alpha": round(total_cause, 6),
            "total_effect_alpha": round(total_effect, 6),
            "maintainers_to_contributors_alpha": round(mc_a, 6),
            "contributors_to_maintainers_alpha": round(cm_a, 6),
            "top_down_alpha": round(td, 6),
            "bottom_up_alpha": round(bu, 6),
            "td_asymmetry_index": round(td_asym, 4),
        },
    }


def run_large_n_scaling() -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    for n in (16, 20):
        st_all1 = (1,) * n
        surviving_bf1 = tuple(range(1, n))
        for regime in REGIMES:
            factors, parents, tiers = build_oss_factors(n, regime, scale_3parent=True)
            sub = pyphi.Substrate.from_factors(factors, parents)
            t0 = time.perf_counter()
            with pyphi.config.override(pyphi.iit4_2026, mip_search="UPPER_BOUND"):
                sia1 = pyphi.System(sub, st_all1).sia()
                siab = pyphi.System(sub, st_all1, subset=surviving_bf1).sia()
            dt = time.perf_counter() - t0
            row = {
                "n": n,
                "regime": regime,
                "phi_all1": round(float(sia1.phi), 6),
                "certified_all1": bool(getattr(sia1, "specified_state_certified", False)),
                "phi_bus_factor_1_surviving": round(float(siab.phi), 6),
                "certified_bf1": bool(getattr(siab, "specified_state_certified", False)),
                "time_s": round(dt, 4),
            }
            rows.append(row)
            print(
                f"  [OSS SCALE n={n:2d} {regime:25s}] phi={row['phi_all1']:.4f}(cert={row['certified_all1']}) "
                f"bf1_surv={row['phi_bus_factor_1_surviving']:.4f}(cert={row['certified_bf1']}) t={row['time_s']:.3f}s",
                flush=True,
            )
    return rows


def main() -> None:
    t0 = time.perf_counter()
    print("=== OSS GOVERNANCE & BUS-FACTOR CAPTURE (n=6) ===", flush=True)
    part_a = []
    for regime in REGIMES:
        r = eval_regime_n6(regime)
        part_a.append(r)
        f26 = r["formalisms"]["IIT_4_0_2026"]
        ac = r["actual_causation"]
        print(
            f"  [{regime:25s}] phi26={f26['phi_all1']:.4f} d1={f26['phi_d1']:.4f} bf1_surv={f26['phi_bus_factor_1_surviving']:.4f} | "
            f"mc={f26['mc_phi']:.4f}{f26['mc_units']} | macro={f26['macro']['win_phi']:.4f}{f26['macro']['win_groups']} | "
            f"AC asym={ac['td_asymmetry_index']:+.2f} mc=({ac['maintainers_to_contributors_alpha']:.2f},{ac['contributors_to_maintainers_alpha']:.2f})",
            flush=True,
        )

    print("=== OSS LARGE-N SCALING & BUS-FACTOR-1 (n=16, 20) ===", flush=True)
    part_b = run_large_n_scaling()

    out = {
        "study": "pyphi2_oss_maintainer_bus_factor",
        "pyphi_version": pyphi.__version__,
        "elapsed_s": round(time.perf_counter() - t0, 3),
        "part_a_n6_regimes": part_a,
        "part_b_large_n_scaling": part_b,
    }
    out_path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).parent / "results" / "summary.json"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(out, indent=2) + "\n", encoding="utf-8")
    print(f"OSS STUDY DONE elapsed_s={out['elapsed_s']}")


if __name__ == "__main__":
    main()
