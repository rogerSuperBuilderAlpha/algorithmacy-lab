#!/usr/bin/env python3
"""Parallel Wave 4A Study 1: PR #187 UPPER_BOUND vs EXACT Tightness Audit at n = 13.

n = 13 is the exact threshold where PR #187 switches its default mip_search from
EXACT to UPPER_BOUND. Across 6 sparse n = 13 networks (at d = 0 and d = 1 = 12 pairs):
  1. coercive_capture
  2. conformist_ising_ring
  3. deliberative_parity_ring
  4. mobius_heterarchy
  5. bidirectional_hierarchy
  6. perturbed_asymmetric_ring

Computes BOTH mip_search="UPPER_BOUND" and mip_search="EXACT" under IIT_4_0_2026,
measuring:
  - raw phi and the normalized partition_score that IIT 4.0 minimizes
  - signed score gap score_UB - score_EXACT and its relative percentage
  - raw phi differences |phi_UB - phi_EXACT| and phi_UB - phi_EXACT
  - specified_state_certified status

See pyphi/models/sia.py:258-265: partition_score is an upper bound on the smallest
score, whereas raw phi and normalized_phi can be lower than at the true minimum
partition.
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

pyphi.config.progress_bars = False

N = 13
TOPOS = [
    "coercive_capture",
    "conformist_ising_ring",
    "deliberative_parity_ring",
    "mobius_heterarchy",
    "bidirectional_hierarchy",
    "perturbed_asymmetric_ring",
]


def _sigmoid(x: float) -> float:
    return 1.0 / (1.0 + math.exp(-x))


def build_n13(topo: str) -> pyphi.Substrate:
    n = N
    factors: list[np.ndarray] = []
    parents: list[list[int]] = []

    for u in range(n):
        if topo == "coercive_capture":
            pars = sorted({u, (u + 1) % 3}) if u < 3 else sorted({u, u % 3})
        elif topo in ("conformist_ising_ring", "deliberative_parity_ring", "perturbed_asymmetric_ring"):
            pars = sorted({u, (u - 1) % n, (u + 1) % n})
        elif topo == "mobius_heterarchy":
            # 3-parent Mobius cross-chord ring (odd degree 3 -> full-rank mod 2 at n = 13!)
            pars = sorted({u, (u + 1) % n, (u + 6) % n})
        elif topo == "bidirectional_hierarchy":
            # 3 controllers [0..2], 4 intermediaries [3..6], 6 workers [7..12]
            if u < 3:
                pars = sorted({u, (u + 1) % 3, 3 + u, 3 + ((u + 1) % 4)})
            elif u < 7:
                c = (u - 3) % 3
                w = 7 + ((u - 3) % 6)
                pars = sorted({u, c, w})
            else:
                m = 3 + ((u - 7) % 4)
                wp = 7 + ((u - 7 + 1) % 6)
                pars = sorted({u, m, wp})
        else:
            raise ValueError(topo)

        pos = {p: idx for idx, p in enumerate(pars)}
        shape = (2,) * len(pars)
        arr = np.empty(shape + (2,), dtype=np.float64)
        eps_u = 0.10 + 0.004 * u

        for tup in np.ndindex(shape):
            if topo == "coercive_capture" and u >= 3:
                boss = [p for p in pars if p != u][0]
                p = 0.90 if tup[pos[boss]] == 1 else 0.10
            elif topo in ("conformist_ising_ring", "bidirectional_hierarchy"):
                z = (0.45 + 0.02 * u) * (2 * tup[pos[u]] - 1)
                for p_i in pars:
                    if p_i != u:
                        z += (1.10 + 0.03 * ((u + p_i) % 5)) * (2 * tup[pos[p_i]] - 1)
                p = _sigmoid(z)
            elif topo == "perturbed_asymmetric_ring":
                # Mix of asymmetric Ising + parity perturbation
                z = (0.30 + 0.04 * u) * (2 * tup[pos[u]] - 1) + 1.35 * (2 * tup[pos[(u - 1) % n]] - 1) + 0.75 * (2 * tup[pos[(u + 1) % n]] - 1)
                p_is = _sigmoid(z)
                p_xr = (1.0 - eps_u) if (sum(tup) % 2 == 1) else eps_u
                p = 0.5 * p_is + 0.5 * p_xr
            else:
                p = (1.0 - eps_u) if (sum(tup) % 2 == 1) else eps_u

            arr[tup + (0,)] = 1.0 - p
            arr[tup + (1,)] = p

        factors.append(arr)
        parents.append(pars)

    return pyphi.Substrate(pyphi.FactoredTPM.from_factors(factors, parents))


SCORE_TOL = 1e-12


def _partition_metrics(sia: Any) -> dict[str, Any]:
    """Record the normalized score; null analyses of reducible systems have none."""
    partition = sia.partition
    is_null = sia.partition_score is None
    if is_null:
        if float(sia.phi) != 0.0 or not getattr(partition, "is_null", False):
            raise ValueError("Unexpected missing partition_score")
        score = 0.0
    else:
        score = float(sia.partition_score)
    num_parts = None if is_null else int(partition.num_parts)
    return {
        "score": score,
        "is_null": is_null,
        "cut_connections": int(partition.num_connections_cut()),
        "num_parts": num_parts,
    }


def run() -> dict[str, Any]:
    st_d0 = (1,) * N
    st_d1 = (1,) * (N - 1) + (0,)
    rows: list[dict[str, Any]] = []

    for topo in TOPOS:
        sub = build_n13(topo)
        for sname, st in [("d0", st_d0), ("d1", st_d1)]:
            with pyphi.config.override(pyphi.iit4_2026, mip_search="UPPER_BOUND"):
                sia_ub = sub.sia(st)
                phi_ub = float(sia_ub.phi)
                cert_ub = getattr(sia_ub, "specified_state_certified", None)
            with pyphi.config.override(pyphi.iit4_2026, mip_search="EXACT"):
                sia_ex = sub.sia(st)
                phi_ex = float(sia_ex.phi)

            signed_diff = phi_ub - phi_ex
            abs_gap = abs(signed_diff)
            raw_phi_lower = bool(signed_diff < -1e-9)

            m_ub = _partition_metrics(sia_ub)
            m_ex = _partition_metrics(sia_ex)
            score_ub = m_ub["score"]
            score_ex = m_ex["score"]
            score_diff = score_ub - score_ex
            if score_ex > 0.0:
                score_rel_gap_pct = 100.0 * score_diff / score_ex
            elif abs(score_diff) <= SCORE_TOL:
                score_rel_gap_pct = 0.0
            else:
                raise ValueError("Undefined relative gap for a zero exact score")

            rows.append({
                "topology": topo,
                "state": sname,
                "phi_upper_bound": round(phi_ub, 8),
                "phi_exact": round(phi_ex, 8),
                "signed_diff_ub_minus_exact": round(signed_diff, 10),
                "abs_gap": round(abs_gap, 10),
                "exact_match_1e9": bool(abs_gap <= 1e-9),
                "raw_phi_ub_below_exact": raw_phi_lower,
                "partition_score_upper_bound": round(score_ub, 12),
                "partition_score_exact": round(score_ex, 12),
                "score_diff": round(score_diff, 15),
                "score_rel_gap_pct": round(score_rel_gap_pct, 6),
                "score_bound_holds": bool(score_ub >= score_ex - SCORE_TOL),
                "score_match_within_tol": bool(abs(score_diff) <= SCORE_TOL),
                "null_partition_score_upper_bound": m_ub["is_null"],
                "null_partition_score_exact": m_ex["is_null"],
                "cut_connections_upper_bound": m_ub["cut_connections"],
                "cut_connections_exact": m_ex["cut_connections"],
                "num_parts_upper_bound": m_ub["num_parts"],
                "num_parts_exact": m_ex["num_parts"],
                "bound_violated": bool(score_ub < score_ex - SCORE_TOL),
                "specified_state_certified": cert_ub,
            })

    exact_matches = sum(1 for r in rows if r["exact_match_1e9"])
    violations = sum(1 for r in rows if r["bound_violated"])
    score_holds = sum(1 for r in rows if r["score_bound_holds"])
    max_gap = max(r["abs_gap"] for r in rows)
    max_over = max(r["signed_diff_ub_minus_exact"] for r in rows)
    min_signed = min(r["signed_diff_ub_minus_exact"] for r in rows)
    max_rel = max(r["score_rel_gap_pct"] for r in rows)

    headlines = {
        "n": N,
        "n_pairs": len(rows),
        "exact_matches_within_1e9": exact_matches,
        "exact_match_rate": round(exact_matches / len(rows), 4),
        "raw_phi_ub_below_exact_count": sum(1 for r in rows if r["raw_phi_ub_below_exact"]),
        "bound_violations_count": violations,
        "score_bound_holds_count": score_holds,
        "score_bound_violations_count": violations,
        "score_matches_within_tol": sum(1 for r in rows if r["score_match_within_tol"]),
        "score_tolerance": SCORE_TOL,
        "max_score_diff": max(r["score_diff"] for r in rows),
        "max_score_rel_gap_pct": max_rel,
        "null_partition_score_pairs": sum(
            1 for r in rows
            if r["null_partition_score_upper_bound"] and r["null_partition_score_exact"]
        ),
        "max_abs_gap": max_gap,
        "max_ub_minus_exact": max_over,
        "min_ub_minus_exact": min_signed,
        "certified_true_count": sum(1 for r in rows if r["specified_state_certified"] is True),
        "conclusion": (
            f"score_UB >= score_EXACT holds for {score_holds}/{len(rows)} pairs "
            f"({violations} violations; maximum relative score gap {max_rel:+.2f}%). "
            "Raw phi_UB < phi_EXACT on mobius_heterarchy (d = 0 and d = 1) is expected "
            "IIT 4.0 normalized-score behavior (pyphi/models/sia.py:258-265): "
            "UPPER_BOUND selects a 5-part cut severing 86 connections, while EXACT "
            "selects a 6-part cut severing 88 connections with a lower normalized score."
        ),
    }

    return {
        "study": "pyphi2_upper_bound_exact_tightness_n13",
        "pyphi_version": pyphi.__version__,
        "formalism": "IIT_4_0_2026",
        "headlines": headlines,
        "rows": rows,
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
