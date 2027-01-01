#!/usr/bin/env python3
"""Parallel Wave 4B: Watts-Strogatz Small-World Rewiring Curve (n = 6, 16, 20).

Sweeps deterministic seeded shortcut rewiring p_rewire in
{0.0, 0.1, 0.25, 0.5, 0.75, 1.0} starting from a local Watts-Strogatz ring
with 3 local neighbors {(u-1)%n, (u+1)%n, (u+2)%n} plus self-loop u (exact
constant fan-in = 4 <= 4, high initial clustering C(0) = 0.50, strongly
connected realizations), across:
  - Sizes: n = 6 (EXACT) and n = 16, 20 (UPPER_BOUND), IIT_4_0_2026
  - Dynamics: conformist_ising and deliberative_parity
  - States: d = 0 (unanimous consensus) and d = 1 (single-unit dissent)

Tracks phi_s, specified_state_certified, average directed shortest-path length L,
undirected clustering coefficient C, small-worldness ratio (C/C0)/(L/L0), and
GF(2) adjacency nullity.
"""

from __future__ import annotations

import json
import math
import os
import random
import sys
from collections import deque
from pathlib import Path
from typing import Any

os.environ.setdefault("PYPHI_WELCOME_OFF", "1")
import numpy as np
import pyphi

pyphi.config.progress_bars = False

NS: tuple[int, ...] = (6, 16, 20)
P_REWIRE_VALUES: tuple[float, ...] = (0.0, 0.1, 0.25, 0.5, 0.75, 1.0)
DYNAMICS: tuple[str, ...] = ("conformist_ising", "deliberative_parity")
SEEDS_PER_P: int = 4


def _sigmoid(x: float) -> float:
    if x >= 0.0:
        return 1.0 / (1.0 + math.exp(-x))
    ex = math.exp(x)
    return ex / (1.0 + ex)


def _is_strongly_connected(n: int, parents: list[list[int]]) -> bool:
    """Check strong connectivity of directed graph where edge p -> u iff p in parents[u]."""
    fwd: list[list[int]] = [[] for _ in range(n)]
    rev: list[list[int]] = [[] for _ in range(n)]
    for u, pars in enumerate(parents):
        for p in pars:
            if p != u:
                fwd[p].append(u)
                rev[u].append(p)

    def _bfs(adj: list[list[int]]) -> int:
        seen = {0}
        q: deque[int] = deque([0])
        while q:
            cur = q.popleft()
            for nxt in adj[cur]:
                if nxt not in seen:
                    seen.add(nxt)
                    q.append(nxt)
        return len(seen)

    return _bfs(fwd) == n and _bfs(rev) == n


def _graph_metrics(n: int, parents: list[list[int]]) -> dict[str, Any]:
    """Compute directed avg shortest path L, undirected clustering C, and GF(2) nullity."""
    fwd: list[list[int]] = [[] for _ in range(n)]
    undir: list[set[int]] = [set() for _ in range(n)]
    mat = np.zeros((n, n), dtype=np.int64)
    for u, pars in enumerate(parents):
        for p in pars:
            mat[u, p] = 1
            if p != u:
                fwd[p].append(u)
                undir[u].add(p)
                undir[p].add(u)

    total_dist = 0
    for src in range(n):
        dist = [-1] * n
        dist[src] = 0
        q: deque[int] = deque([src])
        while q:
            cur = q.popleft()
            for nxt in fwd[cur]:
                if dist[nxt] == -1:
                    dist[nxt] = dist[cur] + 1
                    q.append(nxt)
        total_dist += sum(d for d in dist if d > 0)
    avg_path = total_dist / (n * (n - 1))

    clust_sum = 0.0
    for u in range(n):
        nbrs = list(undir[u])
        deg = len(nbrs)
        if deg < 2:
            continue
        links = 0
        for i in range(deg):
            for j in range(i + 1, deg):
                if nbrs[j] in undir[nbrs[i]]:
                    links += 1
        clust_sum += (2.0 * links) / (deg * (deg - 1))
    avg_clust = clust_sum / n

    a = mat.copy() % 2
    rank = 0
    for col in range(n):
        pivot = None
        for row in range(rank, n):
            if a[row, col] == 1:
                pivot = row
                break
        if pivot is None:
            continue
        if pivot != rank:
            a[[rank, pivot]] = a[[pivot, rank]]
        for row in range(n):
            if row != rank and a[row, col] == 1:
                a[row] ^= a[rank]
        rank += 1
    nullity = n - rank

    return {
        "avg_shortest_path": round(avg_path, 6),
        "clustering_coeff": round(avg_clust, 6),
        "gf2_nullity": int(nullity),
    }


