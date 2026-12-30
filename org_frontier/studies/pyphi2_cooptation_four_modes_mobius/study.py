#!/usr/bin/env python3
"""Round 43 Track 1 & 2:
  Part A: Four-Mode Cooptation & Stark's Mobius Form on a 6-unit Platform-Intermediary-Worker
          network (controllers=[0,1], intermediaries=[2,3], workers=[4,5]):
          - Threat (top-down coercive clamping, zero upward feedback)
          - Blackmail (conditional asymmetric state-dependent leverage / lock-in)
          - Inspiration (symmetric charismatic norm-alignment across all tiers)
          - Reason (bidirectional deliberative parity/cross-check coupling across all tiers)
          Evaluates all 4 pure modes (IIT_4_0_2023 & IIT_4_0_2026), 6 pairwise 50/50 blends,
          4-way equal Mobius blend, and coercive-to-deliberative sweep w in {0, 0.25, 0.5, 0.75, 1.0}
          across micro phi_s, maximal_complex(), macro.complexes(), and actual.account() asymmetry.
  Part B: Large-n scaling (n = 14, 16, 20, 24) of all 4 pure modes under PR #187 UPPER_BOUND
          with specified_state_certified and runtime recorded.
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


def build_platform_factors(
    n: int,
    weights: dict[str, float],
    scale_3parent: bool = False,
) -> tuple[list[np.ndarray], list[list[int]], dict[str, list[int]]]:
    """Build FactoredTPM for a 3-tier platform of size n (controllers, intermediaries, workers)
    as a convex blend of the four cooptation modes: threat, blackmail, inspiration, reason.
    Each unit has <= 4 parents so FactoredTPM scales effortlessly to n = 24+.
    """
    # Partition n units into 3 tiers: ~1/3 controllers, ~1/3 intermediaries, ~1/3 workers
    n_c = max(2, n // 3)
    n_m = max(2, (n - n_c) // 2)
    n_w = n - n_c - n_m
    tiers = {
        "controllers": list(range(0, n_c)),
        "intermediaries": list(range(n_c, n_c + n_m)),
        "workers": list(range(n_c + n_m, n)),
    }
    w_t = float(weights.get("threat", 0.0))
    w_b = float(weights.get("blackmail", 0.0))
    w_i = float(weights.get("inspiration", 0.0))
    w_r = float(weights.get("reason", 0.0))
    w_sum = w_t + w_b + w_i + w_r
    assert w_sum > 0, "Mode weights must sum to > 0"
    w_t, w_b, w_i, w_r = w_t / w_sum, w_b / w_sum, w_i / w_sum, w_r / w_sum

    factors, parents_list = [], []
    for u in range(n):
        if u < n_c:
            # Controller tier: self, peer controller, corresponding intermediary, corresponding worker
            peer = (u + 1) % n_c
            inter = n_c + (u % n_m)
            wrk = n_c + n_m + (u % n_w)
            pars = sorted({u, peer, inter}) if scale_3parent else sorted({u, peer, inter, wrk})
            role = "C"
            up_idx, down_idx, peer_idx, gate_idx = wrk, inter, peer, wrk
        elif u < n_c + n_m:
            # Intermediary tier: self, peer intermediary, corresponding controller, corresponding worker
            local = u - n_c
            peer = n_c + ((local + 1) % n_m)
            ctrl = local % n_c
            wrk = n_c + n_m + (local % n_w)
            pars = sorted({u, ctrl, wrk}) if scale_3parent else sorted({u, peer, ctrl, wrk})
            role = "M"
            up_idx, down_idx, peer_idx, gate_idx = ctrl, wrk, peer, ctrl
        else:
            # Worker tier: self, peer worker, corresponding intermediary, corresponding controller
            local = u - n_c - n_m
            peer = n_c + n_m + ((local + 1) % n_w)
            inter = n_c + (local % n_m)
            ctrl = local % n_c
            pars = sorted({u, peer, inter}) if scale_3parent else sorted({u, peer, inter, ctrl})
            role = "W"
            up_idx, down_idx, peer_idx, gate_idx = inter, ctrl, peer, ctrl

        pos = {p: idx for idx, p in enumerate(pars)}
        shape = (2,) * len(pars)
        p_on = np.empty(shape, dtype=np.float64)
        rng_u = np.random.default_rng(43000 + 100 * n + u)
        jit = rng_u.uniform(-0.005, 0.005, size=shape) if scale_3parent else np.zeros(shape)

        for bits in np.ndindex(*shape):
            s_self = 1.0 if bits[pos[u]] else -1.0
            s_peer = 1.0 if (peer_idx in pos and bits[pos[peer_idx]]) else (-1.0 if peer_idx in pos else 0.0)
            s_up = 1.0 if (up_idx in pos and bits[pos[up_idx]]) else (-1.0 if up_idx in pos else 0.0)
            s_down = 1.0 if (down_idx in pos and bits[pos[down_idx]]) else (-1.0 if down_idx in pos else 0.0)
            b_gate = bits[pos[gate_idx]] if gate_idx in pos else (bits[pos[up_idx]] if up_idx in pos else bits[pos[u]])
            b_self = bits[pos[u]]

            # 1. THREAT: strong top-down coercive clamping, zero upward feedback
            if role == "C":
                # Controllers couple only to themselves and peers (immune to lower tiers)
                p_threat = _sigmoid(1.4 * (s_self + s_peer))
            elif role == "M":
                # Intermediaries clamped by controllers
                p_threat = _sigmoid(2.2 * s_up + 0.4 * s_self)
            else:
                # Workers clamped by intermediaries & controllers
                p_threat = _sigmoid(2.4 * s_up + 0.8 * s_down + 0.2 * s_self)

            # 2. BLACKMAIL: conditional asymmetric state-dependent lock-in
            # Controllers ignore workers (only self+peer); if controller leverage bit == 1,
            # intermediary/worker is locked into compliance (p=0.95); if leverage bit == 0,
            # they drift with weak self-persistence (p=0.60 if self=1 else 0.40).
            if role == "C":
                p_blackmail = _sigmoid(1.3 * (s_self + s_peer))
            else:
                if b_gate == 1:
                    p_blackmail = 0.94
                else:
                    p_blackmail = 0.62 if b_self == 1 else 0.38

            # 3. INSPIRATION: symmetric charismatic mutual alignment across all tiers
            p_insp = _sigmoid(0.95 * (s_self + s_peer + s_up + s_down))

            # 4. REASON: bidirectional deliberative parity/cross-check sensitivity across all tiers
            # Each unit responds to the parity of its local + cross-tier deliberative neighborhood
            parity = sum(bits) % 2
            p_reason = 0.85 if parity == 1 else 0.15

            p_val = w_t * p_threat + w_b * p_blackmail + w_i * p_insp + w_r * p_reason + jit[bits]
            p_on[bits] = float(np.clip(p_val, 0.02, 0.98))

        factors.append(np.stack([1.0 - p_on, p_on], axis=-1))
        parents_list.append(pars)

    return factors, parents_list, tiers


def eval_mode_n6(
    name: str,
    weights: dict[str, float],
    also_2023: bool = False,
) -> dict[str, Any]:
    factors, parents, tiers = build_platform_factors(6, weights)
    sub = pyphi.Substrate.from_factors(factors, parents)
    # Test on unanimous active state (1,1,1,1,1,1) AND single-worker-dissent state (1,1,1,1,1,0)
    st_all1 = (1, 1, 1, 1, 1, 1)
    st_d1 = (1, 1, 1, 1, 1, 0)

    with pyphi.config.override(pyphi.iit4_2026, mip_search="EXACT"):
        phi_2026 = float(pyphi.System(sub, st_all1).sia().phi)
        phi_2026_d1 = float(pyphi.System(sub, st_d1).sia().phi)
        mc = sub.maximal_complex(st_all1)
        mc_phi = float(mc.phi) if mc is not None else 0.0
        mc_units = list(mc.unit_indices) if mc is not None else []

        # Macro coarse-graining (Marshall et al. 2026 intrinsic units, up to size 3)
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

    covered_units = {u for g in macro_win_groups for u in g}
    macro_unifies_all_tiers = (
        bool(covered_units & {0, 1})
        and bool(covered_units & {2, 3})
        and bool(covered_units & {4, 5})
    )
    macro_controller_only = bool(covered_units) and covered_units.issubset({0, 1})

    phi_2023 = None
    phi_2023_d1 = None
    if also_2023:
        with pyphi.config.override(pyphi.iit4_2023, mip_search="EXACT"):
            phi_2023 = round(float(pyphi.System(sub, st_all1).sia().phi), 6)
            phi_2023_d1 = round(float(pyphi.System(sub, st_d1).sia().phi), 6)

    # Actual causation (AC 2019) directional asymmetry on singleton + tier-pair mechanisms
    all6 = (0, 1, 2, 3, 4, 5)
    mechs = [(i,) for i in range(6)] + [(0, 1), (2, 3), (4, 5)]
    tr = actual.Transition(sub, st_all1, st_all1, all6, all6)
    acc = actual.account(tr, mechanisms=mechs)

    def _tier_of(u: int) -> int:
        return 0 if u < 2 else (1 if u < 4 else 2)

    # For effects: mechanism (cause at t) -> purview (effect at t+1)
    top_down_alpha = 0.0
    bottom_up_alpha = 0.0
    total_effect_alpha = 0.0
    total_cause_alpha = float(sum(link.alpha for link in acc.irreducible_causes))
    for link in acc.irreducible_effects:
        a = float(link.alpha)
        total_effect_alpha += a
        src_tier = min(_tier_of(u) for u in link.mechanism)
        dst_tier = max(_tier_of(u) for u in link.purview)
        if src_tier < dst_tier:
            top_down_alpha += a
        src_tier_max = max(_tier_of(u) for u in link.mechanism)
        dst_tier_min = min(_tier_of(u) for u in link.purview)
        if src_tier_max > dst_tier_min:
            bottom_up_alpha += a

    asym_ratio = (top_down_alpha - bottom_up_alpha) / max(1e-12, top_down_alpha + bottom_up_alpha)

    return {
        "mode": name,
        "weights": weights,
        "phi_2026_all1": round(phi_2026, 6),
        "phi_2026_d1": round(phi_2026_d1, 6),
        "phi_2023_all1": phi_2023,
        "phi_2023_d1": phi_2023_d1,
        "micro_mc_phi": round(mc_phi, 6),
        "micro_mc_units": mc_units,
        "macro_win_phi": round(macro_win_phi, 6),
        "macro_win_groups": macro_win_groups,
        "macro_unifies_all_tiers": macro_unifies_all_tiers,
        "macro_controller_only": macro_controller_only,
        "ac_total_cause_alpha": round(total_cause_alpha, 6),
        "ac_total_effect_alpha": round(total_effect_alpha, 6),
        "ac_top_down_alpha": round(top_down_alpha, 6),
        "ac_bottom_up_alpha": round(bottom_up_alpha, 6),
        "ac_asymmetry_index": round(asym_ratio, 4),
    }


def run_large_n_scaling() -> list[dict[str, Any]]:
    rows = []
    pure_modes = [
        ("threat", {"threat": 1.0}),
        ("blackmail", {"blackmail": 1.0}),
        ("inspiration", {"inspiration": 1.0}),
        ("reason", {"reason": 1.0}),
    ]
    for n in (14, 16, 20, 24):
        st_all1 = (1,) * n
        st_d1 = (1,) * (n - 1) + (0,)
        for mname, w in pure_modes:
            factors, parents, tiers = build_platform_factors(n, w, scale_3parent=True)
            sub = pyphi.Substrate.from_factors(factors, parents)
            t0 = time.perf_counter()
            with pyphi.config.override(pyphi.iit4_2026, mip_search="UPPER_BOUND"):
                sia1 = pyphi.System(sub, st_all1).sia()
                siad = pyphi.System(sub, st_d1).sia()
            dt = time.perf_counter() - t0
            row = {
                "n": n,
                "mode": mname,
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
                f"  [SCALE n={n:2d} {mname:11s}] phi1={row['phi_all1']:.4f} (cert={row['certified_all1']}) "
                f"phi_d1={row['phi_d1']:.4f} (cert={row['certified_d1']}) t={row['time_s']:.3f}s",
                flush=True,
            )
    return rows


def main() -> None:
    t0 = time.perf_counter()
    print("=== PART A: FOUR-MODE COOPTATION & MOBIUS FORM (n=6) ===", flush=True)
    configs = [
        # 4 pure modes (both IIT_4_0_2023 and IIT_4_0_2026)
        ("pure_threat", {"threat": 1.0}, True),
        ("pure_blackmail", {"blackmail": 1.0}, True),
        ("pure_inspiration", {"inspiration": 1.0}, True),
        ("pure_reason", {"reason": 1.0}, True),
        # 6 pairwise 50/50 blends
        ("pair_threat_blackmail", {"threat": 0.5, "blackmail": 0.5}, False),
        ("pair_threat_inspiration", {"threat": 0.5, "inspiration": 0.5}, False),
        ("pair_threat_reason", {"threat": 0.5, "reason": 0.5}, False),
        ("pair_blackmail_inspiration", {"blackmail": 0.5, "inspiration": 0.5}, False),
        ("pair_blackmail_reason", {"blackmail": 0.5, "reason": 0.5}, False),
        ("pair_inspiration_reason", {"inspiration": 0.5, "reason": 0.5}, False),
        # 4-way equal Mobius blend
        ("mobius_4way_equal", {"threat": 0.25, "blackmail": 0.25, "inspiration": 0.25, "reason": 0.25}, True),
    ]
    # Coercive -> Deliberative sweep w in {0.0, 0.25, 0.50, 0.75, 1.0}
    for w in (0.0, 0.25, 0.50, 0.75, 1.0):
        configs.append((
            f"sweep_delib_w{w:.2f}",
            {
                "threat": 0.5 * (1.0 - w),
                "blackmail": 0.5 * (1.0 - w),
                "inspiration": 0.5 * w,
                "reason": 0.5 * w,
            },
            False,
        ))

    part_a = []
    for name, wdict, do23 in configs:
        r = eval_mode_n6(name, wdict, also_2023=do23)
        part_a.append(r)
        print(
            f"  [{r['mode']:26s}] phi26={r['phi_2026_all1']:.4f} d1={r['phi_2026_d1']:.4f} | "
            f"macro={r['macro_win_phi']:.4f} {r['macro_win_groups']} (allT={r['macro_unifies_all_tiers']} ctrlOnly={r['macro_controller_only']}) | "
            f"AC td={r['ac_top_down_alpha']:.2f} bu={r['ac_bottom_up_alpha']:.2f} asym={r['ac_asymmetry_index']:+.2f}",
            flush=True,
        )

    print("=== PART B: LARGE-N COOPTATION SCALING (n=14, 16, 20, 24) ===", flush=True)
    part_b = run_large_n_scaling()

    out = {
        "pyphi_version": pyphi.__version__,
        "elapsed_s": round(time.perf_counter() - t0, 3),
        "part_a_n6_modes": part_a,
        "part_b_large_n_scaling": part_b,
    }
    out_path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).parent / "results" / "summary.json"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(out, indent=2) + "\n", encoding="utf-8")
    print(f"TRACK 1+2 DONE elapsed_s={out['elapsed_s']}")


if __name__ == "__main__":
    main()
