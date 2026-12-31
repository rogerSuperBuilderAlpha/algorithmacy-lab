#!/usr/bin/env python3
"""Parallel Wave 6C Study: Adversarial Byzantine Fault Tolerance of Integrated Information.

Measures how whole-system integrated information (phi_s, partition_score) and the
surviving maximal complex respond to f compromised (Byzantine) nodes, under exact
IIT 4.0 (2026) on PyPhi PR #187 (404a74b81).

Base healthy dynamics: deliberative_parity (noisy odd parity, epsilon = 0.05) on
  - mobius_heterarchy : 3-parent {u, (u + 1) mod n, (u + n/2) mod n}
  - flat_ring         : 3-parent {u, (u - 1) mod n, (u + 1) mod n}
  - coercive_hierarchy: one-way controller (control): unit 0 copies itself,
                        every other unit u reads {0, u - 1, u}

Fault models for the f compromised nodes:
  A. frozen_censor            : compromised node ignores all parents, keeps only
                                itself as parent, and outputs 0 with P = 1 - epsilon.
  B. byzantine_collusion_majority: compromised node keeps its exact healthy topology
                                but switches its rule from odd parity to conformist
                                majority (ties keep its own state).
  B2. byzantine_adversary_and : tie-free behavioral adversary. Compromised node keeps
                                its exact healthy topology but switches to the
                                canalizing conjunction (AND) of its parents, an
                                asymmetric rule biased toward 0.
  C. degraded_noise_fault     : compromised node keeps its exact topology and parity
                                rule but injects high noise epsilon_fault = 0.45.

Why B2 exists: on symmetric Model B at n = 16 and n = 20, several fault counts put
the system in an exact specified-state tie. PyPhi then escalates the tie to
composition (Phi of the cause-effect structure), which computes the distinctions of
all 2^n states and does not finish within minutes per case. Model B is therefore
run exactly at n = 6, and the tie-free Model B2 carries the behavioral-subversion
curve to n = 16 and n = 20.

Placement: spaced, indices round(i * n / f) mod n for i = 0 .. f - 1; contiguous
cluster {0 .. f - 1} as a comparison at n = 16.

Scales:
  n = 6  (EXACT)       : f in {0..6}, Models A, B, B2, C, whole-system sia() and
                         maximal_complex() (size, phi, healthy nodes retained).
  n = 16 (UPPER_BOUND) : f in {0, 1, 2, 3, 4, 5, 6, 8, 12, 16}, Models B2, C,
                         spaced and contiguous.
  n = 20 (UPPER_BOUND) : f in {0, 1, 2, 4, 6, 7, 10, 14, 20}, Models B2, C, spaced.
States: d = 0 (all-1) and d = 1 (lowest-index healthy node flipped to 0; node 0
when every node is compromised).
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

EPS: float = 0.05
EPS_FAULT: float = 0.45
TOPOLOGIES: tuple[str, ...] = ("mobius_heterarchy", "flat_ring", "coercive_hierarchy")
MODELS: dict[str, str] = {
    "A": "frozen_censor",
    "B": "byzantine_collusion_majority",
    "B2": "byzantine_adversary_and",
    "C": "degraded_noise_fault",
}
F6: tuple[int, ...] = (0, 1, 2, 3, 4, 5, 6)
F16: tuple[int, ...] = (0, 1, 2, 3, 4, 5, 6, 8, 12, 16)
F20: tuple[int, ...] = (0, 1, 2, 4, 6, 7, 10, 14, 20)
PHI_TOL: float = 1e-9

# Symmetric Model B cases at n = 16 that did not return within a 12 s per-case
# limit during diagnosis (stack trace: _escalate_state_tie_to_composition ->
# compute_distinctions). Recorded as provenance, not recomputed by this script.
SYMMETRIC_B_SLOW_CASES: tuple[str, ...] = (
    "n16_mobius_heterarchy_spaced_f1_d0",
    "n16_mobius_heterarchy_spaced_f1_d1",
    "n16_mobius_heterarchy_spaced_f3_d0",
    "n16_mobius_heterarchy_contiguous_f1_d0",
    "n16_mobius_heterarchy_contiguous_f1_d1",
    "n16_mobius_heterarchy_contiguous_f2_d0",
    "n16_mobius_heterarchy_contiguous_f2_d1",
    "n16_mobius_heterarchy_contiguous_f3_d0",
    "n16_mobius_heterarchy_contiguous_f3_d1",
    "n16_mobius_heterarchy_contiguous_f6_d0",
)


def healthy_parents(n: int, topology: str) -> list[list[int]]:
    out: list[list[int]] = []
    for u in range(n):
        if topology == "mobius_heterarchy":
            p = [u, (u + 1) % n, (u + n // 2) % n]
        elif topology == "flat_ring":
            p = [u, (u - 1) % n, (u + 1) % n]
        elif topology == "coercive_hierarchy":
            p = [0] if u == 0 else [0, u - 1, u]
        else:
            raise ValueError(topology)
        out.append(sorted(set(p)))
    return out


def fault_set(n: int, f: int, placement: str) -> list[int]:
    if f <= 0:
        return []
    if f >= n:
        return list(range(n))
    if placement == "spaced":
        s = sorted({int(round(i * n / f)) % n for i in range(f)})
        if len(s) != f:
            raise ValueError(f"spaced placement collision n={n} f={f}: {s}")
        return s
    if placement == "contiguous":
        return list(range(f))
    raise ValueError(placement)


def build_substrate(
    n: int, topology: str, model: str, faults: list[int]
) -> tuple[pyphi.Substrate, list[list[int]]]:
    base = healthy_parents(n, topology)
    fset = set(faults)
    parents: list[list[int]] = []
    factors: list[np.ndarray] = []
    for u in range(n):
        compromised = u in fset
        if compromised and model == "A":
            pars = [u]
        else:
            pars = list(base[u])
        parents.append(pars)
        shape = (2,) * len(pars)
        arr = np.empty(shape + (2,), dtype=np.float64)
        for x in np.ndindex(shape):
            eps = EPS
            if compromised and model == "A":
                bit = 0
            elif compromised and model == "B":
                s = sum(x)
                if 2 * s > len(pars):
                    bit = 1
                elif 2 * s < len(pars):
                    bit = 0
                else:
                    bit = x[pars.index(u)] if u in pars else 0
            elif compromised and model == "B2":
                bit = 1 if sum(x) == len(pars) else 0
            else:
                bit = sum(x) % 2
                if compromised and model == "C":
                    eps = EPS_FAULT
            p1 = (1.0 - eps) if bit == 1 else eps
            arr[x + (0,)] = 1.0 - p1
            arr[x + (1,)] = p1
        factors.append(arr)
    return pyphi.Substrate(pyphi.FactoredTPM.from_factors(factors, parents)), parents


def state_for(n: int, d: int, faults: list[int]) -> tuple[tuple[int, ...], int | None]:
    st = [1] * n
    if d == 0:
        return tuple(st), None
    healthy = [u for u in range(n) if u not in set(faults)]
    flip = healthy[0] if healthy else 0
    st[flip] = 0
    return tuple(st), flip


def cm_connectivity(sub: pyphi.Substrate) -> dict[str, Any]:
    cm = np.asarray(sub.cm)
    n = cm.shape[0]
    reach = (cm > 0).astype(int)
    acc = np.eye(n, dtype=int)
    power = np.eye(n, dtype=int)
    for _ in range(n):
        power = (power @ reach > 0).astype(int)
        acc = ((acc + power) > 0).astype(int)
    return {"strongly_connected": bool(np.all(acc > 0)), "cm_edges": int(cm.sum())}


def sia_record(sia: Any) -> dict[str, Any]:
    part = sia.partition
    ps = sia.partition_score
    try:
        cut = int(part.num_connections_cut())
    except Exception:  # pragma: no cover - defensive
        cut = None
    parts = None if ps is None else getattr(part, "num_parts", None)
    cert = getattr(sia, "specified_state_certified", None)
    tie = getattr(sia, "state_tie", None)
    return {
        "phi_s": round(float(sia.phi), 8),
        "partition_score": None if ps is None else round(float(ps), 10),
        "null_partition": ps is None,
        "cut_connections": cut,
        "partition_parts": None if parts is None else int(parts),
        "specified_state_certified": cert,
        "certified_or_exhaustive": cert is not False,
        "specified_state_tie": tie is not None,
        "null_reasons": [getattr(r, "name", str(r)) for r in (sia.reasons or [])],
    }


def complex_record(sub: pyphi.Substrate, n: int, st: tuple[int, ...], faults: list[int]) -> dict[str, Any]:
    mc = sub.maximal_complex(st)
    units = [int(x) for x in mc.unit_indices] if mc is not None else []
    phi = round(float(mc.phi), 8) if mc is not None else 0.0
    if phi <= PHI_TOL:
        units, phi = [], 0.0
    fset = set(faults)
    healthy = [u for u in range(n) if u not in fset]
    retained = [u for u in units if u not in fset]
    compromised_in = [u for u in units if u in fset]
    return {
        "maximal_complex_units": units,
        "maximal_complex_size": len(units),
        "maximal_complex_phi": phi,
        "maximal_complex_healthy_units": retained,
        "maximal_complex_compromised_units": compromised_in,
        "healthy_nodes_total": len(healthy),
        "healthy_fraction_retained": (
            round(len(retained) / len(healthy), 6) if healthy else None
        ),
    }


def evaluate(
    n: int, topology: str, model: str, f: int, placement: str, d: int, with_complex: bool
) -> dict[str, Any]:
    faults = fault_set(n, f, placement)
    sub, _parents = build_substrate(n, topology, model, faults)
    st, flip = state_for(n, d, faults)
    sia = sub.sia(st)
    row: dict[str, Any] = {
        "n": n,
        "solver": "EXACT" if n <= 12 else "UPPER_BOUND",
        "topology": topology,
        "fault_model": model,
        "fault_model_name": MODELS[model],
        "f": f,
        "f_over_n": round(f / n, 6),
        "placement": placement,
        "fault_units": faults,
        "d": d,
        "state": list(st),
        "flipped_unit": flip,
        **cm_connectivity(sub),
        **sia_record(sia),
    }
    if with_complex:
        row.update(complex_record(sub, n, st, faults))
    return row


def thresholds(curve: list[tuple[int, float]], n: int) -> dict[str, Any]:
    """Collapse = smallest f at which phi_s is 0 and stays 0 for every larger f.
    Half-decay = smallest f at which phi_s falls to at most half its f = 0 value."""
    fs = [f for f, _ in curve]
    vals = [v for _, v in curve]
    base = vals[0]
    if base <= PHI_TOL:
        return {
            "baseline_phi_s": base,
            "baseline_zero": True,
            "f_c": 0,
            "f_c_over_n": 0.0,
            "f_half": 0,
            "f_half_over_n": 0.0,
            "recovers_after_collapse": False,
        }
    fc = None
    for i in range(len(vals)):
        if all(v <= PHI_TOL for v in vals[i:]):
            fc = fs[i]
            break
    fh = None
    for f, v in curve:
        if v <= 0.5 * base + PHI_TOL:
            fh = f
            break
    seen_zero = False
    recovers = False
    for v in vals:
        if v <= PHI_TOL:
            seen_zero = True
        elif seen_zero:
            recovers = True
    return {
        "baseline_phi_s": base,
        "baseline_zero": False,
        "f_c": fc,
        "f_c_over_n": None if fc is None else round(fc / n, 6),
        "f_half": fh,
        "f_half_over_n": None if fh is None else round(fh / n, 6),
        "recovers_after_collapse": recovers,
    }


PLAN: list[tuple[int, tuple[int, ...], tuple[str, ...], tuple[str, ...]]] = [
    (6, F6, ("A", "B", "B2", "C"), ("spaced",)),
    (16, F16, ("B2", "C"), ("spaced", "contiguous")),
    (20, F20, ("B2", "C"), ("spaced",)),
]


def _job(job: tuple[int, str, str, int, str, int]) -> dict[str, Any]:
    n, topology, model, f, placement, d = job
    solver = "EXACT" if n <= 12 else "UPPER_BOUND"
    with pyphi.config.override(pyphi.iit4_2026, mip_search=solver):
        return evaluate(n, topology, model, f, placement, d, n == 6)


def run() -> dict[str, Any]:
    jobs: list[tuple[int, str, str, int, str, int]] = []
    for n, fs, models, placements in PLAN:
        for topology in TOPOLOGIES:
            for model in models:
                for placement in placements:
                    for f in fs:
                        for d in (0, 1):
                            jobs.append((n, topology, model, f, placement, d))
    workers = int(os.environ.get("STUDY_WORKERS", "4"))
    if workers > 1 and len(jobs) > 1:
        import multiprocessing as mp

        ctx = mp.get_context("fork")
        with ctx.Pool(processes=workers) as pool:
            rows = pool.map(_job, jobs, chunksize=1)
    else:
        rows = [_job(j) for j in jobs]
    if os.environ.get("STUDY_PROGRESS"):
        for r in rows:
            print(
                f"n={r['n']} {r['topology']} {r['fault_model']} {r['placement']} f={r['f']} d={r['d']} phi={r['phi_s']}",
                file=sys.stderr,
                flush=True,
            )

    def series(n: int, topology: str, model: str, placement: str, d: int, key: str) -> list[list[Any]]:
        sel = [
            r for r in rows
            if r["n"] == n and r["topology"] == topology and r["fault_model"] == model
            and r["placement"] == placement and r["d"] == d
        ]
        sel.sort(key=lambda r: r["f"])
        return [[r["f"], r[key]] for r in sel]

    curves: dict[str, Any] = {}
    thr: dict[str, Any] = {}
    for n, fs, models, placements in PLAN:
        for topology in TOPOLOGIES:
            for model in models:
                for placement in placements:
                    for d in (0, 1):
                        k = f"n{n}_{topology}_model{model}_{placement}_d{d}"
                        c = series(n, topology, model, placement, d, "phi_s")
                        curves[k] = {
                            "phi_s": c,
                            "partition_score": series(n, topology, model, placement, d, "partition_score"),
                        }
                        if n == 6:
                            for key in (
                                "maximal_complex_size",
                                "maximal_complex_phi",
                                "healthy_fraction_retained",
                            ):
                                curves[k][key] = series(n, topology, model, placement, d, key)
                        thr[k] = thresholds([(f, v) for f, v in c], n)

    large = [r for r in rows if r["n"] in (16, 20)]
    n6 = [r for r in rows if r["n"] == 6]
    headlines = {
        "n_evaluations": len(rows),
        "n6_evaluations": len(n6),
        "large_evaluations": len(large),
        "large_certified_or_exhaustive": sum(1 for r in large if r["certified_or_exhaustive"]),
        "all_certified_or_exhaustive": all(r["certified_or_exhaustive"] for r in rows),
        "specified_state_certified_values": sorted({str(r["specified_state_certified"]) for r in rows}),
        "n_specified_state_ties": sum(1 for r in rows if r["specified_state_tie"]),
        "symmetric_model_b_slow_cases_n16": list(SYMMETRIC_B_SLOW_CASES),
        "collapse_thresholds": thr,
        "curves": curves,
    }
    return {
        "study": "pyphi2_adversarial_byzantine_fault_tolerance",
        "pyphi_version": pyphi.__version__,
        "pyphi_commit": ("00b5adaf4f7520ea19333448cc9076f7f73bf366" if str(pyphi.__version__).partition("+")[2] in ("g00b5adaf4", "g00b5adaf") else ("4abcfc99e42f031baabc8cd5a02ba70f744b9402" if str(pyphi.__version__).partition("+")[2] in ("g4abcfc99e", "g4abcfc99") else "404a74b810f2932712740ac0c82c6d6b4fb93b7a")),
        "formalism": "IIT_4_0_2026",
        "epsilon": EPS,
        "epsilon_fault": EPS_FAULT,
        "topologies": list(TOPOLOGIES),
        "fault_models": MODELS,
        "headlines": headlines,
        "rows": rows,
    }


def main() -> int:
    out_dir = Path(__file__).resolve().parent / "results"
    out_dir.mkdir(parents=True, exist_ok=True)
    res = run()
    out_path = out_dir / "summary.json"
    out_path.write_text(json.dumps(res, indent=2) + "\n")
    h = res["headlines"]
    for k, v in h["collapse_thresholds"].items():
        c = h["curves"][k]["phi_s"]
        print(
            k,
            "fc=", v["f_c"],
            "fhalf=", v["f_half"],
            " ".join(f"{f}:{p:.4f}" for f, p in c),
        )
    print(json.dumps({k: v for k, v in h.items() if k not in ("curves", "collapse_thresholds")}, indent=2))
    print(f"Wrote {out_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
