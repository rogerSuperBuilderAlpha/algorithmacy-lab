#!/usr/bin/env python3
"""Algorithmic personalization and filter bubble divergence in PyPhi 2.0.

Personalized feed mixtures and one-way or reciprocal recommendations between bubbles.
"""

from __future__ import annotations

import copy
import gc
import itertools
import inspect
import json
import os
import signal
import subprocess
import sys
import time
import warnings
from contextlib import contextmanager
from fractions import Fraction
from pathlib import Path
from typing import Any

os.environ.setdefault("PYPHI_WELCOME_OFF", "1")
for _var in (
    "OMP_NUM_THREADS",
    "OPENBLAS_NUM_THREADS",
    "MKL_NUM_THREADS",
    "NUMEXPR_NUM_THREADS",
):
    os.environ[_var] = "1"

import numpy as np
import pyphi
from pyphi.formalism import iit4


class CaseTimeout(BaseException):
    """Raised when a guarded case exceeds the per-case limit."""


def _alarm(signum: int, frame: Any) -> None:
    raise CaseTimeout("case exceeded the time limit")


@contextmanager
def time_guard(enabled: bool, seconds: float = 5.0):
    if not enabled:
        yield
        return
    previous = signal.signal(signal.SIGALRM, _alarm)
    signal.setitimer(signal.ITIMER_REAL, seconds)
    try:
        yield
    finally:
        signal.setitimer(signal.ITIMER_REAL, 0)
        signal.signal(signal.SIGALRM, previous)


class UnresolvedTie(RuntimeError):
    def __init__(self, candidates: list[dict[str, Any]]):
        super().__init__("Large-system specified-state tie requires composition")
        self.candidates = candidates


@contextmanager
def escalation_monitor(n: int):
    """Record large-system ties before the expensive composition escalation."""
    original = iit4._escalate_state_tie_to_composition
    counts = {"calls": 0}

    def monitored(system: Any, states: dict, *args: Any, **kwargs: Any):
        counts["calls"] += 1
        if n <= 8:
            return original(system, states, *args, **kwargs)
        analyses = inspect.currentframe().f_back.f_locals.get("analyses", {})
        candidates = []
        for key in states:
            if key in analyses:
                candidates.append(
                    {
                        "cause": [int(v) for v in key[0]],
                        "effect": [int(v) for v in key[1]],
                        **sia_record(analyses[key]),
                    }
                )
        raise UnresolvedTie(candidates)

    iit4._escalate_state_tie_to_composition = monitored
    try:
        yield counts
    finally:
        iit4._escalate_state_tie_to_composition = original


def sia_record(sia: Any) -> dict[str, Any]:
    part = sia.partition
    ps = sia.partition_score
    try:
        cut = int(part.num_connections_cut())
    except Exception:
        cut = None
    parts = None if ps is None else getattr(part, "num_parts", None)
    cert = getattr(sia, "specified_state_certified", None)
    return {
        "phi_s": round(float(sia.phi), 8) + 0.0,
        "partition_score": None if ps is None else round(float(ps), 10) + 0.0,
        "null_partition": ps is None,
        "cut_connections": cut,
        "partition_parts": None if parts is None else int(parts),
        "specified_state_certified": cert,
        "certified_or_exhaustive": cert is not False,
        "specified_state_tie": getattr(sia, "state_tie", None) is not None,
        "null_reasons": [getattr(x, "name", str(x)) for x in (sia.reasons or [])],
    }


pyphi.config.progress_bars = False
pyphi.config.parallel = False


NS: tuple[int, ...] = (6, 16, 20)
EPS_F = Fraction(1, 20)
EPS = float(EPS_F)
GAMMAS = tuple(Fraction(i, 4) for i in range(5))
PHI_TOL = 1e-9
BISECTION_STEPS = {6: 7, 16: 4, 20: 3}
PYPHI_COMMIT = "404a74b810f2932712740ac0c82c6d6b4fb93b7a"
REGIMES = (
    "personalization_sweep",
    "two_bubble_homophily_unbridged",
    "serendipity_injection_oneway",
    "serendipity_injection_reciprocal",
)
PRESETS = {"IIT_4_0_2026": pyphi.iit4_2026, "IIT_4_0_2023": pyphi.iit4_2023}
HERE = Path(__file__).resolve().parent
STUDY = "pyphi2_algorithmic_personalization_filter_bubble_divergence"
sys.dont_write_bytecode = True

