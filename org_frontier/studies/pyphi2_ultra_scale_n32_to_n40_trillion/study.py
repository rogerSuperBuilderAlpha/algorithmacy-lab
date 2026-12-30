#!/usr/bin/env python3
"""Parallel Wave 3A2 Study 1: Ultra-Scale n = 32, 36, 40 (1.1 Trillion States) Deliberative Frontier.

Pushes PR #187's FactoredTPM + mip_search="UPPER_BOUND" (IIT_4_0_2026) past the
32-bit boundary (2^32 = 4.29B -> 2^36 = 68.7B -> 2^40 = 1.0995T states!) under
deliberative noisy-parity dynamics (fan-in <= 4) across 4 institutional topologies:
  1. coercive_capture (one-way downward command, zero upward feedback)
  2. flat_peer_ring (nearest-neighbor ring)
  3. bidirectional_hierarchy (vertical multi-tier feedback without cross-chords)
  4. mobius_heterarchy (peer ring + cross-diameter Mobius chords)

Evaluates both d = 0 (consensus) and d = 1 (single worker dissent) and audits
PR #187 for any int32/uint32 bitmask overflow, IndexError, or OverflowError at n > 32.
"""

from __future__ import annotations

import json
import os
import sys
from pathlib import Path
from typing import Any

os.environ.setdefault("PYPHI_WELCOME_OFF", "1")
import numpy as np
import pyphi

pyphi.config.progress_bars = False

NS = [32, 36, 40]
TOPOS = [
    "coercive_capture",
    "flat_peer_ring",
    "bidirectional_hierarchy",
    "mobius_heterarchy",
]


def build_deliberative_ultra(n: int, topo: str) -> pyphi.Substrate:
    """Bounded fan-in (<= 4) deliberative noisy-parity FactoredTPM at n = 32, 36, 40."""
    n_ctrl = 4
    n_mid = (n - n_ctrl) // 2
    n_wrk = n - n_ctrl - n_mid
    factors: list[np.ndarray] = []
    parents: list[list[int]] = []

    for u in range(n):
        if topo == "coercive_capture":
            if u < n_ctrl:
                pars = sorted({u, (u + 1) % n_ctrl})
            elif u < n_ctrl + n_mid:
                pars = sorted({u, (u - n_ctrl) % n_ctrl})
            else:
                pars = sorted({u, n_ctrl + ((u - n_ctrl - n_mid) % n_mid)})
        elif topo == "flat_peer_ring":
            pars = sorted({u, (u - 1) % n, (u + 1) % n})
        elif topo == "bidirectional_hierarchy":
            if u < n_ctrl:
                m1 = n_ctrl + (u % n_mid)
                m2 = n_ctrl + ((u + n_ctrl) % n_mid)
                pars = sorted({u, (u + 1) % n_ctrl, m1, m2})
            elif u < n_ctrl + n_mid:
                c = (u - n_ctrl) % n_ctrl
                w1 = n_ctrl + n_mid + ((u - n_ctrl) % n_wrk)
                pars = sorted({u, c, w1})
            else:
                m = n_ctrl + ((u - n_ctrl - n_mid) % n_mid)
                wp = n_ctrl + n_mid + ((u - n_ctrl - n_mid + 1) % n_wrk)
                pars = sorted({u, m, wp})
        elif topo == "mobius_heterarchy":
            pars = sorted({u, (u - 1) % n, (u + 1) % n, (u + n // 2) % n})
        else:
            raise ValueError(topo)

        assert len(pars) <= 4
        pos = {p: idx for idx, p in enumerate(pars)}
        shape = (2,) * len(pars)
        arr = np.empty(shape + (2,), dtype=np.float64)
        # Smooth per-unit noise heterogeneity in [0.08, 0.236]
        eps_u = 0.08 + 0.004 * u

        for tup in np.ndindex(shape):
            if topo == "coercive_capture" and u >= n_ctrl:
                boss = [p for p in pars if p != u][0]
                p = 0.90 if tup[pos[boss]] == 1 else 0.10
            else:
                p = (1.0 - eps_u) if (sum(tup) % 2 == 1) else eps_u
            arr[tup + (0,)] = 1.0 - p
            arr[tup + (1,)] = p

        factors.append(arr)
        parents.append(pars)

    return pyphi.Substrate(pyphi.FactoredTPM.from_factors(factors, parents))


def run() -> dict[str, Any]:
    rows: list[dict[str, Any]] = []
    errors: list[dict[str, Any]] = []

    with pyphi.config.override(pyphi.iit4_2026, mip_search="UPPER_BOUND"):
        for n in NS:
            st_d0 = (1,) * n
            st_d1 = (1,) * (n - 1) + (0,)
            for topo in TOPOS:
                try:
                    sub = build_deliberative_ultra(n, topo)
                    sia0 = sub.sia(st_d0)
                    sia1 = sub.sia(st_d1)
                    rows.append({
                        "n": n,
                        "state_space_size": 1 << n,
                        "topology": topo,
                        "phi_d0": round(float(sia0.phi), 8),
                        "certified_d0": getattr(sia0, "specified_state_certified", None),
                        "phi_d1": round(float(sia1.phi), 8),
                        "certified_d1": getattr(sia1, "specified_state_certified", None),
                    })
                except Exception as exc:
                    errors.append({"n": n, "topology": topo, "error": f"{type(exc).__name__}: {exc}"})

    n40 = {r["topology"]: r for r in rows if r["n"] == 40}
    headlines = {
        "max_n_reached": max((r["n"] for r in rows), default=0),
        "max_state_space": 1 << max((r["n"] for r in rows), default=0),
        "n_runs": len(rows),
        "n_errors_or_overflows": len(errors),
        "int32_overflow_detected": len(errors) > 0,
        "all_coercive_zero": all(
            r["phi_d0"] == 0.0 and r["phi_d1"] == 0.0 for r in rows if r["topology"] == "coercive_capture"
        ),
        "all_mobius_positive_d0_and_d1": all(
            r["phi_d0"] > 0.0 and r["phi_d1"] > 0.0 for r in rows if r["topology"] == "mobius_heterarchy"
        ),
        "n40_phi_d0_by_topology": {k: v["phi_d0"] for k, v in n40.items()},
        "n40_phi_d1_by_topology": {k: v["phi_d1"] for k, v in n40.items()},
        "n40_mobius_over_ring_d0_ratio": (
            round(n40["mobius_heterarchy"]["phi_d0"] / n40["flat_peer_ring"]["phi_d0"], 4)
            if "mobius_heterarchy" in n40 and "flat_peer_ring" in n40 and n40["flat_peer_ring"]["phi_d0"] > 0
            else None
        ),
    }

    return {
        "study": "pyphi2_ultra_scale_n32_to_n40_trillion",
        "pyphi_version": pyphi.__version__,
        "formalism": "IIT_4_0_2026",
        "headlines": headlines,
        "rows": rows,
        "errors": errors,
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
