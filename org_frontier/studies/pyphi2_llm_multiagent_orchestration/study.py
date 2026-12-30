#!/usr/bin/env python3
"""Parallel Wave 2C — Study 1:
Multi-Agent AI Orchestration Topologies (n = 6 Exact Micro/Macro/AC + n = 16, 20, 24 Scaling).

6-unit multi-agent AI engineering team:
  [0]    coordinator / orchestrator         (control tier)
  [1]    QA / red-team critic               (control tier)
  [2, 3] specialist worker agents           (worker tier)
  [4, 5] verification / user-feedback nodes (verification tier)

Four orchestration patterns:
  1. one_way_fanout_orchestrator   : strict top-down task dispatch, zero worker/critic feedback
  2. orchestrator_plus_critic_loop : coordinator + adversarial QA critic loop, workers remain one-way
  3. flat_peer_swarm               : peer-to-peer ring without cross-tier critique
  4. mobius_heterarchical_team     : cross-cutting builder + critic + user-verification deliberative feedback
                                     (canonical Mobius heterarchy: ring + half-twist chords + cross-tier triads)

Measurements:
  - n = 6 exact under both IIT_4_0_2023 and IIT_4_0_2026:
      whole-system micro phi_s (d = 0 unanimous all-1, d = 1 verifier hallucination, d = 1 worker hallucination),
      maximal_complex(), pyphi.macro.complexes() (overall winner and tier-respecting winner),
      pyphi.actual.account() directional asymmetry (control -> verifiers vs verifiers -> control,
      and full 3-tier top-down vs bottom-up).
  - n = 16, 20, 24 scaling with mip_search="UPPER_BOUND" under IIT_4_0_2026:
      phi_s, partition_score, specified_state_certified on d = 0 and d = 1 hallucination injection.
"""

from __future__ import annotations

import json
import math
import os
import sys
from pathlib import Path
from typing import Any

os.environ.setdefault("PYPHI_WELCOME_OFF", "1")
import numpy as np
import pyphi
from pyphi import actual, macro

pyphi.config.progress_bars = False

PATTERNS = [
    "one_way_fanout_orchestrator",
    "orchestrator_plus_critic_loop",
    "flat_peer_swarm",
    "mobius_heterarchical_team",
]

PARITY_EPS = 0.12
SELF_BLEND = 0.10


def _sigmoid(x: float) -> float:
    if x >= 0:
        return 1.0 / (1.0 + math.exp(-x))
    ex = math.exp(x)
    return ex / (1.0 + ex)


def _spin(bit: int) -> float:
    return 1.0 if bit == 1 else -1.0


def _build_mobius_in_neighbors(n: int) -> list[set[int]]:
    in_nbrs: list[set[int]] = [set() for _ in range(n)]

    def add_undir(a: int, b: int) -> None:
        if a != b:
            in_nbrs[a].add(b)
            in_nbrs[b].add(a)

    for i in range(n):
        add_undir(i, (i + 1) % n)
    half = n // 2
    for i in range(half):
        add_undir(i, (i + half) % n)
    for i in range(0, n, 2):
        add_undir(i, (i + 2) % n)
    return in_nbrs


