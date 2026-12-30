#!/usr/bin/env python3
"""Parallel Wave 2C3 — Study 2:
Regulatory Capture & Revolving-Door Oversight (n = 6 Exact Micro/Macro/AC + n = 16, 20 Scaling).

6-unit regulatory triangle:
  [0, 1] industry incumbents (industry tier)
  [2, 3] regulatory agency   (agency tier)
  [4, 5] public / consumers  (public tier)

Revolving-door capture sweep:
  r in {0.00, 0.25, 0.50, 0.75, 1.00}
  - r = 0.00 : public-accountable independent regulator (cross-tier Mobius deliberative heterarchy)
  - r = 1.00 : full industry capture (closed industry-agency cartel [0,1] <-> [2,3], zero public feedback)
  - intermediate r : convex blend p1 = (1 - r) * p_public + r * p_captured

Measurements:
  - n = 6 exact under both IIT_4_0_2023 and IIT_4_0_2026:
      whole-system micro phi_s (d = 0 unanimous all-1 and d = 1 public dissent),
      maximal_complex(), pyphi.macro.complexes() (identifying exact revolving-door threshold r_c
      where macro flips from unified public governance to industry-agency cartel [[0, 2], [1, 3]]),
      pyphi.actual.account() directional asymmetry (industry -> public vs public -> industry,
      and full 3-tier top-down vs bottom-up).
  - n = 16, 20 scaling with mip_search="UPPER_BOUND" under IIT_4_0_2026 (d = 0 and d = 1).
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

R_VALUES = [0.00, 0.25, 0.50, 0.75, 1.00]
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


def build_regulatory_factors(
    n: int,
    r_capture: float,
) -> tuple[list[np.ndarray], list[list[int]], dict[str, list[int]]]:
    """Build FactoredTPM for an n-unit regulatory triangle at revolving-door capture r."""
    if n == 6:
        n_i, n_a, n_p = 2, 2, 2
    else:
        n_i = max(2, n // 4)
        n_a = max(2, n // 4)
        n_p = n - n_i - n_a

    tiers = {
        "industry": list(range(0, n_i)),
        "agency": list(range(n_i, n_i + n_a)),
        "public": list(range(n_i + n_a, n)),
    }

    mobius_nbrs = _build_mobius_in_neighbors(n)
    factors: list[np.ndarray] = []
    parents_list: list[list[int]] = []

    for u in range(n):
        if u < n_i:
            role = "I"
            local = u
            peer = (local + 1) % n_i
            agency = n_i + (local % n_a)
            ind = u
            cap_pars = {u, peer, agency}
        elif u < n_i + n_a:
            role = "A"
            local = u - n_i
            peer = n_i + ((local + 1) % n_a)
            ind = local % n_i
            agency = u
            cap_pars = {u, ind, peer}
        else:
            role = "P"
            local = u - n_i - n_a
            peer = n_i + n_a + ((local + 1) % n_p)
            agency = n_i + (local % n_a)
            ind = local % n_i
            cap_pars = {u, agency, ind}

        pub_nbrs = sorted(mobius_nbrs[u])
        if r_capture <= 0.0:
            pars = sorted({u, *pub_nbrs})
        elif r_capture >= 1.0:
            pars = sorted(cap_pars)
        else:
            pars = sorted({u, *pub_nbrs} | cap_pars)

        k = len(pars)
        f = np.zeros((2,) * k + (2,), dtype=np.float64)
        idx_map = {p: i for i, p in enumerate(pars)}
        deg = len(pub_nbrs)

        for bits in np.ndindex((2,) * k):
            s_self = _spin(bits[idx_map[u]])
            # Public-accountable deliberative rule (r = 0)
            if r_capture < 1.0:
                nbr_sum = sum(bits[idx_map[v]] for v in pub_nbrs)
                target = 1 if (nbr_sum % 2 == deg % 2) else 0
                p_par = (1.0 - PARITY_EPS) if target == 1 else PARITY_EPS
                p_self = (1.0 - PARITY_EPS) if bits[idx_map[u]] == 1 else PARITY_EPS
                p_pub = (1.0 - SELF_BLEND) * p_par + SELF_BLEND * p_self
            else:
                p_pub = 0.0

            # Full industry-agency capture rule (r = 1)
            if r_capture > 0.0:
                if role == "I":
                    p_cap = _sigmoid(
                        0.5 * s_self
                        + 1.5 * _spin(bits[idx_map[peer]])
                        + 1.3 * _spin(bits[idx_map[agency]])
                    )
                elif role == "A":
                    p_cap = _sigmoid(
                        0.4 * s_self
                        + 1.9 * _spin(bits[idx_map[ind]])
                        + 0.6 * _spin(bits[idx_map[peer]])
                    )
                else:  # P
                    p_cap = _sigmoid(
                        0.2 * s_self
                        + 1.6 * _spin(bits[idx_map[agency]])
                        + 1.6 * _spin(bits[idx_map[ind]])
                    )
            else:
                p_cap = 0.0

            p1 = (1.0 - r_capture) * p_pub + r_capture * p_cap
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
    is_cartel = (win_groups == [[0, 2], [1, 3]]) or (bool(covered) and covered.issubset({0, 1, 2, 3}) and bool(covered & {0, 1}) and bool(covered & {2, 3}))
    return {
        "win_phi": round(win_phi, 6),
        "win_groups": win_groups,
        "unifies_all_tiers": bool(covered & {0, 1}) and bool(covered & {2, 3}) and bool(covered & {4, 5}),
        "excludes_public": bool(covered) and not bool(covered & {4, 5}),
        "is_industry_agency_cartel": is_cartel,
        "tier_respecting_win_phi": round(tr_win_phi, 6),
        "tier_respecting_win_groups": tr_win_groups,
        "tier_respecting_unifies_all_tiers": (
            bool(tr_covered & {0, 1}) and bool(tr_covered & {2, 3}) and bool(tr_covered & {4, 5})
        ),
    }


def eval_r_n6(r_capture: float) -> dict[str, Any]:
    factors, parents, tiers = build_regulatory_factors(6, r_capture)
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

    ind_to_pub = 0.0
    pub_to_ind = 0.0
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
            ind_to_pub += a
        if (m_set & {4, 5}) and (p_set & {0, 1}):
            pub_to_ind += a
        if min(_tier_of(u) for u in link.mechanism) < max(_tier_of(u) for u in link.purview):
            top_down += a
        if max(_tier_of(u) for u in link.mechanism) > min(_tier_of(u) for u in link.purview):
            bottom_up += a

    ip_asym = (
        (ind_to_pub - pub_to_ind) / max(1e-12, ind_to_pub + pub_to_ind)
        if (ind_to_pub + pub_to_ind) > 0
        else 0.0
    )
    td_asym = (
        (top_down - bottom_up) / max(1e-12, top_down + bottom_up)
        if (top_down + bottom_up) > 0
        else 0.0
    )

    return {
        "r_capture": r_capture,
        "tiers": tiers,
        "formalisms": by_formalism,
        "actual_causation": {
            "total_cause_alpha": round(total_cause, 6),
            "total_effect_alpha": round(total_effect, 6),
            "industry_to_public_alpha": round(ind_to_pub, 6),
            "public_to_industry_alpha": round(pub_to_ind, 6),
            "ip_asymmetry_index": round(ip_asym, 4),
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
        for r_capture in R_VALUES:
            factors, parents, tiers = build_regulatory_factors(n, r_capture)
            sub = pyphi.Substrate.from_factors(factors, parents)
            with pyphi.config.override(pyphi.iit4_2026, mip_search="UPPER_BOUND"):
                sia0 = pyphi.System(sub, st_d0).sia()
                siad = pyphi.System(sub, st_d1).sia()
            row = {
                "n": n,
                "r_capture": r_capture,
                "formalism": "IIT_4_0_2026",
                "tier_sizes": [len(tiers["industry"]), len(tiers["agency"]), len(tiers["public"])],
                "phi_d0": round(float(sia0.phi), 6),
                "pscore_d0": round(float(sia0.partition_score or 0.0), 6),
                "certified_d0": bool(getattr(sia0, "specified_state_certified", False)),
                "phi_d1": round(float(siad.phi), 6),
                "certified_d1": bool(getattr(siad, "specified_state_certified", False)),
            }
            rows.append(row)
            print(
                f"  [SCALE n={n:2d} r={r_capture:.2f}] d0={row['phi_d0']:.4f}(cert={row['certified_d0']}) "
                f"d1={row['phi_d1']:.4f}(cert={row['certified_d1']})",
                flush=True,
            )
    return rows


def main() -> None:
    print("=== REGULATORY CAPTURE & REVOLVING-DOOR OVERSIGHT (n=6) ===", flush=True)
    part_a = []
    for r_capture in R_VALUES:
        res = eval_r_n6(r_capture)
        part_a.append(res)
        f23 = res["formalisms"]["IIT_4_0_2023"]
        f26 = res["formalisms"]["IIT_4_0_2026"]
        ac = res["actual_causation"]
        print(
            f"  [r={r_capture:.2f}] 2023: d0={f23['phi_d0']:.4f} d1={f23['phi_d1']:.4f} mc={f23['mc_units']} "
            f"macro={f23['macro']['win_groups']}({f23['macro']['win_phi']:.4f}) | "
            f"2026: d0={f26['phi_d0']:.4f} d1={f26['phi_d1']:.4f} "
            f"macro={f26['macro']['win_groups']}({f26['macro']['win_phi']:.4f}) "
            f"cartel={f26['macro']['is_industry_agency_cartel']} | "
            f"AC ip_asym={ac['ip_asymmetry_index']:+.2f}",
            flush=True,
        )

    print("=== LARGE-N SCALING (n=16, 20; UPPER_BOUND) ===", flush=True)
    part_b = run_large_n_scaling()

    # Identify exact macro cartel flip threshold r_c under IIT_4_0_2026
    r_c_macro_2026 = next(
        (x["r_capture"] for x in part_a if x["formalisms"]["IIT_4_0_2026"]["macro"]["excludes_public"]),
        None,
    )
    r_c_macro_2023 = next(
        (x["r_capture"] for x in part_a if x["formalisms"]["IIT_4_0_2023"]["macro"]["excludes_public"]),
        None,
    )
    r_c_phi_zero_n6 = next(
        (x["r_capture"] for x in part_a if x["formalisms"]["IIT_4_0_2026"]["phi_d0"] == 0.0),
        None,
    )
    print(f"Thresholds: r_c_macro_2026={r_c_macro_2026}, r_c_macro_2023={r_c_macro_2023}, r_c_phi_zero_n6={r_c_phi_zero_n6}", flush=True)

    out = {
        "study": "pyphi2_regulatory_capture_revolving_door",
        "r_values": R_VALUES,
        "thresholds": {
            "r_c_macro_excludes_public_2026": r_c_macro_2026,
            "r_c_macro_excludes_public_2023": r_c_macro_2023,
            "r_c_phi_zero_n6_2026": r_c_phi_zero_n6,
        },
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
