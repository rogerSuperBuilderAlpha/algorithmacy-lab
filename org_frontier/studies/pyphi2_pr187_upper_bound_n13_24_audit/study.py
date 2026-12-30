"""Round 32: Real UPPER_BOUND vs EXACT differential testing at n=13..15
and UPPER_BOUND scaling at n=16..24 on PR #187 (404a74b81).
"""
from __future__ import annotations

import json
import os
import time
from pathlib import Path

os.environ["PYPHI_WELCOME_OFF"] = "1"
import numpy as np
import pyphi
from pyphi import substrate_generator as sg

pyphi.config.progress_bars = False


def make_ring(n: int, seed: int, family: str) -> np.ndarray:
    rng = np.random.default_rng(seed)
    w = np.zeros((n, n))
    if family == "ising_ring":
        for i in range(n):
            w[i, (i + 1) % n] = rng.uniform(0.8, 1.4)
            w[(i + 1) % n, i] = rng.uniform(0.3, 0.9)
            w[i, i] = rng.uniform(0.5, 1.0)
            w[i, (i + 2) % n] = rng.uniform(0.1, 0.5)
    elif family == "modular_2":
        half = n // 2
        for i in range(n):
            w[i, i] = rng.uniform(0.5, 1.0)
            w[i, (i + 1) % n] = rng.uniform(0.7, 1.3)
            w[(i + 1) % n, i] = rng.uniform(0.3, 0.8)
            # intra-module chord
            if i < half:
                j = (i + 2) % half
            else:
                j = half + ((i - half + 2) % (n - half))
            w[i, j] += rng.uniform(0.3, 0.8)
        # weaken bridge edges
        for a, b in [(half - 1, half), (half, half - 1), (n - 1, 0), (0, n - 1)]:
            w[a, b] *= 0.25
    elif family == "sparse_k3":
        for i in range(n):
            w[i, i] = rng.uniform(0.5, 1.0)
            w[i, (i + 1) % n] = rng.uniform(0.7, 1.4)
            w[i, (i - 1) % n] = rng.uniform(0.3, 0.9)
            j = int(rng.integers(0, n))
            if j != i:
                w[i, j] += rng.uniform(0.2, 0.7)
    return w


def run_diff_n13_15() -> list[dict]:
    rows = []
    specs = [
        (13, "ising_ring", 10),
        (13, "modular_2", 10),
        (13, "sparse_k3", 8),
        (14, "ising_ring", 8),
        (14, "modular_2", 8),
        (14, "sparse_k3", 6),
        (15, "ising_ring", 6),
        (15, "modular_2", 6),
    ]
    for n, family, count in specs:
        for k in range(count):
            seed = 10000 * n + (0 if family == "ising_ring" else 1000 if family == "modular_2" else 2000) + k
            sub = sg.build_substrate("ising", make_ring(n, seed, family))
            st = (1,) * n if k % 3 != 2 else tuple([1] * (n - 1) + [0])
            res = {}
            for mode in ("EXACT", "UPPER_BOUND"):
                with pyphi.config.override(pyphi.iit4_2026, mip_search=mode):
                    t0 = time.perf_counter()
                    s = pyphi.System(sub, st).sia()
                    dt = time.perf_counter() - t0
                res[mode] = {
                    "phi": float(s.phi),
                    "normalized_phi": float(s.normalized_phi),
                    "partition_score": float(s.partition_score) if s.partition_score is not None else None,
                    "mip_search": str(s.mip_search),
                    "specified_state": str(s.system_state),
                    "time_s": round(dt, 4),
                }
            ex, ub = res["EXACT"], res["UPPER_BOUND"]
            same_state = ex["specified_state"] == ub["specified_state"]
            # Check partition_score bound (only comparable if same specified state)
            ps_ex = ex["partition_score"]
            ps_ub = ub["partition_score"]
            ps_violation = (
                same_state
                and ps_ex is not None
                and ps_ub is not None
                and ps_ub < ps_ex - 1e-12
            )
            np_violation = (
                same_state
                and ub["normalized_phi"] < ex["normalized_phi"] - 1e-12
            )
            phi_diff = ub["phi"] - ex["phi"]
            rows.append({
                "n": n,
                "family": family,
                "seed": seed,
                "same_state": same_state,
                "phi_exact": ex["phi"],
                "phi_ub": ub["phi"],
                "phi_diff": phi_diff,
                "phi_ub_lower": phi_diff < -1e-12,
                "phi_ub_higher": phi_diff > 1e-12,
                "norm_exact": ex["normalized_phi"],
                "norm_ub": ub["normalized_phi"],
                "score_exact": ps_ex,
                "score_ub": ps_ub,
                "score_violation": ps_violation,
                "norm_violation": np_violation,
                "rec_ok": ex["mip_search"] == "EXACT" and ub["mip_search"] == "UPPER_BOUND",
                "t_exact_s": ex["time_s"],
                "t_ub_s": ub["time_s"],
            })
    return rows