def build_multiagent_factors(
    n: int,
    pattern: str,
) -> tuple[list[np.ndarray], list[list[int]], dict[str, list[int]]]:
    """Build FactoredTPM for a multi-agent AI engineering team of size n."""
    assert pattern in PATTERNS, f"Unknown pattern: {pattern}"
    if n == 6:
        n_o, n_q, n_w, n_v = 1, 1, 2, 2
    else:
        n_c = max(4, n // 4)
        n_o = n_c // 2
        n_q = n_c - n_o
        n_w = n // 2
        n_v = n - n_o - n_q - n_w

    n_c = n_o + n_q
    tiers = {
        "orchestrators": list(range(0, n_o)),
        "critics": list(range(n_o, n_c)),
        "workers": list(range(n_c, n_c + n_w)),
        "verifiers": list(range(n_c + n_w, n)),
    }

    factors: list[np.ndarray] = []
    parents_list: list[list[int]] = []

    if pattern == "mobius_heterarchical_team":
        in_nbrs = _build_mobius_in_neighbors(n)
        for u in range(n):
            nbrs = sorted(in_nbrs[u])
            pars = sorted({u, *nbrs})
            k = len(pars)
            f = np.zeros((2,) * k + (2,), dtype=np.float64)
            idx_map = {p: i for i, p in enumerate(pars)}
            deg = len(nbrs)
            for bits in np.ndindex((2,) * k):
                nbr_sum = sum(bits[idx_map[v]] for v in nbrs)
                target = 1 if (nbr_sum % 2 == deg % 2) else 0
                p_par = (1.0 - PARITY_EPS) if target == 1 else PARITY_EPS
                p_self = (1.0 - PARITY_EPS) if bits[idx_map[u]] == 1 else PARITY_EPS
                p1 = (1.0 - SELF_BLEND) * p_par + SELF_BLEND * p_self
                f[bits + (0,)] = 1.0 - p1
                f[bits + (1,)] = p1
            factors.append(f)
            parents_list.append(pars)
        return factors, parents_list, tiers

    for u in range(n):
        if pattern == "flat_peer_swarm":
            left = (u - 1) % n
            right = (u + 1) % n
            pars = sorted({u, left, right})
            k = len(pars)
            f = np.zeros((2,) * k + (2,), dtype=np.float64)
            idx_map = {p: i for i, p in enumerate(pars)}
            for bits in np.ndindex((2,) * k):
                s_self = _spin(bits[idx_map[u]])
                s_l = _spin(bits[idx_map[left]])
                s_r = _spin(bits[idx_map[right]])
                # Conformist peer-to-peer consensus without cross-tier critique
                p1 = _sigmoid(0.5 * s_self + 1.4 * s_l + 1.4 * s_r)
                f[bits + (0,)] = 1.0 - p1
                f[bits + (1,)] = p1
            factors.append(f)
            parents_list.append(pars)
            continue

        if u < n_o:
            role = "O"
            local = u
            orch = u
            critic = n_o + (local % n_q)
            worker = n_c
            worker2 = n_c + 1
            if pattern == "one_way_fanout_orchestrator":
                if n_o >= 2:
                    peer = (local + 1) % n_o
                    pars = sorted({u, peer})
                else:
                    pars = [u]
            else:  # orchestrator_plus_critic_loop
                pars = sorted({u, critic})
        elif u < n_c:
            role = "Q"
            local = u - n_o
            orch = local % n_o
            critic = u
            worker = n_c
            worker2 = n_c + 1
            pars = sorted({u, orch})
        elif u < n_c + n_w:
            role = "W"
            local = u - n_c
            orch = local % n_o
            critic = n_o + (local % n_q)
            worker = u
            worker2 = n_c + ((local + 1) % n_w)
            pars = sorted({u, orch, critic})
        else:
            role = "V"
            local = u - n_c - n_w
            orch = local % n_o
            critic = n_o + (local % n_q)
            worker = n_c + (local % n_w)
            worker2 = n_c + ((local + 1) % n_w)
            pars = sorted({u, worker, worker2})

        k = len(pars)
        f = np.zeros((2,) * k + (2,), dtype=np.float64)
        idx_map = {p: i for i, p in enumerate(pars)}

        for bits in np.ndindex((2,) * k):
            s_self = _spin(bits[idx_map[u]])
            if pattern == "one_way_fanout_orchestrator":
                if role == "O":
                    other = [p for p in pars if p != u]
                    if other:
                        p1 = _sigmoid(0.6 * s_self + 2.0 * _spin(bits[idx_map[other[0]]]))
                    else:
                        p1 = _sigmoid(2.2 * s_self)
                elif role == "Q":
                    p1 = _sigmoid(0.4 * s_self + 2.2 * _spin(bits[idx_map[orch]]))
                elif role == "W":
                    p1 = _sigmoid(
                        0.3 * s_self
                        + 1.8 * _spin(bits[idx_map[orch]])
                        + 1.0 * _spin(bits[idx_map[critic]])
                    )
                else:  # V
                    p1 = _sigmoid(
                        0.3 * s_self
                        + 1.4 * _spin(bits[idx_map[worker]])
                        + 1.4 * _spin(bits[idx_map[worker2]])
                    )
            else:  # orchestrator_plus_critic_loop
                if role == "O":
                    p1 = _sigmoid(0.5 * s_self + 2.1 * _spin(bits[idx_map[critic]]))
                elif role == "Q":
                    p1 = _sigmoid(0.5 * s_self + 2.1 * _spin(bits[idx_map[orch]]))
                elif role == "W":
                    p1 = _sigmoid(
                        0.3 * s_self
                        + 1.6 * _spin(bits[idx_map[orch]])
                        + 1.4 * _spin(bits[idx_map[critic]])
                    )
                else:  # V
                    p1 = _sigmoid(
                        0.3 * s_self
                        + 1.4 * _spin(bits[idx_map[worker]])
                        + 1.4 * _spin(bits[idx_map[worker2]])
                    )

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
        "excludes_workers_and_verifiers": bool(covered) and covered.issubset({0, 1}),
        "control_only": bool(covered) and covered.issubset({0, 1}),
        "tier_respecting_win_phi": round(tr_win_phi, 6),
        "tier_respecting_win_groups": tr_win_groups,
        "tier_respecting_unifies_all_tiers": (
            bool(tr_covered & {0, 1}) and bool(tr_covered & {2, 3}) and bool(tr_covered & {4, 5})
        ),
    }


