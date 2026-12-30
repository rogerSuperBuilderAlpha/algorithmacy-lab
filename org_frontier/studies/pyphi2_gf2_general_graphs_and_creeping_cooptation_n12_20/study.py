#!/usr/bin/env python3
"""Round 39 Track 1: Generalizing the GF(2) Invertibility Law beyond rings (n = 12, 16, 20)
and Creeping Cooptation (progressive return-edge severing on n = 16 hierarchical governance).

Pre-registered hypotheses:
  H1 (General Full-Rank Law): Across 64 diverse sparse organizational graphs (Watts-Strogatz,
      Erdos-Renyi, hierarchical multi-tier with feedback, random 3-regular) at n in {12, 16, 20},
      strongly connected full-rank (nullity == 0) graphs achieve ~100% random-state positive
      phi_s coverage and ~100% d=1 survival even when non-regular and asymmetric.
  H2 (2^{-nullity} Scaling Law): Across strongly connected graphs spanning nullity = 0, 1, 2, 3+,
      random-state positive coverage scales tightly with 2^{-nullity} (high R^2, low MAE).
  H3 (Creeping Cooptation Degradation): On a full-rank strongly connected n=16 3-tier
      hierarchical governance graph, progressively severing feedback/return edges separates
      algebraic rank drop (partial coverage loss proportional to 2^{-nullity}) from topological
      strong-connectivity loss (total integration collapse to phi_s == 0).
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


def gf2_rank(mat: np.ndarray) -> int:
    A = (np.array(mat, dtype=int) & 1).copy()
    rows, cols = A.shape
    r = 0
    for c in range(cols):
        piv = None
        for i in range(r, rows):
            if A[i, c]:
                piv = i
                break
        if piv is None:
            continue
        if piv != r:
            A[[r, piv]] = A[[piv, r]]
        for i in range(rows):
            if i != r and A[i, c]:
                A[i] ^= A[r]
        r += 1
    return r


def count_sccs(A: np.ndarray) -> int:
    """Tarjan's SCC count on directed graph where A[i, j] = 1 means edge j -> i."""
    n = A.shape[0]
    adj = [[] for _ in range(n)]
    for i in range(n):
        for j in range(n):
            if A[i, j]:
                adj[j].append(i)
    index = 0
    indices = [-1] * n
    lowlink = [0] * n
    on_stack = [False] * n
    stack: list[int] = []
    sccs = 0

    def strongconnect(v: int) -> None:
        nonlocal index, sccs
        indices[v] = lowlink[v] = index
        index += 1
        stack.append(v)
        on_stack[v] = True
        for w in adj[v]:
            if indices[w] == -1:
                strongconnect(w)
                lowlink[v] = min(lowlink[v], lowlink[w])
            elif on_stack[w]:
                lowlink[v] = min(lowlink[v], indices[w])
        if lowlink[v] == indices[v]:
            sccs += 1
            while True:
                w = stack.pop()
                on_stack[w] = False
                if w == v:
                    break

    for v in range(n):
        if indices[v] == -1:
            strongconnect(v)
    return sccs


