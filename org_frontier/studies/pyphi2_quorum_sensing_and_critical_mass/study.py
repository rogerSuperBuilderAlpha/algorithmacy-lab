#!/usr/bin/env python3
"""Parallel Wave 8C Study: Quorum Sensing and the Critical Mass of Deliberation.

Embeds m_delib deliberative odd-parity reformers in a canalizing AND population
or a conformist majority population. Reformers are either evenly spaced or placed
in a contiguous vanguard starting at unit 0. The topologies and update rules are
those of the Byzantine fault-tolerance study, with the two roles reversed.

d = 0 is the all-1 consensus, a deterministic fixed point of all three rules.
d = 1 flips deliberative unit 0, which is a reformer under both placements
whenever m_delib > 0. At m_delib = 0, d = 1 flips background unit 0.

Whole-system results are primary under IIT_4_0_2026. n = 6 also records maximal
complexes, the integrated information of the reformer subset, and IIT_4_0_2023
controls. Identical conditions reuse the result of the first evaluation.
"""

from __future__ import annotations

import gc
import json
import os
import signal
import sys
import time
import warnings
from pathlib import Path
from typing import Any

os.environ.setdefault("PYPHI_WELCOME_OFF", "1")
for _var in (
    "OMP_NUM_THREADS",
    "OPENBLAS_NUM_THREADS",
    "MKL_NUM_THREADS",
    "NUMEXPR_NUM_THREADS",
):
    os.environ.setdefault(_var, "1")

import numpy as np
import pyphi

pyphi.config.progress_bars = False
pyphi.config.parallel = False

EPS: float = 0.05
PHI_TOL: float = 1e-9
CASE_LIMIT_S: int = 10
PYPHI_COMMIT: str = "404a74b810f2932712740ac0c82c6d6b4fb93b7a"
TOPOLOGIES: tuple[str, ...] = ("mobius_heterarchy", "flat_ring")
PLACEMENTS: tuple[str, ...] = ("spaced_distributed", "contiguous_vanguard")
PLAN: tuple[tuple[int, tuple[int, ...], tuple[str, ...]], ...] = (
    (6, tuple(range(7)), ("AND", "majority")),
    (16, tuple(range(0, 17, 2)), ("AND",)),
    (20, tuple(range(0, 21, 2)), ("AND",)),
)


class CaseTimeout(BaseException):
    """Raised when a case exceeds the diagnostic time limit."""


def _alarm(signum: int, frame: Any) -> None:
    raise CaseTimeout("case exceeded the time limit")


