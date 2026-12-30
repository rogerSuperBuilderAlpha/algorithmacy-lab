#!/usr/bin/env python3
"""Round 41 Track 1:
  Part A: Diagnose the 18 GF(3) false negatives (n = 4, seed = 4033) from Round 40.
  Part B: Full pyphi.analyze() structure (big_phi, distinctions, relations) & maximal_complex()
          inside vs outside im(M) on singular GF(2) graphs (n = 4, 5).
  Part C: Multi-step Markov power M^t (t = 1, 2, 3) on singular GF(2) graphs (n = 5)
          where rank(M) > rank(M^2), testing phi_s(s, t) > 0 <==> s in im(M^t).
"""

from __future__ import annotations

import itertools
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


def gf_rank(mat: np.ndarray, p: int) -> int:
    A = (np.array(mat, dtype=int) % p).copy()
    rows, cols = A.shape
    r = 0
    for c in range(cols):
        piv = None
        for i in range(r, rows):
            if A[i, c] % p != 0:
                piv = i
                break
        if piv is None:
            continue
        if piv != r:
            A[[r, piv]] = A[[piv, r]]
        inv = pow(int(A[r, c]), p - 2, p)
        A[r] = (A[r] * inv) % p
        for i in range(rows):
            if i != r and A[i, c] != 0:
                A[i] = (A[i] - A[i, c] * A[r]) % p
        r += 1
    return r


def in_image_gf(M: np.ndarray, s: tuple[int, ...], p: int) -> bool:
    rM = gf_rank(M, p)
    aug = np.hstack([M % p, np.array(s, dtype=int).reshape(-1, 1) % p])
    return gf_rank(aug, p) == rM


def is_strongly_connected(A: np.ndarray) -> bool:
    n = A.shape[0]
    adj = [[i for i in range(n) if A[i, j] != 0] for j in range(n)]
    radj = [[j for j in range(n) if A[i, j] != 0] for i in range(n)]
    for g in (adj, radj):
        seen = {0}
        stack = [0]
        while stack:
            v = stack.pop()
            for w in g[v]:
                if w not in seen:
                    seen.add(w)
                    stack.append(w)
        if len(seen) != n:
            return False
    return True


def sample_singular_sc_graphs(n: int, p: int, target_count: int, seed: int) -> list[np.ndarray]:
    rng = np.random.default_rng(seed)
    found: list[np.ndarray] = []
    seen: set[bytes] = set()
    attempts = 0
    while len(found) < target_count and attempts < 50000:
        attempts += 1
        M = np.zeros((n, n), dtype=int)
        for i in range(n):
            M[i, (i - 1) % n] = int(rng.integers(1, p))
            M[i, i] = int(rng.integers(1, p))
            extra = int(rng.integers(0, min(3, n - 1)))
            cand = [j for j in range(n) if M[i, j] == 0]
            for j in rng.choice(cand, size=extra, replace=False):
                M[i, int(j)] = int(rng.integers(1, p))
        rk = gf_rank(M, p)
        if n - rk >= 1 and is_strongly_connected(M):
            key = M.tobytes()
            if key not in seen:
                seen.add(key)
                found.append(M)
    return found


def build_ternary_mod3_substrate(M: np.ndarray, eps: float, jitter: float = 0.0) -> pyphi.Substrate:
    rng = np.random.default_rng(4100)
    n = M.shape[0]
    factors, parents = [], []
    for i in range(n):
        pars = [j for j in range(n) if M[i, j] % 3 != 0]
        weights = [int(M[i, j] % 3) for j in pars]
        shape = (3,) * len(pars) + (3,)
        tpm = np.full(shape, eps / 2.0, dtype=np.float64)
        for idx in np.ndindex(*((3,) * len(pars))):
            target = sum(w * x for w, x in zip(weights, idx)) % 3
            tpm[idx + (target,)] = 1.0 - eps
            if jitter > 0.0:
                row = np.clip(tpm[idx] + rng.uniform(-jitter, jitter, size=3), 0.01, 0.98)
                tpm[idx] = row / row.sum()
        factors.append(tpm)
        parents.append(pars)
    return pyphi.Substrate.from_factors(factors, parents)


def build_binary_xor_substrate(M: np.ndarray, eps: float) -> pyphi.Substrate:
    n = M.shape[0]
    factors, parents = [], []
    for i in range(n):
        pars = [j for j in range(n) if M[i, j] % 2 != 0]
        if not pars:
            # Constant-0 unit with noise eps
            factors.append(np.array([1.0 - eps, eps], dtype=np.float64))
            parents.append([])
            continue
        shape = (2,) * len(pars)
        p_on = np.empty(shape, dtype=np.float64)
        for idx in np.ndindex(*shape):
            p_on[idx] = (1.0 - eps) if (sum(idx) % 2 == 1) else eps
        factors.append(np.stack([1.0 - p_on, p_on], axis=-1))
        parents.append(pars)
    return pyphi.Substrate.from_factors(factors, parents)


