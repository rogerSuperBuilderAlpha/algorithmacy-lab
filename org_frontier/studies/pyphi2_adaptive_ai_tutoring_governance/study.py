#!/usr/bin/env python3
"""Parallel Wave 2C2 — Study 1:
Adaptive AI Tutoring & Classroom Governance (n = 6 Exact Micro/Macro/AC + n = 16, 20 Scaling).

6-unit learning ecosystem:
  [0, 1] curriculum / AI-tutor engines (engine tier)
  [2, 3] instructors / coaches         (instructor tier)
  [4, 5] learners                      (learner tier)

Three governance regimes:
  1. automated_drill_lms          : one-way content push, zero learner/instructor curriculum feedback
  2. instructor_dashboard_only    : bidirectional instructor-AI loop excluding learner agency
  3. socratic_adaptive_colearning : reciprocal learner-instructor-AI deliberative feedback
                                    (canonical cross-tier Mobius deliberative heterarchy)

Measurements:
  - n = 6 exact under both IIT_4_0_2023 and IIT_4_0_2026:
      whole-system micro phi_s (d = 0 unanimous all-1 and d = 1 learner dissent),
      maximal_complex(), pyphi.macro.complexes() (overall winner and tier-respecting winner),
      pyphi.actual.account() directional asymmetry (engines -> learners vs learners -> engines,
      and full 3-tier top-down vs bottom-up).
  - n = 16, 20 scaling with mip_search="UPPER_BOUND" under IIT_4_0_2026:
      phi_s, partition_score, specified_state_certified on d = 0 and d = 1 learner dissent.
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

REGIMES = [
    "automated_drill_lms",
    "instructor_dashboard_only",
    "socratic_adaptive_colearning",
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


def build_tutoring_factors(
    n: int,
    regime: str,
) -> tuple[list[np.ndarray], list[list[int]], dict[str, list[int]]]:
    """Build FactoredTPM for a 3-tier AI tutoring & classroom ecosystem of size n."""
    assert regime in REGIMES, f"Unknown regime: {regime}"
    if n == 6:
        n_e, n_i, n_l = 2, 2, 2
    else:
        n_e = max(2, n // 4)
        n_i = max(2, n // 4)
        n_l = n - n_e - n_i

    tiers = {
        "engines": list(range(0, n_e)),
        "instructors": list(range(n_e, n_e + n_i)),
        "learners": list(range(n_e + n_i, n)),
    }

    factors: list[np.ndarray] = []
    parents_list: list[list[int]] = []

    if regime == "socratic_adaptive_colearning":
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
        if u < n_e:
            role = "E"
            local = u
            peer = (local + 1) % n_e
            inst = n_e + (local % n_i)
            eng = u
            if regime == "automated_drill_lms":
                pars = sorted({u, peer})
            else:  # instructor_dashboard_only
                pars = sorted({u, peer, inst})
        elif u < n_e + n_i:
            role = "I"
            local = u - n_e
            peer = n_e + ((local + 1) % n_i)
            eng = local % n_e
            inst = u
            pars = sorted({u, eng, peer})
        else:
            role = "L"
            local = u - n_e - n_i
            peer = n_e + n_i + ((local + 1) % n_l)
            inst = n_e + (local % n_i)
            eng = local % n_e
            pars = sorted({u, inst, eng})

        k = len(pars)
        f = np.zeros((2,) * k + (2,), dtype=np.float64)
        idx_map = {p: i for i, p in enumerate(pars)}

        for bits in np.ndindex((2,) * k):
            s_self = _spin(bits[idx_map[u]])
            if regime == "automated_drill_lms":
                if role == "E":
                    p1 = _sigmoid(0.6 * s_self + 2.0 * _spin(bits[idx_map[peer]]))
                elif role == "I":
                    p1 = _sigmoid(
                        0.4 * s_self
                        + 2.1 * _spin(bits[idx_map[eng]])
                        + 0.4 * _spin(bits[idx_map[peer]])
                    )
                else:  # L
                    p1 = _sigmoid(
                        0.2 * s_self
                        + 1.6 * _spin(bits[idx_map[inst]])
                        + 1.6 * _spin(bits[idx_map[eng]])
                    )
            else:  # instructor_dashboard_only
                if role == "E":
                    p1 = _sigmoid(
                        0.5 * s_self
                        + 1.5 * _spin(bits[idx_map[peer]])
                        + 1.3 * _spin(bits[idx_map[inst]])
                    )
                elif role == "I":
                    p1 = _sigmoid(
                        0.4 * s_self
                        + 1.9 * _spin(bits[idx_map[eng]])
                        + 0.6 * _spin(bits[idx_map[peer]])
                    )
                else:  # L
                    p1 = _sigmoid(
                        0.2 * s_self
                        + 1.6 * _spin(bits[idx_map[inst]])
                        + 1.6 * _spin(bits[idx_map[eng]])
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
        "excludes_learners": bool(covered) and not bool(covered & {4, 5}),
        "engines_only": bool(covered) and covered.issubset({0, 1}),
        "tier_respecting_win_phi": round(tr_win_phi, 6),
        "tier_respecting_win_groups": tr_win_groups,
        "tier_respecting_unifies_all_tiers": (
            bool(tr_covered & {0, 1}) and bool(tr_covered & {2, 3}) and bool(tr_covered & {4, 5})
        ),
    }


def eval_regime_n6(regime: str) -> dict[str, Any]:
    factors, parents, tiers = build_tutoring_factors(6, regime)
    sub = pyphi.Substrate.from_factors(factors, parents)
    st_d0 = (1, 1, 1, 1, 1, 1)
    st_d1 = (1, 1, 1, 1, 1, 0)

    by_formalism: dict[str, Any] = {}
    for fname, preset in (("IIT_4_0_2023", pyphi.iit4_2023), ("IIT_4_0_2026", pyphi.iit4_2026)):
        with pyphi.config.override(preset, mip_search="EXACT"):
            phi_d0 = float(pyphi.System(sub, st_d0).sia().phi)
            phi_d1 = float(pyphi.System(sub, st_d1).sia().phi)
            mc = sub.maximal_complex(st_d0)
            mc_phi = float(mc.phi) if mc is not None else 0.0
            mc_units = [int(i) for i in mc.unit_indices] if mc is not None else []
            macro_info = _extract_macro_results(sub, st_d0)
        by_formalism[fname] = {
            "phi_d0": round(phi_d0, 6),
            "phi_d1": round(phi_d1, 6),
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

    eng_to_lrn = 0.0
    lrn_to_eng = 0.0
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
            eng_to_lrn += a
        if (m_set & {4, 5}) and (p_set & {0, 1}):
            lrn_to_eng += a
        if min(_tier_of(u) for u in link.mechanism) < max(_tier_of(u) for u in link.purview):
            top_down += a
        if max(_tier_of(u) for u in link.mechanism) > min(_tier_of(u) for u in link.purview):
            bottom_up += a

    el_asym = (
        (eng_to_lrn - lrn_to_eng) / max(1e-12, eng_to_lrn + lrn_to_eng)
        if (eng_to_lrn + lrn_to_eng) > 0
        else 0.0
    )
    td_asym = (
        (top_down - bottom_up) / max(1e-12, top_down + bottom_up)
        if (top_down + bottom_up) > 0
        else 0.0
    )

    return {
        "regime": regime,
        "tiers": tiers,
        "formalisms": by_formalism,
        "actual_causation": {
            "total_cause_alpha": round(total_cause, 6),
            "total_effect_alpha": round(total_effect, 6),
            "engines_to_learners_alpha": round(eng_to_lrn, 6),
            "learners_to_engines_alpha": round(lrn_to_eng, 6),
            "el_asymmetry_index": round(el_asym, 4),
            "top_down_alpha": round(top_down, 6),
            "bottom_up_alpha": round(bottom_up, 6),
            "td_asymmetry_index": round(td_asym, 4),
        },
    }


def run_large_n_scaling() -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    for n in (16, 20):
        st_d0 = (1,) * n
        st_d1 = (1,) * (n - 1) + (0,)
        for regime in REGIMES:
            factors, parents, tiers = build_tutoring_factors(n, regime)
            sub = pyphi.Substrate.from_factors(factors, parents)
            with pyphi.config.override(pyphi.iit4_2026, mip_search="UPPER_BOUND"):
                sia0 = pyphi.System(sub, st_d0).sia()
                siad = pyphi.System(sub, st_d1).sia()
            row = {
                "n": n,
                "regime": regime,
                "formalism": "IIT_4_0_2026",
                "tier_sizes": [len(tiers["engines"]), len(tiers["instructors"]), len(tiers["learners"])],
                "phi_d0": round(float(sia0.phi), 6),
                "pscore_d0": round(float(sia0.partition_score or 0.0), 6),
                "certified_d0": bool(getattr(sia0, "specified_state_certified", False)),
                "phi_d1": round(float(siad.phi), 6),
                "certified_d1": bool(getattr(siad, "specified_state_certified", False)),
            }
            rows.append(row)
            print(
                f"  [SCALE n={n:2d} {regime:30s}] d0={row['phi_d0']:.4f}(cert={row['certified_d0']}) "
                f"d1={row['phi_d1']:.4f}(cert={row['certified_d1']})",
                flush=True,
            )
    return rows


def main() -> None:
    print("=== ADAPTIVE AI TUTORING & CLASSROOM GOVERNANCE (n=6) ===", flush=True)
    part_a = []
    for regime in REGIMES:
        r = eval_regime_n6(regime)
        part_a.append(r)
        f23 = r["formalisms"]["IIT_4_0_2023"]
        f26 = r["formalisms"]["IIT_4_0_2026"]
        ac = r["actual_causation"]
        print(
            f"  [{regime:30s}] 2023: d0={f23['phi_d0']:.4f} d1={f23['phi_d1']:.4f} mc={f23['mc_units']} | "
            f"2026: d0={f26['phi_d0']:.4f} d1={f26['phi_d1']:.4f} "
            f"macro={f26['macro']['win_groups']}({f26['macro']['win_phi']:.4f}) | "
            f"AC el_asym={ac['el_asymmetry_index']:+.2f} td_asym={ac['td_asymmetry_index']:+.2f}",
            flush=True,
        )

    print("=== LARGE-N SCALING (n=16, 20; UPPER_BOUND) ===", flush=True)
    part_b = run_large_n_scaling()

    out = {
        "study": "pyphi2_adaptive_ai_tutoring_governance",
        "regimes": REGIMES,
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
