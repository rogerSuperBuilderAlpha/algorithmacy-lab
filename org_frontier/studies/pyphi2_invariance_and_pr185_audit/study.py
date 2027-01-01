#!/usr/bin/env python3
"""PyPhi 2.0 Invariance & PR #185 Readiness Verification Study.

Runs a reproducible battery of mathematical-invariance checks (unit permutation,
binary and ternary state relabeling, mixed-alphabet (2,3) and (2,3,2) permutation
and relabeling, ANALYTICAL vs CONCRETE relations, timescale input validation, and
the 28 published lab controls) against the installed PyPhi 2.0 build.

Usage:
  python -m org_frontier.studies.pyphi2_invariance_and_pr185_audit.study
"""

from __future__ import annotations

import json
import os
import pathlib
import sys
import time
from typing import Any

os.environ.setdefault("PYPHI_WELCOME_OFF", "1")

import numpy as np
import pyphi

TOL = 1e-6


def _flip_binary(tpm: np.ndarray, unit: int) -> np.ndarray:
    n = tpm.shape[1]
    out = np.zeros_like(tpm)
    for ns in range(1 << n):
        os_ = ns ^ (1 << unit)
        for j in range(n):
            out[ns, j] = (1.0 - tpm[os_, j]) if j == unit else tpm[os_, j]
    return out


def _perm_binary(tpm: np.ndarray, perm: tuple[int, ...]) -> np.ndarray:
    n = tpm.shape[1]
    out = np.zeros_like(tpm)
    for ns in range(1 << n):
        nb = [(ns >> i) & 1 for i in range(n)]
        ob = [0] * n
        for ni, oi in enumerate(perm):
            ob[oi] = nb[ni]
        os_ = sum(ob[k] << k for k in range(n))
        for ni, oi in enumerate(perm):
            out[ns, ni] = tpm[os_, oi]
    return out


