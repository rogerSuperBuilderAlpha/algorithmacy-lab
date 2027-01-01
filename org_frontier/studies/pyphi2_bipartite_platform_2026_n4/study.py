#!/usr/bin/env python3
"""Two-Sided Bipartite Platform under PyPhi 2.0 (IIT 4.0 2023 vs 2026, n = 4).

Re-runs the four-party two-sided platform model (B, S, M, P) natively on PyPhi 2.0
(pyphi.Substrate / pyphi.analyze) under both IIT_4_0_2023 and IIT_4_0_2026, with
structural, permutation, and state-relabeling invariance audits.

Usage:
  python -m org_frontier.studies.pyphi2_bipartite_platform_2026_n4.study
"""

from __future__ import annotations

import hashlib
import itertools
import json
import os
import pathlib
import sys
import time
from typing import Any

os.environ.setdefault("PYPHI_WELCOME_OFF", "1")

import numpy as np
import pyphi

NODES = ("B", "S", "M", "P")
N = 4
ALL_STATES = tuple(tuple((idx >> i) & 1 for i in range(N)) for idx in range(1 << N))
MULTI_SUBSETS = tuple(comb for r in range(2, N + 1) for comb in itertools.combinations(range(N), r))
MAIN_D = (0.0, 0.25, 0.50, 0.75, 1.0)
MAIN_P = (0.0, 0.50, 1.0)
RULES = ("AND", "XOR", "MAJ")
NOISE_EPS = (0.0, 0.01, 0.05, 0.15, 0.30, 0.50)
CORNERS = ((0.0, 0.0), (0.0, 1.0), (1.0, 0.0), (1.0, 1.0))
FORMALISMS = ("IIT_4_0_2023", "IIT_4_0_2026")
TOL = 1e-6


def pyphi_tree_sha256() -> tuple[int, str]:
    p = pathlib.Path(pyphi.__file__).resolve().parent
    files = sorted(p.rglob("*.py"))
    h = hashlib.sha256()
    for f in files:
        rel = f.relative_to(p).as_posix()
        h.update(rel.encode())
        h.update(b"\0")
        h.update(f.read_bytes())
        h.update(b"\0")
    return len(files), h.hexdigest()


def g2(rule: str, x: int, y: int) -> int:
    if rule == "AND":
        return x & y
    if rule == "XOR":
        return x ^ y
    if rule == "MAJ":
        return x | y
    raise ValueError(rule)


def g3(rule: str, x: int, y: int, z: int) -> int:
    if rule == "AND":
        return x & y & z
    if rule == "XOR":
        return x ^ y ^ z
    if rule == "MAJ":
        return 1 if (x + y + z) >= 2 else 0
    raise ValueError(rule)


def build_tpm_and_cm(d: float, p: float, rule: str, eps: float) -> tuple[np.ndarray, np.ndarray]:
    tpm = np.zeros((1 << N, N), dtype=float)
    for idx, (b, s_, m, pr) in enumerate(ALL_STATES):
        q_b = (1.0 - d) * g2(rule, m, pr) + d * g2(rule, s_, pr)
        q_s = (1.0 - d) * g2(rule, m, pr) + d * g2(rule, b, pr)
        q_m = (1.0 - p) * g2(rule, b, s_) + p * g3(rule, b, s_, pr)
        q_p = (1.0 - p) * g2(rule, b, s_) + p * g3(rule, b, s_, m)
        for j, q in enumerate((q_b, q_s, q_m, q_p)):
            tpm[idx, j] = (1.0 - 2.0 * eps) * q + eps

    cm = np.zeros((N, N), dtype=int)
    if d < 1.0:
        cm[2, 0] = 1
        cm[2, 1] = 1
    if d > 0.0:
        cm[1, 0] = 1
        cm[0, 1] = 1
    cm[3, 0] = 1
    cm[3, 1] = 1
    cm[0, 2] = 1
    cm[1, 2] = 1
    cm[0, 3] = 1
    cm[1, 3] = 1
    if p > 0.0:
        cm[3, 2] = 1
        cm[2, 3] = 1
    return tpm, cm


def permute_tpm_cm(tpm: np.ndarray, cm: np.ndarray, perm: tuple[int, ...]) -> tuple[np.ndarray, np.ndarray]:
    new_tpm = np.zeros_like(tpm)
    for ns in range(1 << N):
        nb = [(ns >> i) & 1 for i in range(N)]
        ob = [0] * N
        for ni, oi in enumerate(perm):
            ob[oi] = nb[ni]
        os_ = sum(ob[k] << k for k in range(N))
        for ni, oi in enumerate(perm):
            new_tpm[ns, ni] = tpm[os_, oi]
    new_cm = np.zeros_like(cm)
    for ni, oi in enumerate(perm):
        for nj, oj in enumerate(perm):
            new_cm[ni, nj] = cm[oi, oj]
    return new_tpm, new_cm


