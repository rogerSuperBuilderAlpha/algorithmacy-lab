#!/usr/bin/env python3
"""Parallel Stream B — Study 2:
Organizational Topology Gallery: Stark's Mobius / Heterarchy vs Hierarchy vs Flat vs Hub-and-Spoke
(n = 6 Exact Micro/Macro/AC + d = 1 Dissent Resilience + n = 16, 20 UPPER_BOUND Scaling).

Compares 5 canonical organizational topologies while holding noise and coupling strength fixed
within each of two dynamics panels:
  Panel 1 (Ferromagnetic Ising alignment):
      J_self = 0.5, J_total = 2.0, T = 1.0 (incoming weight J_total / deg per neighbor)
  Panel 2 (Deliberative noisy-parity cross-check):
      eps = 0.12 (fixed noise; unit outputs 1 with prob 1-eps iff incoming neighbor parity matches
      the all-1 reference parity, testing structural dissent resilience without dilution bias)

Five canonical topologies:
  1. strict_top_down_hierarchy : unidirectional binary tree (parent -> child)
  2. bidirectional_hierarchy   : bidirectional binary tree (parent <-> child)
  3. hub_and_spoke_star        : central platform hub <-> peripheral workers
                                 (exact single-hub star at n=6; 2-level clustered hub-and-spoke
                                  at n=16, 20 to keep per-unit parent fan-in <= 5)
  4. flat_peer_to_peer_ring    : bidirectional ring (i <-> (i+1) mod n)
  5. starks_mobius_heterarchy  : overlapping cross-tier triadic feedback loops uniting insiders
                                 and outsiders (ring + Mobius half-twist chords + triadic closure)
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

TOPOLOGIES = [
    "strict_top_down_hierarchy",
    "bidirectional_hierarchy",
    "hub_and_spoke_star",
    "flat_peer_to_peer_ring",
    "starks_mobius_heterarchy",
]

J_SELF = 0.5
J_TOTAL = 2.0
TEMP = 1.0
PARITY_EPS = 0.12


def _sigmoid(x: float) -> float:
    if x >= 0:
        return 1.0 / (1.0 + math.exp(-x))
    ex = math.exp(x)
    return ex / (1.0 + ex)


def _spin(bit: int) -> float:
    return 1.0 if bit == 1 else -1.0


def build_topology_edges(n: int, topology: str) -> list[set[int]]:
    """Return directed incoming-neighbor sets in_nbrs[u] (excluding self) for each unit u."""
    in_nbrs: list[set[int]] = [set() for _ in range(n)]

    def add_dir(src: int, dst: int) -> None:
        if src != dst:
            in_nbrs[dst].add(src)

    def add_undir(a: int, b: int) -> None:
        add_dir(a, b)
        add_dir(b, a)

    if topology == "strict_top_down_hierarchy":
        for i in range(1, n):
            add_dir((i - 1) // 2, i)

    elif topology == "bidirectional_hierarchy":
        for i in range(1, n):
            add_undir((i - 1) // 2, i)

    elif topology == "hub_and_spoke_star":
        if n <= 8:
            for i in range(1, n):
                add_undir(0, i)
        else:
            # 2-level clustered hub-and-spoke so every unit has <= 5 parents at n=16, 20
            n_sub = 4
            for h in range(1, 1 + n_sub):
                add_undir(0, h)
            for idx, w in enumerate(range(1 + n_sub, n)):
                sub_hub = 1 + (idx % n_sub)
                add_undir(sub_hub, w)

    elif topology == "flat_peer_to_peer_ring":
        for i in range(n):
            add_undir(i, (i + 1) % n)

    elif topology == "starks_mobius_heterarchy":
        # Ring + Mobius half-twist chords + overlapping cross-tier triadic closure
        for i in range(n):
            add_undir(i, (i + 1) % n)
        half = n // 2
        for i in range(half):
            add_undir(i, (i + half) % n)
        for i in range(0, n, 2):
            add_undir(i, (i + 2) % n)

    else:
        raise ValueError(f"Unknown topology: {topology}")

    return in_nbrs


def build_topology_substrate(
    n: int,
    topology: str,
    dynamics: str = "ising",
) -> tuple[pyphi.Substrate, list[set[int]]]:
    in_nbrs = build_topology_edges(n, topology)
    factors: list[np.ndarray] = []
    parents_list: list[list[int]] = []

    for u in range(n):
        nbrs = sorted(in_nbrs[u])
        pars = sorted({u, *nbrs})
        k = len(pars)
        f = np.zeros((2,) * k + (2,), dtype=np.float64)
        idx_map = {p: i for i, p in enumerate(pars)}
        deg = len(nbrs)

        for bits in np.ndindex((2,) * k):
            if dynamics == "ising":
                h = J_SELF * _spin(bits[idx_map[u]])
                if deg > 0:
                    w = J_TOTAL / deg
                    h += sum(w * _spin(bits[idx_map[v]]) for v in nbrs)
                p1 = _sigmoid(h / TEMP)
            elif dynamics == "deliberative_parity":
                if deg == 0:
                    # Root with no incoming neighbors follows noisy self-persistence
                    p1 = (1.0 - PARITY_EPS) if bits[idx_map[u]] == 1 else PARITY_EPS
                else:
                    nbr_sum = sum(bits[idx_map[v]] for v in nbrs)
                    # Reference parity: all-1 neighbors map to 1
                    target = 1 if (nbr_sum % 2 == deg % 2) else 0
                    p_par = (1.0 - PARITY_EPS) if target == 1 else PARITY_EPS
                    # Small self-persistence (10%) breaks pure parity degeneracy cleanly
                    p_self = (1.0 - PARITY_EPS) if bits[idx_map[u]] == 1 else PARITY_EPS
                    p1 = 0.90 * p_par + 0.10 * p_self
            else:
                raise ValueError(f"Unknown dynamics: {dynamics}")

            f[bits + (0,)] = 1.0 - p1
            f[bits + (1,)] = p1

        factors.append(f)
        parents_list.append(pars)

    return pyphi.Substrate.from_factors(factors, parents_list), in_nbrs


def _extract_macro(sub: pyphi.Substrate, state: tuple[int, ...]) -> dict[str, Any]:
    bounds = macro.SearchBounds(max_micro_units=3, max_update_grain=1, max_depth=1)
    mres = macro.complexes(sub, (state,), bounds=bounds)
    win_phi = 0.0
    win_groups: list[list[int]] = []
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
        "covers_all_units": len(covered) == len(state),
        "covered_count": len(covered),
    }


def eval_topology_n6(topology: str, dynamics: str) -> dict[str, Any]:
    sub, in_nbrs = build_topology_substrate(6, topology, dynamics=dynamics)
    st_all1 = (1, 1, 1, 1, 1, 1)
    d1_states = [tuple(0 if j == u else 1 for j in range(6)) for u in range(6)]

    by_formalism: dict[str, Any] = {}
    for fname, preset in (("IIT_4_0_2023", pyphi.iit4_2023), ("IIT_4_0_2026", pyphi.iit4_2026)):
        with pyphi.config.override(preset, mip_search="EXACT"):
            phi_all1 = float(pyphi.System(sub, st_all1).sia().phi)
            d1_phis = [float(pyphi.System(sub, st).sia().phi) for st in d1_states]
            mc = sub.maximal_complex(st_all1)
            mc_phi = float(mc.phi) if mc is not None else 0.0
            mc_units = [int(i) for i in mc.unit_indices] if mc is not None else []
            macro_info = _extract_macro(sub, st_all1)

        by_formalism[fname] = {
            "phi_all1": round(phi_all1, 6),
            "phi_d1_by_unit": [round(x, 6) for x in d1_phis],
            "phi_d1_mean": round(sum(d1_phis) / len(d1_phis), 6),
            "phi_d1_max": round(max(d1_phis), 6),
            "d1_positive_count": sum(1 for x in d1_phis if x > 1e-9),
            "mc_phi": round(mc_phi, 6),
            "mc_units": mc_units,
            "macro": macro_info,
        }

    # Unbiased singleton mechanisms for Actual Causation directional asymmetry
    all6 = (0, 1, 2, 3, 4, 5)
    mechs = [(i,) for i in range(6)]
    tr = actual.Transition(sub, st_all1, st_all1, all6, all6)
    acc = actual.account(tr, mechanisms=mechs)

    # Depth tiers for tree/star: Tier 0 = {0}, Tier 1 = {1, 2}, Tier 2 = {3, 4, 5}
    # Equal-size halves for insider/outsider symmetry: Top = {0, 1, 2}, Bottom = {3, 4, 5}
    def _depth_tier(u: int) -> int:
        return 0 if u == 0 else (1 if u in (1, 2) else 2)

    td_depth = 0.0
    bu_depth = 0.0
    td_half = 0.0
    bu_half = 0.0
    total_cause = float(sum(link.alpha for link in acc.irreducible_causes))
    total_effect = 0.0

    for link in acc.irreducible_effects:
        a = float(link.alpha)
        total_effect += a
        src = link.mechanism[0]
        dsts = link.purview
        if _depth_tier(src) < max(_depth_tier(v) for v in dsts):
            td_depth += a
        if _depth_tier(src) > min(_depth_tier(v) for v in dsts):
            bu_depth += a
        if src < 3 and any(v >= 3 for v in dsts):
            td_half += a
        if src >= 3 and any(v < 3 for v in dsts):
            bu_half += a

    depth_asym = (td_depth - bu_depth) / max(1e-12, td_depth + bu_depth) if (td_depth + bu_depth) > 0 else 0.0
    half_asym = (td_half - bu_half) / max(1e-12, td_half + bu_half) if (td_half + bu_half) > 0 else 0.0

    return {
        "topology": topology,
        "dynamics": dynamics,
        "directed_edge_count": sum(len(s) for s in in_nbrs),
        "in_degrees": [len(s) for s in in_nbrs],
        "formalisms": by_formalism,
        "actual_causation": {
            "total_cause_alpha": round(total_cause, 6),
            "total_effect_alpha": round(total_effect, 6),
            "depth_top_down_alpha": round(td_depth, 6),
            "depth_bottom_up_alpha": round(bu_depth, 6),
            "depth_asymmetry_index": round(depth_asym, 4),
            "half_top_down_alpha": round(td_half, 6),
            "half_bottom_up_alpha": round(bu_half, 6),
            "half_asymmetry_index": round(half_asym, 4),
        },
    }


def run_large_n_scaling(dynamics: str) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    for n in (16, 20):
        st_all1 = (1,) * n
        st_d1 = (1,) * (n - 1) + (0,)
        for topology in TOPOLOGIES:
            sub, in_nbrs = build_topology_substrate(n, topology, dynamics=dynamics)
            t0 = time.perf_counter()
            with pyphi.config.override(pyphi.iit4_2026, mip_search="UPPER_BOUND"):
                sia1 = pyphi.System(sub, st_all1).sia()
                siad = pyphi.System(sub, st_d1).sia()
            dt = time.perf_counter() - t0
            row = {
                "n": n,
                "topology": topology,
                "dynamics": dynamics,
                "formalism": "IIT_4_0_2026",
                "max_in_degree": max(len(s) for s in in_nbrs),
                "directed_edge_count": sum(len(s) for s in in_nbrs),
                "phi_all1": round(float(sia1.phi), 6),
                "pscore_all1": round(float(sia1.partition_score or 0.0), 6),
                "certified_all1": bool(getattr(sia1, "specified_state_certified", False)),
                "phi_d1": round(float(siad.phi), 6),
                "certified_d1": bool(getattr(siad, "specified_state_certified", False)),
                "time_s": round(dt, 4),
            }
            rows.append(row)
            print(
                f"  [SCALE {dynamics[:4]} n={n:2d} {topology:26s}] phi1={row['phi_all1']:.4f} (cert={row['certified_all1']}) "
                f"phi_d1={row['phi_d1']:.4f} (cert={row['certified_d1']}) t={row['time_s']:.3f}s",
                flush=True,
            )
    return rows


def main() -> None:
    t0 = time.perf_counter()
    panels_n6: dict[str, list[dict[str, Any]]] = {}
    panels_scale: dict[str, list[dict[str, Any]]] = {}

    for dyn in ("ising", "deliberative_parity"):
        print(f"=== TOPOLOGY GALLERY n=6 ({dyn}) ===", flush=True)
        rows_n6 = []
        for topology in TOPOLOGIES:
            r = eval_topology_n6(topology, dyn)
            rows_n6.append(r)
            f23 = r["formalisms"]["IIT_4_0_2023"]
            f26 = r["formalisms"]["IIT_4_0_2026"]
            ac = r["actual_causation"]
            print(
                f"  [{topology:26s}] 2023={f23['phi_all1']:.4f}(d1={f23['phi_d1_mean']:.4f},pos={f23['d1_positive_count']}/6) "
                f"2026={f26['phi_all1']:.4f} | mc26={f26['mc_phi']:.4f}{f26['mc_units']} | "
                f"macro26={f26['macro']['win_phi']:.4f}{f26['macro']['win_groups']} | "
                f"AC half_asym={ac['half_asymmetry_index']:+.2f} depth_asym={ac['depth_asymmetry_index']:+.2f}",
                flush=True,
            )
        panels_n6[dyn] = rows_n6

        print(f"=== TOPOLOGY GALLERY SCALING n=16, 20 ({dyn}) ===", flush=True)
        panels_scale[dyn] = run_large_n_scaling(dyn)

    out = {
        "study": "pyphi2_mobius_topology_gallery",
        "pyphi_version": pyphi.__version__,
        "fixed_params": {
            "ising": {"J_self": J_SELF, "J_total": J_TOTAL, "T": TEMP},
            "deliberative_parity": {"eps": PARITY_EPS, "self_blend": 0.10},
        },
        "elapsed_s": round(time.perf_counter() - t0, 3),
        "part_a_n6_by_dynamics": panels_n6,
        "part_b_large_n_scaling_by_dynamics": panels_scale,
    }
    out_path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).parent / "results" / "summary.json"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(out, indent=2) + "\n", encoding="utf-8")
    print(f"TOPOLOGY GALLERY DONE elapsed_s={out['elapsed_s']}")


if __name__ == "__main__":
    main()