def make_graph(family: str, n: int, rng: np.random.Generator) -> np.ndarray:
    """Generate sparse directed adjacency A (A[i, j]=1 => j is parent of i), max in-degree <= 5."""
    A = np.zeros((n, n), dtype=int)
    if family == "watts_strogatz":
        for i in range(n):
            A[i, i] = 1
            A[i, (i - 1) % n] = 1
            A[i, (i + 1) % n] = 1
        # Rewire ~25% of non-self edges
        for i in range(n):
            for nb in ((i - 1) % n, (i + 1) % n):
                if rng.random() < 0.25:
                    A[i, nb] = 0
                    cand = [j for j in range(n) if A[i, j] == 0]
                    A[i, int(rng.choice(cand))] = 1
    elif family == "erdos_renyi":
        # Start with a directed cycle so most are strongly connected, add random parents up to in-deg 2..4
        for i in range(n):
            A[i, i] = 1
            A[i, (i - 1) % n] = 1
            extra_k = int(rng.integers(1, 3))
            cand = [j for j in range(n) if A[i, j] == 0]
            for j in rng.choice(cand, size=extra_k, replace=False):
                A[i, int(j)] = 1
    elif family == "hierarchical_feedback":
        # 3 tiers: top (0..t1-1), mid (t1..t2-1), base (t2..n-1)
        t1 = max(2, n // 4)
        t2 = max(t1 + 3, (3 * n) // 5)
        for i in range(n):
            A[i, i] = 1
            if i < t1:
                # Top tier receives peer + feedback from mid/base
                A[i, (i + 1) % t1] = 1
                fb = int(rng.integers(t2, n))
                A[i, fb] = 1
                if rng.random() < 0.5:
                    A[i, int(rng.integers(t1, t2))] = 1
            elif i < t2:
                # Mid tier receives from top + peer
                A[i, int(rng.integers(0, t1))] = 1
                A[i, t1 + ((i - t1 + 1) % (t2 - t1))] = 1
                if rng.random() < 0.5:
                    A[i, int(rng.integers(t2, n))] = 1
            else:
                # Base tier receives from mid + peer
                A[i, int(rng.integers(t1, t2))] = 1
                A[i, t2 + ((i - t2 + 1) % (n - t2))] = 1
    elif family == "random_3regular":
        # Each unit has exactly 3 distinct parents (sum of 3 random permutations, deduplicated)
        for i in range(n):
            pars = rng.choice(n, size=3, replace=False)
            for j in pars:
                A[i, int(j)] = 1
    else:
        raise ValueError(family)
    return A


def substrate_from_adj(A: np.ndarray, eps: float = 0.15, seed: int = 3900) -> pyphi.Substrate:
    n = A.shape[0]
    rng = np.random.default_rng(seed)
    factors, parents_list = [], []
    for i in range(n):
        pars = [j for j in range(n) if A[i, j]]
        if not pars:
            pars = [i]
        shape = (2,) * len(pars)
        jit = rng.uniform(-0.01, 0.01, size=shape)
        p_on = np.empty(shape, dtype=np.float64)
        for idx in np.ndindex(*shape):
            base = (1.0 - eps) if (sum(idx) % 2 == 1) else eps
            p_on[idx] = float(np.clip(base + jit[idx], 0.05, 0.95))
        factors.append(np.stack([1.0 - p_on, p_on], axis=-1))
        parents_list.append(pars)
    return pyphi.Substrate.from_factors(factors, parents_list)


def eval_graph(
    A: np.ndarray,
    n_rand: int,
    n_d1: int,
    seed: int,
) -> dict[str, Any]:
    n = A.shape[0]
    mode = "EXACT" if n <= 12 else "UPPER_BOUND"
    rk = gf2_rank(A)
    null = n - rk
    n_sccs = count_sccs(A)
    sc = n_sccs == 1
    sub = substrate_from_adj(A, eps=0.15, seed=seed + 10000)
    rng = np.random.default_rng(seed)

    def _sia(st: tuple[int, ...]) -> tuple[float, float]:
        with pyphi.config.override(pyphi.iit4_2026, mip_search=mode):
            s = pyphi.System(sub, st).sia()
        return float(s.phi), (float(s.partition_score) if s.partition_score is not None else 0.0)

    r_phis, r_scores = [], []
    for _ in range(n_rand):
        st = tuple(int(x) for x in rng.integers(0, 2, size=n))
        p, sc_val = _sia(st)
        r_phis.append(p)
        r_scores.append(sc_val)

    d1_positions = [int(round(k * (n - 1) / max(1, n_d1 - 1))) for k in range(n_d1)]
    d1_phis = []
    for pos in d1_positions:
        st = [0] * n
        st[pos] = 1
        d1_phis.append(_sia(tuple(st))[0])

    return {
        "n": n,
        "mode": mode,
        "rank_gf2": rk,
        "nullity_gf2": null,
        "n_sccs": n_sccs,
        "strongly_connected": sc,
        "rand_pos": sum(1 for x in r_phis if x > 1e-12),
        "rand_n": n_rand,
        "rand_frac": round(sum(1 for x in r_phis if x > 1e-12) / n_rand, 4),
        "d1_pos": sum(1 for x in d1_phis if x > 1e-12),
        "d1_n": n_d1,
        "d1_frac": round(sum(1 for x in d1_phis if x > 1e-12) / n_d1, 4),
        "mean_phi": round(float(np.mean(r_phis)), 6),
        "mean_partition_score": round(float(np.mean(r_scores)), 6),
    }


def run_creeping_cooptation() -> list[dict[str, Any]]:
    """Start from a full-rank, strongly connected n=16 3-tier hierarchy and sever return edges 1 by 1."""
    n = 16
    # Top: 0..3, Mid: 4..9, Base: 10..15
    # Deterministic backbone + 8 return edges (Base/Mid -> Top)
    A = np.zeros((n, n), dtype=int)
    for i in range(n):
        A[i, i] = 1
    # Intra-tier rings
    for tier in ([0, 1, 2, 3], [4, 5, 6, 7, 8, 9], [10, 11, 12, 13, 14, 15]):
        for idx, u in enumerate(tier):
            A[u, tier[(idx - 1) % len(tier)]] = 1
    # Downward command edges (Top -> Mid, Mid -> Base)
    down_edges = [
        (4, 0), (5, 0), (6, 1), (7, 2), (8, 2), (9, 3),
        (10, 4), (11, 5), (12, 6), (13, 7), (14, 8), (15, 9),
    ]
    for dst, src in down_edges:
        A[dst, src] = 1
    # 8 upward feedback/return edges (Base/Mid -> Top) chosen so baseline is full rank 16
    return_edges = [
        (0, 10), (1, 11), (2, 12), (3, 13),
        (0, 14), (1, 15), (2, 6), (3, 9),
    ]
    for dst, src in return_edges:
        A[dst, src] = 1
    # Tweak one downward edge if needed to guarantee baseline rank == 16
    if gf2_rank(A) < n:
        for dst in range(4, n):
            for src in range(n):
                if A[dst, src] == 0:
                    A[dst, src] = 1
                    if gf2_rank(A) == n:
                        break
                    A[dst, src] = 0
            if gf2_rank(A) == n:
                break

    trajectory = []
    cur = A.copy()
    for step in range(len(return_edges) + 1):
        if step > 0:
            dst, src = return_edges[step - 1]
            cur[dst, src] = 0
        res = eval_graph(cur, n_rand=24, n_d1=8, seed=39900 + step)
        row = {
            "step": step,
            "return_edges_remaining": len(return_edges) - step,
            "severed_edge": list(return_edges[step - 1]) if step > 0 else None,
            **res,
        }
        trajectory.append(row)
        print(
            f"[COOPT step={step} rem={row['return_edges_remaining']}] "
            f"rk={row['rank_gf2']:2d} null={row['nullity_gf2']} sc={row['strongly_connected']} sccs={row['n_sccs']} | "
            f"rand={row['rand_pos']}/{row['rand_n']} d1={row['d1_pos']}/{row['d1_n']} "
            f"phi={row['mean_phi']:.4f} pscore={row['mean_partition_score']:.4f}",
            flush=True,
        )
    return trajectory


def main() -> None:
    t0 = time.perf_counter()
    families = ("watts_strogatz", "erdos_renyi", "hierarchical_feedback", "random_3regular")
    sizes = (12, 16, 20)
    # 64 graphs total: 16 per family (6 at n=12, 5 at n=16, 5 at n=20)
    per_size = {12: 6, 16: 5, 20: 5}
    graphs = []
    gid = 0
    for fam in families:
        for n in sizes:
            for rep in range(per_size[n]):
                rng = np.random.default_rng(39000 + gid * 31)
                A = make_graph(fam, n, rng)
                res = eval_graph(A, n_rand=16, n_d1=4, seed=39500 + gid)
                row = {"graph_id": gid, "family": fam, "rep": rep, **res}
                graphs.append(row)
                gid += 1

    # Aggregate statistics on strongly connected graphs
    sc_graphs = [g for g in graphs if g["strongly_connected"]]
    disc_graphs = [g for g in graphs if not g["strongly_connected"]]
    full_rank_sc = [g for g in sc_graphs if g["nullity_gf2"] == 0]
    sing_sc = [g for g in sc_graphs if g["nullity_gf2"] > 0]

    by_nullity: dict[str, dict[str, Any]] = {}
    for nu in sorted({g["nullity_gf2"] for g in sc_graphs}):
        sub_g = [g for g in sc_graphs if g["nullity_gf2"] == nu]
        by_nullity[str(nu)] = {
            "count": len(sub_g),
            "predicted_2_minus_nu": round(2.0 ** (-nu), 4),
            "observed_mean_rand_frac": round(float(np.mean([g["rand_frac"] for g in sub_g])), 4),
            "observed_mean_d1_frac": round(float(np.mean([g["d1_frac"] for g in sub_g])), 4),
            "observed_mean_phi": round(float(np.mean([g["mean_phi"] for g in sub_g])), 6),
        }

    obs = np.array([g["rand_frac"] for g in sc_graphs], dtype=float)
    pred = np.array([2.0 ** (-g["nullity_gf2"]) for g in sc_graphs], dtype=float)
    corr = float(np.corrcoef(obs, pred)[0, 1]) if len(obs) > 1 else 0.0
    mae = float(np.mean(np.abs(obs - pred)))
    ss_res = float(np.sum((obs - pred) ** 2))
    ss_tot = float(np.sum((obs - np.mean(obs)) ** 2))
    r2_identity = 1.0 - ss_res / ss_tot if ss_tot > 0 else 0.0

    # Run creeping cooptation
    coopt = run_creeping_cooptation()

    h1_mean_rand = float(np.mean([g["rand_frac"] for g in full_rank_sc])) if full_rank_sc else 0.0
    h1_mean_d1 = float(np.mean([g["d1_frac"] for g in full_rank_sc])) if full_rank_sc else 0.0
    disc_max_phi = max((g["mean_phi"] for g in disc_graphs), default=0.0)

    summary_stats = {
        "total_graphs": len(graphs),
        "strongly_connected_count": len(sc_graphs),
        "non_sc_count": len(disc_graphs),
        "non_sc_max_mean_phi": disc_max_phi,
        "full_rank_sc_count": len(full_rank_sc),
        "singular_sc_count": len(sing_sc),
        "full_rank_sc_mean_rand_frac": round(h1_mean_rand, 4),
        "full_rank_sc_mean_d1_frac": round(h1_mean_d1, 4),
        "pearson_r_vs_2_minus_nu": round(corr, 4),
        "r2_vs_2_minus_nu": round(r2_identity, 4),
        "mae_vs_2_minus_nu": round(mae, 4),
        "by_nullity_sc": by_nullity,
    }

    hypotheses = {
        "H1_full_rank_sc_near_100pct": h1_mean_rand >= 0.95 and h1_mean_d1 >= 0.95,
        "H2_scaling_2_minus_nu_tight": corr >= 0.90 and mae <= 0.10,
        "H3_cooptation_separates_rank_and_sc": (
            coopt[0]["strongly_connected"]
            and coopt[0]["rand_frac"] >= 0.95
            and not coopt[-1]["strongly_connected"]
            and coopt[-1]["mean_phi"] == 0.0
        ),
    }

    out = {
        "pyphi_version": pyphi.__version__,
        "elapsed_s": round(time.perf_counter() - t0, 3),
        "hypotheses": hypotheses,
        "summary_stats": summary_stats,
        "creeping_cooptation": coopt,
        "graphs": graphs,
    }
    out_path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).parent / "results" / "summary.json"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(out, indent=2) + "\n", encoding="utf-8")
    print("SUMMARY_STATS:", json.dumps(summary_stats, indent=2))
    print("HYPOTHESES:", json.dumps(hypotheses))
    print(f"elapsed_s={out['elapsed_s']}")


if __name__ == "__main__":
    main()