def wiring(n: int, topology: str) -> list[list[int]]:
    out: list[list[int]] = []
    for u in range(n):
        if topology == "mobius_heterarchy":
            p = [u, (u + 1) % n, (u + n // 2) % n]
        elif topology == "flat_ring":
            p = [u, (u - 1) % n, (u + 1) % n]
        else:
            raise ValueError(topology)
        out.append(sorted(set(p)))
    return out


def reformers(n: int, m: int, placement: str) -> list[int]:
    if placement == "spaced_distributed":
        out = sorted({int(round(i * n / m)) % n for i in range(m)}) if m else []
    elif placement == "contiguous_vanguard":
        out = list(range(m))
    else:
        raise ValueError(placement)
    if len(out) != m:
        raise ValueError(f"placement collision: n={n}, m={m}, {placement}")
    return out


def build_substrate(
    n: int, topology: str, background: str, refs: list[int]
) -> pyphi.Substrate:
    parents = wiring(n, topology)
    rset = set(refs)
    factors: list[np.ndarray] = []
    for u, pars in enumerate(parents):
        shape = (2,) * len(pars)
        arr = np.empty(shape + (2,), dtype=np.float64)
        for x in np.ndindex(shape):
            s = sum(x)
            if u in rset:
                bit = s % 2
            elif background == "AND":
                bit = int(s == len(pars))
            elif background == "majority":
                bit = int(2 * s > len(pars))
            else:
                raise ValueError(background)
            p1 = (1.0 - EPS) if bit else EPS
            arr[x + (0,)] = 1.0 - p1
            arr[x + (1,)] = p1
        factors.append(arr)
    return pyphi.Substrate(pyphi.FactoredTPM.from_factors(factors, parents))


def sia_record(sia: Any) -> dict[str, Any]:
    part = sia.partition
    ps = sia.partition_score
    try:
        cut = int(part.num_connections_cut())
    except Exception:  # reducible systems have no cut
        cut = None
    parts = None if ps is None else getattr(part, "num_parts", None)
    cert = getattr(sia, "specified_state_certified", None)
    return {
        "phi_s": round(float(sia.phi), 8) + 0.0,
        "partition_score": None if ps is None else round(float(ps), 10),
        "null_partition": ps is None,
        "cut_connections": cut,
        "partition_parts": None if parts is None else int(parts),
        "specified_state_certified": cert,
        "certified_or_exhaustive": cert is not False,
        "specified_state_tie": getattr(sia, "state_tie", None) is not None,
        "null_reasons": [getattr(x, "name", str(x)) for x in (sia.reasons or [])],
    }


def classify_complex(n: int, refs: list[int], units: list[int]) -> str:
    if not units:
        return "no_complex"
    if len(units) == n:
        return "whole_society"
    r, c = set(refs), set(units)
    if not r & c:
        return "background_only"
    if not c - r:
        return "reformers_only"
    return "mixed_partial"


def complex_data(
    sub: pyphi.Substrate, n: int, st: tuple[int, ...], refs: list[int]
) -> dict[str, Any]:
    mc = sub.maximal_complex(st)
    units = sorted(int(x) for x in mc.unit_indices) if mc is not None else []
    phi = round(float(mc.phi), 8) + 0.0 if mc is not None else 0.0
    if phi <= PHI_TOL:
        units, phi = [], 0.0
    if 0 < len(refs) < n:
        rs = sub.sia(st, subset=refs)
        reformer_phi: float | None = round(float(rs.phi), 8) + 0.0
        p = rs.partition_score
        reformer_score: float | None = None if p is None else round(float(p), 10)
    else:
        reformer_phi = None
        reformer_score = None
    rset = set(refs)
    return {
        "maximal_complex_units": units,
        "maximal_complex_size": len(units),
        "maximal_complex_phi": phi,
        "maximal_complex_reformers": [u for u in units if u in rset],
        "maximal_complex_background": [u for u in units if u not in rset],
        "maximal_complex_class": classify_complex(n, refs, units),
        "maximal_complex_contains_all_reformers": bool(refs) and rset.issubset(units),
        "reformer_subset_phi": reformer_phi,
        "reformer_subset_partition_score": reformer_score,
    }


def compute(
    n: int, topology: str, background: str, refs: list[int], d: int, formalism: str
) -> dict[str, Any]:
    solver = "EXACT" if n == 6 else "UPPER_BOUND"
    st_list = [1] * n
    if d == 1:
        st_list[0] = 0
    st = tuple(st_list)
    sub = build_substrate(n, topology, background, refs)
    preset = pyphi.iit4_2026 if formalism == "IIT_4_0_2026" else pyphi.iit4_2023
    with pyphi.config.override(preset, mip_search=solver):
        pyphi.config.parallel = False
        sia = sub.sia(st)
        out = sia_record(sia)
        if n == 6 and formalism == "IIT_4_0_2026":
            out.update(complex_data(sub, n, st, refs))
            if len(refs) == n:
                out["reformer_subset_phi"] = out["phi_s"]
                out["reformer_subset_partition_score"] = out["partition_score"]
    return out


def threshold_record(curve: list[dict[str, Any]], n: int) -> dict[str, Any]:
    ms = [r["m_delib"] for r in curve]
    vals = [r["phi_s"] for r in curve]

    def entry(i: int | None) -> dict[str, Any] | None:
        if i is None:
            return None
        return {
            "m_delib": ms[i],
            "m_delib_over_n": round(ms[i] / n, 6),
            "previous_sampled_m_delib": ms[i - 1] if i > 0 else None,
        }

    def first(pred: Any) -> int | None:
        return next((i for i, v in enumerate(vals) if pred(v)), None)

    def sustained(pred: Any) -> int | None:
        return next(
            (i for i in range(len(vals)) if all(pred(v) for v in vals[i:])), None
        )

    full = vals[-1]
    positive = lambda v: v > PHI_TOL
    out: dict[str, Any] = {
        "first_positive": entry(first(positive)),
        "sustained_positive": entry(sustained(positive)),
        "full_deliberative_phi_s": full,
        "monotone_nondecreasing": all(b >= a - PHI_TOL for a, b in zip(vals, vals[1:])),
        "positive_points": sum(1 for v in vals if v > PHI_TOL),
        "sampled_points": len(vals),
    }
    jumps = []
    for i in range(1, len(vals)):
        jumps.append(
            {
                "from_m_delib": ms[i - 1],
                "to_m_delib": ms[i],
                "from_phi_s": vals[i - 1],
                "to_phi_s": vals[i],
                "change": round(vals[i] - vals[i - 1], 8) + 0.0,
            }
        )
    out["largest_absolute_increase"] = max(jumps, key=lambda j: j["change"])
    if full > PHI_TOL:
        tenth = lambda v: v >= 0.1 * full - PHI_TOL
        out["first_tenth_of_full"] = entry(first(tenth))
        out["sustained_tenth_of_full"] = entry(sustained(tenth))
        half = lambda v: v >= 0.5 * full - PHI_TOL
        out["first_half_of_full"] = entry(first(half))
        out["sustained_half_of_full"] = entry(sustained(half))
    if "maximal_complex_size" in curve[0]:
        sizes = [r["maximal_complex_size"] for r in curve]
        absorbing = [i for i, sz in enumerate(sizes) if all(s == n for s in sizes[i:])]
        idx = absorbing[0] if absorbing else None
        out["sustained_whole_complex"] = entry(idx)
    return out


def run() -> dict[str, Any]:
    pyphi.config.parallel = False
    memo: dict[tuple[Any, ...], dict[str, Any]] = {}
    rows: list[dict[str, Any]] = []
    controls: list[dict[str, Any]] = []
    caught: list[str] = []
    progress = bool(os.environ.get("STUDY_PROGRESS"))
    old_handler = signal.signal(signal.SIGALRM, _alarm)
    computed = 0

    try:
        with warnings.catch_warnings(record=True) as wlist:
            warnings.simplefilter("always")
            for formalism in ("IIT_4_0_2026", "IIT_4_0_2023"):
                for n, ms, backgrounds in PLAN:
                    if formalism == "IIT_4_0_2023" and n != 6:
                        continue
                    for topology in TOPOLOGIES:
                        for background in backgrounds:
                            for placement in PLACEMENTS:
                                for m in ms:
                                    refs = reformers(n, m, placement)
                                    for d in (0, 1):
                                        key = (
                                            n,
                                            topology,
                                            background,
                                            tuple(refs),
                                            d,
                                            formalism,
                                        )
                                        if m == n:
                                            key = (
                                                n,
                                                topology,
                                                "full",
                                                tuple(refs),
                                                d,
                                                formalism,
                                            )
                                        label = (
                                            f"{formalism} n={n} {topology} bg={background} "
                                            f"{placement} m={m} d={d}"
                                        )
                                        if key not in memo:
                                            t0 = time.perf_counter()
                                            if progress:
                                                print(
                                                    "begin " + label,
                                                    file=sys.stderr,
                                                    flush=True,
                                                )
                                            signal.alarm(CASE_LIMIT_S)
                                            try:
                                                memo[key] = compute(
                                                    n,
                                                    topology,
                                                    background,
                                                    refs,
                                                    d,
                                                    formalism,
                                                )
                                            except CaseTimeout as exc:
                                                raise RuntimeError(
                                                    "Timed out: " + label
                                                ) from exc
                                            finally:
                                                signal.alarm(0)
                                            computed += 1
                                            elapsed = time.perf_counter() - t0
                                            if progress:
                                                v = memo[key]
                                                print(
                                                    f"end {label} {elapsed:.3f}s phi={v['phi_s']} "
                                                    f"score={v['partition_score']} "
                                                    f"tie={v['specified_state_tie']} "
                                                    f"complex={v.get('maximal_complex_units')}",
                                                    file=sys.stderr,
                                                    flush=True,
                                                )
                                            pyphi.cache.clear_all()
                                            if computed % 20 == 0:
                                                gc.collect()
                                        st = [1] * n
                                        if d:
                                            st[0] = 0
                                        row: dict[str, Any] = {
                                            "n": n,
                                            "solver": "EXACT"
                                            if n == 6
                                            else "UPPER_BOUND",
                                            "formalism": formalism,
                                            "topology": topology,
                                            "background": background,
                                            "placement": placement,
                                            "m_delib": m,
                                            "m_delib_over_n": round(m / n, 6),
                                            "reformer_units": refs,
                                            "d": d,
                                            "state": st,
                                            "flipped_unit": 0 if d else None,
                                            "flipped_unit_is_deliberative": (0 in refs)
                                            if d
                                            else None,
                                            **memo[key],
                                        }
                                        target = (
                                            rows
                                            if formalism == "IIT_4_0_2026"
                                            else controls
                                        )
                                        target.append(row)
            for w in wlist:
                msg = f"{w.category.__name__}: {w.message}"
                if msg not in caught:
                    caught.append(msg)
    finally:
        signal.alarm(0)
        signal.signal(signal.SIGALRM, old_handler)
        pyphi.cache.clear_all()

    def make_curves(
        data: list[dict[str, Any]],
    ) -> tuple[dict[str, Any], dict[str, Any]]:
        groups: dict[str, list[dict[str, Any]]] = {}
        for r in data:
            k = (
                f"n{r['n']}_{r['topology']}_{r['background']}_"
                f"{r['placement']}_d{r['d']}"
            )
            groups.setdefault(k, []).append(r)
        curves: dict[str, Any] = {}
        thresholds: dict[str, Any] = {}
        for k, g in groups.items():
            g = sorted(g, key=lambda r: r["m_delib"])
            c: dict[str, Any] = {
                "m_delib": [r["m_delib"] for r in g],
                "m_delib_over_n": [r["m_delib_over_n"] for r in g],
                "phi_s": [r["phi_s"] for r in g],
                "partition_score": [r["partition_score"] for r in g],
            }
            if "maximal_complex_size" in g[0]:
                for field in (
                    "maximal_complex_size",
                    "maximal_complex_phi",
                    "maximal_complex_units",
                    "maximal_complex_class",
                    "reformer_subset_phi",
                ):
                    c[field] = [r[field] for r in g]
            curves[k] = c
            thresholds[k] = threshold_record(g, g[0]["n"])
        return curves, thresholds

    curves, thresholds = make_curves(rows)
    control_curves, control_thresholds = make_curves(controls)
    large = [r for r in rows if r["n"] > 6]

    with pyphi.config.override(pyphi.iit4_2026, mip_search="EXACT"):
        relation = pyphi.config.relation_computation
        relation_name = str(getattr(relation, "name", relation))

    headlines = {
        "n_evaluations": len(rows),
        "n6_evaluations": sum(1 for r in rows if r["n"] == 6),
        "large_evaluations": len(large),
        "large_certified_or_exhaustive": sum(
            1 for r in large if r["certified_or_exhaustive"]
        ),
        "all_certified_or_exhaustive": all(
            r["certified_or_exhaustive"] for r in rows + controls
        ),
        "specified_state_certified_values": sorted(
            {str(r["specified_state_certified"]) for r in rows + controls}
        ),
        "n_specified_state_ties": sum(1 for r in rows if r["specified_state_tie"]),
        "large_specified_state_ties": sum(1 for r in large if r["specified_state_tie"]),
        "n_comparison_2023": len(controls),
        "unique_computations": computed,
        "thresholds": thresholds,
        "curves": curves,
        "warnings": caught,
    }
    return {
        "study": "pyphi2_quorum_sensing_and_critical_mass",
        "pyphi_version": pyphi.__version__,
        "pyphi_commit": ("00b5adaf4f7520ea19333448cc9076f7f73bf366" if str(pyphi.__version__).partition("+")[2] in ("g00b5adaf4", "g00b5adaf") else ("4abcfc99e42f031baabc8cd5a02ba70f744b9402" if str(pyphi.__version__).partition("+")[2] in ("g4abcfc99e", "g4abcfc99") else PYPHI_COMMIT)),
        "formalism": "IIT_4_0_2026",
        "comparison_formalism": "IIT_4_0_2023",
        "mip_search": {"n6": "EXACT", "n16": "UPPER_BOUND", "n20": "UPPER_BOUND"},
        "relation_computation": relation_name,
        "epsilon": EPS,
        "topologies": {
            "mobius_heterarchy": "parents (u, (u+1)%n, (u+n//2)%n)",
            "flat_ring": "parents (u, (u-1)%n, (u+1)%n)",
        },
        "rules": {
            "deliberative": "odd parity of the three parents",
            "AND": "conjunction of the three parents",
            "majority": "1 if at least two of the three parents are 1, else 0",
        },
        "placements": {
            "spaced_distributed": "round(i*n/m_delib) for i = 0, ..., m_delib-1; Python ties-to-even rounding",
            "contiguous_vanguard": "0, 1, ..., m_delib-1",
        },
        "states": {
            "d0": "all-1 consensus",
            "d1": "unit 0 flipped to 0; unit 0 is deliberative whenever m_delib > 0",
        },
        "state_coverage": "two selected states per condition; no average over the full state space",
        "complex_scope": "n = 6, IIT_4_0_2026",
        "threshold_definition": (
            "Sampled thresholds on the listed m_delib grid. First positive requires "
            "phi_s > 1e-9. Sustained means the condition holds at that and every "
            "larger sampled m_delib. Half of full compares with the m_delib = n value. One tenth of full "
            "identifies departure from the weak positive baseline of the AND background."
        ),
        "headlines": headlines,
        "rows": rows,
        "comparison_2023_rows": controls,
        "comparison_2023_curves": control_curves,
        "comparison_2023_thresholds": control_thresholds,
    }


def main() -> int:
    t0 = time.perf_counter()
    out_dir = Path(__file__).resolve().parent / "results"
    res = run()
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "summary.json"
    out_path.write_text(json.dumps(res, indent=2) + "\n")
    for k, c in res["headlines"]["curves"].items():
        print(k, " ".join(f"{m}:{p:.4f}" for m, p in zip(c["m_delib"], c["phi_s"])))
    print(f"Wrote {out_path} in {time.perf_counter() - t0:.2f} s")
    return 0


if __name__ == "__main__":
    sys.exit(main())
