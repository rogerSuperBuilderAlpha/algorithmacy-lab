#!/usr/bin/env python3
"""Condorcet independence, groupthink, and reciprocal Möbius deliberation in jury decisions, using PyPhi 2.0."""

from __future__ import annotations

import copy
import gc
import inspect
import json
import math
import os
import signal
import subprocess
import sys
import time
import warnings
from contextlib import contextmanager
from fractions import Fraction as F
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

pyphi.config.progress_bars = False
pyphi.config.parallel = False

sys.dont_write_bytecode = True


class UnresolvedTie(RuntimeError):
    def __init__(self, candidates: list[dict[str, Any]]):
        super().__init__("Large-system specified-state tie requires composition")
        self.candidates = candidates


class CaseTimeout(BaseException):
    """Interrupt a slow case within the single process."""


@contextmanager
def case_guard(n: int, seconds: float = 4.0):
    original = iit4._escalate_state_tie_to_composition
    counts = {"calls": 0}

    def monitored(system: Any, states: dict, *args: Any, **kwargs: Any):
        counts["calls"] += 1
        if n <= 9:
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

    def on_alarm(signum: int, frame: Any) -> None:
        raise CaseTimeout()

    old_handler = signal.signal(signal.SIGALRM, on_alarm)
    iit4._escalate_state_tie_to_composition = monitored
    signal.setitimer(signal.ITIMER_REAL, seconds)
    try:
        yield counts
    finally:
        signal.setitimer(signal.ITIMER_REAL, 0)
        signal.signal(signal.SIGALRM, old_handler)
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


def unresolved_record(status: str, candidates: list[dict[str, Any]]) -> dict[str, Any]:
    return {
        "status": status,
        "phi_s": None,
        "partition_score": None,
        "null_partition": None,
        "cut_connections": None,
        "partition_parts": None,
        "specified_state_certified": None,
        "certified_or_exhaustive": False,
        "specified_state_tie": True if status == "unresolved_state_tie" else None,
        "null_reasons": [],
        "pre_escalation_phi_values": sorted({c["phi_s"] for c in candidates}),
        "pre_escalation_partition_scores": sorted(
            {
                c["partition_score"]
                for c in candidates
                if c["partition_score"] is not None
            }
        ),
        "pre_escalation_candidates": candidates,
    }


def serialize_complex(c: Any) -> dict[str, Any] | None:
    if c is None:
        return None
    phi = round(float(c.phi), 8) + 0.0
    units = sorted(int(v) for v in c.unit_indices)
    if phi <= PHI_TOL or not units:
        return None
    return {"units": units, "phi": phi}


def sccs(parents: list[list[int]]) -> list[list[int]]:
    n = len(parents)
    reach = []
    for start in range(n):
        seen = {start}
        stack = [start]
        while stack:
            u = stack.pop()
            for p in parents[u]:
                if p not in seen:
                    seen.add(p)
                    stack.append(p)
        reach.append(seen)
    comps = []
    visited = set()
    for u in range(n):
        if u not in visited:
            comps.append([v for v in range(n) if v in reach[u] and u in reach[v]])
            visited.update(comps[-1])
    return comps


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


NS = (6, 12, 16)
EPS = F(1, 20)
PERSISTENCE = F(19, 20)
PHI_TOL = 1e-9
PYPHI_COMMIT = "404a74b810f2932712740ac0c82c6d6b4fb93b7a"
PRESETS = {"IIT_4_0_2026": pyphi.iit4_2026, "IIT_4_0_2023": pyphi.iit4_2023}
HERE = Path(__file__).resolve().parent
REGIMES = (
    "condorcet_independent_jurors",
    "conformist_groupthink_jury",
    "oneway_foreperson_jury",
    "mobius_deliberative_jury",
    "hybrid_signal_plus_mobius",
)
ALPHAS = (F(0), F(1, 4), F(1, 2), F(3, 4), F(1))
# (condition, regime, individual accuracy, hybrid weight)
CONDITIONS = (
    ("condorcet_p70", REGIMES[0], F(7, 10), None),
    ("condorcet_p85", REGIMES[0], F(17, 20), None),
    ("groupthink", REGIMES[1], None, None),
    ("foreperson_p85", REGIMES[2], F(17, 20), None),
    ("mobius", REGIMES[3], None, None),
    ("hybrid_a000", REGIMES[4], F(17, 20), F(0)),
    ("hybrid_a025", REGIMES[4], F(17, 20), F(1, 4)),
    ("hybrid_a050", REGIMES[4], F(17, 20), F(1, 2)),
    ("hybrid_a075", REGIMES[4], F(17, 20), F(3, 4)),
    ("hybrid_a100", REGIMES[4], F(17, 20), F(1)),
    # Supplementary controls, excluded from the primary Pareto frontiers.
    ("foreperson_p70", REGIMES[2], F(7, 10), None),
    ("mobius_persistent_signal", "mobius_persistent_signal_control", None, None),
)