def generate_small_world_parents(n: int, p_rewire: float, seed: int) -> list[list[int]]:
    """Generate a strongly connected Watts-Strogatz ring with exact constant fan-in = 4."""
    base = [sorted({u, (u - 1) % n, (u + 1) % n, (u + 2) % n}) for u in range(n)]
    if p_rewire == 0.0:
        return base

    rng = random.Random(seed)
    for _attempt in range(500):
        parents: list[list[int]] = []
        for u in range(n):
            non_self = [(u - 1) % n, (u + 1) % n, (u + 2) % n]
            new_pars: list[int] = []
            for p_orig in non_self:
                if rng.random() < p_rewire:
                    candidates = [v for v in range(n) if v != u and v not in new_pars]
                    new_pars.append(rng.choice(candidates))
                else:
                    if p_orig not in new_pars:
                        new_pars.append(p_orig)
                    else:
                        candidates = [v for v in range(n) if v != u and v not in new_pars]
                        new_pars.append(rng.choice(candidates))
            pars = sorted({u, *new_pars})
            assert len(pars) == 4, f"expected fan-in 4, got {pars}"
            parents.append(pars)
        if _is_strongly_connected(n, parents):
            return parents
    raise RuntimeError(f"Failed to sample strongly connected graph for n={n}, p={p_rewire}, seed={seed}")


def build_substrate(n: int, parents: list[list[int]], dynamics: str) -> pyphi.Substrate:
    """Build bounded fan-in (= 4) FactoredTPM for conformist Ising or deliberative parity."""
    factors: list[np.ndarray] = []
    for u, pars in enumerate(parents):
        pos = {p: idx for idx, p in enumerate(pars)}
        shape = (2,) * len(pars)
        arr = np.empty(shape + (2,), dtype=np.float64)
        for tup in np.ndindex(shape):
            if dynamics == "conformist_ising":
                j_self = 0.45 + 0.008 * (u % 10)
                z = j_self * (2 * tup[pos[u]] - 1)
                for p_i in pars:
                    if p_i != u:
                        j_e = 0.78 + 0.015 * ((u * 3 + p_i) % 7)
                        z += j_e * (2 * tup[pos[p_i]] - 1)
                prob1 = _sigmoid(z)
            elif dynamics == "deliberative_parity":
                parity = sum(tup[pos[p_i]] for p_i in pars) % 2
                # Strong deliberative parity (~0.90/0.10) + tiny unique self-bias
                # to prevent exact GF(2) coset cause-state ties at large n.
                z = 2.2 * (2 * parity - 1) + (0.04 + 0.002 * u) * (2 * tup[pos[u]] - 1)
                prob1 = _sigmoid(z)
            else:
                raise ValueError(f"unknown dynamics: {dynamics}")
            arr[tup + (0,)] = 1.0 - prob1
            arr[tup + (1,)] = prob1
        factors.append(arr)
    return pyphi.Substrate(pyphi.FactoredTPM.from_factors(factors, parents))


def _mean(xs: list[float]) -> float:
    return round(sum(xs) / len(xs), 8) if xs else 0.0