def run_scaling_n16_24() -> list[dict]:
    rows = []
    for n in (16, 18, 20, 22, 24):
        rng = np.random.default_rng(500 + n)
        factors, parents = [], []
        for i in range(n):
            par = sorted({(i - 1) % n, i, (i + 1) % n})
            # 3 binary parents -> shape (2,2,2)
            p = np.zeros((2, 2, 2))
            for a in (0, 1):
                for b in (0, 1):
                    for c in (0, 1):
                        logit = -0.8 + 1.1 * a + 1.3 * b + 0.9 * c + rng.uniform(-0.15, 0.15)
                        p[a, b, c] = 1.0 / (1.0 + np.exp(-logit))
            factors.append(np.stack([1.0 - p, p], axis=-1))
            parents.append(par)
        sub = pyphi.Substrate.from_factors(factors, parents)
        st = (1,) * n
        with pyphi.config.override(pyphi.iit4_2026, mip_search="UPPER_BOUND"):
            t0 = time.perf_counter()
            s = pyphi.System(sub, st).sia()
            dt = time.perf_counter() - t0
        rows.append({
            "n": n,
            "phi": float(s.phi),
            "normalized_phi": float(s.normalized_phi),
            "mip_search": str(s.mip_search),
            "specified_state_certified": getattr(s, "specified_state_certified", None),
            "time_s": round(dt, 4),
        })
        print("scale:", rows[-1], flush=True)
    return rows


def run_diff_2023() -> dict:
    rows = []
    for n, family, count in [(13, "ising_ring", 8), (13, "modular_2", 8), (14, "ising_ring", 6), (14, "modular_2", 6), (15, "ising_ring", 6)]:
        for k in range(count):
            seed = 10000 * n + (0 if family == "ising_ring" else 1000) + k
            sub = sg.build_substrate("ising", make_ring(n, seed, family))
            st = (1,) * n if k % 3 != 2 else tuple([1] * (n - 1) + [0])
            res = {}
            for mode in ("EXACT", "UPPER_BOUND"):
                with pyphi.config.override(pyphi.iit4_2023, mip_search=mode):
                    s = pyphi.System(sub, st).sia()
                res[mode] = (float(s.phi), float(s.normalized_phi), float(s.partition_score) if s.partition_score is not None else None, str(s.mip_search), str(s.system_state))
            ex, ub = res["EXACT"], res["UPPER_BOUND"]
            same = ex[4] == ub[4]
            rows.append({
                "n": n, "family": family, "seed": seed, "same_state": same,
                "phi_exact": ex[0], "phi_ub": ub[0],
                "norm_exact": ex[1], "norm_ub": ub[1],
                "score_violation": same and ex[2] is not None and ub[2] is not None and ub[2] < ex[2] - 1e-12,
                "norm_violation": same and ub[1] < ex[1] - 1e-12,
                "rec_ok": ex[3] == "EXACT" and ub[3] == "UPPER_BOUND",
            })
    nz = [r for r in rows if r["phi_exact"] > 0]
    return {
        "n_checks": len(rows),
        "n_nonzero": len(nz),
        "n_all_rec_ok": sum(r["rec_ok"] for r in rows),
        "n_score_violations": sum(r["score_violation"] for r in rows),
        "n_norm_violations": sum(r["norm_violation"] for r in rows),
        "n_phi_exact_match": sum(abs(r["phi_ub"] - r["phi_exact"]) <= 1e-12 for r in rows),
        "n_phi_ub_lower": sum(r["phi_ub"] < r["phi_exact"] - 1e-12 for r in rows),
        "n_phi_ub_higher": sum(r["phi_ub"] > r["phi_exact"] + 1e-12 for r in rows),
        "misses": [r for r in rows if abs(r["phi_ub"] - r["phi_exact"]) > 1e-12],
    }


def main() -> None:
    t0 = time.perf_counter()
    diff_rows = run_diff_n13_15()
    scale_rows = run_scaling_n16_24()
    nonzero = [r for r in diff_rows if r["phi_exact"] > 0]
    summary = {
        "pyphi_version": pyphi.__version__,
        "n_diff": len(diff_rows),
        "n_nonzero_exact": len(nonzero),
        "n_all_rec_ok": sum(r["rec_ok"] for r in diff_rows),
        "n_same_state": sum(r["same_state"] for r in diff_rows),
        "n_score_violations": sum(r["score_violation"] for r in diff_rows),
        "n_norm_violations": sum(r["norm_violation"] for r in diff_rows),
        "n_phi_exact_match": sum(abs(r["phi_diff"]) <= 1e-12 for r in diff_rows),
        "n_phi_ub_lower": sum(r["phi_ub_lower"] for r in diff_rows),
        "n_phi_ub_higher": sum(r["phi_ub_higher"] for r in diff_rows),
        "nonzero_phi_ub_lower": sum(r["phi_ub_lower"] for r in nonzero),
        "nonzero_phi_ub_higher": sum(r["phi_ub_higher"] for r in nonzero),
        "nonzero_phi_exact_match": sum(abs(r["phi_diff"]) <= 1e-12 for r in nonzero),
        "elapsed_s": round(time.perf_counter() - t0, 2),
        "scaling_n16_24": scale_rows,
        "misses": [r for r in diff_rows if abs(r["phi_diff"]) > 1e-12],
    }
    diff_2023 = run_diff_2023()
    summary["iit_4_0_2023"] = diff_2023
    out_path = Path(__file__).parent / "results" / "summary.json"
    out_path.parent.mkdir(exist_ok=True)
    out_path.write_text(json.dumps(summary, indent=2) + "\n")
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