NORMALIZATION = {
    "factors_checked": 0,
    "probability_vectors_checked": 0,
    "max_normalization_error": 0.0,
}


def ring(group: list[int]) -> dict[int, list[int]]:
    k = len(group)
    if k == 3:
        return {u: sorted(group) for u in group}
    return {
        u: sorted({u, group[(i + 1) % k], group[(i + k // 2) % k]})
        for i, u in enumerate(group)
    }


def gf2_rank(parents: list[list[int]]) -> int:
    basis: dict[int, int] = {}
    for ps in parents:
        v = sum(1 << p for p in ps)
        while v:
            pivot = v.bit_length() - 1
            if pivot in basis:
                v ^= basis[pivot]
            else:
                basis[pivot] = v
                break
    return len(basis)


def formalisms_for(n: int) -> list[str]:
    return list(PRESETS) if n == 6 else ["IIT_4_0_2026"]


def states_for(n: int) -> list[tuple[str, int, tuple[int, ...]]]:
    specs = [
        ("consensus", ()),
        ("single_dissenter", (1,)),
        ("paired_dissent", (1, n // 2 + 1)),
    ]
    out = []
    for label, flipped in specs:
        st = [1] * n
        for u in flipped:
            st[u] = 0
        out.append((label, len(flipped), tuple(st)))
    return out


def noisy(bit: int) -> Fraction:
    return 1 - EPS_F if bit else EPS_F


def majority(values: list[int]) -> int:
    assert len(values) == 3
    return int(sum(values) >= 2)


def model(
    n: int, regime: str, variant: str, gamma: Fraction = Fraction(0), k: int = 0
) -> dict[str, Any]:
    h = n // 2
    bubbles = [list(range(h)), list(range(h, n))]
    if regime == "personalization_sweep":
        p = ring(list(range(n)))
        if variant == "self_echo" and gamma == 1:
            p = {u: [u] for u in range(n)}
    else:
        p = {}
        for b in bubbles:
            p.update(ring(b))
        for j in range(k):
            a, b = j, h + j
            if regime in (
                "serendipity_injection_oneway",
                "serendipity_injection_reciprocal",
            ):
                p[a] = sorted(p[a] + [b])
            if regime == "serendipity_injection_reciprocal":
                p[b] = sorted(p[b] + [a])
    ps = [p[u] for u in range(n)]
    assert all(len(set(x)) == len(x) for x in ps)
    return {
        "n": n,
        "regime": regime,
        "variant": variant,
        "gamma": gamma,
        "k_bridges": k,
        "parents": ps,
        "bubbles": bubbles,
    }


def sweep_model(n: int, variant: str, gamma: Fraction) -> dict[str, Any]:
    return model(n, "personalization_sweep", variant, gamma=gamma)


def conditions(n: int) -> list[dict[str, Any]]:
    out = []
    for variant in ("self_echo", "homophilous_majority"):
        for g in GAMMAS:
            out.append(sweep_model(n, variant, g))
    for variant in ("majority", "parity"):
        out.append(model(n, "two_bubble_homophily_unbridged", variant))
    for k in (1, 2):
        out.append(model(n, "serendipity_injection_oneway", f"k{k}", k=k))
        out.append(model(n, "serendipity_injection_reciprocal", f"k{k}", k=k))
    return out


def components(cm: np.ndarray) -> list[list[int]]:
    n = len(cm)
    reach = []
    for start in range(n):
        seen = {start}
        stack = [start]
        while stack:
            u = stack.pop()
            for v in np.flatnonzero(cm[u]):
                iv = int(v)
                if iv not in seen:
                    seen.add(iv)
                    stack.append(iv)
        reach.append(seen)
    out = []
    visited: set[int] = set()
    for u in range(n):
        if u not in visited:
            comp = [v for v in range(n) if v in reach[u] and u in reach[v]]
            out.append(comp)
            visited.update(comp)
    return out


STRUCTURES: dict[str, dict[str, Any]] = {}
SUBSTRATES: dict[str, pyphi.Substrate] = {}


def condition_id(s: dict[str, Any]) -> str:
    parts = [f"n{s['n']}", s["regime"], s["variant"]]
    if s["regime"] == "personalization_sweep":
        parts.append(f"gamma={s['gamma']}")
    return "/".join(parts)


def build_substrate(s: dict[str, Any]) -> pyphi.Substrate:
    key = condition_id(s)
    if key in SUBSTRATES:
        return SUBSTRATES[key]
    n = s["n"]
    gamma: Fraction = s["gamma"]
    whole_ring = ring(list(range(n)))
    factors = []
    for u, ps in enumerate(s["parents"]):
        arr = np.empty((2,) * len(ps) + (2,), dtype=np.float64)
        shape = (2,) * len(ps)
        for x in itertools.product((0, 1), repeat=len(ps)):
            v = dict(zip(ps, x))
            if s["regime"] == "personalization_sweep":
                echo = (
                    v[u]
                    if s["variant"] == "self_echo"
                    else majority([v[p] for p in whole_ring[u]])
                )
                if gamma == 1:
                    p1 = noisy(echo)
                else:
                    parity = sum(v[p] for p in whole_ring[u]) % 2
                    p1 = (1 - gamma) * noisy(parity) + gamma * noisy(echo)
            elif (
                s["regime"] == "two_bubble_homophily_unbridged"
                and s["variant"] == "majority"
            ):
                p1 = noisy(majority(list(x)))
            else:
                p1 = noisy(sum(x) % 2)
            p0 = 1 - p1
            assert 0 <= p1 <= 1 and p0 + p1 == 1
            arr[x] = (float(p0), float(p1))
        assert arr.shape == shape + (2,)
        assert np.all(np.isfinite(arr)) and np.all(arr >= 0) and np.all(arr <= 1)
        error = float(np.max(np.abs(arr.sum(axis=-1) - 1.0)))
        assert error <= 1e-15
        NORMALIZATION["factors_checked"] += 1
        NORMALIZATION["probability_vectors_checked"] += 2 ** len(ps)
        NORMALIZATION["max_normalization_error"] = max(
            NORMALIZATION["max_normalization_error"], error
        )
        factors.append(arr)
    sub = pyphi.Substrate(pyphi.FactoredTPM.from_factors(factors, s["parents"]))
    cm = np.asarray(sub.cm, dtype=int)
    declared = np.zeros((n, n), dtype=int)
    for u, ps in enumerate(s["parents"]):
        for p in ps:
            declared[p, u] = 1
    assert np.all(cm <= declared)
    h = n // 2
    directed = [[int(a), int(b)] for a, b in zip(*np.nonzero(cm)) if int(a) != int(b)]
    cross = [e for e in directed if (e[0] < h) != (e[1] < h)]
    if s["regime"] != "personalization_sweep":
        if s["regime"] == "two_bubble_homophily_unbridged":
            assert not cross
        elif s["regime"] == "serendipity_injection_oneway":
            assert len(cross) == s["k_bridges"]
            assert all(a >= h and b < h for a, b in cross)
        else:
            assert len(cross) == 2 * s["k_bridges"]
            assert all([b, a] in cross for a, b in cross)
    if gamma in GAMMAS or s["regime"] != "personalization_sweep":
        comp = components(cm)
        pure_parity = s["regime"] != "personalization_sweep" and not (
            s["regime"] == "two_bubble_homophily_unbridged"
            and s["variant"] == "majority"
        )
        if s["regime"] == "personalization_sweep" and (
            gamma == 0 or (gamma == 1 and s["variant"] == "self_echo")
        ):
            pure_parity = True
        STRUCTURES[key] = {
            "n": n,
            "regime": s["regime"],
            "variant": s["variant"],
            "gamma": float(gamma) if s["regime"] == "personalization_sweep" else None,
            "k_bridges": s["k_bridges"],
            "bubbles": s["bubbles"],
            "parents": s["parents"],
            "directed_edges_excluding_self": len(directed),
            "self_loops": int(np.trace(cm)),
            "cross_bubble_edges": []
            if s["regime"] == "personalization_sweep"
            else cross,
            "strongly_connected": len(comp) == 1,
            "strongly_connected_components": comp,
            "parity_gf2_rank": gf2_rank(s["parents"]) if pure_parity else None,
        }
    SUBSTRATES[key] = sub
    return sub


def release_substrate(s: dict[str, Any]) -> None:
    SUBSTRATES.pop(condition_id(s), None)
    pyphi.cache.clear_all()


def evaluate_sia(
    sub: pyphi.Substrate, st: tuple[int, ...], subset: list[int] | None = None
) -> dict[str, Any]:
    try:
        with time_guard(True, 10.0):
            sia = sub.sia(st) if subset is None else sub.sia(st, subset=subset)
            rec = sia_record(sia)
        rec["status"] = "computed"
        return rec
    except UnresolvedTie as exc:
        return {
            "status": "unresolved_state_tie",
            "phi_s": None,
            "partition_score": None,
            "tie_candidate_phi_values": sorted({c["phi_s"] for c in exc.candidates}),
            "tie_candidate_partition_scores": sorted(
                {
                    c["partition_score"]
                    for c in exc.candidates
                    if c["partition_score"] is not None
                }
            ),
        }
    except CaseTimeout:
        return {"status": "unresolved_timeout", "phi_s": None, "partition_score": None}


def serialize_complex(c: Any) -> dict[str, Any] | None:
    if c is None:
        return None
    phi = round(float(c.phi), 8) + 0.0
    units = sorted(int(v) for v in c.unit_indices)
    if phi <= PHI_TOL or not units:
        return None
    return {"units": units, "phi": phi}


def compute_complexes(sub: pyphi.Substrate, st: tuple[int, ...]) -> dict[str, Any]:
    try:
        with time_guard(True, 10.0):
            found = sub.complexes(st, parallel=False, progress=False)
            comps = [r for c in found if (r := serialize_complex(c)) is not None]
    except (CaseTimeout, UnresolvedTie) as exc:
        return {
            "complex_status": "unresolved_timeout"
            if isinstance(exc, CaseTimeout)
            else "unresolved_state_tie",
            "complexes": None,
            "maximal_complex": None,
        }
    return {
        "complex_status": "full",
        "complexes": comps,
        "maximal_complex": serialize_complex(found[0])
        if found and serialize_complex(found[0]) is not None
        else {"units": [], "phi": 0.0},
    }


def positive(r: dict[str, Any]) -> bool:
    return r["phi_s"] is not None and r["phi_s"] > PHI_TOL


def identity(r: dict[str, Any]) -> dict[str, Any]:
    return {
        k: r[k] for k in ("n", "regime", "variant", "gamma", "state_label", "formalism")
    }


def evaluate(
    sub: pyphi.Substrate,
    s: dict[str, Any],
    label: str,
    d: int,
    st: tuple[int, ...],
    formalism: str,
) -> dict[str, Any]:
    n = s["n"]
    key = condition_id(s)
    solver = "EXACT" if n == 6 else "UPPER_BOUND"
    with pyphi.config.override(PRESETS[formalism], mip_search=solver):
        pyphi.config.parallel = False
        with escalation_monitor(n) as counts:
            whole = evaluate_sia(sub, st)
            edges = STRUCTURES[key]["directed_edges_excluding_self"]
            phi = whole["phi_s"]
            row: dict[str, Any] = {
                "condition": key,
                "n": n,
                "regime": s["regime"],
                "variant": s["variant"],
                "gamma": float(s["gamma"])
                if s["regime"] == "personalization_sweep"
                else None,
                "k_bridges": s["k_bridges"],
                "d": d,
                "state_label": label,
                "state": list(st),
                "formalism": formalism,
                "mip_search": solver,
                "relation_computation": str(
                    getattr(
                        pyphi.config.relation_computation,
                        "name",
                        pyphi.config.relation_computation,
                    )
                ).upper(),
                **whole,
                "directed_edges_excluding_self": edges,
                "phi_s_per_edge": round(phi / edges, 10) + 0.0
                if phi is not None and edges
                else None,
            }
            subsets = []
            if s["regime"] != "personalization_sweep":
                for name, units in zip(("bubble_A", "bubble_B"), s["bubbles"]):
                    rec = evaluate_sia(sub, st, units)
                    subsets.append(
                        {
                            "candidate": name,
                            "units": units,
                            **{
                                k: v
                                for k, v in rec.items()
                                if k
                                in (
                                    "status",
                                    "phi_s",
                                    "partition_score",
                                    "specified_state_certified",
                                    "tie_candidate_phi_values",
                                    "tie_candidate_partition_scores",
                                )
                            },
                        }
                    )
            row["subsystems"] = subsets
            if n == 6:
                row.update(compute_complexes(sub, st))
            else:
                row.update(
                    {
                        "complex_status": "not_evaluated",
                        "complexes": None,
                        "maximal_complex": None,
                    }
                )
            row["state_tie_escalations"] = counts["calls"]
    return row


REFINEMENT: dict[str, Any] = {}


def refined_value(
    n: int, variant: str, gamma: Fraction, label: str, formalism: str
) -> dict[str, Any]:
    key = f"n{n}/{variant}/gamma={gamma}/{label}/{formalism}"
    if key not in REFINEMENT:
        s = sweep_model(n, variant, gamma)
        sub = build_substrate(s)
        st = next(st for lab, _, st in states_for(n) if lab == label)
        solver = "EXACT" if n == 6 else "UPPER_BOUND"
        with (
            pyphi.config.override(PRESETS[formalism], mip_search=solver),
            escalation_monitor(n),
        ):
            pyphi.config.parallel = False
            rec = evaluate_sia(sub, st)
        REFINEMENT[key] = {
            "gamma": float(gamma),
            "gamma_exact": str(gamma),
            "status": rec["status"],
            "phi_s": rec["phi_s"],
            "partition_score": rec["partition_score"],
        }
        if len(SUBSTRATES) >= 8:
            SUBSTRATES.clear()
            pyphi.cache.clear_all()
    return REFINEMENT[key]


def meets(phi: float | None, baseline: float, criterion: str) -> bool | None:
    if phi is None:
        return None
    if criterion == "below_half":
        return phi < baseline / 2.0
    if criterion == "zero":
        return phi <= PHI_TOL
    raise ValueError(criterion)


def find_threshold(
    curve: list[dict[str, Any]],
    criterion: str,
    grid: dict[Fraction, dict[str, Any]],
) -> dict[str, Any]:
    first = curve[0]
    n, variant = first["n"], first["variant"]
    label, formalism = first["state_label"], first["formalism"]
    base = {
        "n": n,
        "variant": variant,
        "d": first["d"],
        "state_label": label,
        "formalism": formalism,
        "criterion": criterion,
        "baseline_phi_s": first["phi_s"],
    }
    baseline = first["phi_s"]
    if baseline is None or baseline <= PHI_TOL:
        return {**base, "status": "baseline_not_positive"}

    def value(g: Fraction) -> dict[str, Any]:
        if g in grid:
            return grid[g]
        return refined_value(n, variant, g, label, formalism)

    def flag(g: Fraction) -> bool | None:
        return meets(value(g)["phi_s"], baseline, criterion)

    flags = [(g, flag(g)) for g in sorted(grid)]
    base["unresolved_grid_points"] = [float(g) for g, f in flags if f is None]
    crossings = [g for g, f in flags if f is True]
    if not crossings:
        return {**base, "status": "not_reached"}
    hi = crossings[0]
    previous = [g for g, _ in flags if g < hi]
    resolved = [g for g in previous if flag(g) is False]
    if not resolved:
        return {**base, "status": "unresolved"}
    lo = resolved[-1]
    base.update(
        {
            "initial_interval": [float(lo), float(hi)],
            "recovered_at_later_grid_point": any(
                f is False for g, f in flags if g > hi
            ),
        }
    )
    trace = []
    status = "bracketed"
    for _ in range(BISECTION_STEPS[n]):
        mid = (lo + hi) / 2
        f = flag(mid)
        v = value(mid)
        trace.append({"gamma": float(mid), "phi_s": v["phi_s"], "status": v["status"]})
        if f is None:
            status = "unresolved_refinement"
            break
        if f:
            hi = mid
        else:
            lo = mid
    return {
        **base,
        "status": status,
        "gamma_lower": float(lo),
        "gamma_upper": float(hi),
        "gamma_lower_exact": str(lo),
        "gamma_upper_exact": str(hi),
        "gamma_star": float((lo + hi) / 2),
        "bracket_width": float(hi - lo),
        "phi_lower": value(lo)["phi_s"],
        "phi_upper": value(hi)["phi_s"],
        "bisection_trace": trace,
    }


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


def run() -> dict[str, Any]:
    installed = provenance_commit()
    if installed is not None and installed not in (PYPHI_COMMIT, "4abcfc99e42f031baabc8cd5a02ba70f744b9402", "00b5adaf4f7520ea19333448cc9076f7f73bf366"):
        raise RuntimeError(f"Expected PyPhi commit {PYPHI_COMMIT} or 4abcfc99e42f031baabc8cd5a02ba70f744b9402 or 00b5adaf4f7520ea19333448cc9076f7f73bf366, found {installed}")
    STRUCTURES.clear()
    SUBSTRATES.clear()
    REFINEMENT.clear()
    rows: list[dict[str, Any]] = []
    thresholds: list[dict[str, Any]] = []
    with warnings.catch_warnings(record=True) as ws:
        warnings.simplefilter("always")
        for n in NS:
            for s in conditions(n):
                sub = build_substrate(s)
                duplicate_baseline = (
                    s["regime"] == "personalization_sweep"
                    and s["variant"] == "homophilous_majority"
                    and s["gamma"] == 0
                )
                for formalism in formalisms_for(n):
                    for label, d, st in states_for(n):
                        if duplicate_baseline:
                            source = next(
                                r
                                for r in rows
                                if r["n"] == n
                                and r["regime"] == "personalization_sweep"
                                and r["variant"] == "self_echo"
                                and r["gamma"] == 0.0
                                and r["state_label"] == label
                                and r["formalism"] == formalism
                            )
                            copied = copy.deepcopy(source)
                            copied["condition"] = condition_id(s)
                            copied["variant"] = s["variant"]
                            copied["reused_from"] = source["condition"]
                            rows.append(copied)
                        else:
                            rows.append(evaluate(sub, s, label, d, st, formalism))
                release_substrate(s)
            gc.collect()

        for n in NS:
            for formalism in formalisms_for(n):
                for variant in ("self_echo", "homophilous_majority"):
                    for label, _, _ in states_for(n):
                        curve = [
                            r
                            for r in rows
                            if r["n"] == n
                            and r["formalism"] == formalism
                            and r["regime"] == "personalization_sweep"
                            and r["variant"] == variant
                            and r["state_label"] == label
                        ]
                        assert len(curve) == len(GAMMAS)
                        grid = {g: dict(r) for g, r in zip(GAMMAS, curve)}
                        criteria = ["below_half"]
                        if curve[0]["d"] > 0:
                            criteria.append("zero")
                        for criterion in criteria:
                            thresholds.append(find_threshold(curve, criterion, grid))
        warning_messages = sorted({f"{w.category.__name__}: {w.message}" for w in ws})

    disagreement = []
    max_formalism_diff = 0.0
    index = {(r["condition"], r["state_label"], r["formalism"]): r for r in rows}
    for r in rows:
        if r["n"] == 6 and r["formalism"] == "IIT_4_0_2026":
            other = index[(r["condition"], r["state_label"], "IIT_4_0_2023")]
            if r["phi_s"] is not None and other["phi_s"] is not None:
                max_formalism_diff = max(
                    max_formalism_diff, abs(r["phi_s"] - other["phi_s"])
                )
                if positive(r) != positive(other):
                    disagreement.append(identity(r))

    comparison = []
    for n in NS:
        for formalism in formalisms_for(n):
            for label, d, _ in states_for(n):

                def get(regime: str, variant: str) -> dict[str, Any]:
                    return next(
                        r
                        for r in rows
                        if r["n"] == n
                        and r["formalism"] == formalism
                        and r["state_label"] == label
                        and r["regime"] == regime
                        and r["variant"] == variant
                    )

                for k in (1, 2):
                    one = get("serendipity_injection_oneway", f"k{k}")
                    rec = get("serendipity_injection_reciprocal", f"k{k}")
                    comparison.append(
                        {
                            "n": n,
                            "formalism": formalism,
                            "d": d,
                            "state_label": label,
                            "k_bridges": k,
                            "oneway_phi_s": one["phi_s"],
                            "reciprocal_phi_s": rec["phi_s"],
                            "reciprocal_partition_score": rec["partition_score"],
                            "phi_s_gain": round(rec["phi_s"] - one["phi_s"], 8) + 0.0
                            if rec["phi_s"] is not None and one["phi_s"] is not None
                            else None,
                        }
                    )

    relation = pyphi.config.relation_computation
    return {
        "study": STUDY,
        "pyphi_version": pyphi.__version__,
        "pyphi_commit": installed or PYPHI_COMMIT,
        "formalism": "IIT_4_0_2026",
        "comparison_formalism": "IIT_4_0_2023",
        "formalisms": {f"n{n}": formalisms_for(n) for n in NS},
        "mip_search": {f"n{n}": "EXACT" if n == 6 else "UPPER_BOUND" for n in NS},
        "relation_computation": str(getattr(relation, "name", relation)).upper(),
        "epsilon": EPS,
        "gammas": [float(g) for g in GAMMAS],
        "regimes": list(REGIMES),
        "edge_definition": "directed connections between distinct units; self-loops excluded",
        "state_coverage": "three selected states at each size; not the full state space",
        "complex_scope": "n = 6 only; exhaustive search; larger systems report direct bubble subsystem values",
        "normalization": dict(NORMALIZATION),
        "threshold_method": {
            "bisection_steps": {f"n{n}": BISECTION_STEPS[n] for n in NS},
            "below_half": "first sampled crossing to whole-system phi_s strictly below one half of the same curve at gamma = 0",
            "zero": "first sampled crossing to whole-system phi_s <= 1e-9 in a dissent state",
            "interpretation": "numerical brackets; each crossing within an interval is located by assuming one crossing there",
        },
        "headlines": {
            "n_evaluations": len(rows),
            "computed": sum(r["status"] == "computed" for r in rows),
            "positive": sum(positive(r) for r in rows),
            "unresolved": [identity(r) for r in rows if r["status"] != "computed"],
            "unresolved_subsystems": sum(
                g["status"] != "computed" for r in rows for g in r["subsystems"]
            ),
            "unresolved_complexes": [
                identity(r)
                for r in rows
                if r["complex_status"] not in ("full", "not_evaluated")
            ],
            "n_subsystem_evaluations": sum(len(r["subsystems"]) for r in rows),
            "n_refinement_evaluations": len(REFINEMENT),
            "n_reused_identical_baselines": sum("reused_from" in r for r in rows),
            "formalism_positive_zero_disagreements": disagreement,
            "formalism_max_abs_phi_s_difference": round(max_formalism_diff, 8) + 0.0,
        },
        "thresholds": thresholds,
        "serendipity_comparison": comparison,
        "structure": STRUCTURES,
        "rows": rows,
        "refinement": {k: REFINEMENT[k] for k in sorted(REFINEMENT)},
        "warnings": warning_messages,
    }


def main() -> int:
    start = time.perf_counter()
    res = run()
    out = Path(sys.argv[1]) if len(sys.argv) > 1 else HERE / "results" / "summary.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(res, indent=2, allow_nan=False) + "\n", encoding="utf-8")
    print(f"Wrote {out} in {time.perf_counter() - start:.2f} s")
    return 0


if __name__ == "__main__":
    sys.exit(main())
