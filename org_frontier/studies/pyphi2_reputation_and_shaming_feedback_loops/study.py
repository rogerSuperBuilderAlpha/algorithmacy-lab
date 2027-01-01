#!/usr/bin/env python3
"""PyPhi 2.0 study: algorithmic reputation scoring and public shaming.

Compares direct peer trust, one-way public shaming, a right of reply, and
fast, slow, and majority-based reputation ledgers.
"""

from __future__ import annotations

import gc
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
for _var in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ[_var] = "1"

import numpy as np
import pyphi
from pyphi.formalism import iit4

pyphi.config.progress_bars = False
pyphi.config.parallel = False

STUDY = "pyphi2_reputation_and_shaming_feedback_loops"
HERE = Path(__file__).resolve().parent
NS = (6, 12, 16)
EPS = Fraction(1, 20)
PHI_TOL = 1e-9
COMPLEX_DONE = ("computed", "restricted")
PYPHI_COMMIT = "404a74b810f2932712740ac0c82c6d6b4fb93b7a"
TARGET = 0
OBSERVERS = (1, 2, 3)
DIRECT = "direct_peer_trust_mobius"
ONEWAY = "oneway_shaming_pileon"
REPLY = "reciprocal_right_of_reply"
FAST = "reputation_ledger_fast_forgiveness"
SCAR = "reputation_ledger_permanent_scar"
REGIMES = (DIRECT, ONEWAY, REPLY, FAST, SCAR)
CONDITIONS = (
    (DIRECT, "parity"),
    (ONEWAY, "parity"),
    (ONEWAY, "majority"),
    (REPLY, "parity"),
    (REPLY, "majority"),
    (FAST, "parity"),
    (SCAR, "slow_inertia"),
    (SCAR, "majority_lockout"),
)
FLIPS = {
    "consensus": (),
    "target_dissent": (0,),
    "observer_dissent": (1,),
    "paired_dissent": (0, 1),
}
PRESETS = {"IIT_4_0_2026": pyphi.iit4_2026, "IIT_4_0_2023": pyphi.iit4_2023}


