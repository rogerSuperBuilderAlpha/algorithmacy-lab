#!/usr/bin/env python3
"""Parallel Wave 2B2 — Study 2:
Recommender Echo Chambers vs Bridging-Based Ranking
(n = 6 Exact Micro/Macro/AC + n = 16, 20 Scaling).

6-unit public-sphere recommender architecture:
  [0, 1] ranking algorithms      (rankers tier)
  [2, 3] cluster curators        (curators tier)
  [4, 5] two opposing user clusters (clusters tier)

Three governance regimes:
  1. engagement_echo_chamber   : one-way algorithmic amplification locking each cluster in its echo silo
  2. chronological_unamplified : weak chronological relay without cross-cluster bridging
  3. bridging_based_ranking    : deliberative cross-cluster bridging rewarding mutual cross-checking

Measurements:
  - n = 6 exact under both IIT_4_0_2023 and IIT_4_0_2026:
      whole-system micro phi_s (concordant all-1 and cross-cluster disagreement d=1),
      maximal_complex(), pyphi.macro.complexes() (overall winner and tier-respecting winner),
      pyphi.actual.account() directional asymmetry (rankers -> clusters vs clusters -> rankers
      and full 3-tier top-down vs bottom-up).
  - n = 16, 20 scaling with mip_search="UPPER_BOUND" under IIT_4_0_2026:
      phi_s, partition_score, and specified_state_certified on all-1 and d=1 disagreement.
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
    "engagement_echo_chamber",
    "chronological_unamplified",
    "bridging_based_ranking",
]


def _sigmoid(x: float) -> float:
    if x >= 0:
        return 1.0 / (1.0 + math.exp(-x))
    ex = math.exp(x)
    return ex / (1.0 + ex)


def _spin(bit: int) -> float:
    return 1.0 if bit == 1 else -1.0


def build_recommender_factors(
    n: int,
    regime: str,
    scale_3parent: bool = False,
) -> tuple[list[np.ndarray], list[list[int]], dict[str, list[int]]]:
    """Build FactoredTPM for a 3-tier public-sphere recommender of size n."""
    assert regime in REGIMES, f"Unknown regime: {regime}"
    if n == 6:
        n_r, n_c, n_u = 2, 2, 2
    else:
        n_r = max(2, n // 4)
        n_c = max(2, n // 4)
        n_u = n - n_r - n_c

    tiers = {
        "rankers": list(range(0, n_r)),
        "curators": list(range(n_r, n_r + n_c)),
        "clusters": list(range(n_r + n_c, n)),
    }

    factors: list[np.ndarray] = []
    parents_list: list[list[int]] = []

    for u in range(n):
        if u < n_r:
            role = "R"
            local = u
            peer = (local + 1) % n_r
            curator = n_r + (local % n_c)
            cluster = n_r + n_c + (local % n_u)
            if regime == "engagement_echo_chamber":
                pars = sorted({u, peer})
            elif regime == "chronological_unamplified":
                # Passive chronological relay: each ranker reads its local curator & weak peer sync
                pars = sorted({u, peer, curator})
            else:  # bridging_based_ranking
                pars = sorted({u, curator, cluster}) if scale_3parent else sorted({u, peer, curator, cluster})

        elif u < n_r + n_c:
            role = "C"
            local = u - n_r
            peer = n_r + ((local + 1) % n_c)
            ranker = local % n_r
            cluster = n_r + n_c + (local % n_u)
            if regime == "engagement_echo_chamber":
                # Siloed echo amplification: curator follows its own ranker, no cross-cluster input
                pars = sorted({u, ranker})
            elif regime == "chronological_unamplified":
                # Local chronological curator relays between own ranker and own user cluster (no cross-cluster peer)
                pars = sorted({u, ranker, cluster})
            else:  # bridging_based_ranking
                pars = sorted({u, ranker, cluster}) if scale_3parent else sorted({u, peer, ranker, cluster})

        else:
            role = "U"
            local = u - n_r - n_c
            peer = n_r + n_c + ((local + 1) % n_u)
            curator = n_r + (local % n_c)
            # In engagement_echo_chamber, each cluster is locked to its own ranker/curator silo;
            # in bridging_based_ranking, ranker [1] bridges across opposing clusters.
            bridge_ranker = (1 if n_r >= 2 else 0) if (local % 2 == 1 or n == 6) else (local % n_r)
            own_ranker = local % n_r
            if regime == "engagement_echo_chamber":
                pars = sorted({u, curator, own_ranker})
            elif regime == "chronological_unamplified":
                pars = sorted({u, peer, curator}) if scale_3parent else sorted({u, curator})
            else:  # bridging_based_ranking
                pars = sorted({u, peer, curator}) if scale_3parent else sorted({u, peer, curator, bridge_ranker})

        k = len(pars)
        f = np.zeros((2,) * k + (2,), dtype=np.float64)
        idx_map = {p: i for i, p in enumerate(pars)}

        for bits in np.ndindex((2,) * k):
            s_self = _spin(bits[idx_map[u]])
            if regime == "engagement_echo_chamber":
                if role == "R":
                    s_peer = _spin(bits[idx_map[peer]])
                    p1 = _sigmoid(0.6 * s_self + 2.0 * s_peer)
                elif role == "C":
                    s_rnk = _spin(bits[idx_map[ranker]])
                    p1 = _sigmoid(0.4 * s_self + 2.4 * s_rnk)
                else:  # U
                    s_cur = _spin(bits[idx_map[curator]])
                    s_or = _spin(bits[idx_map[own_ranker]])
                    p1 = _sigmoid(0.2 * s_self + 1.6 * s_cur + 1.6 * s_or)

            elif regime == "chronological_unamplified":
                # Weak unamplified chronological relay without cross-cluster bridging
                if role == "R":
                    s_peer = _spin(bits[idx_map[peer]])
                    s_cur = _spin(bits[idx_map[curator]])
                    p1 = _sigmoid(0.7 * s_self + 0.55 * s_peer + 0.75 * s_cur)
                elif role == "C":
                    s_rnk = _spin(bits[idx_map[ranker]])
                    s_clu = _spin(bits[idx_map[cluster]])
                    p1 = _sigmoid(0.7 * s_self + 0.75 * s_rnk + 0.75 * s_clu)
                else:  # U
                    s_cur = _spin(bits[idx_map[curator]])
                    peer_term = 0.45 * _spin(bits[idx_map[peer]]) if peer in idx_map else 0.0
                    p1 = _sigmoid(0.8 * s_self + 0.80 * s_cur + peer_term)

            else:  # bridging_based_ranking
                # Deliberative cross-cluster bridging rewarding mutual cross-checking across clusters & rankers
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
        "bridges_both_clusters": (4 in covered) and (5 in covered),
        "ranker_only": bool(covered) and covered.issubset({0, 1}),
        "tier_respecting_win_phi": round(tr_win_phi, 6),
        "tier_respecting_win_groups": tr_win_groups,
        "tier_respecting_unifies_all_tiers": bool(tr_covered & {0, 1}) and bool(tr_covered & {2, 3}) and bool(tr_covered & {4, 5}),
    }


def eval_regime_n6(regime: str) -> dict[str, Any]:
    factors, parents, tiers = build_recommender_factors(6, regime, scale_3parent=False)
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

    rnk_to_clu = 0.0
    clu_to_rnk = 0.0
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
            rnk_to_clu += a
        if (m_set & {4, 5}) and (p_set & {0, 1}):
            clu_to_rnk += a
        if min(_tier_of(u) for u in link.mechanism) < max(_tier_of(u) for u in link.purview):
            top_down += a
        if max(_tier_of(u) for u in link.mechanism) > min(_tier_of(u) for u in link.purview):
            bottom_up += a

    rc_asym = (rnk_to_clu - clu_to_rnk) / max(1e-12, rnk_to_clu + clu_to_rnk) if (rnk_to_clu + clu_to_rnk) > 0 else 0.0
    td_asym = (top_down - bottom_up) / max(1e-12, top_down + bottom_up) if (top_down + bottom_up) > 0 else 0.0

    return {
        "regime": regime,
        "tiers": tiers,
        "formalisms": by_formalism,
        "actual_causation": {
            "total_cause_alpha": round(total_cause, 6),
            "total_effect_alpha": round(total_effect, 6),
            "rankers_to_clusters_alpha": round(rnk_to_clu, 6),
            "clusters_to_rankers_alpha": round(clu_to_rnk, 6),
            "rc_asymmetry_index": round(rc_asym, 4),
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
            factors, parents, tiers = build_recommender_factors(n, regime, scale_3parent=True)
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
                "tier_sizes": [len(tiers["rankers"]), len(tiers["curators"]), len(tiers["clusters"])],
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
    print("=== RECOMMENDER ECHO CHAMBERS VS BRIDGING-BASED RANKING (n=6) ===", flush=True)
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
            f"(r->c={ac['rankers_to_clusters_alpha']:.2f}, c->r={ac['clusters_to_rankers_alpha']:.2f})",
            flush=True,
        )

    print("\n=== LARGE-N SCALING (n=16, 20, UPPER_BOUND, IIT_4_0_2026) ===", flush=True)
    part_b = run_large_n_scaling()

    out_dir = Path(__file__).resolve().parent / "results"
    out_dir.mkdir(parents=True, exist_ok=True)
    summary = {
        "study": "pyphi2_recommender_bridging_ranking",
        "pyphi_version": pyphi.__version__,
        "part_a_n6_exact": part_a,
        "part_b_large_n_scaling": part_b,
    }
    (out_dir / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")
    print(f"\nDone in {time.perf_counter() - t0:.2f}s. Saved {out_dir / 'summary.json'}", flush=True)


if __name__ == "__main__":
    main()
