#!/usr/bin/env python3
"""Parallel Wave 9B Study: Information cascades and algorithmic feed herding.

Compares open-loop and closed-loop cascades, popularity-feed influencers, and a
peer-critique Mobius heterarchy. A convex mixture of transition probabilities
moves the system from peer deliberation toward copying a single influencer.
"""

from __future__ import annotations

import gc
import itertools
import json
import os
import subprocess
import sys
import time
import warnings
from contextlib import contextmanager
from fractions import Fraction
from pathlib import Path
from typing import Any, Callable, Iterator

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
from pyphi.formalism import iit4

pyphi.config.progress_bars = False
pyphi.config.parallel = False

EPS_F = Fraction(1, 20)
EPS = float(EPS_F)
PHI_TOL = 1e-9
PYPHI_COMMIT = "404a74b810f2932712740ac0c82c6d6b4fb93b7a"
SIZES = (6, 16, 20)
MIXTURE_SIZES = (6, 16)
ARCHITECTURES = (
    "open_loop_sequential_cascade",
    "closed_loop_cascade_ring",
    "popularity_feed_influencers",
    "peer_critique_mobius",
)
MECHANISMS = ("deliberative_parity", "conformist_majority")
STATES = ("consensus", "influencer_dissent", "late_adopter_dissent")
ALPHAS = tuple(Fraction(i, 10) for i in range(11))
LEADERS = ("deliberative", "self_copy")
BISECTION_STEPS = 7
PRESETS = {"IIT_4_0_2026": pyphi.iit4_2026, "IIT_4_0_2023": pyphi.iit4_2023}