def run() -> dict[str, Any]:
    realizations: list[dict[str, Any]] = []
    curve_summary: list[dict[str, Any]] = []

    for n in NS:
        solver = "EXACT" if n <= 12 else "UPPER_BOUND"
        st_d0 = (1,) * n
        st_d1 = (1,) * (n - 1) + (0,)
        base_metrics = _graph_metrics(n, generate_small_world_parents(n, 0.0, 0))
        c0 = base_metrics["clustering_coeff"]
        l0 = base_metrics["avg_shortest_path"]

        with pyphi.config.override(pyphi.iit4_2026, mip_search=solver):
            for p_idx, p_rewire in enumerate(P_REWIRE_VALUES):
                seeds = [0] if p_rewire == 0.0 else [
                    1000 * n + 100 * p_idx + s for s in range(SEEDS_PER_P)
                ]
                by_dyn: dict[str, list[dict[str, Any]]] = {d: [] for d in DYNAMICS}

                for seed in seeds:
                    parents = generate_small_world_parents(n, p_rewire, seed)
                    metrics = _graph_metrics(n, parents)
                    for dyn in DYNAMICS:
                        sub = build_substrate(n, parents, dyn)
                        sia0 = sub.sia(st_d0)
                        sia1 = sub.sia(st_d1)
                        row = {
                            "n": n,
                            "solver": solver,
                            "p_rewire": p_rewire,
                            "seed": seed,
                            "dynamics": dyn,
                            "phi_d0": round(float(sia0.phi), 8),
                            "certified_d0": getattr(sia0, "specified_state_certified", None) is not False,
                            "phi_d1": round(float(sia1.phi), 8),
                            "certified_d1": getattr(sia1, "specified_state_certified", None) is not False,
                            **metrics,
                        }
                        realizations.append(row)
                        by_dyn[dyn].append(row)

                for dyn in DYNAMICS:
                    grp = by_dyn[dyn]
                    mean_l = sum(r["avg_shortest_path"] for r in grp) / len(grp)
                    mean_c = sum(r["clustering_coeff"] for r in grp) / len(grp)
                    sw_sigma = (
                        round((mean_c / c0) / (mean_l / l0), 4)
                        if c0 > 0.0 and l0 > 0.0
                        else None
                    )
                    curve_summary.append({
                        "n": n,
                        "solver": solver,
                        "p_rewire": p_rewire,
                        "dynamics": dyn,
                        "n_realizations": len(grp),
                        "mean_phi_d0": _mean([r["phi_d0"] for r in grp]),
                        "min_phi_d0": round(min(r["phi_d0"] for r in grp), 8),
                        "max_phi_d0": round(max(r["phi_d0"] for r in grp), 8),
                        "mean_phi_d1": _mean([r["phi_d1"] for r in grp]),
                        "frac_d1_positive": round(
                            sum(1 for r in grp if r["phi_d1"] > 0.0) / len(grp), 4
                        ),
                        "mean_avg_shortest_path": round(mean_l, 6),
                        "mean_clustering_coeff": round(mean_c, 6),
                        "small_world_sigma": sw_sigma,
                        "mean_gf2_nullity": round(
                            sum(r["gf2_nullity"] for r in grp) / len(grp), 4
                        ),
                        "all_certified": all(
                            r["certified_d0"] and r["certified_d1"] for r in grp
                        ),
                    })

    def _peak(n_val: int, dyn: str, key: str) -> dict[str, Any]:
        sub = [r for r in curve_summary if r["n"] == n_val and r["dynamics"] == dyn]
        best = max(sub, key=lambda r: r[key])
        p0 = next(r for r in sub if r["p_rewire"] == 0.0)
        p1 = next(r for r in sub if r["p_rewire"] == 1.0)
        ratio = round(best[key] / p0[key], 4) if p0[key] > 0.0 else None
        return {
            "p_star": best["p_rewire"],
            "peak_value": best[key],
            "p0_value": p0[key],
            "p1_value": p1[key],
            "peak_over_ring_ratio": ratio,
        }

    headlines = {
        "n_realization_evals": len(realizations),
        "all_certified": all(
            r["certified_d0"] and r["certified_d1"] for r in realizations
        ),
        "peaks_d0": {
            f"n{n}_{dyn}": _peak(n, dyn, "mean_phi_d0")
            for n in NS
            for dyn in DYNAMICS
        },
        "peaks_d1": {
            f"n{n}_{dyn}": _peak(n, dyn, "mean_phi_d1")
            for n in NS
            for dyn in DYNAMICS
        },
    }

    return {
        "study": "pyphi2_small_world_rewiring_curve",
        "pyphi_version": pyphi.__version__,
        "formalism": "IIT_4_0_2026",
        "fan_in": 4,
        "p_rewire_values": list(P_REWIRE_VALUES),
        "seeds_per_nonzero_p": SEEDS_PER_P,
        "headlines": headlines,
        "curve_summary": curve_summary,
        "realizations": realizations,
    }


def main() -> int:
    out_dir = Path(__file__).resolve().parent / "results"
    out_dir.mkdir(parents=True, exist_ok=True)
    res = run()
    out_path = out_dir / "summary.json"
    out_path.write_text(json.dumps(res, indent=2) + "\n")
    print(json.dumps(res["headlines"], indent=2))
    print(f"Wrote {out_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