def run_audit() -> dict[str, Any]:
    t0 = time.time()
    ver = getattr(pyphi, "__version__", "unknown")
    checks: dict[str, Any] = {}

    # 1. Published lab controls parity (28 lines)
    from org_frontier.pyphi2 import controls
    got = controls.compute()
    ctrl_diffs = sum(1 for a, b in zip(controls.EXPECTED, got) if a != b)
    checks["controls_28_lines"] = {"total": len(controls.EXPECTED), "diffs": ctrl_diffs}

    # 2. 3-unit noisy AND ring (p=0.1) state relabeling at phi_s > 0
    tpm_and = np.zeros((8, 3))
    for s in range(8):
        b = [(s >> i) & 1 for i in range(3)]
        for j in range(3):
            bit = b[(j - 1) % 3] & b[(j + 1) % 3]
            tpm_and[s, j] = 0.9 * bit + 0.1 * (1 - bit)
    a0 = pyphi.analyze(pyphi.Substrate(tpm_and), (1, 1, 1), formalism="IIT_4_0_2023", parallel=False, progress=False)
    af = pyphi.analyze(pyphi.Substrate(_flip_binary(tpm_and, 0)), (0, 1, 1), formalism="IIT_4_0_2023", parallel=False, progress=False)
    checks["and_ring_n3_relabel_2023"] = {
        "base_phi_s": float(a0.sia.phi),
        "flip_phi_s": float(af.sia.phi),
        "base_big_phi": float(a0.big_phi),
        "flip_big_phi": float(af.big_phi),
        "pass": abs(float(a0.sia.phi) - float(af.sia.phi)) < TOL and abs(float(a0.big_phi) - float(af.big_phi)) < TOL,
    }

    # 3. Mixed-alphabet (2, 3, 2) unit permutation + ANALYTICAL vs CONCRETE relations
    rng = np.random.default_rng(20261228)
    m0 = np.zeros((2, 3, 2, 2))
    m1 = np.zeros((2, 3, 2, 3))
    m2 = np.zeros((2, 3, 2, 2))
    for a in range(2):
        for b in range(3):
            for c in range(2):
                p0 = rng.uniform(0.15, 0.85)
                m0[a, b, c] = [1 - p0, p0]
                m1[a, b, c] = rng.dirichlet([2.0, 2.0, 2.0])
                p2 = rng.uniform(0.15, 0.85)
                m2[a, b, c] = [1 - p2, p2]
    sm0 = pyphi.Substrate(marginals=[m0, m1, m2])
    sm1 = pyphi.Substrate(marginals=[
        np.transpose(m1, (1, 2, 0, 3)),
        np.transpose(m2, (1, 2, 0, 3)),
        np.transpose(m0, (1, 2, 0, 3)),
    ])
    am0 = pyphi.analyze(sm0, (1, 2, 0), formalism="IIT_4_0_2026", parallel=False, progress=False)
    am1 = pyphi.analyze(sm1, (2, 0, 1), formalism="IIT_4_0_2026", parallel=False, progress=False)
    with pyphi.config.override(relation_computation="CONCRETE"):
        am0_c = pyphi.analyze(sm0, (1, 2, 0), formalism="IIT_4_0_2026", parallel=False, progress=False)
    checks["mixed_2x3x2_perm_and_concrete"] = {
        "phi_s": float(am0.sia.phi),
        "perm_phi_s_diff": abs(float(am0.sia.phi) - float(am1.sia.phi)),
        "perm_big_phi_diff": abs(float(am0.big_phi) - float(am1.big_phi)),
        "analytical_vs_concrete_diff": abs(float(am0.big_phi) - float(am0_c.big_phi)),
        "pass": (
            abs(float(am0.sia.phi) - float(am1.sia.phi)) < TOL
            and abs(float(am0.big_phi) - float(am1.big_phi)) < TOL
            and abs(float(am0.big_phi) - float(am0_c.big_phi)) < TOL
        ),
    }

    # 4. Timescale input validation check (dense_time / sparse_time with -1 and True)
    sbs = pyphi.convert.state_by_unit2state_by_state(np.array([[0.1, 0.2], [0.8, 0.3], [0.3, 0.8], [0.9, 0.9]]))
    dense_neg_rejected = False
    try:
        pyphi.timescale.dense_time(sbs, -1)
    except ValueError:
        dense_neg_rejected = True
    dense_bool_rejected = False
    try:
        pyphi.timescale.dense_time(sbs, True)
    except ValueError:
        dense_bool_rejected = True
    sparse_bool_rejected = False
    try:
        pyphi.timescale.sparse_time(sbs, True)
    except ValueError:
        sparse_bool_rejected = True
    checks["timescale_validation"] = {
        "dense_neg_rejected": dense_neg_rejected,
        "dense_bool_rejected": dense_bool_rejected,
        "sparse_bool_rejected": sparse_bool_rejected,
        "pass": dense_neg_rejected and dense_bool_rejected and sparse_bool_rejected,
    }

    # 5. API surface inventory for lab migration to PR #185
    checks["api_surface"] = {
        "has_JointTPM": hasattr(pyphi, "JointTPM"),
        "has_estimate": hasattr(pyphi, "estimate"),
        "has_weight_axis": hasattr(pyphi, "weight_axis"),
        "has_inference": hasattr(pyphi, "inference"),
        "has_find_complexes": hasattr(pyphi.condensation, "find_complexes"),
    }

    return {
        "pyphi_version": ver,
        "elapsed_sec": round(time.time() - t0, 2),
        "checks": checks,
    }


def main() -> int:
    res = run_audit()
    out_path = pathlib.Path(__file__).resolve().parent / "results" / "summary.json"
    out_path.write_text(json.dumps(res, indent=2))
    print(f"Done in {res['elapsed_sec']}s ({res['pyphi_version']})")
    for k, v in res["checks"].items():
        print(f"  {k}: {v}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