def flip_unit_tpm(tpm: np.ndarray, unit: int) -> np.ndarray:
    out = np.zeros_like(tpm)
    for ns in range(1 << N):
        os_ = ns ^ (1 << unit)
        for j in range(N):
            out[ns, j] = (1.0 - tpm[os_, j]) if j == unit else tpm[os_, j]
    return out


def eval_full_cell(d: float, p: float, rule: str, eps: float) -> dict[str, Any]:
    tpm, cm = build_tpm_and_cm(d, p, rule, eps)
    sub = pyphi.Substrate(tpm, cm=cm, unit_labels=NODES)
    out: dict[str, Any] = {"d": d, "p": p, "rule": rule, "eps": eps, "formalisms": {}}
    for form in FORMALISMS:
        phis = []
        unreachable = 0
        pos_states = 0
        for st in ALL_STATES:
            try:
                sia = pyphi.analyze(sub, st, formalism=form, compute="sia", parallel=False, progress=False)
                val = float(sia.phi)
                phis.append(val)
                if val > 1e-9:
                    pos_states += 1
            except Exception as exc:
                if "Unreachable" in type(exc).__name__:
                    unreachable += 1
                else:
                    raise
        out["formalisms"][form] = {
            "mean_phi4": float(np.mean(phis)) if phis else 0.0,
            "max_phi4": float(np.max(phis)) if phis else 0.0,
            "reachable": len(phis),
            "unreachable": unreachable,
            "pos_states": pos_states,
        }
    return out


def run_invariance_audits() -> dict[str, Any]:
    """Run C2 (twin-swap & reversal permutation) and C3 (unit-0 state relabeling) on corner cells at eps=0.05."""
    c2_checked = 0
    c2_failures = []
    c3_checked = 0
    c3_failures = []
    for d, p in CORNERS:
        for rule in RULES:
            tpm, cm = build_tpm_and_cm(d, p, rule, 0.05)
            sub0 = pyphi.Substrate(tpm, cm=cm)
            # C2: twin swap (1, 0, 2, 3) and reversal (3, 2, 1, 0)
            p_twin = (1, 0, 2, 3)
            p_rev = (3, 2, 1, 0)
            sub_twin = pyphi.Substrate(*permute_tpm_cm(tpm, cm, p_twin))
            sub_rev = pyphi.Substrate(*permute_tpm_cm(tpm, cm, p_rev))
            # C3: flip unit 0 (B)
            sub_flip = pyphi.Substrate(flip_unit_tpm(tpm, 0), cm=cm)
            for form in FORMALISMS:
                for st in ALL_STATES:
                    a0 = pyphi.analyze(sub0, st, formalism=form, compute="sia", parallel=False, progress=False)
                    v0 = float(a0.phi)
                    # Twin swap & reversal
                    for label, psub, perm in (("twin", sub_twin, p_twin), ("rev", sub_rev, p_rev)):
                        c2_checked += 1
                        pst = tuple(st[k] for k in perm)
                        ap = pyphi.analyze(psub, pst, formalism=form, compute="sia", parallel=False, progress=False)
                        vp = float(ap.phi)
                        if abs(v0 - vp) > TOL:
                            c2_failures.append({
                                "d": d, "p": p, "rule": rule, "form": form, "state": st,
                                "perm": label, "phi0": v0, "phi_p": vp, "diff": abs(v0 - vp),
                            })
                    # State relabeling on B
                    c3_checked += 1
                    fst = (1 - st[0],) + st[1:]
                    af = pyphi.analyze(sub_flip, fst, formalism=form, compute="sia", parallel=False, progress=False)
                    vf = float(af.phi)
                    if abs(v0 - vf) > TOL:
                        c3_failures.append({
                            "d": d, "p": p, "rule": rule, "form": form, "state": st,
                            "phi0": v0, "phi_f": vf, "diff": abs(v0 - vf),
                            "reasons0": str(getattr(a0, "reasons", None)),
                            "reasons_f": str(getattr(af, "reasons", None)),
                        })
    return {
        "c2_checked": c2_checked,
        "c2_failures": c2_failures,
        "c3_checked": c3_checked,
        "c3_failures": c3_failures,
    }