def jurors(n: int) -> list[int]:
    return list(range(1, n))


def representatives(n: int) -> list[int]:
    m = n - 1
    return [1, 1 + m // 2]


def peer_ring(n: int) -> dict[int, list[int]]:
    group = jurors(n)
    m = len(group)
    return {
        u: sorted({u, group[(i + 1) % m], group[(i + m // 2) % m]})
        for i, u in enumerate(group)
    }


def noisy(bit: int, reliability: F = 1 - EPS) -> F:
    return reliability if bit else 1 - reliability


def probability_one(n: int, condition: str, u: int, x: Any) -> F:
    _, regime, p, alpha = next(c for c in CONDITIONS if c[0] == condition)
    if regime == "hybrid_signal_plus_mobius":
        c0 = probability_one(n, "condorcet_p85", u, x)
        c1 = probability_one(n, "mobius", u, x)
        return (1 - alpha) * c0 + alpha * c1
    if regime in ("mobius_deliberative_jury", "mobius_persistent_signal_control"):
        if regime == "mobius_persistent_signal_control" and u == 0:
            disagreements = sum(int(x[j]) != int(x[0]) for j in representatives(n))
            keep = PERSISTENCE - F(1, 20) * disagreements
            return keep if x[0] else 1 - keep
        if u == 0:
            ps = [0] + representatives(n)
        else:
            ps = [0] + peer_ring(n)[u]
        return noisy(sum(int(x[j]) for j in ps) % 2)
    if u == 0:
        return noisy(int(x[0]), PERSISTENCE)
    if regime == "condorcet_independent_jurors":
        return noisy(int(x[0]), p)
    if regime == "conformist_groupthink_jury":
        m = n - 1
        previous = 1 + (u - 2) % m
        following = 1 + u % m
        return noisy(int(int(x[0]) + int(x[previous]) + int(x[following]) >= 2))
    if regime == "oneway_foreperson_jury":
        source = 0 if u == 1 else 1
        return noisy(int(x[source]), p)
    raise ValueError(condition)


def declared_parents(n: int, condition: str) -> list[list[int]]:
    _, regime, _, alpha = next(c for c in CONDITIONS if c[0] == condition)
    m = n - 1
    if regime == "hybrid_signal_plus_mobius":
        c0 = declared_parents(n, "condorcet_p85")
        c1 = declared_parents(n, "mobius")
        return [sorted(set(a) | set(b)) for a, b in zip(c0, c1, strict=True)]
    out = [[0]]
    if regime in ("mobius_deliberative_jury", "mobius_persistent_signal_control"):
        out[0] = sorted([0] + representatives(n))
    ring = peer_ring(n)
    for i in range(m):
        u = i + 1
        if regime == "condorcet_independent_jurors":
            out.append([0])
        elif regime == "conformist_groupthink_jury":
            out.append(sorted([0, 1 + (i - 1) % m, 1 + (i + 1) % m]))
        elif regime == "oneway_foreperson_jury":
            out.append([0] if u == 1 else [1])
        elif regime in ("mobius_deliberative_jury", "mobius_persistent_signal_control"):
            out.append(sorted([0] + ring[u]))
        else:
            raise ValueError(condition)
    return out


def model(n: int, condition: str) -> dict[str, Any]:
    _, regime, p, alpha = next(c for c in CONDITIONS if c[0] == condition)
    parents = []
    tables = []
    for u, ps in enumerate(declared_parents(n, condition)):
        table: dict[int, F] = {}
        for bits in np.ndindex((2,) * len(ps)):
            x = [0] * n
            for parent, bit in zip(ps, bits, strict=True):
                x[parent] = int(bit)
            table[sum(int(b) << k for k, b in enumerate(bits))] = probability_one(
                n, condition, u, x
            )
        active = []
        for k, parent in enumerate(ps):
            if any(
                table[mask] != table[mask ^ (1 << k)]
                for mask in table
                if not (mask >> k) & 1
            ):
                active.append(parent)
        reduced: dict[int, F] = {}
        for bits in np.ndindex((2,) * len(active)):
            x = [0] * n
            for parent, bit in zip(active, bits, strict=True):
                x[parent] = int(bit)
            reduced[sum(int(b) << k for k, b in enumerate(bits))] = probability_one(
                n, condition, u, x
            )
        parents.append(active)
        tables.append(reduced)
    components = sccs(parents)
    return {
        "n": n,
        "condition": condition,
        "regime": regime,
        "p": None if p is None else float(p),
        "alpha": None if alpha is None else float(alpha),
        "parents": parents,
        "directed_edges_excluding_self": sum(
            parent != u for u, ps in enumerate(parents) for parent in ps
        ),
        "strongly_connected": len(components) == 1,
        "strongly_connected_components": components,
        "_tables": tables,
    }


def lookup(s: dict[str, Any], u: int, st: tuple[int, ...]) -> F:
    mask = sum(int(st[p]) << k for k, p in enumerate(s["parents"][u]))
    return s["_tables"][u][mask]


def build_substrate(s: dict[str, Any]) -> pyphi.Substrate:
    n = s["n"]
    factors = []
    for u, ps in enumerate(s["parents"]):
        arr = np.empty((2,) * len(ps) + (2,), dtype=np.float64)
        for bits in np.ndindex((2,) * len(ps)):
            p1 = float(s["_tables"][u][sum(int(b) << k for k, b in enumerate(bits))])
            arr[bits] = (1.0 - p1, p1)
        factors.append(arr)
    sub = pyphi.Substrate(pyphi.FactoredTPM.from_factors(factors, s["parents"]))
    declared = np.zeros((n, n), dtype=int)
    for u, ps in enumerate(s["parents"]):
        for p in ps:
            declared[p, u] = 1
    assert np.array_equal(np.asarray(sub.cm, dtype=int), declared), (
        s["condition"],
        n,
        sub.cm,
        declared,
    )
    return sub


def states_for(n: int) -> list[tuple[str, int, tuple[int, ...]]]:
    consensus = tuple([0] * n)
    dissent = [0] * n
    dissent[1] = 1
    return [("consensus", 0, consensus), ("single_juror_dissent", 1, tuple(dissent))]


def vote_distribution(correct: list[F]) -> list[F]:
    dist = [F(1)]
    for q in correct:
        nxt = [F(0)] * (len(dist) + 1)
        for k, mass in enumerate(dist):
            nxt[k] += mass * (1 - q)
            nxt[k + 1] += mass * q
        dist = nxt
    assert sum(dist) == 1
    return dist


def accuracy(s: dict[str, Any], st: tuple[int, ...]) -> dict[str, Any]:
    n = s["n"]
    truth = st[0]
    probs = [lookup(s, u, st) for u in range(n)]
    correct = [q if truth == 1 else 1 - q for q in probs]
    dist = vote_distribution(correct[1:])
    m = n - 1
    assert m % 2 == 1
    threshold = m // 2 + 1
    acc = sum(dist[threshold:], F(0))
    mean = sum(correct[1:], F(0)) / m
    # Independent jurors give a product distribution. Enumerate n = 6 as a check.
    if n == 6:
        brute = F(0)
        for bits in np.ndindex((2,) * m):
            mass = F(1)
            right = 0
            for bit, q in zip(bits, probs[1:], strict=True):
                mass *= q if bit else 1 - q
                right += int(bit == truth)
            if right >= threshold:
                brute += mass
        assert brute == acc
    return {
        "accuracy": round(float(acc), 10),
        "accuracy_exact": str(acc),
        "mean_juror_accuracy": round(float(mean), 10),
        "next_signal_persistence": round(float(correct[0]), 10),
        "accuracy_vs_next_signal": round(
            float(acc * correct[0] + (1 - acc) * (1 - correct[0])), 10
        ),
        "correct_vote_distribution_exact": [str(v) for v in dist],
        "next_probability_one": [round(float(q), 10) for q in probs],
    }


SUPPLEMENTARY = {"foreperson_p70", "mobius_persistent_signal"}


def all_states(n: int) -> list[tuple[str, int, tuple[int, ...], bool]]:
    out = [(label, d, st, True) for label, d, st in states_for(n)]
    other = [0] * n
    other[2] = 1
    out.append(("other_juror_dissent", 1, tuple(other), False))
    out.append(("collective_error", n - 1, tuple([0] + [1] * (n - 1)), False))
    return out


def relation_name() -> str:
    relation = pyphi.config.relation_computation
    return str(getattr(relation, "name", relation)).upper()


def restricted_complex_record(
    sub: pyphi.Substrate,
    s: dict[str, Any],
    st: tuple[int, ...],
    whole: dict[str, Any],
) -> dict[str, Any]:
    """Compare a fixed set of large-system candidates, using ties as bounds."""
    from pyphi.exceptions import StateUnreachableError

    n = s["n"]
    groups: set[tuple[int, ...]] = {
        tuple(range(n)),
        tuple(range(1, n)),
        tuple([0] + representatives(n)),
        tuple([0] + peer_ring(n)[1]),
        tuple(peer_ring(n)[1]),
    }
    groups.update(tuple(c) for c in s["strongly_connected_components"])
    groups.update((u,) for u in range(n))
    candidates = sorted(groups, key=lambda g: (-len(g), g))
    values: list[dict[str, Any]] = []
    bounded: list[dict[str, Any]] = []
    failure = None
    try:
        for c in candidates:
            try:
                if len(c) == n:
                    if whole["status"] == "unresolved_state_tie":
                        raise UnresolvedTie(whole.get("pre_escalation_candidates", []))
                    if whole["status"] != "computed":
                        raise CaseTimeout()
                    phi = float(whole["phi_s"])
                else:
                    with case_guard(n, 3.0):
                        phi = round(float(sub.sia(st, subset=list(c)).phi), 8) + 0.0
            except StateUnreachableError:
                continue
            except UnresolvedTie as exc:
                tied = [float(x["phi_s"]) for x in exc.candidates]
                bounded.append(
                    {
                        "units": list(c),
                        "phi_upper_bound": max(tied) if tied else None,
                    }
                )
                continue
            if phi > PHI_TOL:
                values.append({"units": list(c), "phi": phi})
    except CaseTimeout:
        failure = "unresolved_timeout"

    values.sort(key=lambda c: (-c["phi"], -len(c["units"]), c["units"]))
    best = values[0]["phi"] if values else 0.0
    if failure is None and any(
        t["phi_upper_bound"] is None
        or (t["phi_upper_bound"] >= best - PHI_TOL and t["phi_upper_bound"] > PHI_TOL)
        for t in bounded
    ):
        failure = "unresolved_state_tie"
    winners = [c for c in values if abs(c["phi"] - best) <= PHI_TOL]
    winner = winners[0] if winners else {"units": [], "phi": 0.0}
    return {
        "complex_status": failure or "restricted",
        "complex_method": "restricted_candidates",
        "complex_candidate_count": len(candidates),
        "complex_size": None if failure else len(winner["units"]),
        "complex_units": None if failure else winner["units"],
        "complex_phi": None if failure else winner["phi"],
        "complex_tied_winners": [c["units"] for c in winners]
        if not failure and len(winners) > 1
        else [],
        "complex_bounded_candidates": bounded,
    }


def complex_record(
    sub: pyphi.Substrate,
    s: dict[str, Any],
    st: tuple[int, ...],
    whole: dict[str, Any],
) -> dict[str, Any]:
    n = s["n"]
    if n > 6:
        return restricted_complex_record(sub, s, st, whole)
    with case_guard(n, 10.0):
        try:
            found = sub.complexes(st, parallel=False, progress=False)
            positive_complexes = [
                r for c in found if (r := serialize_complex(c)) is not None
            ]
        except (CaseTimeout, UnresolvedTie) as exc:
            return {
                "complex_status": "unresolved_timeout"
                if isinstance(exc, CaseTimeout)
                else "unresolved_state_tie",
                "complex_method": "exhaustive",
                "complex_size": None,
                "complex_units": None,
                "complex_phi": None,
            }
    positive_complexes.sort(key=lambda c: (-c["phi"], -len(c["units"]), c["units"]))
    mc = positive_complexes[0] if positive_complexes else {"units": [], "phi": 0.0}
    return {
        "complex_status": "computed",
        "complex_method": "exhaustive",
        "complex_candidate_count": None,
        "complex_size": len(mc["units"]),
        "complex_units": mc["units"],
        "complex_phi": mc["phi"],
    }


def evaluate(
    sub: pyphi.Substrate,
    s: dict[str, Any],
    label: str,
    d: int,
    st: tuple[int, ...],
    primary_state: bool,
    formalism: str,
) -> dict[str, Any]:
    n = s["n"]
    solver = "EXACT" if n == 6 else "UPPER_BOUND"
    row: dict[str, Any] = {
        "n": n,
        "condition": s["condition"],
        "regime": s["regime"],
        "p": s["p"],
        "alpha": s["alpha"],
        "supplementary_control": s["condition"] in SUPPLEMENTARY,
        "primary_state": primary_state,
        "d": d,
        "state_label": label,
        "state": list(st),
        "formalism": formalism,
        "mip_search": solver,
        **accuracy(s, st),
    }
    with pyphi.config.override(PRESETS[formalism], mip_search=solver):
        pyphi.config.parallel = False
        row["relation_computation"] = relation_name()
        with case_guard(n, 5.0 if n == 6 else 3.0) as counts:
            try:
                sia = sub.sia(st)
            except UnresolvedTie as exc:
                row.update(unresolved_record("unresolved_state_tie", exc.candidates))
            except CaseTimeout:
                row.update(unresolved_record("unresolved_timeout", []))
            else:
                row["status"] = "computed"
                row.update(sia_record(sia))
            row["state_tie_escalations"] = counts["calls"]
        row.update(complex_record(sub, s, st, row))
    return row


def identity(r: dict[str, Any]) -> dict[str, Any]:
    return {k: r[k] for k in ("n", "condition", "state_label", "formalism")}


def frontier(group: list[dict[str, Any]]) -> dict[str, Any]:
    valid = [r for r in group if r["phi_s"] is not None]

    def point(r: dict[str, Any]) -> tuple[F, float]:
        return F(r["accuracy_exact"]), float(r["phi_s"])

    def dominates(a: dict[str, Any], b: dict[str, Any]) -> bool:
        aa, ap = point(a)
        ba, bp = point(b)
        same_phi = abs(ap - bp) <= PHI_TOL
        at_least = aa >= ba and (ap >= bp or same_phi)
        strictly = aa > ba or (ap > bp and not same_phi)
        return at_least and strictly

    kept = []
    dominated = []
    for r in valid:
        by = [o["condition"] for o in valid if o is not r and dominates(o, r)]
        if by:
            dominated.append({"condition": r["condition"], "dominated_by": by})
        else:
            kept.append(
                {
                    k: r[k]
                    for k in (
                        "condition",
                        "regime",
                        "p",
                        "alpha",
                        "accuracy",
                        "accuracy_exact",
                        "phi_s",
                        "partition_score",
                        "complex_size",
                    )
                }
            )
    kept.sort(key=lambda r: (r["accuracy"], r["phi_s"], r["condition"]))
    return {
        "frontier": kept,
        "dominated": dominated,
        "unresolved": [r["condition"] for r in group if r["phi_s"] is None],
    }


def check_models(models: dict[str, dict[str, Any]], n: int) -> dict[str, int]:
    checks = {"endpoint_tables": 0, "condorcet_binomial": 0}
    for hybrid, endpoint in (
        ("hybrid_a000", "condorcet_p85"),
        ("hybrid_a100", "mobius"),
    ):
        assert models[hybrid]["parents"] == models[endpoint]["parents"]
        assert models[hybrid]["_tables"] == models[endpoint]["_tables"]
        checks["endpoint_tables"] += 1
    m = n - 1
    for c, regime, p, alpha in CONDITIONS:
        s = models[c]
        if regime == "condorcet_independent_jurors":
            assert s["parents"][1:] == [[0]] * m
            binom = sum(
                F(math.comb(m, k)) * p**k * (1 - p) ** (m - k)
                for k in range(m // 2 + 1, m + 1)
            )
            for _, _, st, _ in all_states(n):
                assert F(accuracy(s, st)["accuracy_exact"]) == binom
                checks["condorcet_binomial"] += 1
        if regime == "mobius_deliberative_jury":
            for u, ps in peer_ring(n).items():
                assert len(ps) == 3 and set(ps).issubset(s["parents"][u])
                assert 0 in s["parents"][u]
            assert s["strongly_connected"]
    return checks


def run() -> dict[str, Any]:
    installed = provenance_commit()
    if installed is not None and installed not in (PYPHI_COMMIT, "4abcfc99e42f031baabc8cd5a02ba70f744b9402", "00b5adaf4f7520ea19333448cc9076f7f73bf366"):
        raise RuntimeError(f"Expected PyPhi commit {PYPHI_COMMIT} or 4abcfc99e42f031baabc8cd5a02ba70f744b9402 or 00b5adaf4f7520ea19333448cc9076f7f73bf366, found {installed}")
    rows: list[dict[str, Any]] = []
    structures = []
    checks = []
    with warnings.catch_warnings(record=True) as ws:
        warnings.simplefilter("always")
        for n in NS:
            models = {c[0]: model(n, c[0]) for c in CONDITIONS}
            checks.append({"n": n, **check_models(models, n)})
            evaluated: dict[tuple[Any, ...], dict[str, Any]] = {}
            signatures = {
                name: (
                    tuple(tuple(ps) for ps in s["parents"]),
                    tuple(tuple(t.items()) for t in s["_tables"]),
                )
                for name, s in models.items()
            }
            for condition, *_ in CONDITIONS:
                s = models[condition]
                structures.append({k: v for k, v in s.items() if k != "_tables"})
                pyphi.cache.clear_all()
                sub = build_substrate(s)
                alpha = next(c[3] for c in CONDITIONS if c[0] == condition)
                for formalism in PRESETS:
                    # IIT 4.0 (2023) repeats the two primary states for every main condition.
                    for label, d, st, primary_state in all_states(n):
                        if condition in SUPPLEMENTARY and not primary_state:
                            continue
                        if formalism == "IIT_4_0_2023" and (
                            not primary_state or (n > 6 and condition in SUPPLEMENTARY)
                        ):
                            continue
                        key = (signatures[condition], st, formalism)
                        if key in evaluated:
                            # Identical transition tables give identical integration.
                            previous = evaluated[key]
                            row = copy.deepcopy(previous)
                            for field in (
                                "condition",
                                "regime",
                                "p",
                                "alpha",
                                "supplementary_control",
                            ):
                                row[field] = (
                                    condition in SUPPLEMENTARY
                                    if field == "supplementary_control"
                                    else s[field]
                                )
                            row.pop("global_mixture_accuracy_comparison", None)
                            row["reused_from"] = previous["condition"]
                        else:
                            row = evaluate(
                                sub, s, label, d, st, primary_state, formalism
                            )
                            row["reused_from"] = None
                            evaluated[key] = copy.deepcopy(row)
                        if alpha is not None:
                            c0 = F(
                                accuracy(models["condorcet_p85"], st)["accuracy_exact"]
                            )
                            c1 = F(accuracy(models["mobius"], st)["accuracy_exact"])
                            row["global_mixture_accuracy_comparison"] = round(
                                float((1 - alpha) * c0 + alpha * c1), 10
                            )
                        rows.append(row)
                    pyphi.cache.clear_all()
                gc.collect()
        warning_messages = sorted({f"{w.category.__name__}: {w.message}" for w in ws})

    idx = {(r["n"], r["condition"], r["state_label"], r["formalism"]): r for r in rows}
    endpoint_mismatches = []
    for r in rows:
        endpoint = {"hybrid_a000": "condorcet_p85", "hybrid_a100": "mobius"}.get(
            r["condition"]
        )
        if endpoint:
            other = idx[(r["n"], endpoint, r["state_label"], r["formalism"])]
            for k in ("phi_s", "partition_score", "complex_size", "accuracy_exact"):
                if r[k] != other[k]:
                    endpoint_mismatches.append({**identity(r), "field": k})

    pareto = []
    comparison = []
    for n in NS:
        for formalism in PRESETS:
            for label, d, _, primary_state in all_states(n):
                group = [
                    r
                    for r in rows
                    if r["n"] == n
                    and r["formalism"] == formalism
                    and r["state_label"] == label
                ]
                if not group:
                    continue
                main_group = [r for r in group if not r["supplementary_control"]]
                hybrid = [
                    r for r in main_group if r["regime"] == "hybrid_signal_plus_mobius"
                ]
                pareto.append(
                    {
                        "n": n,
                        "formalism": formalism,
                        "d": d,
                        "state_label": label,
                        "primary_state": primary_state,
                        "all_regimes": frontier(main_group),
                        "hybrid_only": frontier(hybrid),
                    }
                )
                comparison.append(
                    {
                        "n": n,
                        "formalism": formalism,
                        "d": d,
                        "state_label": label,
                        "primary_state": primary_state,
                        "results": [
                            {
                                k: r[k]
                                for k in (
                                    "condition",
                                    "status",
                                    "accuracy",
                                    "phi_s",
                                    "partition_score",
                                    "complex_size",
                                    "complex_units",
                                )
                            }
                            for r in group
                        ],
                    }
                )

    disagreements = []
    for r in rows:
        if r["formalism"] != "IIT_4_0_2026":
            continue
        other = idx.get((r["n"], r["condition"], r["state_label"], "IIT_4_0_2023"))
        if other is not None and r["phi_s"] is not None and other["phi_s"] is not None:
            if (r["phi_s"] > PHI_TOL) != (other["phi_s"] > PHI_TOL):
                disagreements.append(identity(r))

    return {
        "study": HERE.name,
        "pyphi_version": pyphi.__version__,
        "pyphi_commit": installed or PYPHI_COMMIT,
        "formalism": "IIT_4_0_2026",
        "comparison_formalism": "IIT_4_0_2023",
        "formalisms": {f"n{n}": list(PRESETS) for n in NS},
        "mip_search": {f"n{n}": "EXACT" if n == 6 else "UPPER_BOUND" for n in NS},
        "relation_computation": rows[0]["relation_computation"],
        "epsilon": float(EPS),
        "signal_baseline_persistence": float(PERSISTENCE),
        "regimes": list(REGIMES),
        "alphas": [float(a) for a in ALPHAS],
        "accuracy_definition": "Exact probability that a strict majority of the n - 1 jurors after one synchronous step matches the signal S before that step; S does not vote.",
        "hybrid_definition": "Each unit independently blends its two transition probabilities; units update conditionally independently given the current state.",
        "pareto_definition": "Maximize exact majority accuracy and whole-system phi_s; separate frontier for each size, formalism, and state; supplementary controls excluded.",
        "complex_scope": "Exhaustive complexes at n = 6. At n = 12 and 16, the highest phi among restricted candidates: whole system, all jurors, signal with its two representatives, three juror inputs of juror 1 (alone and together with the signal), strongly connected components, and singletons. Tied candidates use their pre-escalation phi as a bound. Equal winners select the larger set. complex_size = 0 when no positive complex is found.",
        "state_coverage": "Four selected states at each size; not the full state space.",
        "edge_definition": "Directed connections between distinct units; self-loops excluded.",
        "headlines": {
            "n_evaluations": len(rows),
            "computed": sum(r["status"] == "computed" for r in rows),
            "unresolved": [identity(r) for r in rows if r["status"] != "computed"],
            "unresolved_complexes": [
                identity(r) for r in rows if r["complex_size"] is None
            ],
            "formalism_positive_zero_disagreements": disagreements,
            "endpoint_mismatches": endpoint_mismatches,
            "checks": checks,
            "pareto": pareto,
            "comparison": comparison,
        },
        "structure": structures,
        "rows": rows,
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