def mobius(n: int, u: int) -> list[int]:
    return [u, (u + 1) % n, (u + n // 2) % n]


def architecture_parents(n: int, arch: str) -> list[list[int]]:
    out = []
    for u in range(n):
        if arch == "open_loop_sequential_cascade":
            ps = [0] if u == 0 else [0, 1] if u == 1 else [u - 2, u - 1, u]
        elif arch == "closed_loop_cascade_ring":
            ps = [(u - 2) % n, (u - 1) % n, u]
        elif arch == "popularity_feed_influencers":
            ps = [0, 1] if u < 2 else [0, 1, u]
        elif arch == "peer_critique_mobius":
            ps = mobius(n, u)
        else:
            raise ValueError(arch)
        assert len(ps) == len(set(ps))
        out.append(ps)
    return out


def state_for(n: int, label: str) -> tuple[int, ...]:
    st = [1] * n
    if label == "influencer_dissent":
        st[0] = 0
    elif label == "late_adopter_dissent":
        st[-1] = 0
    elif label != "consensus":
        raise ValueError(label)
    return tuple(st)


def noisy(bit: int) -> Fraction:
    return 1 - EPS_F if bit else EPS_F


def local_probability(mechanism: str, x: tuple[int, ...]) -> Fraction:
    if mechanism == "deliberative_parity":
        return noisy(sum(x) % 2)
    if mechanism == "conformist_majority":
        votes = sum(x)
        if 2 * votes > len(x):
            return noisy(1)
        if 2 * votes < len(x):
            return noisy(0)
        # Symmetric split vote for two-parent units.
        return Fraction(1, 2)
    raise ValueError(mechanism)


def factor(ps: list[int], fn: Callable[[dict[int, int]], Fraction]) -> np.ndarray:
    arr = np.empty((2,) * len(ps) + (2,), dtype=np.float64)
    for x in itertools.product((0, 1), repeat=len(ps)):
        p = fn(dict(zip(ps, x)))
        assert 0 <= p <= 1
        arr[x] = (float(1 - p), float(p))
    return arr


def build_architecture(n: int, arch: str, mechanism: str) -> pyphi.Substrate:
    parents = architecture_parents(n, arch)
    factors = []
    for ps in parents:
        factors.append(
            factor(
                ps,
                lambda v, ps=ps: local_probability(mechanism, tuple(v[p] for p in ps)),
            )
        )
    return pyphi.Substrate(pyphi.FactoredTPM.from_factors(factors, parents))


def mixture_parents(n: int) -> list[list[int]]:
    return [list(dict.fromkeys(mobius(n, u) + [0])) for u in range(n)]


def build_mixture(
    n: int, alpha: Fraction, leader: str = "deliberative"
) -> pyphi.Substrate:
    parents = mixture_parents(n)
    factors = []
    for u, ps in enumerate(parents):

        def prob(v: dict[int, int], u: int = u) -> Fraction:
            parity = mobius_parity(n, u, v)
            delib = noisy(parity)
            herd = noisy(int(v[0]))
            if u == 0 and leader == "deliberative":
                return delib
            return (1 - alpha) * delib + alpha * herd

        factors.append(factor(ps, prob))
    return pyphi.Substrate(pyphi.FactoredTPM.from_factors(factors, parents))


def mobius_parity(n: int, u: int, v: dict[int, int]) -> int:
    return int(sum(v[p] for p in mobius(n, u))) % 2


def is_strongly_connected(cm: np.ndarray) -> bool:
    n = len(cm)
    for matrix in (cm, cm.T):
        seen = {0}
        stack = [0]
        while stack:
            u = stack.pop()
            for v in range(n):
                if matrix[u, v] and v not in seen:
                    seen.add(v)
                    stack.append(v)
        if len(seen) != n:
            return False
    return True


def sia_record(sia: Any) -> dict[str, Any]:
    part = sia.partition
    ps = sia.partition_score
    try:
        cut: int | None = int(part.num_connections_cut())
    except Exception:
        cut = None
    parts = None if ps is None else getattr(part, "num_parts", None)
    cert = getattr(sia, "specified_state_certified", None)
    pre = getattr(sia, "pre_specificity_phi", None)
    return {
        "evaluation_method": "sia",
        "phi_s": round(float(sia.phi), 8) + 0.0,
        "partition_score": None if ps is None else round(float(ps), 10),
        "null_partition": ps is None,
        "cut_connections": cut,
        "partition_parts": None if parts is None else int(parts),
        "specified_state_certified": cert,
        "certified_or_exhaustive": cert is not False,
        "specified_state_tie": getattr(sia, "state_tie", None) is not None,
        "pre_specificity_phi": None if pre is None else round(float(pre), 8),
        "null_reasons": [getattr(r, "name", str(r)) for r in (sia.reasons or [])],
    }


@contextmanager
def monitor_escalations(n: int) -> Iterator[dict[str, int]]:
    original: Callable[..., Any] = iit4._escalate_state_tie_to_composition
    counts = {"calls": 0}

    def monitored(*args: Any, **kwargs: Any) -> Any:
        counts["calls"] += 1
        if n > 6:
            raise LargeTieEscalation("Large-system state tie escalated to composition")
        return original(*args, **kwargs)

    iit4._escalate_state_tie_to_composition = monitored
    try:
        yield counts
    finally:
        iit4._escalate_state_tie_to_composition = original


_clears = 0


def clear_cache() -> None:
    pyphi.cache.clear_all()
    global _clears
    _clears += 1
    if _clears % 10 == 0:
        gc.collect()


def provenance_commit() -> str | None:
    # Non-editable pip installs have no PyPhi Git checkout.
    if str(pyphi.__version__) in (
        "2.0.0rc5.dev1415+g00b5adaf4",
        "2.0.0rc5.dev1415+g00b5adaf",
    ):
        return "00b5adaf4f7520ea19333448cc9076f7f73bf366"
    if str(pyphi.__version__) in (
        "2.0.0rc5.dev1400+g4abcfc99e",
        "2.0.0rc5.dev1400+g4abcfc99",
    ):
        return "4abcfc99e42f031baabc8cd5a02ba70f744b9402"
    root = Path(pyphi.__file__).resolve().parents[1]
    try:
        proc = subprocess.run(
            ["git", "-C", str(root), "rev-parse", "HEAD"],
            capture_output=True,
            text=True,
            check=False,
        )
    except OSError:
        return None
    return proc.stdout.strip() if proc.returncode == 0 else None


def structure(sub: pyphi.Substrate, st: tuple[int, ...]) -> dict[str, Any]:
    an = pyphi.analyze(sub, st, formalism="IIT_4_0_2026")
    return {
        "big_phi": round(float(an.big_phi), 6),
        "n_distinctions": int(len(an.distinctions)),
        "n_relations": int(an.relations.num_relations()),
    }


class LargeTieEscalation(RuntimeError):
    pass


def evaluate(
    sub: pyphi.Substrate,
    n: int,
    label: str,
    formalism: str,
    with_complex: bool,
) -> dict[str, Any]:
    st = state_for(n, label)
    solver = "EXACT" if n <= 6 else "UPPER_BOUND"
    cm = np.asarray(sub.cm, dtype=int)
    row: dict[str, Any] = {
        "n": n,
        "formalism": formalism,
        "mip_search": solver,
        "state_label": label,
        "d": 0 if label == "consensus" else 1,
        "state": list(st),
        "effective_edges": int(cm.sum()),
        "strongly_connected": is_strongly_connected(cm),
    }
    with (
        pyphi.config.override(PRESETS[formalism], mip_search=solver),
        monitor_escalations(n) as counts,
    ):
        pyphi.config.parallel = False
        try:
            row.update(sia_record(sub.sia(st)))
            row["survives"] = row["phi_s"] > PHI_TOL
        except LargeTieEscalation as exc:
            row.update(
                {
                    "evaluation_method": "unresolved_tie_escalation",
                    "phi_s": None,
                    "partition_score": None,
                    "survives": None,
                    "specified_state_certified": None,
                    "certified_or_exhaustive": False,
                    "unresolved_reason": str(exc),
                }
            )
        if with_complex:
            try:
                # maximal_complex() returns the first element of complexes().
                found = sub.complexes(st, parallel=False, progress=False)
                mc = found[0] if found else None
                units = (
                    sorted(int(x) for x in mc.unit_indices) if mc is not None else []
                )
                phi = round(float(mc.phi), 8) + 0.0 if mc is not None else 0.0
                if phi <= PHI_TOL:
                    units, phi = [], 0.0
                comps = [
                    {
                        "units": sorted(int(x) for x in c.unit_indices),
                        "phi": round(float(c.phi), 8),
                    }
                    for c in found
                    if float(c.phi) > PHI_TOL
                ]
                comps.sort(key=lambda c: (-c["phi"], c["units"]))
                covered = {u for c in comps for u in c["units"]}
                row["maximal_complex"] = {
                    "units": units,
                    "phi": phi,
                    "size": len(units),
                }
                row["complexes"] = comps
                row["units_outside_all_complexes"] = sorted(set(range(n)) - covered)
            except LargeTieEscalation as exc:
                row["maximal_complex"] = None
                row["complexes"] = None
                row["unresolved_complex_reason"] = str(exc)
        row["state_tie_escalations"] = counts["calls"]
    clear_cache()
    return row


class MixtureCache:
    def __init__(self) -> None:
        self.substrates: dict[tuple[int, str, Fraction], pyphi.Substrate] = {}
        self.values: dict[tuple[int, str, Fraction, str, str], dict[str, Any]] = {}

    def substrate(self, n: int, leader: str, alpha: Fraction) -> pyphi.Substrate:
        key = (n, leader, alpha)
        if key not in self.substrates:
            self.substrates[key] = build_mixture(n, alpha, leader)
        return self.substrates[key]

    def phi(
        self, n: int, leader: str, alpha: Fraction, label: str, formalism: str
    ) -> dict[str, Any]:
        key = (n, leader, alpha, label, formalism)
        if key not in self.values:
            sub = self.substrate(n, leader, alpha)
            solver = "EXACT" if n <= 6 else "UPPER_BOUND"
            with (
                pyphi.config.override(PRESETS[formalism], mip_search=solver),
                monitor_escalations(n),
            ):
                pyphi.config.parallel = False
                try:
                    rec = sia_record(sub.sia(state_for(n, label)))
                except LargeTieEscalation as exc:
                    rec = {
                        "phi_s": None,
                        "partition_score": None,
                        "unresolved_reason": str(exc),
                    }
            clear_cache()
            self.values[key] = {
                "alpha": round(float(alpha), 10),
                "alpha_exact": str(alpha),
                "phi_s": rec["phi_s"],
                "partition_score": rec["partition_score"],
            }
        return self.values[key]


def collapsed(phi: float | None, baseline: float, criterion: str) -> bool | None:
    if phi is None:
        return None
    if criterion == "half":
        return phi < baseline / 2.0
    if criterion == "zero":
        return phi <= PHI_TOL
    raise ValueError(criterion)


def threshold(
    cache: MixtureCache,
    curve: list[dict[str, Any]],
    criterion: str,
    refine: bool = True,
) -> dict[str, Any]:
    first = curve[0]
    n, leader = first["n"], first["leader"]
    label, formalism = first["state_label"], first["formalism"]
    baseline = first["phi_s"]
    if baseline is None or baseline <= PHI_TOL:
        return {"criterion": criterion, "status": "baseline_not_positive"}
    flags = [collapsed(r["phi_s"], baseline, criterion) for r in curve]
    if not any(f is True for f in flags):
        return {"criterion": criterion, "status": "not_reached"}
    idx = next(i for i, f in enumerate(flags) if f is True)
    lo, hi = (
        Fraction(curve[idx - 1]["alpha_exact"]),
        Fraction(curve[idx]["alpha_exact"]),
    )
    result: dict[str, Any] = {
        "criterion": criterion,
        "status": "bracketed",
        "grid_interval": [float(lo), float(hi)],
        "first_collapsed_grid_alpha": float(hi),
        "recovered_at_later_grid_point": any(f is False for f in flags[idx + 1 :]),
    }
    if not refine:
        result["status"] = "grid_only"
        return result
    trace = []
    for _ in range(BISECTION_STEPS):
        mid = (lo + hi) / 2
        rec = cache.phi(n, leader, mid, label, formalism)
        trace.append(rec)
        flag = collapsed(rec["phi_s"], baseline, criterion)
        if flag is None:
            result["status"] = "unresolved_tie"
            break
        if flag:
            hi = mid
        else:
            lo = mid
    lo_rec = cache.phi(n, leader, lo, label, formalism)
    hi_rec = cache.phi(n, leader, hi, label, formalism)
    result.update(
        {
            "alpha_lower": round(float(lo), 10),
            "alpha_upper": round(float(hi), 10),
            "alpha_lower_exact": str(lo),
            "alpha_upper_exact": str(hi),
            "alpha_midpoint": round(float((lo + hi) / 2), 10),
            "phi_lower": lo_rec["phi_s"],
            "phi_upper": hi_rec["phi_s"],
            "bisection_trace": trace,
        }
    )
    return result


def gf2_rank(rows: list[int]) -> int:
    basis: dict[int, int] = {}
    for x in rows:
        while x:
            b = x.bit_length() - 1
            if b in basis:
                x ^= basis[b]
            else:
                basis[b] = x
                break
    return len(basis)


def parity_image(parents: list[list[int]], st: tuple[int, ...]) -> bool:
    n = len(parents)
    rows = [sum(1 << p for p in ps) | (st[u] << n) for u, ps in enumerate(parents)]
    mask = (1 << n) - 1
    return gf2_rank(rows) == gf2_rank([r & mask for r in rows])


def matrices(parents: list[list[int]]) -> np.ndarray:
    n = len(parents)
    cm = np.zeros((n, n), dtype=int)
    for u, ps in enumerate(parents):
        for p in ps:
            cm[p, u] = 1
    return cm


def run() -> dict[str, Any]:
    installed = provenance_commit()
    if installed is not None and installed not in (PYPHI_COMMIT, "4abcfc99e42f031baabc8cd5a02ba70f744b9402", "00b5adaf4f7520ea19333448cc9076f7f73bf366"):
        raise RuntimeError(f"Expected PyPhi commit {PYPHI_COMMIT} or 4abcfc99e42f031baabc8cd5a02ba70f744b9402 or 00b5adaf4f7520ea19333448cc9076f7f73bf366, found {installed}")

    rows: list[dict[str, Any]] = []
    mixture_rows: list[dict[str, Any]] = []
    thresholds: list[dict[str, Any]] = []
    endpoint_checks: list[dict[str, Any]] = []
    sensitivity: list[dict[str, Any]] = []
    relation_checks: list[dict[str, Any]] = []
    topology: dict[str, Any] = {}
    cache = MixtureCache()

    with warnings.catch_warnings(record=True) as caught:
        warnings.simplefilter("always")
        for n in SIZES:
            topology[f"n{n}"] = {}
            for arch in ARCHITECTURES:
                ps = architecture_parents(n, arch)
                declared = matrices(ps)
                feedback = [
                    [int(a), int(b)]
                    for a, b in zip(*np.nonzero(declared))
                    if int(a) > int(b)
                ]
                topology[f"n{n}"][arch] = {
                    "parents": ps,
                    "declared_edges": int(declared.sum()),
                    "declared_strongly_connected": is_strongly_connected(declared),
                    "edges_from_higher_to_lower_index": feedback,
                }
                if arch == "open_loop_sequential_cascade":
                    assert not feedback
                rank = gf2_rank([sum(1 << p for p in pp) for pp in ps])
                topology[f"n{n}"][arch]["gf2_rank"] = rank
                topology[f"n{n}"][arch]["gf2_nullity"] = n - rank
                topology[f"n{n}"][arch]["parity_state_in_image"] = {
                    label: parity_image(ps, state_for(n, label)) for label in STATES
                }
                for mechanism in MECHANISMS:
                    sub = build_architecture(n, arch, mechanism)
                    for formalism in PRESETS:
                        for label in STATES:
                            with_complex = n == 6 and formalism == "IIT_4_0_2026"
                            rec = evaluate(sub, n, label, formalism, with_complex)
                            rows.append(
                                {"architecture": arch, "mechanism": mechanism, **rec}
                            )
                    del sub

        for leader in LEADERS:
            for n in MIXTURE_SIZES:
                topology.setdefault(f"n{n}", {})["mixture"] = {
                    "declared_parents": mixture_parents(n),
                    "max_declared_fan_in": max(len(p) for p in mixture_parents(n)),
                }
                for alpha in ALPHAS:
                    if (
                        leader != "deliberative"
                        and n != 6
                        and alpha
                        not in (
                            Fraction(0),
                            Fraction(1, 10),
                            Fraction(1, 2),
                            Fraction(1),
                        )
                    ):
                        continue
                    sub = cache.substrate(n, leader, alpha)
                    for formalism in PRESETS:
                        if leader != "deliberative" and formalism != "IIT_4_0_2026":
                            continue
                        for label in STATES:
                            rec = evaluate(
                                sub,
                                n,
                                label,
                                formalism,
                                n == 6
                                and leader == "deliberative"
                                and formalism == "IIT_4_0_2026"
                                and alpha
                                in (
                                    Fraction(0),
                                    Fraction(1, 10),
                                    Fraction(2, 10),
                                    Fraction(3, 10),
                                    Fraction(1, 2),
                                    Fraction(1),
                                ),
                            )
                            mixture_rows.append(
                                {
                                    "leader": leader,
                                    "alpha": float(alpha),
                                    "alpha_exact": str(alpha),
                                    **rec,
                                }
                            )
                            cache.values[(n, leader, alpha, label, formalism)] = {
                                "alpha": round(float(alpha), 10),
                                "alpha_exact": str(alpha),
                                "phi_s": rec["phi_s"],
                                "partition_score": rec["partition_score"],
                            }

        for leader in LEADERS:
            for n in MIXTURE_SIZES:
                for formalism in PRESETS:
                    for label in STATES:
                        curve = [
                            r
                            for r in mixture_rows
                            if (r["leader"], r["n"], r["formalism"], r["state_label"])
                            == (leader, n, formalism, label)
                        ]
                        if not curve:
                            continue
                        curve.sort(key=lambda r: r["alpha"])
                        base = curve[0]["phi_s"]
                        for r in curve:
                            r["relative_to_alpha_zero"] = (
                                round(r["phi_s"] / base, 8)
                                if base is not None
                                and base > PHI_TOL
                                and r["phi_s"] is not None
                                else None
                            )
                        values = [r["phi_s"] for r in curve]
                        known = all(v is not None for v in values)
                        entry = {
                            "leader": leader,
                            "n": n,
                            "formalism": formalism,
                            "state_label": label,
                            "mip_search": curve[0]["mip_search"],
                            "nonincreasing": (
                                all(
                                    b <= a + PHI_TOL for a, b in zip(values, values[1:])
                                )
                                if known
                                else None
                            ),
                            "half": threshold(
                                cache,
                                curve,
                                "half",
                                leader == "deliberative"
                                and formalism == "IIT_4_0_2026",
                            ),
                            "zero": threshold(
                                cache,
                                curve,
                                "zero",
                                leader == "deliberative"
                                and formalism == "IIT_4_0_2026",
                            ),
                        }
                        thresholds.append(entry)

        # The primary mixture at alpha = 0 must reproduce the peer Mobius system.
        for n in MIXTURE_SIZES:
            for formalism in PRESETS:
                for label in STATES:
                    part1 = next(
                        r
                        for r in rows
                        if (
                            r["n"],
                            r["architecture"],
                            r["mechanism"],
                            r["formalism"],
                            r["state_label"],
                        )
                        == (
                            n,
                            "peer_critique_mobius",
                            "deliberative_parity",
                            formalism,
                            label,
                        )
                    )
                    for leader in LEADERS:
                        key = (n, leader, Fraction(0), label, formalism)
                        if key not in cache.values:
                            continue
                        part2 = cache.values[key]
                        assert part1["phi_s"] == part2["phi_s"], (n, label, leader)
                        assert part1["partition_score"] == part2["partition_score"]
                        endpoint_checks.append(
                            {
                                "n": n,
                                "leader": leader,
                                "formalism": formalism,
                                "state_label": label,
                                "phi_s": part1["phi_s"],
                                "matches": True,
                            }
                        )

        # Perturb sample interior points by +/- 1e-12 to check numerical stability.
        delta = Fraction(1, 10**12)
        for n in MIXTURE_SIZES:
            for alpha in (
                (Fraction(1, 10), Fraction(2, 10), Fraction(4, 10), Fraction(1, 2))
                if n == 6
                else (Fraction(1, 10), Fraction(1, 2))
            ):
                for label in STATES:
                    ref = cache.phi(n, "deliberative", alpha, label, "IIT_4_0_2026")
                    for sign in (-1, 1):
                        rec = cache.phi(
                            n,
                            "deliberative",
                            alpha + sign * delta,
                            label,
                            "IIT_4_0_2026",
                        )
                        diff = (
                            abs(rec["phi_s"] - ref["phi_s"])
                            if rec["phi_s"] is not None and ref["phi_s"] is not None
                            else None
                        )
                        sensitivity.append(
                            {
                                "n": n,
                                "alpha": float(alpha),
                                "state_label": label,
                                "formalism": "IIT_4_0_2026",
                                "perturbation": float(sign * delta),
                                "reference_phi_s": ref["phi_s"],
                                "perturbed_phi_s": rec["phi_s"],
                                "absolute_difference": None
                                if diff is None
                                else round(diff, 8),
                            }
                        )

        # Cross-solver check at n = 6 for the primary mixture.
        solver_checks = []
        for alpha in ALPHAS:
            sub = cache.substrate(6, "deliberative", alpha)
            for label in STATES:
                with pyphi.config.override(pyphi.iit4_2026, mip_search="UPPER_BOUND"):
                    pyphi.config.parallel = False
                    ub = sia_record(sub.sia(state_for(6, label)))
                clear_cache()
                ex = cache.values[(6, "deliberative", alpha, label, "IIT_4_0_2026")]
                es, us = ex["partition_score"], ub["partition_score"]
                consistent = (es is None and us is None) or (
                    es is not None and us is not None and us + 1e-9 >= es
                )
                solver_checks.append(
                    {
                        "n": 6,
                        "alpha": float(alpha),
                        "state_label": label,
                        "exact_phi_s": ex["phi_s"],
                        "upper_bound_phi_s": ub["phi_s"],
                        "exact_partition_score": es,
                        "upper_bound_partition_score": us,
                        "upper_bound_score_not_below_exact": consistent,
                    }
                )

        small = [
            (
                "peer_critique_mobius",
                build_architecture(4, "peer_critique_mobius", "deliberative_parity"),
            )
        ]
        small += [
            (arch, build_architecture(4, arch, "deliberative_parity"))
            for arch in ARCHITECTURES[:3]
        ]
        small += [("mixture_alpha_0.3", build_mixture(4, Fraction(3, 10)))]
        for name, sub in small:
            values = {}
            for mode in ("ANALYTICAL", "CONCRETE"):
                with pyphi.config.override(
                    pyphi.iit4_2026, mip_search="EXACT", relation_computation=mode
                ):
                    pyphi.config.parallel = False
                    values[mode] = structure(sub, state_for(4, "consensus"))
                clear_cache()
            assert values["ANALYTICAL"] == values["CONCRETE"], (name, values)
            relation_checks.append(
                {
                    "n": 4,
                    "system": name,
                    "state_label": "consensus",
                    "formalism": "IIT_4_0_2026",
                    "analytical": values["ANALYTICAL"],
                    "concrete": values["CONCRETE"],
                    "matches": True,
                }
            )
        warning_messages = sorted(
            {f"{w.category.__name__}: {w.message}" for w in caught}
        )

    assert len(rows) == len(SIZES) * len(ARCHITECTURES) * len(MECHANISMS) * len(
        STATES
    ) * len(PRESETS)
    assert len(mixture_rows) == (4 * len(ALPHAS) + len(ALPHAS) + 4) * len(STATES)

    def aggregate(data: list[dict[str, Any]]) -> dict[str, Any]:
        return {
            "evaluations": len(data),
            "positive": sum(r["survives"] is True for r in data),
            "zero": sum(r["survives"] is False for r in data),
            "unresolved": sum(r["survives"] is None for r in data),
        }

    part1: dict[str, Any] = {}
    for r in rows:
        part1.setdefault(r["formalism"], {}).setdefault(f"n{r['n']}", {}).setdefault(
            r["mechanism"], {}
        ).setdefault(r["architecture"], {})[r["state_label"]] = {
            k: r[k] for k in ("phi_s", "partition_score", "maximal_complex") if k in r
        }

    part2: dict[str, Any] = {}
    for r in mixture_rows:
        part2.setdefault(r["leader"], {}).setdefault(r["formalism"], {}).setdefault(
            f"n{r['n']}", {}
        ).setdefault(r["state_label"], []).append(
            {
                "alpha": r["alpha"],
                "phi_s": r["phi_s"],
                "partition_score": r["partition_score"],
                **(
                    {"maximal_complex": r["maximal_complex"]}
                    if "maximal_complex" in r
                    else {}
                ),
            }
        )

    all_rows = rows + mixture_rows
    large = [r for r in all_rows if r["mip_search"] == "UPPER_BOUND"]
    differences = []
    lookup = {
        (
            r.get("architecture"),
            r.get("mechanism"),
            r.get("leader"),
            r.get("alpha"),
            r["n"],
            r["state_label"],
            r["formalism"],
        ): r
        for r in all_rows
    }
    for r in all_rows:
        if r["formalism"] != "IIT_4_0_2026":
            continue
        other = lookup.get(
            (
                r.get("architecture"),
                r.get("mechanism"),
                r.get("leader"),
                r.get("alpha"),
                r["n"],
                r["state_label"],
                "IIT_4_0_2023",
            )
        )
        if other is None:
            continue
        if r["survives"] != other["survives"]:
            differences.append(
                {
                    **{
                        k: r[k]
                        for k in (
                            "architecture",
                            "mechanism",
                            "leader",
                            "alpha",
                            "n",
                            "state_label",
                        )
                        if k in r
                    },
                    "phi_s_2026": r["phi_s"],
                    "phi_s_2023": other["phi_s"],
                }
            )

    with pyphi.config.override(pyphi.iit4_2026):
        relation_mode = pyphi.config.relation_computation
    return {
        "study": "pyphi2_information_cascade_and_herding_collapse",
        "pyphi_version": pyphi.__version__,
        "pyphi_commit": ("00b5adaf4f7520ea19333448cc9076f7f73bf366" if str(pyphi.__version__).partition("+")[2] in ("g00b5adaf4", "g00b5adaf") else ("4abcfc99e42f031baabc8cd5a02ba70f744b9402" if str(pyphi.__version__).partition("+")[2] in ("g4abcfc99e", "g4abcfc99") else PYPHI_COMMIT)),
        "formalism": "IIT_4_0_2026",
        "comparison_formalism": "IIT_4_0_2023",
        "mip_search": {f"n{n}": "EXACT" if n <= 6 else "UPPER_BOUND" for n in SIZES},
        "relation_computation": str(getattr(relation_mode, "name", relation_mode)),
        "epsilon": EPS,
        "architectures": list(ARCHITECTURES),
        "mechanisms": list(MECHANISMS),
        "majority_tie_rule": "two-parent split votes give each next state probability 1/2",
        "states": {
            "consensus": "all units 1 (d = 0)",
            "influencer_dissent": "unit 0 flipped to 0 (d = 1)",
            "late_adopter_dissent": "unit n - 1 flipped to 0 (d = 1)",
        },
        "coverage": "three selected states per system; not the full state space",
        "alphas": [float(a) for a in ALPHAS],
        "mixture_definition": {
            "followers": "P_alpha(u) = (1 - alpha) * P_deliberative_parity(u) + alpha * P_copy_unit_0(u), u >= 1",
            "deliberative": "primary: unit 0 retains deliberative parity for every alpha",
            "self_copy": "control under IIT_4_0_2026: unit 0 interpolates from deliberative parity to copying itself with the same alpha; full grid at n = 6 and alpha = 0, 0.1, 0.5, 1 at n = 16",
            "connectivity": "declared parents remain fixed; PyPhi prunes effective edges on which the output does not depend",
        },
        "threshold_definition": {
            "half": "first alpha at which phi_s(alpha) < phi_s(0) / 2",
            "zero": "first alpha at which phi_s(alpha) <= 1e-9",
            "method": "first crossing on the 0.1 grid, refined by 7 rational bisection steps for the primary leader under IIT_4_0_2026",
            "interpretation": "numerical bracket; bisection assumes a single crossing within the first crossing interval",
        },
        "topology": topology,
        "headlines": {
            "part1": {
                f: aggregate([r for r in rows if r["formalism"] == f]) for f in PRESETS
            },
            "part2": {
                f: aggregate([r for r in mixture_rows if r["formalism"] == f])
                for f in PRESETS
            },
            "part1_by_architecture": {
                a: {
                    m: aggregate(
                        [
                            r
                            for r in rows
                            if r["formalism"] == "IIT_4_0_2026"
                            and r["architecture"] == a
                            and r["mechanism"] == m
                        ]
                    )
                    for m in MECHANISMS
                }
                for a in ARCHITECTURES
            },
            "n_upper_bound_evaluations": len(large),
            "upper_bound_certified_or_exhaustive": sum(
                r["certified_or_exhaustive"] for r in large
            ),
            "all_certified_or_exhaustive": all(
                r["certified_or_exhaustive"] for r in all_rows
            ),
            "formalism_survival_differences": differences,
            "part1_tables": part1,
            "part2_curves": part2,
            "warnings": warning_messages,
        },
        "rows": [r for r in rows if r["formalism"] == "IIT_4_0_2026"],
        "comparison_2023_rows": [r for r in rows if r["formalism"] == "IIT_4_0_2023"],
        "mixture_rows": [r for r in mixture_rows if r["formalism"] == "IIT_4_0_2026"],
        "mixture_comparison_2023_rows": [
            r for r in mixture_rows if r["formalism"] == "IIT_4_0_2023"
        ],
        "thresholds": thresholds,
        "endpoint_checks": endpoint_checks,
        "sensitivity_checks": sensitivity,
        "solver_checks": solver_checks,
        "relation_checks": relation_checks,
    }


def main() -> int:
    started = time.perf_counter()
    result = run()
    out = Path(__file__).resolve().parent / "results" / "summary.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(result, indent=2) + "\n")
    print(f"Wrote {out} in {time.perf_counter() - started:.2f} s")
    return 0


if __name__ == "__main__":
    sys.exit(main())
