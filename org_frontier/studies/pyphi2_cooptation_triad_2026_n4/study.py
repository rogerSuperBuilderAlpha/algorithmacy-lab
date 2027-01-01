#!/usr/bin/env python3
"""Cooptation Regimes in a 4-Node Mediated Triad under PyPhi 2.0 (IIT 4.0 2023 vs 2026).

Usage:
  python -m org_frontier.studies.pyphi2_cooptation_triad_2026_n4.study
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

NODES = ("P", "A", "M", "R")
N = 4
ALL_STATES = tuple(tuple((idx >> i) & 1 for i in range(N)) for idx in range(1 << N))
REGIMES = ("coercive_and", "blackmail_asym", "inspirational_maj", "reasoned_xor")
NOISE_EPS = (0.0, 0.01, 0.05, 0.10, 0.20, 0.35, 0.50)
ENGAGED_STATES = ((1, 1, 1, 1), (1, 0, 1, 0))
FORMALISMS = ("IIT_4_0_2023", "IIT_4_0_2026")
TOL = 1e-6


def build_regime_tpm(regime: str, eps: float) -> np.ndarray:
    tpm = np.zeros((1 << N, N), dtype=float)
    for idx, (p, a, m, r) in enumerate(ALL_STATES):
        if regime == "coercive_and":
            bits = (a & m, p & m, p & a & r, m & p)
        elif regime == "blackmail_asym":
            bits = (m & r, m & (1 - r), p & (a | r), p ^ a)
        elif regime == "inspirational_maj":
            bits = (
                1 if (a + m + r) >= 2 else 0,
                1 if (p + m + r) >= 2 else 0,
                1 if (p + a + r) >= 2 else 0,
                1 if (p + a + m) >= 2 else 0,
            )
        elif regime == "reasoned_xor":
            bits = (a ^ m, p ^ m, p ^ a ^ r, m ^ p)
        else:
            raise ValueError(regime)
        for j, bit in enumerate(bits):
            tpm[idx, j] = (1.0 - eps) * bit + eps * (1 - bit)
    return tpm


def permute_tpm(tpm: np.ndarray, perm: tuple[int, ...]) -> np.ndarray:
    out = np.zeros_like(tpm)
    for ns in range(1 << N):
        nb = [(ns >> i) & 1 for i in range(N)]
        ob = [0] * N
        for ni, oi in enumerate(perm):
            ob[oi] = nb[ni]
        os_ = sum(ob[k] << k for k in range(N))
        for ni, oi in enumerate(perm):
            out[ns, ni] = tpm[os_, oi]
    return out


def flip_tpm(tpm: np.ndarray, unit: int) -> np.ndarray:
    out = np.zeros_like(tpm)
    for ns in range(1 << N):
        os_ = ns ^ (1 << unit)
        for j in range(N):
            out[ns, j] = (1.0 - tpm[os_, j]) if j == unit else tpm[os_, j]
    return out


def run_study() -> dict[str, Any]:
    t0 = time.time()
    records = []
    identity_violations = []
    concrete_violations = []
    perm_violations = []
    relabel_violations = []

    for regime in REGIMES:
        for eps in NOISE_EPS:
            tpm = build_regime_tpm(regime, eps)
            sub = pyphi.Substrate(tpm, unit_labels=NODES)
            rec: dict[str, Any] = {"regime": regime, "eps": eps, "formalisms": {}}
            for form in FORMALISMS:
                phis = []
                unreach = 0
                for st in ALL_STATES:
                    try:
                        sia = pyphi.analyze(sub, st, formalism=form, compute="sia", parallel=False, progress=False)
                        phis.append(float(sia.phi))
                    except Exception as exc:
                        if "Unreachable" in type(exc).__name__:
                            unreach += 1
                        else:
                            raise
                engaged = {}
                for st in ENGAGED_STATES:
                    try:
                        an = pyphi.analyze(sub, st, formalism=form, parallel=False, progress=False)
                    except Exception as exc:
                        if "Unreachable" in type(exc).__name__:
                            engaged[str(st)] = {"unreachable": True}
                            continue
                        raise
                    sd = float(sum(d.phi for d in an.distinctions))
                    sr = float(an.relations.sum_phi() if callable(an.relations.sum_phi) else an.relations.sum_phi)
                    nr = int(an.relations.num_relations() if callable(an.relations.num_relations) else an.relations.num_relations)
                    bp = float(an.big_phi)
                    if abs(bp - (sd + sr)) > TOL:
                        identity_violations.append({"regime": regime, "eps": eps, "form": form, "state": st, "bp": bp, "sum": sd + sr})
                    engaged[str(st)] = {
                        "phi_s": float(an.sia.phi),
                        "big_phi": bp,
                        "n_dist": len(an.distinctions),
                        "n_rel": nr,
                    }
                    # Spot-check CONCRETE vs ANALYTICAL at eps == 0.10
                    if abs(eps - 0.10) < 1e-12 and st == (1, 1, 1, 1):
                        with pyphi.config.override(relation_computation="CONCRETE"):
                            an_c = pyphi.analyze(sub, st, formalism=form, parallel=False, progress=False)
                        if abs(float(an_c.big_phi) - bp) > TOL:
                            concrete_violations.append({"regime": regime, "form": form, "analytical": bp, "concrete": float(an_c.big_phi)})
                    # Invariance audit at eps in {0.05, 0.10}
                    if eps in (0.05, 0.10) and float(an.sia.phi) > 1e-9:
                        perm = (2, 0, 3, 1)
                        an_p = pyphi.analyze(pyphi.Substrate(permute_tpm(tpm, perm)), tuple(st[k] for k in perm), formalism=form, parallel=False, progress=False)
                        if abs(float(an.sia.phi) - float(an_p.sia.phi)) > TOL or abs(bp - float(an_p.big_phi)) > TOL:
                            perm_violations.append({"regime": regime, "eps": eps, "form": form, "state": st, "phi0": float(an.sia.phi), "phi_p": float(an_p.sia.phi), "bp0": bp, "bp_p": float(an_p.big_phi)})
                        an_f = pyphi.analyze(pyphi.Substrate(flip_tpm(tpm, 0)), (1 - st[0],) + st[1:], formalism=form, parallel=False, progress=False)
                        if abs(float(an.sia.phi) - float(an_f.sia.phi)) > TOL or abs(bp - float(an_f.big_phi)) > TOL:
                            relabel_violations.append({
                                "regime": regime, "eps": eps, "form": form, "state": st,
                                "phi0": float(an.sia.phi), "phi_f": float(an_f.sia.phi),
                                "bp0": bp, "bp_f": float(an_f.big_phi),
                                "reasons_f": str(getattr(an_f.sia, "reasons", None)),
                            })
                rec["formalisms"][form] = {
                    "mean_phi_s": float(np.mean(phis)) if phis else 0.0,
                    "max_phi_s": float(np.max(phis)) if phis else 0.0,
                    "unreachable": unreach,
                    "engaged": engaged,
                }
            records.append(rec)

    elapsed = round(time.time() - t0, 2)
    return {
        "pyphi_version": getattr(pyphi, "__version__", "unknown"),
        "elapsed_sec": elapsed,
        "n_networks": len(records),
        "identity_violations": identity_violations,
        "concrete_violations": concrete_violations,
        "perm_violations": perm_violations,
        "relabel_violations": relabel_violations,
        "records": records,
    }


def main() -> int:
    summary = run_study()
    out_path = pathlib.Path(__file__).resolve().parent / "results" / "summary.json"
    out_path.write_text(json.dumps(summary, indent=2))
    print(f"Done in {summary['elapsed_sec']}s ({summary['pyphi_version']}), {summary['n_networks']} networks")
    print("At eps=0.10 mean_phi_s:")
    for r in summary["records"]:
        if abs(r["eps"] - 0.10) < 1e-12:
            print(f"  {r['regime']:18s} 2023={r['formalisms']['IIT_4_0_2023']['mean_phi_s']:.6f}  2026={r['formalisms']['IIT_4_0_2026']['mean_phi_s']:.6f}")
    print(f"Violations: id={len(summary['identity_violations'])}, concrete={len(summary['concrete_violations'])}, perm={len(summary['perm_violations'])}, relabel={len(summary['relabel_violations'])}")
    for v in summary["relabel_violations"][:5]:
        print("  RELABEL VIOL:", v)
    return 0


if __name__ == "__main__":
    sys.exit(main())
