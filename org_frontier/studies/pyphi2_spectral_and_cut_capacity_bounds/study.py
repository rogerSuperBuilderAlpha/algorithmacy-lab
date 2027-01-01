#!/usr/bin/env python3
"""Parallel Wave 2A Study 1: Spectral & Cut-Capacity Predictors of phi_s (n = 4, 5).

Generates 100 deterministic seeded random strongly connected directed graphs
(50 at n = 4, 50 at n = 5 across varying edge densities) and computes exact
IIT 4.0 (IIT_4_0_2026) phi_s under both:
  - Conformist ferromagnetic Ising dynamics (normalized incoming budget J_in = 1.8 / deg)
  - Deliberative noisy-parity XOR dynamics (eps = 0.12)

Correlates exact phi_s (Pearson r and Spearman rho) against 5 graph invariants:
  1. edge_density
  2. min_directed_cut
  3. fiedler_value (symmetrized Laplacian lambda_2)
  4. spectral_gap (1 - |lambda_2| of row-normalized lazy walk W on A + I)
  5. gf2_nullity (n - rank_{GF(2)}(A))
"""

from __future__ import annotations

import json
import math
import os
import sys
import time
from collections import deque
from pathlib import Path
from typing import Any

os.environ.setdefault("PYPHI_WELCOME_OFF", "1")
import numpy as np
import pyphi

pyphi.config.progress_bars = False


def _sigmoid(x: float) -> float:
    if x >= 0:
        return 1.0 / (1.0 + math.exp(-x))
    ex = math.exp(x)
    return ex / (1.0 + ex)


def is_strongly_connected(A: np.ndarray) -> bool:
    n = A.shape[0]
    for mat in (A, A.T):
        seen = {0}
        q = deque([0])
        while q:
            u = q.popleft()
            for v in range(n):
                if mat[u, v] and v not in seen:
                    seen.add(v)
                    q.append(v)
        if len(seen) < n:
            return False
    return True


def gf2_rank(M: np.ndarray) -> int:
    A = (M.copy().astype(int)) % 2
    n_rows, n_cols = A.shape
    r = 0
    for c in range(n_cols):
        piv = None
        for i in range(r, n_rows):
            if A[i, c] == 1:
                piv = i
                break
        if piv is None:
            continue
        A[[r, piv]] = A[[piv, r]]
        for i in range(n_rows):
            if i != r and A[i, c] == 1:
                A[i] ^= A[r]
        r += 1
    return r


def graph_invariants(A: np.ndarray) -> dict[str, float]:
    n = A.shape[0]
    off_edges = int(np.sum(A) - np.trace(A))
    edge_density = off_edges / float(n * (n - 1))

    # Exact minimum directed edge cut over all nontrivial subsets S
    min_cut = n * n
    for mask in range(1, (1 << n) - 1):
        cut = 0
        for i in range(n):
            if (mask >> i) & 1:
                for j in range(n):
                    if not ((mask >> j) & 1) and A[i, j]:
                        cut += 1
        if cut < min_cut:
            min_cut = cut

    # Symmetrized Laplacian Fiedler value
    A_off = A.copy().astype(float)
    np.fill_diagonal(A_off, 0.0)
    A_sym = 0.5 * (A_off + A_off.T)
    L = np.diag(np.sum(A_sym, axis=1)) - A_sym
    eigs_L = np.sort(np.linalg.eigvalsh(L))
    fiedler = float(max(0.0, eigs_L[1]))

    # Spectral gap of lazy random walk W on A + I
    B = np.clip(A + np.eye(n, dtype=int), 0, 1).astype(float)
    W = B / np.sum(B, axis=1, keepdims=True)
    eigs_W = np.sort(np.abs(np.linalg.eigvals(W)))[::-1]
    spec_gap = float(max(0.0, 1.0 - eigs_W[1]))

    # GF(2) nullity of update matrix M = A^T (column i = outputs of unit i, row u = inputs to u)
    nullity = int(n - gf2_rank(A.T))

    return {
        "edge_density": round(edge_density, 6),
        "min_directed_cut": float(min_cut),
        "fiedler_value": round(fiedler, 6),
        "spectral_gap": round(spec_gap, 6),
        "gf2_nullity": float(nullity),
    }


def build_ising_from_adj(A: np.ndarray, j_self: float = 0.4, j_total: float = 1.8) -> pyphi.Substrate:
    n = A.shape[0]
    factors, parents = [], []
    for u in range(n):
        in_nbrs = [i for i in range(n) if A[i, u] == 1 and i != u]
        pars = sorted(set(in_nbrs) | {u})
        pos = {p: idx for idx, p in enumerate(pars)}
        shape = (2,) * len(pars)
        arr = np.empty(shape + (2,), dtype=np.float64)
        w_nbr = j_total / max(1, len(in_nbrs))
        for tup in np.ndindex(shape):
            z = j_self * (2 * tup[pos[u]] - 1)
            for nb in in_nbrs:
                z += w_nbr * (2 * tup[pos[nb]] - 1)
            p = _sigmoid(z)
            arr[tup + (0,)] = 1.0 - p
            arr[tup + (1,)] = p
        factors.append(arr)
        parents.append(pars)
    return pyphi.Substrate(pyphi.FactoredTPM.from_factors(factors, parents))


def build_xor_from_adj(A: np.ndarray, eps: float = 0.12) -> pyphi.Substrate:
    n = A.shape[0]
    factors, parents = [], []
    for u in range(n):
        pars = sorted([i for i in range(n) if A[i, u] == 1])
        shape = (2,) * len(pars)
        arr = np.empty(shape + (2,), dtype=np.float64)
        for tup in np.ndindex(shape):
            p = (1.0 - eps) if (sum(tup) % 2 == 1) else eps
            arr[tup + (0,)] = 1.0 - p
            arr[tup + (1,)] = p
        factors.append(arr)
        parents.append(pars)
    return pyphi.Substrate(pyphi.FactoredTPM.from_factors(factors, parents))