def ring(nodes: list[int]) -> dict[int, list[int]]:
    k = len(nodes)
    return {
        u: [u, nodes[(i + 1) % k], nodes[(i + k // 2) % k]]
        for i, u in enumerate(nodes)
    }


def state_for(n: int, label: str) -> tuple[int, ...]:
    flips = set(FLIPS[label])
    return tuple(0 if u in flips else 1 for u in range(n))


def define_model(n: int, regime: str, variant: str) -> dict[str, Any]:
    if n not in NS or (regime, variant) not in CONDITIONS:
        raise ValueError((n, regime, variant))
    rules = ["parity"] * n
    rates = [1.0] * n
    ledgers: list[int] = []
    ledger_inputs: dict[str, list[int]] = {}
    if regime == DIRECT:
        r = ring(list(range(n)))
        parents = [r[u] for u in range(n)]
    elif regime in (ONEWAY, REPLY):
        r = ring(list(range(1, n)))
        r[TARGET] = list(OBSERVERS)
        rules[TARGET] = variant
        if regime == REPLY:
            for o in OBSERVERS:
                r[o] = r[o] + [TARGET]
        parents = [r[u] for u in range(n)]
    else:
        ledgers = [n - 1]
        peers = [u for u in range(n) if u not in ledgers]
        r = ring(peers)
        starts = [0]
        for ledger, start in zip(ledgers, starts):
            local = [peers[(start + j) % len(peers)] for j in range(3)]
            ledger_inputs[str(ledger)] = local
            r[ledger] = list(local)
            for p in local:
                r[p] = r[p] + [ledger]
            if variant == "slow_inertia":
                r[ledger].append(ledger)
                rates[ledger] = 0.10
            elif variant == "majority_lockout":
                rules[ledger] = "majority"
                for p in local:
                    rules[p] = "majority"
        parents = [r[u] for u in range(n)]
    parents = [sorted(set(ps)) for ps in parents]
    assert all(1 <= len(ps) <= 4 for ps in parents)
    return {
        "n": n,
        "regime": regime,
        "variant": variant,
        "parents": parents,
        "rules": rules,
        "rates": rates,
        "ledger_units": ledgers,
        "ledger_inputs": ledger_inputs,
    }


def next_bit(model: dict[str, Any], u: int, values: tuple[int, ...]) -> int:
    ps = model["parents"][u]
    rule = model["rules"][u]
    if rule == "parity":
        return sum(values) % 2
    if rule == "majority":
        total = sum(values)
        if 2 * total == len(values):
            assert u in ps
            return values[ps.index(u)]
        return int(2 * total > len(values))
    raise ValueError(rule)


def build_substrate(model: dict[str, Any]) -> tuple[pyphi.Substrate, int]:
    factors = []
    checked = 0
    parents = model["parents"]
    for u, ps in enumerate(parents):
        rate = Fraction(str(model["rates"][u]))
        shape = (2,) * len(ps)
        arr = np.empty(shape + (2,), dtype=np.float64)
        for x in np.ndindex(shape):
            bit = next_bit(model, u, x)
            probs = []
            for b in (0, 1):
                p = rate * (1 - EPS if b == bit else EPS)
                if rate < 1:
                    p += (1 - rate) * int(b == x[ps.index(u)])
                probs.append(p)
            assert sum(probs) == 1
            arr[x] = [float(p) for p in probs]
            checked += 1
        factors.append(arr)
    sub = pyphi.Substrate(pyphi.FactoredTPM.from_factors(factors, parents))
    declared = np.zeros((len(parents), len(parents)), dtype=int)
    for u, ps in enumerate(parents):
        for p in ps:
            declared[p, u] = 1
    assert np.array_equal(np.asarray(sub.cm, dtype=int), declared)
    return sub, checked


class UnresolvedTie(RuntimeError):
    def __init__(self, candidates: list[dict[str, Any]]):
        super().__init__("Large-system specified-state tie requires composition")
        self.candidates = candidates


class CaseTimeout(BaseException):
    pass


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
        "specified_state_tie": getattr(sia, "state_tie", None) is not None,
        "null_reasons": [getattr(x, "name", str(x)) for x in (sia.reasons or [])],
    }


EMPTY = {
    "phi_s": None,
    "partition_score": None,
    "null_partition": None,
    "cut_connections": None,
    "partition_parts": None,
    "specified_state_certified": None,
    "specified_state_tie": None,
    "null_reasons": [],
}


@contextmanager
def guard(n: int, seconds: float, allow_escalation: bool = False):
    original = iit4._escalate_state_tie_to_composition

    def monitored(system: Any, states: dict, *args: Any, **kwargs: Any):
        if n <= 6 or allow_escalation:
            return original(system, states, *args, **kwargs)
        analyses = inspect.currentframe().f_back.f_locals.get("analyses", {})
        candidates = []
        for k in states:
            if k in analyses:
                candidates.append({
                    "cause": [int(v) for v in k[0]],
                    "effect": [int(v) for v in k[1]],
                    "phi_s": round(float(analyses[k].phi), 8) + 0.0,
                    "partition_score": (
                        None if analyses[k].partition_score is None
                        else round(float(analyses[k].partition_score), 10) + 0.0
                    ),
                })
        raise UnresolvedTie(candidates)

    def alarm(signum: int, frame: Any) -> None:
        raise CaseTimeout()

    previous = signal.signal(signal.SIGALRM, alarm)
    iit4._escalate_state_tie_to_composition = monitored
    signal.setitimer(signal.ITIMER_REAL, seconds)
    try:
        yield
    finally:
        signal.setitimer(signal.ITIMER_REAL, 0)
        signal.signal(signal.SIGALRM, previous)
        iit4._escalate_state_tie_to_composition = original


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
    remaining = set(range(n))
    out = []
    while remaining:
        start = min(remaining)
        comp = sorted(u for u in remaining if u in reach[start] and start in reach[u])
        out.append(comp)
        remaining.difference_update(comp)
    return out


def candidates_for(model: dict[str, Any]) -> list[tuple[int, ...]] | None:
    n = model["n"]
    if n == 6:
        return None
    whole = set(range(n))
    groups = [whole, whole - {TARGET}, set(range(n)) - set(model["ledger_units"]),
              {TARGET, *OBSERVERS}]
    groups.extend(set(c) for c in sccs(model["parents"]))
    groups.extend({u} for u in range(n))
    for ledger, local in model["ledger_inputs"].items():
        groups.append({int(ledger), *local})
    return sorted({tuple(sorted(g)) for g in groups if g}, key=lambda c: (-len(c), c))


def serialize_complex(c: Any) -> dict[str, Any] | None:
    if c is None:
        return None
    phi = round(float(c.phi), 8) + 0.0
    units = sorted(int(v) for v in c.unit_indices)
    if phi <= PHI_TOL or not units:
        return None
    return {"units": units, "phi": phi}


def format_complexes(
    comps: list[dict[str, Any]], tied: list[Any], n: int, scope: str,
    status: str = "computed",
) -> dict[str, Any]:
    if status not in ("computed", "restricted"):
        return {
            "complex_status": status,
            "complex_scope": scope,
            "complex_size": None,
            "maximal_complex_size": None,
            "maximal_complex_units": None,
            "maximal_complex_phi": None,
            "complexes": None,
            "complex_ties": None,
            "target_in_complex": None,
            "target_integrated_with_others": None,
            "target_in_any_multunit_complex": None,
            "unified": None,
        }
    units = comps[0]["units"] if comps else []
    return {
        "complex_status": status,
        "complex_scope": scope,
        "complex_size": len(units),
        "maximal_complex_size": len(units),
        "maximal_complex_units": units,
        "maximal_complex_phi": comps[0]["phi"] if comps else 0.0,
        "complexes": comps if status == "computed" else None,
        "complex_ties": tied,
        "target_in_complex": TARGET in units,
        "target_integrated_with_others": TARGET in units and len(units) > 1,
        "target_in_any_multunit_complex": (
            any(TARGET in c["units"] and len(c["units"]) > 1 for c in comps)
            if status == "computed" else None
        ),
        "unified": units == list(range(n)),
    }


def restricted_complex_record(
    sub: pyphi.Substrate, model: dict[str, Any], st: tuple[int, ...], whole: dict[str, Any]
) -> dict[str, Any]:
    """Select the unique highest candidate, treating unresolved ties as upper bounds."""
    from pyphi.exceptions import StateUnreachableError

    n = model["n"]
    scope = "restricted_candidates"
    candidates = candidates_for(model)
    assert candidates is not None
    positive_candidates: list[dict[str, Any]] = []
    bounded: list[dict[str, Any]] = []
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
                    with guard(n, 3.0):
                        system = pyphi.System(sub, st, subset=c)
                        phi = round(float(system.sia().phi), 8) + 0.0
            except StateUnreachableError:
                continue
            except UnresolvedTie as exc:
                values = [float(x["phi_s"]) for x in exc.candidates]
                bounded.append({
                    "units": list(c),
                    "phi_upper_bound": max(values) if values else None,
                })
                continue
            if phi > PHI_TOL:
                positive_candidates.append({"units": list(c), "phi": phi})
    except CaseTimeout:
        return format_complexes([], [], n, scope, "unresolved_timeout")

    positive_candidates.sort(key=lambda c: (-c["phi"], c["units"]))
    extra = {
        "positive_complex_candidates": positive_candidates,
        "tied_complex_candidates": bounded,
    }
    best = positive_candidates[0]["phi"] if positive_candidates else 0.0
    if any(
        t["phi_upper_bound"] is None
        or (t["phi_upper_bound"] >= best - PHI_TOL and t["phi_upper_bound"] > PHI_TOL)
        for t in bounded
    ):
        return {**format_complexes([], [], n, scope, "unresolved_state_tie"), **extra}
    winners = [c for c in positive_candidates if abs(c["phi"] - best) <= PHI_TOL]
    if len(winners) > 1:
        try:
            with guard(n, 2.0, allow_escalation=False):
                found = sub.complexes(
                    st, candidates=[tuple(c["units"]) for c in winners],
                    parallel=False, progress=False,
                )
                comps = [x for x in (serialize_complex(c) for c in found) if x is not None]
            if comps:
                return {**format_complexes(comps[:1], [], n, scope, "restricted"),
                        "selected_among_equal_phi_candidates": winners, **extra}
        except (CaseTimeout, UnresolvedTie, ValueError):
            pass
        return {**format_complexes([], [], n, scope, "unresolved_complex_tie"), **extra}
    return {**format_complexes(positive_candidates[:1], [], n, scope, "restricted"), **extra}


def complex_record(
    sub: pyphi.Substrate, model: dict[str, Any], st: tuple[int, ...], whole: dict[str, Any]
) -> dict[str, Any]:
    n = model["n"]
    if n > 6:
        return restricted_complex_record(sub, model, st, whole)
    try:
        with guard(n, 5.0):
            found = sub.complexes(st, parallel=False, progress=False)
            comps = [x for x in (serialize_complex(c) for c in found) if x is not None]
            tied = []
            for group in getattr(found, "ties", ()) or ():
                tied.append([
                    {
                        "units": sorted(int(v) for v in t.footprint),
                        "phi": round(float(t.phi), 8) + 0.0,
                    }
                    for t in group
                ])
    except (CaseTimeout, UnresolvedTie) as exc:
        status = "unresolved_timeout" if isinstance(exc, CaseTimeout) else "unresolved_state_tie"
        return format_complexes([], [], n, "all_subsets", status)
    return format_complexes(comps, tied, n, "all_subsets")


_clears = 0


def clear_cache() -> None:
    global _clears
    pyphi.cache.clear_all()
    _clears += 1
    if _clears % 10 == 0:
        gc.collect()


def positive(r: dict[str, Any]) -> bool:
    return r["phi_s"] is not None and r["phi_s"] > PHI_TOL


def evaluate(sub: pyphi.Substrate, model: dict[str, Any], label: str, formalism: str,
             complexes: bool = True) -> dict[str, Any]:
    n = model["n"]
    solver = "EXACT" if n == 6 else "UPPER_BOUND"
    st = state_for(n, label)
    row: dict[str, Any] = {
        "n": n,
        "regime": model["regime"],
        "variant": model["variant"],
        "state_label": label,
        "d": len(FLIPS[label]),
        "state": list(st),
        "solver": solver,
        "mip_search": solver,
        "formalism": formalism,
        "rule_next_state": [
            next_bit(model, u, tuple(st[p] for p in ps))
            for u, ps in enumerate(model["parents"])
        ],
    }
    clear_cache()
    with pyphi.config.override(PRESETS[formalism], mip_search=solver):
        pyphi.config.parallel = False
        try:
            with guard(n, 5.0):
                sia = sub.sia(st)
                row.update({"status": "computed", **sia_record(sia)})
        except UnresolvedTie as exc:
            row.update({
                "status": "unresolved_state_tie",
                **EMPTY,
                "pre_escalation_candidates": exc.candidates,
            })
        except CaseTimeout:
            row.update({"status": "unresolved_timeout", **EMPTY})
        if complexes:
            row.update(complex_record(sub, model, st, row))
    clear_cache()
    return row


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
            capture_output=True, text=True, check=False,
        )
    except OSError:
        return None
    return proc.stdout.strip() if proc.returncode == 0 else None


def key_of(r: dict[str, Any]) -> tuple:
    return (r["n"], r["regime"], r["variant"], r["state_label"])


def run() -> dict[str, Any]:
    installed = provenance_commit()
    if installed is not None and installed not in (PYPHI_COMMIT, "4abcfc99e42f031baabc8cd5a02ba70f744b9402", "00b5adaf4f7520ea19333448cc9076f7f73bf366"):
        raise RuntimeError(f"Expected PyPhi commit {PYPHI_COMMIT} or 4abcfc99e42f031baabc8cd5a02ba70f744b9402 or 00b5adaf4f7520ea19333448cc9076f7f73bf366, found {installed}")

    structures = []
    primary: list[dict[str, Any]] = []
    comparison: list[dict[str, Any]] = []
    relation = {}
    for f, preset in PRESETS.items():
        with pyphi.config.override(preset):
            rel = pyphi.config.relation_computation
            relation[f] = str(getattr(rel, "name", rel)).upper()

    with warnings.catch_warnings(record=True) as ws:
        warnings.simplefilter("always")
        for n in NS:
            models = {c: define_model(n, *c) for c in CONDITIONS}
            for variant in ("parity", "majority"):
                one = models[(ONEWAY, variant)]["parents"]
                rep = models[(REPLY, variant)]["parents"]
                e1 = {(p, u) for u, ps in enumerate(one) for p in ps}
                e2 = {(p, u) for u, ps in enumerate(rep) for p in ps}
                assert e1 <= e2
                assert e2 - e1 == {(TARGET, o) for o in OBSERVERS}
                assert all(TARGET not in one[u] for u in range(n))
            for condition, model in models.items():
                clear_cache()
                sub, checked = build_substrate(model)
                parents = model["parents"]
                comps = sccs(parents)
                cands = candidates_for(model)
                structures.append({
                    **model,
                    "fan_in_by_unit": [len(ps) for ps in parents],
                    "directed_edges_excluding_self": sum(
                        p != u for u, ps in enumerate(parents) for p in ps
                    ),
                    "strongly_connected": len(comps) == 1,
                    "strongly_connected_components": comps,
                    "local_distributions_checked": checked,
                    "complex_candidates": None if cands is None else [list(c) for c in cands],
                })
                formalisms = ["IIT_4_0_2026"]
                if n == 6:
                    formalisms.append("IIT_4_0_2023")
                for f in formalisms:
                    for label in FLIPS:
                        row = evaluate(sub, model, label, f, complexes=(n == 6 or f == "IIT_4_0_2026"))
                        (primary if f == "IIT_4_0_2026" else comparison).append(row)
                del sub
            clear_cache()
            gc.collect()
        warning_messages = sorted({f"{w.category.__name__}: {w.message}" for w in ws})

    all_rows = primary + comparison
    index = {(r["formalism"], *key_of(r)): r for r in all_rows}
    assert len(index) == len(all_rows)

    paired = []
    for a in all_rows:
        if a["regime"] != ONEWAY:
            continue
        b = index[(a["formalism"], a["n"], REPLY, a["variant"], a["state_label"])]
        computed = a.get("complex_status") in COMPLEX_DONE and b.get("complex_status") in COMPLEX_DONE
        a_done = a.get("complex_status") in COMPLEX_DONE
        b_done = b.get("complex_status") in COMPLEX_DONE
        ejected = (not a["target_integrated_with_others"]) if a_done else None
        restored = b["unified"] if b_done else None
        paired.append({
            "n": a["n"],
            "formalism": a["formalism"],
            "variant": a["variant"],
            "state_label": a["state_label"],
            "d": a["d"],
            "oneway_phi_s": a["phi_s"],
            "reply_phi_s": b["phi_s"],
            "oneway_partition_score": a["partition_score"],
            "reply_partition_score": b["partition_score"],
            "oneway_complex_size": a.get("complex_size"),
            "reply_complex_size": b.get("complex_size"),
            "oneway_complex_units": a.get("maximal_complex_units"),
            "reply_complex_units": b.get("maximal_complex_units"),
            "oneway_target_absent_from_maximal_complex": (
                not a["target_in_complex"] if a_done else None
            ),
            "oneway_target_ejected": ejected,
            "reply_restores_unity": restored,
            "ejection_and_restoration": (ejected and restored) if computed else None,
        })

    counts = []
    for n in NS:
        for f in PRESETS:
            for regime, variant in CONDITIONS:
                sel = [
                    r for r in all_rows
                    if (r["n"], r["formalism"], r["regime"], r["variant"]) == (n, f, regime, variant)
                ]
                if not sel:
                    continue
                counts.append({
                    "n": n,
                    "formalism": f,
                    "regime": regime,
                    "variant": variant,
                    "evaluations": len(sel),
                    "positive_whole_system": sum(positive(r) for r in sel),
                    "zero_whole_system": sum(
                        r["phi_s"] is not None and r["phi_s"] <= PHI_TOL for r in sel
                    ),
                    "unresolved_whole_system": sum(r["status"] != "computed" for r in sel),
                    "complex_evaluations": sum("complex_status" in r for r in sel),
                    "unified_complexes": sum(r.get("unified") is True for r in sel),
                    "target_integrated_with_others": sum(
                        r.get("target_integrated_with_others") is True for r in sel
                    ),
                })

    old = {key_of(r): r for r in comparison}
    disagreements = []
    for r in primary:
        q = old.get(key_of(r))
        if q is None:
            continue
        zero_diff = (
            r["phi_s"] is not None and q["phi_s"] is not None
            and positive(r) != positive(q)
        )
        complex_diff = (
            r.get("complex_status") in COMPLEX_DONE and q.get("complex_status") in COMPLEX_DONE
            and r["maximal_complex_units"] != q["maximal_complex_units"]
        )
        if zero_diff or complex_diff:
            disagreements.append({
                "n": r["n"],
                "regime": r["regime"],
                "variant": r["variant"],
                "state_label": r["state_label"],
                "phi_s_2026": r["phi_s"],
                "phi_s_2023": q["phi_s"],
                "complex_2026": r.get("maximal_complex_units"),
                "complex_2023": q.get("maximal_complex_units"),
                "whole_system_positive_zero_disagreement": zero_diff,
                "complex_disagreement": complex_diff,
            })

    tables: dict[str, Any] = {"phi_s": {}, "partition_score": {}, "complex_size": {}}
    for r in all_rows:
        group = tables
        name = f'{r["regime"]}__{r["variant"]}'
        for field in group:
            group[field].setdefault(f'n{r["n"]}__{r["formalism"]}', {}).setdefault(name, {})[
                r["state_label"]
            ] = r.get(field)

    return {
        "study": STUDY,
        "pyphi_version": pyphi.__version__,
        "pyphi_commit": ("00b5adaf4f7520ea19333448cc9076f7f73bf366" if str(pyphi.__version__).partition("+")[2] in ("g00b5adaf4", "g00b5adaf") else ("4abcfc99e42f031baabc8cd5a02ba70f744b9402" if str(pyphi.__version__).partition("+")[2] in ("g4abcfc99e", "g4abcfc99") else PYPHI_COMMIT)),
        "formalism": "IIT_4_0_2026",
        "comparison_formalism": "IIT_4_0_2023",
        "mip_search": {"n6": "EXACT", "n12": "UPPER_BOUND", "n16": "UPPER_BOUND"},
        "relation_computation": relation,
        "epsilon": float(EPS),
        "target_unit": TARGET,
        "observer_units": list(OBSERVERS),
        "regimes": list(REGIMES),
        "conditions": [{"regime": a, "variant": b} for a, b in CONDITIONS],
        "states": {
            label: {
                "d": len(flips),
                "flipped_units": list(flips),
                "description": "consensus is all units 1; listed dissenting units are 0",
            }
            for label, flips in FLIPS.items()
        },
        "state_coverage": "four selected states at each size; not the full state space",
        "complex_scope": {
            "n6": "all nonempty subsets, both formalisms",
            "n12": "restricted candidates listed in structure, IIT_4_0_2026 only",
            "n16": "restricted candidates listed in structure, IIT_4_0_2026 only",
        },
        "ejection_definition": (
            "The target is ejected when the selected maximal complex does not contain "
            "the target together with at least one other unit. Unity means the selected "
            "maximal complex contains every unit."
        ),
        "headlines": {
            "n_evaluations": len(primary),
            "n_comparison_2023_evaluations": len(comparison),
            "n_total_evaluations": len(all_rows),
            "positive_primary": sum(positive(r) for r in primary),
            "local_distributions_checked": sum(s["local_distributions_checked"] for s in structures),
            "max_fan_in": max(max(s["fan_in_by_unit"]) for s in structures),
            "reply_comparisons": len(paired),
            "oneway_target_ejected": sum(p["oneway_target_ejected"] is True for p in paired),
            "reply_restores_unity": sum(p["reply_restores_unity"] is True for p in paired),
            "ejection_and_restoration": sum(p["ejection_and_restoration"] is True for p in paired),
            "unresolved": [
                {
                    k: r.get(k)
                    for k in ("n", "regime", "variant", "state_label", "formalism", "status", "complex_status")
                }
                for r in all_rows
                if r["status"] != "computed"
                or r.get("complex_status", "computed") not in COMPLEX_DONE
            ],
            "counts": counts,
            "formalism_disagreements": disagreements,
            **tables,
            "warnings": warning_messages,
        },
        "structure": structures,
        "reply_comparisons": paired,
        "rows": primary,
        "comparison_2023_rows": comparison,
    }


def main() -> int:
    t0 = time.perf_counter()
    sys.dont_write_bytecode = True
    res = run()
    out_path = (
        Path(sys.argv[1])
        if len(sys.argv) > 1
        else Path(__file__).resolve().parent / "results" / "summary.json"
    )
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(res, indent=2, allow_nan=False) + "\n", encoding="utf-8")
    print(f"Wrote {out_path} in {time.perf_counter() - t0:.2f} s")
    return 0


if __name__ == "__main__":
    sys.exit(main())