def diagnose_gf3_fns() -> dict[str, Any]:
    ter_graphs = sample_singular_sc_graphs(4, p=3, target_count=12, seed=4033)
    fn_cases = []
    per_graph_fn = []
    for gid, M in enumerate(ter_graphs):
        nu = 4 - gf_rank(M, 3)
        sub = build_ternary_mod3_substrate(M, eps=0.15, jitter=0.0)
        sub_jit = build_ternary_mod3_substrate(M, eps=0.15, jitter=0.002)
        g_fns = 0
        g_fns_jit = 0
        g_in_im = 0
        sample_mip = None
        for s in itertools.product((0, 1, 2), repeat=4):
            if not in_image_gf(M, s, 3):
                continue
            g_in_im += 1
            with pyphi.config.override(pyphi.iit4_2026, mip_search="EXACT"):
                sia = pyphi.System(sub, s).sia()
                sia_j = pyphi.System(sub_jit, s).sia()
            if float(sia.phi) <= 1e-12:
                g_fns += 1
                c_val = float(sia.cause.phi) if sia.cause is not None and hasattr(sia.cause, "phi") else 0.0
                e_val = float(sia.effect.phi) if sia.effect is not None and hasattr(sia.effect, "phi") else 0.0
                if sample_mip is None:
                    sample_mip = str(getattr(sia, "partition", None))
                fn_cases.append({
                    "gid": gid,
                    "s": list(s),
                    "phi": float(sia.phi),
                    "phi_jitter": float(sia_j.phi),
                    "cause_phi": c_val,
                    "effect_phi": e_val,
                    "partition": str(getattr(sia, "partition", None)),
                })
            if float(sia_j.phi) <= 1e-12:
                g_fns_jit += 1
        # Check for proportional rows over GF(3) (row_i = c * row_j mod 3)
        prop_pairs = []
        for i in range(4):
            for j in range(i + 1, 4):
                if np.array_equal(M[i] % 3, M[j] % 3) or np.array_equal(M[i] % 3, (2 * M[j]) % 3):
                    prop_pairs.append((i, j))
        # Check for proportional columns over GF(3)
        prop_cols = []
        for i in range(4):
            for j in range(i + 1, 4):
                if np.array_equal(M[:, i] % 3, M[:, j] % 3) or np.array_equal(M[:, i] % 3, (2 * M[:, j]) % 3):
                    prop_cols.append((i, j))
        if g_fns > 0:
            per_graph_fn.append({
                "gid": gid,
                "nullity": nu,
                "in_im_count": g_in_im,
                "fn_count": g_fns,
                "fn_count_with_jitter": g_fns_jit,
                "proportional_rows": prop_pairs,
                "proportional_cols": prop_cols,
                "M": M.tolist(),
                "sample_mip": sample_mip,
            })
    return {
        "total_fn": len(fn_cases),
        "total_fn_with_jitter": sum(g["fn_count_with_jitter"] for g in per_graph_fn),
        "graphs_with_fn": per_graph_fn,
        "sample_cases": fn_cases[:6],
    }


def analyze_bigphi_and_complexes() -> dict[str, Any]:
    graphs = [
        *[(4, M) for M in sample_singular_sc_graphs(4, p=2, target_count=3, seed=4004)],
        *[(5, M) for M in sample_singular_sc_graphs(5, p=2, target_count=3, seed=4005)],
    ]
    in_rows, out_rows = [], []
    for gid, (n, M) in enumerate(graphs):
        sub = build_binary_xor_substrate(M, eps=0.15)
        # Sample up to 8 in-image and 8 out-of-image states per graph
        all_s = list(itertools.product((0, 1), repeat=n))
        in_s = [s for s in all_s if in_image_gf(M, s, 2)][:8]
        out_s = [s for s in all_s if not in_image_gf(M, s, 2)][:8]
        for label, bucket, states in (("in_im", in_rows, in_s), ("out_im", out_rows, out_s)):
            for s in states:
                with pyphi.config.override(pyphi.iit4_2026, mip_search="EXACT"):
                    an = pyphi.analyze(sub, s)
                    mc = sub.maximal_complex(s)
                ces = an.ces
                n_dist = len(ces.distinctions) if ces is not None else 0
                rels = getattr(ces, "relations", None) if ces is not None else None
                if rels is None:
                    n_rel = 0
                elif hasattr(rels, "num_relations"):
                    n_rel = int(rels.num_relations() if callable(rels.num_relations) else rels.num_relations)
                elif hasattr(rels, "__len__"):
                    n_rel = len(rels)
                else:
                    n_rel = sum(1 for _ in rels) if hasattr(rels, "__iter__") else 0
                big_phi = float(getattr(an, "big_phi", getattr(ces, "phi", 0.0)) or 0.0)
                mc_size = len(mc.unit_indices) if mc is not None and mc.phi > 1e-12 else 0
                mc_phi = float(mc.phi) if mc is not None else 0.0
                bucket.append({
                    "gid": gid,
                    "n": n,
                    "phi_s": float(an.phi),
                    "big_phi": big_phi,
                    "n_distinctions": n_dist,
                    "n_relations": n_rel,
                    "mc_size": mc_size,
                    "mc_phi": mc_phi,
                    "mc_is_whole": mc_size == n,
                    "mc_is_proper_sub": 0 < mc_size < n,
                })
    def _agg(rows: list[dict[str, Any]]) -> dict[str, Any]:
        return {
            "count": len(rows),
            "mean_phi_s": round(float(np.mean([r["phi_s"] for r in rows])), 6),
            "mean_big_phi": round(float(np.mean([r["big_phi"] for r in rows])), 6),
            "mean_distinctions": round(float(np.mean([r["n_distinctions"] for r in rows])), 3),
            "mean_relations": round(float(np.mean([r["n_relations"] for r in rows])), 3),
            "mc_whole_frac": round(float(np.mean([r["mc_is_whole"] for r in rows])), 4),
            "mc_proper_sub_frac": round(float(np.mean([r["mc_is_proper_sub"] for r in rows])), 4),
            "mc_mean_size": round(float(np.mean([r["mc_size"] for r in rows])), 3),
            "mc_mean_phi": round(float(np.mean([r["mc_phi"] for r in rows])), 6),
        }
    return {"in_im": _agg(in_rows), "out_im": _agg(out_rows)}