def _pearson(x: np.ndarray, y: np.ndarray) -> float:
    if np.std(x) < 1e-12 or np.std(y) < 1e-12:
        return 0.0
    return float(np.corrcoef(x, y)[0, 1])


def _ranks(v: np.ndarray) -> np.ndarray:
    order = np.argsort(v)
    r = np.empty_like(v, dtype=float)
    i = 0
    n = len(v)
    while i < n:
        j = i
        while j + 1 < n and v[order[j + 1]] == v[order[i]]:
            j += 1
        avg = 0.5 * (i + j) + 1.0
        for k in range(i, j + 1):
            r[order[k]] = avg
        i = j + 1
    return r


def _spearman(x: np.ndarray, y: np.ndarray) -> float:
    return _pearson(_ranks(x), _ranks(y))


def generate_sc_graphs(n: int, target_count: int, seed: int) -> list[np.ndarray]:
    rng = np.random.default_rng(seed)
    probs = [0.30, 0.45, 0.60, 0.75, 0.90]
    graphs: list[np.ndarray] = []
    seen: set[bytes] = set()
    attempts = 0
    while len(graphs) < target_count and attempts < 50000:
        attempts += 1
        p = probs[len(graphs) % len(probs)]
        A = (rng.random((n, n)) < p).astype(int)
        # Allow self-loops with probability 0.35 so GF(2) rank varies richly
        for i in range(n):
            A[i, i] = int(rng.random() < 0.35)
        if not is_strongly_connected(A):
            continue
        if any(np.sum(A[:, u]) == 0 for u in range(n)):
            continue
        key = A.tobytes()
        if key in seen:
            continue
        seen.add(key)
        graphs.append(A)
    return graphs


def run() -> dict[str, Any]:
    t0 = time.perf_counter()
    records: list[dict[str, Any]] = []

    with pyphi.config.override(pyphi.iit4_2026, mip_search="EXACT"):
        for n, count, seed in [(4, 50, 202604), (5, 50, 202605)]:
            graphs = generate_sc_graphs(n, count, seed)
            st_all1 = (1,) * n
            # Sample 8 deterministic states (all 16 for n=4, 8 spread states for n=5) for fast mean XOR phi_s
            all_states = [pyphi.convert.le_index2state(i, n) for i in range(1 << n)]
            sample_states = all_states if n == 4 else all_states[::4]

            for gid, A in enumerate(graphs):
                inv = graph_invariants(A)
                sub_is = build_ising_from_adj(A)
                sub_xr = build_xor_from_adj(A)

                phi_is_d0 = float(sub_is.sia(st_all1).phi)
                phi_xr_d0 = float(sub_xr.sia(st_all1).phi)
                phi_xr_sample = [float(sub_xr.sia(st).phi) for st in sample_states]
                phi_xr_mean = float(np.mean(phi_xr_sample))
                phi_xr_frac_pos = float(np.mean([1.0 if v > 0.0 else 0.0 for v in phi_xr_sample]))

                records.append({
                    "n": n,
                    "gid": gid,
                    **inv,
                    "phi_ising_d0": round(phi_is_d0, 6),
                    "phi_xor_d0": round(phi_xr_d0, 6),
                    "phi_xor_mean": round(phi_xr_mean, 6),
                    "phi_xor_frac_pos": round(phi_xr_frac_pos, 4),
                })

    inv_names = ["edge_density", "min_directed_cut", "fiedler_value", "spectral_gap", "gf2_nullity"]
    targets = ["phi_ising_d0", "phi_xor_d0", "phi_xor_mean", "phi_xor_frac_pos"]
    correlations: dict[str, dict[str, dict[str, float]]] = {}
    for tgt in targets:
        y = np.array([r[tgt] for r in records], dtype=float)
        correlations[tgt] = {}
        for inv_name in inv_names:
            x = np.array([r[inv_name] for r in records], dtype=float)
            correlations[tgt][inv_name] = {
                "pearson_r": round(_pearson(x, y), 4),
                "spearman_rho": round(_spearman(x, y), 4),
            }

    best_predictor: dict[str, Any] = {}
    for tgt in targets:
        best_inv = max(inv_names, key=lambda k: abs(correlations[tgt][k]["spearman_rho"]))
        best_predictor[tgt] = {
            "best_invariant": best_inv,
            **correlations[tgt][best_inv],
        }

    headlines = {
        "n_graphs": len(records),
        "best_predictor_by_target": best_predictor,
        "ising_vs_xor_best_predictors_differ": (
            best_predictor["phi_ising_d0"]["best_invariant"]
            != best_predictor["phi_xor_mean"]["best_invariant"]
        ),
    }

    return {
        "study": "pyphi2_spectral_and_cut_capacity_bounds",
        "pyphi_version": pyphi.__version__,
        "formalism": "IIT_4_0_2026",
        "headlines": headlines,
        "correlations": correlations,
        "records": records,
        "elapsed_s": round(time.perf_counter() - t0, 3),
    }


def main() -> int:
    out_dir = Path(__file__).resolve().parent / "results"
    out_dir.mkdir(parents=True, exist_ok=True)
    res = run()
    out_path = out_dir / "summary.json"
    out_path.write_text(json.dumps(res, indent=2) + "\n")
    print(json.dumps(res["headlines"], indent=2))
    print(f"Wrote {out_path} in {res['elapsed_s']}s")
    return 0


if __name__ == "__main__":
    sys.exit(main())
