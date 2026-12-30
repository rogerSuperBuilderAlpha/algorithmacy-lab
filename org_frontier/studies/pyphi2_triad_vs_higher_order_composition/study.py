#!/usr/bin/env python3
"""Round 44 Track 2: Triadic vs Dyadic vs Higher-Order (n >= 4) Integration & Relation Structure.

Compares exact full pyphi.analyze() (phi_s, big_phi, distinction count, and relation-degree
distribution across 2-relations, 3-relations, and 4+-relations) on:
  Part A: Minimal 3-unit triads (noisy-XOR triad, majority triad, cyclic feedback triad,
          ternary GF(3) mod-3 triad).
  Part B: 4-unit and 5-unit networks built from purely dyadic (k=2), triadic (k=3), and
          higher-order (k=4, k=5) noisy-XOR and logistic-majority interactions.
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

pyphi.config.progress_bars = False


def build_k_order_ring(n: int, k: int, rule: str, eps: float = 0.15) -> pyphi.Substrate:
    """Build n-unit ring where each unit depends on k consecutive neighbors: (i, i+1, ..., i+k-1) mod n."""
    factors, parents = [], []
    for i in range(n):
        par = sorted({(i + offset) % n for offset in range(k)})
        shape = (2,) * len(par)
        p_on = np.empty(shape, dtype=np.float64)
        for idx in np.ndindex(*shape):
            if rule == "xor":
                p_on[idx] = (1.0 - eps) if (sum(idx) % 2 == 1) else eps
            elif rule == "majority":
                # Normalized coupling strength so total logit scale is comparable across k
                h = sum(1.0 if b else -1.0 for b in idx) / math.sqrt(len(par))
                p_on[idx] = 1.0 / (1.0 + math.exp(-1.5 * h))
            else:
                raise ValueError(rule)
        factors.append(np.stack([1.0 - p_on, p_on], axis=-1))
        parents.append(par)
    return pyphi.Substrate.from_factors(factors, parents)


def build_ternary_triad(eps: float = 0.15) -> pyphi.Substrate:
    # 3-unit GF(3) full-rank triad: u0 = (u0+u1)%3, u1 = (u0+u1+u2)%3, u2 = (u1+u2)%3
    M = np.array([[1, 1, 0], [1, 1, 1], [0, 1, 1]], dtype=int)
    factors, parents = [], []
    for i in range(3):
        pars = [j for j in range(3) if M[i, j] != 0]
        shape = (3,) * len(pars) + (3,)
        tpm = np.full(shape, eps / 2.0, dtype=np.float64)
        for idx in np.ndindex(*((3,) * len(pars))):
            target = sum(idx) % 3
            tpm[idx + (target,)] = 1.0 - eps
        factors.append(tpm)
        parents.append(pars)
    return pyphi.Substrate.from_factors(factors, parents)


def analyze_structure(sub: pyphi.Substrate, state: tuple[int, ...], label: str, n: int, k: int) -> dict[str, Any]:
    with pyphi.config.override(pyphi.iit4_2026, mip_search="EXACT"):
        an = pyphi.analyze(sub, state)
    phi_s = float(an.phi)
    ces = an.ces
    dists = list(ces.distinctions) if ces is not None else []
    n_dist = len(dists)
    dist_phi_sum = float(sum(float(d.phi) for d in dists))
    rels = ces.relations if ces is not None else None
    rel_phi_sum = float(rels.sum_phi()) if rels is not None and hasattr(rels, "sum_phi") else 0.0
    big_phi = float(getattr(an, "big_phi", dist_phi_sum + rel_phi_sum) or (dist_phi_sum + rel_phi_sum))

    # Relation degree distribution: 2-relations, 3-relations, 4+-relations
    deg_counts = {"deg2": 0, "deg3": 0, "deg4plus": 0}
    deg_phi = {"deg2": 0.0, "deg3": 0.0, "deg4plus": 0.0}
    if rels is not None and hasattr(rels, "degree_spectrum"):
        spec = rels.degree_spectrum()
        for deg, val in spec.items():
            d_int = int(deg)
            if isinstance(val, tuple):
                cnt, p_val = int(val[0]), float(val[1])
            else:
                cnt = int(val)
                p_val = float(rels.sum_phi_of_degree(d_int)) if hasattr(rels, "sum_phi_of_degree") else 0.0
            if d_int == 2:
                deg_counts["deg2"] += int(cnt)
                deg_phi["deg2"] += p_val
            elif d_int == 3:
                deg_counts["deg3"] += int(cnt)
                deg_phi["deg3"] += p_val
            elif d_int >= 4:
                deg_counts["deg4plus"] += int(cnt)
                deg_phi["deg4plus"] += p_val

    denom = max(1e-12, big_phi)
    return {
        "label": label,
        "n": n,
        "k_order": k,
        "phi_s": round(phi_s, 6),
        "phi_s_per_unit": round(phi_s / n, 6),
        "big_phi": round(big_phi, 6),
        "big_phi_per_unit": round(big_phi / n, 6),
        "n_distinctions": n_dist,
        "dist_phi_sum": round(dist_phi_sum, 6),
        "rel_phi_sum": round(rel_phi_sum, 6),
        "deg_counts": deg_counts,
        "frac_big_phi_deg2": round(deg_phi["deg2"] / denom, 4),
        "frac_big_phi_deg3": round(deg_phi["deg3"] / denom, 4),
        "frac_big_phi_deg4plus": round(deg_phi["deg4plus"] / denom, 4),
    }


def main() -> None:
    t0 = time.perf_counter()
    rows = []

    # Part A: Minimal 3-unit triads
    print("=== PART A: MINIMAL 3-UNIT TRIADS ===", flush=True)
    # 1. Noisy-XOR triad (invertible: u0=u0^u1, u1=u0^u1^u2, u2=u1^u2)
    M_xor3 = np.array([[1, 1, 0], [1, 1, 1], [0, 1, 1]], dtype=int)
    f_x3, p_x3 = [], []
    for i in range(3):
        pars = [j for j in range(3) if M_xor3[i, j]]
        p_on = np.array([0.85 if sum(idx) % 2 == 1 else 0.15 for idx in np.ndindex(*((2,) * len(pars)))]).reshape((2,) * len(pars))
        f_x3.append(np.stack([1.0 - p_on, p_on], axis=-1))
        p_x3.append(pars)
    triads = [
        ("triad_xor_n3", pyphi.Substrate.from_factors(f_x3, p_x3), (1, 1, 1), 3, 3),
        ("triad_majority_n3", build_k_order_ring(3, 3, "majority"), (1, 1, 1), 3, 3),
        ("triad_cyclic_dyadic_n3", build_k_order_ring(3, 2, "xor"), (1, 1, 1), 3, 2),
        ("triad_ternary_gf3_n3", build_ternary_triad(eps=0.15), (0, 0, 0), 3, 3),
    ]
    for lbl, sub, st, n, k in triads:
        r = analyze_structure(sub, st, lbl, n, k)
        rows.append(r)
        print(
            f"  [{lbl:24s}] phi_s={r['phi_s']:.4f} ({r['phi_s_per_unit']:.4f}/u) big_phi={r['big_phi']:8.3f} "
            f"dists={r['n_distinctions']:2d} | rel_frac(2/3/4+)={r['frac_big_phi_deg2']:.2f}/{r['frac_big_phi_deg3']:.2f}/{r['frac_big_phi_deg4plus']:.2f}",
            flush=True,
        )

    # Part B: n = 4 and n = 5 dyadic (k=2) vs triadic (k=3) vs higher-order (k=4, 5)
    print("=== PART B: DYADIC vs TRIADIC vs HIGHER-ORDER (n=4, 5) ===", flush=True)
    for n in (4, 5):
        for rule in ("majority", "xor"):
            for k in range(2, n + 1):
                # For XOR, pick an invertible state (0,)*n (always in im(M)!) so we compare positive regimes cleanly
                st = (0,) * n if rule == "xor" else (1,) * n
                sub = build_k_order_ring(n, k, rule)
                lbl = f"n{n}_{rule}_k{k}"
                r = analyze_structure(sub, st, lbl, n, k)
                rows.append(r)
                print(
                    f"  [{lbl:16s}] phi_s={r['phi_s']:.4f} ({r['phi_s_per_unit']:.4f}/u) big_phi={r['big_phi']:9.3f} "
                    f"dists={r['n_distinctions']:2d} | rel_frac(2/3/4+)={r['frac_big_phi_deg2']:.2f}/{r['frac_big_phi_deg3']:.2f}/{r['frac_big_phi_deg4plus']:.2f}",
                    flush=True,
                )

    out = {
        "pyphi_version": pyphi.__version__,
        "elapsed_s": round(time.perf_counter() - t0, 3),
        "rows": rows,
    }
    out_path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).parent / "results" / "summary.json"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(out, indent=2) + "\n", encoding="utf-8")
    print(f"TRACK 2 DONE elapsed_s={out['elapsed_s']}")


if __name__ == "__main__":
    main()
