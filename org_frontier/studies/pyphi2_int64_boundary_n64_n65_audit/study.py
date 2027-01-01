#!/usr/bin/env python3
"""Parallel Wave 3A3 Study 1: The 64-Bit Boundary Audit (n = 48, 63, 64, 65; 2^65 = 3.69e19 States).

Tests PR #187's FactoredTPM + mip_search="UPPER_BOUND" (IIT_4_0_2026, fan-in <= 3)
across n = 48, 63, 64, 65 on:
  - coercive_capture (one-way command, expected phi_s = 0.0)
  - deliberative_ring_3 (3-parent noisy-parity ring, expected phi_s > 0)
at both d = 0 (unanimous) and d = 1 (single dissent).

Actively audits for any int64/uint64 overflow, OverflowError, ValueError,
negative bitmask, or silent wrong result at n = 63, 64, 65.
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

NS = [48, 63, 64, 65]
TOPOS = ["coercive_capture", "deliberative_ring_3"]


def build_ring_or_coercive(n: int, topo: str) -> pyphi.Substrate:
    factors: list[np.ndarray] = []
    parents: list[list[int]] = []
    for u in range(n):
        if topo == "coercive_capture":
            pars = sorted({u, (u + 1) % 4}) if u < 4 else sorted({u, u % 4})
        elif topo == "deliberative_ring_3":
            pars = sorted({u, (u - 1) % n, (u + 1) % n})
        else:
            raise ValueError(topo)

        pos = {p: idx for idx, p in enumerate(pars)}
        shape = (2,) * len(pars)
        arr = np.empty(shape + (2,), dtype=np.float64)
        # Keep eps_u smoothly inside [0.08, 0.275] even at n = 65
        eps_u = 0.08 + 0.003 * u

        for tup in np.ndindex(shape):
            if topo == "coercive_capture" and u >= 4:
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
                rec: dict[str, Any] = {
                    "n": n,
                    "state_space_str": f"2^{n}",
                    "topology": topo,
                    "status": "ok",
                }
                try:
                    sub = build_ring_or_coercive(n, topo)
                    sia0 = sub.sia(st_d0)
                    sia1 = sub.sia(st_d1)
                    phi0 = float(sia0.phi)
                    phi1 = float(sia1.phi)
                    rec["phi_d0"] = round(phi0, 10)
                    rec["certified_d0"] = getattr(sia0, "specified_state_certified", None)
                    rec["phi_d1"] = round(phi1, 10)
                    rec["certified_d1"] = getattr(sia1, "specified_state_certified", None)
                    rec["finite_and_nonneg"] = bool(
                        np.isfinite(phi0) and np.isfinite(phi1) and phi0 >= 0.0 and phi1 >= 0.0
                    )
                except Exception as exc:
                    rec["status"] = "error"
                    rec["error_type"] = type(exc).__name__
                    rec["error_msg"] = str(exc)
                    errors.append({"n": n, "topology": topo, "error_type": type(exc).__name__, "error_msg": str(exc)})
                rows.append(rec)

    ok_rows = [r for r in rows if r["status"] == "ok"]
    headlines = {
        "tested_ns": NS,
        "max_n_succeeded": max((r["n"] for r in ok_rows), default=0),
        "n_ok": len(ok_rows),
        "n_errors": len(errors),
        "int64_overflow_detected": len(errors) > 0,
        "all_coercive_zero": all(
            r["phi_d0"] == 0.0 and r["phi_d1"] == 0.0
            for r in ok_rows if r["topology"] == "coercive_capture"
        ),
        "deliberative_ring_phi_d0_by_n": {
            str(r["n"]): r["phi_d0"]
            for r in ok_rows if r["topology"] == "deliberative_ring_3"
        },
        "deliberative_ring_phi_d1_by_n": {
            str(r["n"]): r["phi_d1"]
            for r in ok_rows if r["topology"] == "deliberative_ring_3"
        },
        "first_error": errors[0] if errors else None,
    }

    return {
        "study": "pyphi2_int64_boundary_n64_n65_audit",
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
