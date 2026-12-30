#!/usr/bin/env python3
"""Parallel Stream B2 — Study 1:
Mobius Heterarchy Scale & Fault-Tolerance Curve (n = 6, 12, 16, 20, 24, 28).

Compares three canonical topologies under deliberative noisy-parity cross-check
(eps = 0.12, 10% self-persistence, max per-unit parent fan-in <= 5):
  - starks_mobius_heterarchy : ring + Mobius half-twist chords + overlapping cross-tier triads
  - flat_peer_to_peer_ring   : bidirectional ring
  - bidirectional_hierarchy  : bidirectional binary tree

Parts:
  A. Scale curve: n in {6, 12, 16, 20, 24, 28}, unanimous d=0 and single-unit dissent d=1,
     under IIT_4_0_2026 with mip_search="UPPER_BOUND" (specified_state_certified logged on every run).
  B. Multi-unit dissent curves: d in {0, 1, 2, 3} at n in {12, 16, 20}.
  C. Node-capture shocks: k_cap in {0, 1, 2, 3} distributed captured units at n in {12, 16, 20},
     measuring BOTH:
       (i)  hard-capture surviving subnetwork phi_s (captured units fixed as background conditions),
       (ii) soft-capture whole-system phi_s (captured units 85% clamped to external coercer + 15% peer).
"""

from __future__ import annotations

import json
import os
import sys
import time
from pathlib import Path
from typing import Any

os.environ.setdefault("PYPHI_WELCOME_OFF", "1")
import numpy as np
import pyphi

pyphi.config.progress_bars = False

TOPOLOGIES = [
    "starks_mobius_heterarchy",
    "flat_peer_to_peer_ring",
    "bidirectional_hierarchy",
]

PARITY_EPS = 0.12
SELF_BLEND = 0.10