def eval_pattern_n6(pattern: str) -> dict[str, Any]:
    factors, parents, tiers = build_multiagent_factors(6, pattern)
    sub = pyphi.Substrate.from_factors(factors, parents)
    st_d0 = (1, 1, 1, 1, 1, 1)
    st_d1_verifier = (1, 1, 1, 1, 1, 0)
    st_d1_worker = (1, 1, 0, 1, 1, 1)

    by_formalism: dict[str, Any] = {}
    for fname, preset in (("IIT_4_0_2023", pyphi.iit4_2023), ("IIT_4_0_2026", pyphi.iit4_2026)):
        with pyphi.config.override(preset, mip_search="EXACT"):
            phi_d0 = float(pyphi.System(sub, st_d0).sia().phi)
            phi_d1_v = float(pyphi.System(sub, st_d1_verifier).sia().phi)
            phi_d1_w = float(pyphi.System(sub, st_d1_worker).sia().phi)
            mc = sub.maximal_complex(st_d0)
            mc_phi = float(mc.phi) if mc is not None else 0.0
            mc_units = [int(i) for i in mc.unit_indices] if mc is not None else []
            macro_info = _extract_macro_results(sub, st_d0)
        by_formalism[fname] = {
            "phi_d0": round(phi_d0, 6),
            "phi_d1_verifier": round(phi_d1_v, 6),
            "phi_d1_worker": round(phi_d1_w, 6),
            "mc_phi": round(mc_phi, 6),
            "mc_units": mc_units,
            "macro": macro_info,
        }

    all6 = (0, 1, 2, 3, 4, 5)
    mechs = [(i,) for i in range(6)] + [(0, 1), (2, 3), (4, 5)]
    tr = actual.Transition(sub, st_d0, st_d0, all6, all6)
    acc = actual.account(tr, mechanisms=mechs)

    def _tier_of(u: int) -> int:
        return 0 if u < 2 else (1 if u < 4 else 2)

    ctrl_to_ver = 0.0
    ver_to_ctrl = 0.0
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
            ctrl_to_ver += a
        if (m_set & {4, 5}) and (p_set & {0, 1}):
            ver_to_ctrl += a
        if min(_tier_of(u) for u in link.mechanism) < max(_tier_of(u) for u in link.purview):
            top_down += a
        if max(_tier_of(u) for u in link.mechanism) > min(_tier_of(u) for u in link.purview):
            bottom_up += a

    cv_asym = (
        (ctrl_to_ver - ver_to_ctrl) / max(1e-12, ctrl_to_ver + ver_to_ctrl)
        if (ctrl_to_ver + ver_to_ctrl) > 0
        else 0.0
    )
    td_asym = (
        (top_down - bottom_up) / max(1e-12, top_down + bottom_up)
        if (top_down + bottom_up) > 0
        else 0.0
    )

    return {
        "pattern": pattern,
        "tiers": tiers,
        "formalisms": by_formalism,
        "actual_causation": {
            "total_cause_alpha": round(total_cause, 6),
            "total_effect_alpha": round(total_effect, 6),
            "control_to_verifiers_alpha": round(ctrl_to_ver, 6),
            "verifiers_to_control_alpha": round(ver_to_ctrl, 6),
            "cv_asymmetry_index": round(cv_asym, 4),
            "top_down_alpha": round(top_down, 6),
            "bottom_up_alpha": round(bottom_up, 6),
            "td_asymmetry_index": round(td_asym, 4),
        },
    }