def test_multistep_markov_powers() -> list[dict[str, Any]]:
    # Find 4 strongly connected n=5 GF(2) graphs where rank(M) > rank(M^2) (strictly shrinking image!)
    rng = np.random.default_rng(4199)
    chosen = []
    seen = set()
    for _ in range(100000):
        if len(chosen) >= 4:
            break
        M = np.zeros((5, 5), dtype=int)
        for i in range(5):
            M[i, (i - 1) % 5] = 1
            for j in rng.choice(5, size=int(rng.integers(1, 3)), replace=False):
                M[i, int(j)] = 1
        r1 = gf_rank(M, 2)
        M2 = (M @ M) % 2
        r2 = gf_rank(M2, 2)
        if r1 < 5 and r2 < r1 and r2 >= 1 and is_strongly_connected(M):
            key = M.tobytes()
            if key not in seen:
                seen.add(key)
                chosen.append(M)

    rows = []
    for gid, M in enumerate(chosen):
        Mt = np.eye(5, dtype=int)
        for t in (1, 2, 3):
            Mt = (Mt @ M) % 2
            rk = gf_rank(Mt, 2)
            sc = is_strongly_connected(Mt)
            sub = build_binary_xor_substrate(Mt, eps=0.15)
            cm = {"TP": 0, "FP": 0, "TN": 0, "FN": 0}
            for s in itertools.product((0, 1), repeat=5):
                with pyphi.config.override(pyphi.iit4_2026, mip_search="EXACT"):
                    phi = float(pyphi.System(sub, s).sia().phi)
                pos = phi > 1e-12
                in_im = in_image_gf(Mt, s, 2)
                if in_im and pos:
                    cm["TP"] += 1
                elif not in_im and pos:
                    cm["FP"] += 1
                elif not in_im and not pos:
                    cm["TN"] += 1
                else:
                    cm["FN"] += 1
            rows.append({
                "gid": gid,
                "t": t,
                "rank_Mt": rk,
                "nullity_Mt": 5 - rk,
                "sc_Mt": sc,
                "im_size": 2 ** rk,
                "confusion_im_Mt": cm,
                "accuracy": round((cm["TP"] + cm["TN"]) / 32.0, 4),
            })
    return rows


def main() -> None:
    t0 = time.perf_counter()
    part_a = diagnose_gf3_fns()
    print("=== PART A: GF(3) 18-FN DIAGNOSIS ===", json.dumps({
        "total_fn": part_a["total_fn"],
        "total_fn_with_jitter": part_a["total_fn_with_jitter"],
        "n_graphs_with_fn": len(part_a["graphs_with_fn"]),
        "graphs_summary": [
            {k: g[k] for k in ("gid", "nullity", "in_im_count", "fn_count", "fn_count_with_jitter", "proportional_rows", "proportional_cols", "sample_mip")}
            for g in part_a["graphs_with_fn"]
        ],
    }, indent=2), flush=True)

    part_b = analyze_bigphi_and_complexes()
    print("=== PART B: BIG_PHI & MAXIMAL_COMPLEX INSIDE VS OUTSIDE im(M) ===", json.dumps(part_b, indent=2), flush=True)

    part_c = test_multistep_markov_powers()
    print("=== PART C: MULTI-STEP M^t (n=5) ===", flush=True)
    for r in part_c:
        print(f"  gid={r['gid']} t={r['t']} rk={r['rank_Mt']} sc={r['sc_Mt']} im={r['im_size']:2d} cm={r['confusion_im_Mt']} acc={r['accuracy']}", flush=True)

    out = {
        "pyphi_version": pyphi.__version__,
        "elapsed_s": round(time.perf_counter() - t0, 3),
        "part_a_gf3_fn_diagnosis": part_a,
        "part_b_bigphi_and_complexes": part_b,
        "part_c_multistep_markov_powers": part_c,
    }
    out_path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).parent / "results" / "summary.json"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(out, indent=2) + "\n", encoding="utf-8")
    print(f"TRACK 1 DONE elapsed_s={out['elapsed_s']}")


if __name__ == "__main__":
    main()