def main() -> int:
    t0 = time.time()
    n_files_before, sha_before = pyphi_tree_sha256()

    # Build unique cell keys (45 main grid + 60 extra corner noise cells = 105 unique)
    seen = set()
    cells = []
    for d in MAIN_D:
        for p in MAIN_P:
            for rule in RULES:
                key = (d, p, rule, 0.05)
                if key not in seen:
                    seen.add(key)
                    cells.append(key)
    for d, p in CORNERS:
        for rule in RULES:
            for eps in NOISE_EPS:
                key = (d, p, rule, eps)
                if key not in seen:
                    seen.add(key)
                    cells.append(key)

    results = [eval_full_cell(*key) for key in cells]
    audits = run_invariance_audits()

    n_files_after, sha_after = pyphi_tree_sha256()
    elapsed = round(time.time() - t0, 2)

    # Aggregate hypothesis checks
    main_grid = [r for r in results if abs(r["eps"] - 0.05) < 1e-12]
    grand_means = {}
    for form in FORMALISMS:
        grand_means[form] = {
            rule: float(np.mean([r["formalisms"][form]["mean_phi4"] for r in main_grid if r["rule"] == rule]))
            for rule in RULES
        }

    # H2: 2026 deterministic collapse at eps=0.0
    eps0_cells = [r for r in results if abs(r["eps"]) < 1e-12]
    h2_max_2026_eps0 = max(r["formalisms"]["IIT_4_0_2026"]["mean_phi4"] for r in eps0_cells)

    # H3: 2026 interior noise peak across 12 corner curves
    h3_interior_peaks = 0
    corner_curves = []
    for d, p in CORNERS:
        for rule in RULES:
            pts = sorted(
                [r for r in results if r["d"] == d and r["p"] == p and r["rule"] == rule],
                key=lambda x: x["eps"],
            )
            vals26 = [(x["eps"], x["formalisms"]["IIT_4_0_2026"]["mean_phi4"]) for x in pts]
            vals23 = [(x["eps"], x["formalisms"]["IIT_4_0_2023"]["mean_phi4"]) for x in pts]
            best_eps, best_val = max(vals26, key=lambda kv: kv[1])
            is_interior = (0.0 < best_eps < 0.50) and (best_val > 1e-9)
            if is_interior:
                h3_interior_peaks += 1
            corner_curves.append({
                "d": d, "p": p, "rule": rule,
                "peak_eps_2026": best_eps, "peak_phi4_2026": best_val, "interior": is_interior,
                "curve_2023": vals23, "curve_2026": vals26,
            })

    # H4: 2026 <= 2023 across all 105 cells
    h4_violations = [
        {"d": r["d"], "p": r["p"], "rule": r["rule"], "eps": r["eps"],
         "phi23": r["formalisms"]["IIT_4_0_2023"]["mean_phi4"],
         "phi26": r["formalisms"]["IIT_4_0_2026"]["mean_phi4"]}
        for r in results
        if r["formalisms"]["IIT_4_0_2026"]["mean_phi4"] > r["formalisms"]["IIT_4_0_2023"]["mean_phi4"] + 1e-9
    ]

    summary = {
        "pyphi_version": getattr(pyphi, "__version__", "unknown"),
        "pyphi_files": n_files_before,
        "pyphi_sha256_before": sha_before,
        "pyphi_sha256_after": sha_after,
        "sha_match": sha_before == sha_after,
        "elapsed_sec": elapsed,
        "n_unique_networks": len(results),
        "grand_means_main_grid": grand_means,
        "h2_max_2026_eps0": h2_max_2026_eps0,
        "h3_interior_peaks": h3_interior_peaks,
        "h4_violations": h4_violations,
        "audits": audits,
        "corner_curves": corner_curves,
        "cells": results,
    }

    out_path = pathlib.Path(__file__).resolve().parent / "results" / "summary.json"
    out_path.write_text(json.dumps(summary, indent=2))

    print(f"Done in {elapsed}s ({summary['pyphi_version']}), {len(results)} networks")
    print("Grand means (main grid, eps=0.05):")
    for form, d_ in grand_means.items():
        print(f"  {form}: " + ", ".join(f"{k}={v:.6f}" for k, v in d_.items()))
    print(f"H2 max mean_phi4 at eps=0.0 (2026): {h2_max_2026_eps0:.6f}")
    print(f"H3 interior peaks (2026): {h3_interior_peaks}/12")
    print(f"H4 2026 > 2023 violations: {len(h4_violations)}")
    print(f"C2 perm audit: {audits['c2_checked']} checks, {len(audits['c2_failures'])} failures")
    print(f"C3 relabel audit: {audits['c3_checked']} checks, {len(audits['c3_failures'])} failures")
    if audits["c3_failures"]:
        for f in audits["c3_failures"][:10]:
            print("  C3 FAIL:", f)
    return 0


if __name__ == "__main__":
    sys.exit(main())