def run_large_n_scaling() -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    for n in (16, 20, 24):
        st_d0 = (1,) * n
        st_d1_verifier = (1,) * (n - 1) + (0,)
        for pattern in PATTERNS:
            factors, parents, tiers = build_multiagent_factors(n, pattern)
            sub = pyphi.Substrate.from_factors(factors, parents)
            worker_idx = tiers["workers"][0]
            st_d1_worker = tuple(0 if i == worker_idx else 1 for i in range(n))
            with pyphi.config.override(pyphi.iit4_2026, mip_search="UPPER_BOUND"):
                sia0 = pyphi.System(sub, st_d0).sia()
                siav = pyphi.System(sub, st_d1_verifier).sia()
                siaw = pyphi.System(sub, st_d1_worker).sia()
            row = {
                "n": n,
                "pattern": pattern,
                "formalism": "IIT_4_0_2026",
                "tier_sizes": [
                    len(tiers["orchestrators"]),
                    len(tiers["critics"]),
                    len(tiers["workers"]),
                    len(tiers["verifiers"]),
                ],
                "phi_d0": round(float(sia0.phi), 6),
                "pscore_d0": round(float(sia0.partition_score or 0.0), 6),
                "certified_d0": bool(getattr(sia0, "specified_state_certified", False)),
                "phi_d1_verifier": round(float(siav.phi), 6),
                "certified_d1_verifier": bool(getattr(siav, "specified_state_certified", False)),
                "phi_d1_worker": round(float(siaw.phi), 6),
                "certified_d1_worker": bool(getattr(siaw, "specified_state_certified", False)),
            }
            rows.append(row)
            print(
                f"  [SCALE n={n:2d} {pattern:30s}] d0={row['phi_d0']:.4f}(cert={row['certified_d0']}) "
                f"d1_v={row['phi_d1_verifier']:.4f}(cert={row['certified_d1_verifier']}) "
                f"d1_w={row['phi_d1_worker']:.4f}(cert={row['certified_d1_worker']})",
                flush=True,
            )
    return rows


def main() -> None:
    print("=== MULTI-AGENT AI ORCHESTRATION TOPOLOGIES (n=6) ===", flush=True)
    part_a = []
    for pattern in PATTERNS:
        r = eval_pattern_n6(pattern)
        part_a.append(r)
        f23 = r["formalisms"]["IIT_4_0_2023"]
        f26 = r["formalisms"]["IIT_4_0_2026"]
        ac = r["actual_causation"]
        print(
            f"  [{pattern:30s}] 2023: d0={f23['phi_d0']:.4f} d1_v={f23['phi_d1_verifier']:.4f} "
            f"d1_w={f23['phi_d1_worker']:.4f} mc={f23['mc_units']} | "
            f"2026: d0={f26['phi_d0']:.4f} d1_v={f26['phi_d1_verifier']:.4f} d1_w={f26['phi_d1_worker']:.4f} "
            f"macro={f26['macro']['win_groups']}({f26['macro']['win_phi']:.4f}) | "
            f"AC td_asym={ac['td_asymmetry_index']:+.2f}",
            flush=True,
        )

    print("=== LARGE-N SCALING (n=16, 20, 24; UPPER_BOUND) ===", flush=True)
    part_b = run_large_n_scaling()

    out = {
        "study": "pyphi2_llm_multiagent_orchestration",
        "patterns": PATTERNS,
        "n6_exact": part_a,
        "large_n_scaling": part_b,
    }

    if len(sys.argv) > 1:
        out_path = Path(sys.argv[1])
    else:
        out_path = Path(__file__).resolve().parent / "results" / "summary.json"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(out, indent=2) + "\n", encoding="utf-8")
    print(f"Wrote {out_path}", flush=True)


if __name__ == "__main__":
    main()