def build_topology_edges(n: int, topology: str) -> list[set[int]]:
    in_nbrs: list[set[int]] = [set() for _ in range(n)]

    def add_undir(a: int, b: int) -> None:
        if a != b:
            in_nbrs[a].add(b)
            in_nbrs[b].add(a)

    if topology == "flat_peer_to_peer_ring":
        for i in range(n):
            add_undir(i, (i + 1) % n)
    elif topology == "bidirectional_hierarchy":
        for i in range(1, n):
            add_undir((i - 1) // 2, i)
    elif topology == "starks_mobius_heterarchy":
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


def build_deliberative_substrate(
    n: int,
    topology: str,
    soft_captured: set[int] | None = None,
    soft_clamp_weight: float = 0.85,
) -> tuple[pyphi.Substrate, list[set[int]]]:
    in_nbrs = build_topology_edges(n, topology)
    captured = soft_captured or set()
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
            nbr_sum = sum(bits[idx_map[v]] for v in nbrs)
            target = 1 if (nbr_sum % 2 == deg % 2) else 0
            p_par = (1.0 - PARITY_EPS) if target == 1 else PARITY_EPS
            p_self = (1.0 - PARITY_EPS) if bits[idx_map[u]] == 1 else PARITY_EPS
            p_base = (1.0 - SELF_BLEND) * p_par + SELF_BLEND * p_self
            if u in captured:
                # Coerced unit: 85% clamped to external coercer output 1, 15% residual peer coupling
                p1 = soft_clamp_weight * 0.95 + (1.0 - soft_clamp_weight) * p_base
            else:
                p1 = p_base
            f[bits + (0,)] = 1.0 - p1
            f[bits + (1,)] = p1

        factors.append(f)
        parents_list.append(pars)

    return pyphi.Substrate.from_factors(factors, parents_list), in_nbrs


def run_sia(sub: pyphi.Substrate, state: tuple[int, ...], units: tuple[int, ...] | None = None) -> dict[str, Any]:
    t0 = time.perf_counter()
    with pyphi.config.override(pyphi.iit4_2026, mip_search="UPPER_BOUND"):
        sys_obj = pyphi.System(sub, state) if units is None else pyphi.System(sub, state, subset=units)
        sia = sys_obj.sia()
    dt = time.perf_counter() - t0
    return {
        "phi": round(float(sia.phi), 6),
        "partition_score": round(float(sia.partition_score or 0.0), 6),
        "certified": bool(getattr(sia, "specified_state_certified", False)),
        "time_s": round(dt, 4),
    }


def main() -> None:
    t0 = time.perf_counter()

    # Part A: Scale curve n = 6, 12, 16, 20, 24, 28
    print("=== PART A: SCALE CURVE (n = 6, 12, 16, 20, 24, 28) ===", flush=True)
    part_a: list[dict[str, Any]] = []
    for n in (6, 12, 16, 20, 24, 28):
        st0 = (1,) * n
        st1 = (1,) * (n - 1) + (0,)
        for topo in TOPOLOGIES:
            sub, in_nbrs = build_deliberative_substrate(n, topo)
            r0 = run_sia(sub, st0)
            r1 = run_sia(sub, st1)
            row = {
                "n": n,
                "topology": topo,
                "max_parents": max(len(s) + 1 for s in in_nbrs),
                "phi_d0": r0["phi"],
                "pscore_d0": r0["partition_score"],
                "certified_d0": r0["certified"],
                "time_d0_s": r0["time_s"],
                "phi_d1": r1["phi"],
                "certified_d1": r1["certified"],
                "time_d1_s": r1["time_s"],
            }
            part_a.append(row)
            print(
                f"  [SCALE n={n:2d} {topo:25s}] d0={row['phi_d0']:.4f}(cert={row['certified_d0']},{row['time_d0_s']:.2f}s) "
                f"d1={row['phi_d1']:.4f}(cert={row['certified_d1']},{row['time_d1_s']:.2f}s)",
                flush=True,
            )

    # Part B: Multi-unit dissent curve d = 0, 1, 2, 3 at n = 12, 16, 20
    print("=== PART B: MULTI-UNIT DISSENT CURVE (d = 0..3, n = 12, 16, 20) ===", flush=True)
    part_b: list[dict[str, Any]] = []
    for n in (12, 16, 20):
        for topo in TOPOLOGIES:
            sub, _ = build_deliberative_substrate(n, topo)
            d_rows = []
            for d in (0, 1, 2, 3):
                # Distributed dissent indices (spacing n//4) so dissenters are spread across tiers
                dissent_idx = {(n - 1 - j * (n // 4)) % n for j in range(d)}
                st = tuple(0 if i in dissent_idx else 1 for i in range(n))
                res = run_sia(sub, st)
                d_rows.append({"d": d, "dissent_indices": sorted(dissent_idx), **res})
            part_b.append({"n": n, "topology": topo, "dissent_curve": d_rows})
            summary_str = " ".join(f"d={x['d']}:{x['phi']:.4f}" for x in d_rows)
            print(f"  [DISSENT n={n:2d} {topo:25s}] {summary_str}", flush=True)

    # Part C: Node-capture shocks k_cap = 0, 1, 2, 3 at n = 12, 16, 20
    print("=== PART C: NODE-CAPTURE SHOCKS (k_cap = 0..3, n = 12, 16, 20) ===", flush=True)
    part_c: list[dict[str, Any]] = []
    for n in (12, 16, 20):
        st_all1 = (1,) * n
        # Distributed capture sites spaced across the graph
        cap_order = [0, n // 4, n // 2]
        for topo in TOPOLOGIES:
            base_sub, _ = build_deliberative_substrate(n, topo)
            c_rows = []
            for k_cap in (0, 1, 2, 3):
                cap_set = set(cap_order[:k_cap])
                surviving = tuple(i for i in range(n) if i not in cap_set)
                # (i) Hard capture: surviving uncaptured subnetwork with captured units as background
                hard_res = run_sia(base_sub, st_all1, units=surviving)
                # (ii) Soft capture: whole system with captured units 85% coerced
                soft_sub, _ = build_deliberative_substrate(n, topo, soft_captured=cap_set) if k_cap > 0 else (base_sub, None)
                soft_res = run_sia(soft_sub, st_all1)
                c_rows.append({
                    "k_cap": k_cap,
                    "captured_units": sorted(cap_set),
                    "hard_surviving_phi": hard_res["phi"],
                    "hard_surviving_certified": hard_res["certified"],
                    "hard_time_s": hard_res["time_s"],
                    "soft_whole_phi": soft_res["phi"],
                    "soft_whole_certified": soft_res["certified"],
                    "soft_time_s": soft_res["time_s"],
                })
            part_c.append({"n": n, "topology": topo, "capture_curve": c_rows})
            h_str = " ".join(f"k={x['k_cap']}:{x['hard_surviving_phi']:.4f}" for x in c_rows)
            s_str = " ".join(f"k={x['k_cap']}:{x['soft_whole_phi']:.4f}" for x in c_rows)
            print(f"  [CAPTURE n={n:2d} {topo:25s}] hard_surv=[{h_str}] | soft_whole=[{s_str}]", flush=True)

    out = {
        "study": "pyphi2_mobius_scale_and_fault_tolerance",
        "pyphi_version": pyphi.__version__,
        "fixed_params": {"eps": PARITY_EPS, "self_blend": SELF_BLEND, "soft_clamp_weight": 0.85},
        "elapsed_s": round(time.perf_counter() - t0, 3),
        "part_a_scale_curve": part_a,
        "part_b_multi_unit_dissent": part_b,
        "part_c_node_capture_shocks": part_c,
    }
    out_path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).parent / "results" / "summary.json"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(out, indent=2) + "\n", encoding="utf-8")
    print(f"MOBIUS SCALE & FAULT TOLERANCE DONE elapsed_s={out['elapsed_s']}")


if __name__ == "__main__":
    main()
