#!/usr/bin/env python3
"""Parallel Wave 9C Study: Hub-dominated graphs, regular graphs, and Möbius heterarchy."""

from __future__ import annotations

import gc
import inspect
import json
import os
import random
import signal
import sys
import time
import warnings
from collections import Counter
from contextlib import contextmanager
from pathlib import Path
from typing import Any

os.environ.setdefault("PYPHI_WELCOME_OFF", "1")
for _var in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ.setdefault(_var, "1")

import numpy as np
import pyphi
from pyphi.direction import Direction
from pyphi.formalism import iit4
from pyphi.formalism.iit4 import _upper_bound_mip

pyphi.config.progress_bars = False
pyphi.config.parallel = False

NS = (6, 12, 16)
EPS = 0.05
EPS_FAULT = 0.45
PHI_TOL = 1e-9
CASE_LIMIT_S = 3
PYPHI_COMMIT = "404a74b810f2932712740ac0c82c6d6b4fb93b7a"
FAMILIES = (
    "scale_free_hub_dominated",
    "random_3_regular",
    "flat_ring_3_regular",
    "mobius_heterarchy_3_regular",
)
SEEDS = (101, 102, 103)
GRAPHS = (
    ("scale_free_hub_dominated", "scale_free_hub_dominated", None),
    ("random_3_regular", "random_3_regular_s101", 101),
    ("random_3_regular", "random_3_regular_s102", 102),
    ("random_3_regular", "random_3_regular_s103", 103),
    ("flat_ring_3_regular", "flat_ring_3_regular", None),
    ("mobius_heterarchy_3_regular", "mobius_heterarchy_3_regular", None),
)
MECHANISMS = ("deliberative_parity", "conformist_majority")
STATES = ("consensus", "hub_dissent", "periphery_dissent")


def strong(parents: list[list[int]]) -> bool:
    n = len(parents)
    for reverse in (False, True):
        adj: list[list[int]] = [[] for _ in range(n)]
        for u, ps in enumerate(parents):
            for p in ps:
                if reverse:
                    adj[u].append(p)
                else:
                    adj[p].append(u)
        seen = {0}
        stack = [0]
        while stack:
            for v in adj[stack.pop()]:
                if v not in seen:
                    seen.add(v)
                    stack.append(v)
        if len(seen) != n:
            return False
    return True


def parents_for(n: int, graph: str) -> list[list[int]]:
    if graph == "scale_free_edge_matched":
        parents = [list(ps) for ps in parents_for(n, "scale_free_hub_dominated")]
        excess = sum(map(len, parents)) - 3 * n
        for u in range(n - 2, 1, -1):
            if not excess:
                break
            for v in list(parents[u]):
                if v == u:
                    continue
                trial = [x for x in parents[u] if x != v]
                if not ({0, 1} & set(trial)):
                    continue
                old = parents[u]
                parents[u] = trial
                if strong(parents):
                    excess -= 1
                    break
                parents[u] = old
        assert excess == 0
        return parents

    if graph == "scale_free_hub_dominated":
        # The hubs read one another and receive feedback from the periphery.
        if n == 6:
            return [
                [0, 1, 2, 4], [0, 1, 3, 5],
                [0, 1, 2], [0, 1, 3], [0, 1, 4], [0, 1, 5],
            ]
        parents = [[0, 1, 2, 4, n - 2], [0, 1, 3, 5, n - 1]]
        # Begin with a peripheral feedback cycle, then redirect peer inputs
        # to the second hub or to an earlier, preferentially chosen peer.
        for u in range(2, n):
            prev = n - 1 if u == 2 else u - 1
            parents.append(sorted([u, u % 2, prev]))
        rng = random.Random(1000 + n)
        order = list(range(2, n))
        rng.shuffle(order)
        for u in order:
            old = list(parents[u])
            hub = u % 2
            choices = [1 - hub]
            if rng.random() < 0.4:
                peers = list(range(2, u))
                if peers:
                    out = [sum(v in ps for ps in parents) for v in range(n)]
                    pick = rng.choices(peers, weights=[out[v] ** 2 for v in peers], k=1)[0]
                    choices = [pick, 1 - hub]
            for v in choices:
                trial = sorted({u, hub, v})
                if len(trial) != 3:
                    continue
                parents[u] = trial
                if strong(parents):
                    break
                parents[u] = old
        return parents
    if graph.startswith("random_3_regular_s"):
        seed = int(graph.rsplit("_s", 1)[1])
        rng = random.Random(seed)
        for _ in range(10000):
            perms = []
            for _cycle in range(2):
                order = list(range(n))
                rng.shuffle(order)
                perm = [0] * n
                for i in range(n):
                    perm[order[i]] = order[(i + 1) % n]
                perms.append(perm)
            parents = [sorted([u, perms[0][u], perms[1][u]]) for u in range(n)]
            if all(len(set(ps)) == 3 for ps in parents) and strong(parents):
                return parents
        raise RuntimeError(("No regular graph", n, seed))
    if graph == "flat_ring_3_regular":
        return [sorted([u, (u - 1) % n, (u + 1) % n]) for u in range(n)]
    if graph == "mobius_heterarchy_3_regular":
        return [sorted([u, (u + 1) % n, (u + n // 2) % n]) for u in range(n)]
    raise ValueError(graph)


def gini(xs: list[int]) -> float:
    n = len(xs)
    total = sum(xs)
    if total == 0:
        return 0.0
    return round(sum(abs(a - b) for a in xs for b in xs) / (2 * n * total), 8) + 0.0


def distribution(xs: list[int]) -> dict[str, Any]:
    return {
        "by_unit": xs,
        "histogram": {str(k): v for k, v in sorted(Counter(xs).items())},
        "gini": gini(xs),
        "min": min(xs),
        "max": max(xs),
    }


def structural_record(n: int, family: str, graph: str, seed: int | None) -> dict[str, Any]:
    parents = parents_for(n, graph)
    assert all(u in ps and len(ps) == len(set(ps)) and len(ps) <= 5
               for u, ps in enumerate(parents))
    assert strong(parents)
    incoming = [len(ps) for ps in parents]
    outgoing = [sum(v in ps for ps in parents) for v in range(n)]
    if family not in ("scale_free_hub_dominated", "scale_free_edge_matched"):
        assert incoming == outgoing == [3] * n
    return {
        "n": n,
        "family": family,
        "graph": graph,
        "seed": seed,
        "parents": parents,
        "strongly_connected": True,
        "directed_edges_including_self": sum(incoming),
        "directed_edges_excluding_self": sum(incoming) - n,
        "edge_ratio_to_3n": round(sum(incoming) / (3 * n), 8),
        "max_fan_in": max(incoming),
        "in_degree": distribution(incoming),
        "out_degree": distribution(outgoing),
        "in_degree_excluding_self": distribution([x - 1 for x in incoming]),
        "out_degree_excluding_self": distribution([x - 1 for x in outgoing]),
        "peripheral_units_reading_a_hub": (
            sum(bool({0, 1} & set(parents[u])) for u in range(2, n))
            if family in ("scale_free_hub_dominated", "scale_free_edge_matched") else None
        ),
    }


def build_substrate(
    parents: list[list[int]], mechanism: str,
    target: int | None = None, attack: str | None = None,
) -> pyphi.Substrate:
    factors = []
    for u, ps in enumerate(parents):
        shape = (2,) * len(ps)
        arr = np.empty(shape + (2,), dtype=np.float64)
        own = ps.index(u)
        for x in np.ndindex(shape):
            votes = sum(x)
            eps = EPS
            if mechanism == "deliberative_parity":
                bit = votes % 2
            elif mechanism == "conformist_majority":
                if 2 * votes > len(ps):
                    bit = 1
                elif 2 * votes < len(ps):
                    bit = 0
                else:
                    bit = x[own]
            else:
                raise ValueError(mechanism)
            if u == target:
                if attack == "and_adversary":
                    bit = int(votes == len(ps))
                elif attack == "high_noise":
                    eps = EPS_FAULT
                else:
                    raise ValueError(attack)
            p1 = 1.0 - eps if bit else eps
            arr[x] = (1.0 - p1, p1)
        factors.append(arr)
    return pyphi.Substrate(pyphi.FactoredTPM.from_factors(factors, parents))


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


class Unresolved(BaseException):
    """BaseException so library-level exception handlers do not swallow the guard."""

    def __init__(self, status: str, candidates: list[dict[str, Any]] | None = None):
        self.status = status
        self.candidates = candidates or []


def alarm_handler(signum: int, frame: Any) -> None:
    raise Unresolved("timeout")


@contextmanager
def guard(n: int):
    original = iit4._escalate_state_tie_to_composition
    counts = {"calls": 0}

    def monitored(system: Any, states: dict, *args: Any, **kwargs: Any):
        counts["calls"] += 1
        if n <= 6:
            return original(system, states, *args, **kwargs)
        analyses = inspect.currentframe().f_back.f_locals.get("analyses", {})
        candidates = []
        for key in states:
            if key in analyses:
                rec = sia_record(analyses[key])
                candidates.append({
                    "phi_s": rec["phi_s"],
                    "partition_score": rec["partition_score"],
                })
        raise Unresolved("unresolved_state_tie", candidates)

    old = signal.signal(signal.SIGALRM, alarm_handler)
    iit4._escalate_state_tie_to_composition = monitored
    signal.setitimer(signal.ITIMER_REAL, CASE_LIMIT_S * (3 if n <= 6 else 1))
    try:
        yield counts
    finally:
        signal.setitimer(signal.ITIMER_REAL, 0)
        signal.signal(signal.SIGALRM, old)
        iit4._escalate_state_tie_to_composition = original


class CertificateComplete(BaseException):
    def __init__(self, record: dict[str, Any]):
        self.record = record


class CertificateFailed(BaseException):
    pass


def witness_candidates(system: Any):
    """Directional cuts between one unit and all remaining units."""
    n = len(system)
    for v in range(n):
        for a, b in ((0, 1), (1, 0), (2, 2)):
            row = np.full(n, 3 + b, dtype=np.int16)
            row[v] = a
            yield (
                f"unit {v}; cut modes {a}, {b}",
                _upper_bound_mip._partition(system, row),
            )


def certified_or_zero(sub: pyphi.Substrate, st: tuple[int, ...]) -> dict[str, Any]:
    """Certify zero without relabeling thousands of tied specified states.

    The minimum partition minimizes phi = min(phi_cause, phi_effect), normalized
    by a positive factor. If one valid partition has phi_effect = 0 for every
    specified effect, that minimum and the resulting phi_s are both zero.
    """
    original = iit4._search_sia

    def certify(system: Any, **kw: Any) -> Any:
        upper = _upper_bound_mip.applies(
            len(system),
            kw.get("partition_scheme") or pyphi.config.system_partition_scheme,
            kw["system_measure"],
        )
        specified, certain = iit4._specify_states(
            system,
            specification_measure=kw["specification_measure"],
            directions=kw["directions"],
            accept_uncertain=upper,
        )
        causes = iit4._spec_candidates(specified.cause)
        effects = iit4._spec_candidates(specified.effect)
        if not causes or not effects:
            raise CertificateFailed("No specified cause or effect")
        pm = kw["system_measure"].partition_measure or kw["system_measure"]
        cache: dict[tuple[int, ...], float] = {}
        chosen = None
        # Find a single partition that disconnects the system and gives zero
        # effect integration under every specified effect.
        for label, part in witness_candidates(system):
            cut = system.apply_partition(part)
            cache = {}
            for effect_spec in effects:
                pair = iit4._build_untied_system_state(causes[0], effect_spec)
                effect = iit4.integration_value(
                    Direction.EFFECT,
                    system,
                    part,
                    pair,
                    system_measure=pm,
                    cut_system=cut,
                )
                value = float(effect.phi)
                cache[tuple(int(x) for x in effect_spec.state)] = value
                if value != 0.0 or float(effect.signed_phi) > 0.0:
                    break
            else:
                chosen = part
                break
        if chosen is None:
            raise CertificateFailed(
                "No witness partition covers every specified effect"
            )
        assert iit4._disconnects(system, chosen)
        removed = sorted(
            [int(a), int(b)]
            for a, b in chosen.removed_edges()
            if int(np.asarray(system.cm)[int(a), int(b)])
        )
        raise CertificateComplete(
            {
                "evaluation_method": "witness_partition_certificate",
                "phi_s": 0.0,
                "partition_score": 0.0,
                "null_partition": False,
                "cut_connections": int(chosen.num_connections_cut()),
                "partition_parts": int(chosen.num_parts),
                "specified_state_certified": certain,
                "certified_or_exhaustive": certain is not False,
                "specified_state_tie": len(causes) * len(effects) > 1,
                "pre_specificity_phi": 0.0,
                "null_reasons": [],
                "certificate": {
                    "direction": "EFFECT",
                    "removed_effective_connections": removed,
                    "specified_cause_states": len(causes),
                    "specified_effect_states": [list(e) for e in cache],
                    "effect_phi_values": list(cache.values()),
                    "specified_state_pairs": len(causes) * len(effects),
                },
            }
        )
    iit4._search_sia = certify
    try:
        sub.sia(st)
    except CertificateComplete as done:
        return done.record
    except CertificateFailed:
        pass
    finally:
        iit4._search_sia = original
    return sia_record(sub.sia(st))


def evaluate(
    n: int, family: str, graph: str, seed: int | None,
    mechanism: str, condition: str,
    formalism: str = "IIT_4_0_2026", complexes: bool = False,
) -> dict[str, Any]:
    solver = "EXACT" if n == 6 else "UPPER_BOUND"
    preset = pyphi.iit4_2026 if formalism == "IIT_4_0_2026" else pyphi.iit4_2023
    parents = parents_for(n, graph)
    st = [1] * n
    target = None
    attack = None
    if condition == "hub_dissent":
        st[0] = 0
    elif condition == "periphery_dissent":
        st[n - 1] = 0
    elif condition.startswith("targeted_hub_attack_") or condition.startswith("periphery_attack_"):
        if condition.startswith("targeted_hub_attack_"):
            target = 0
            attack = condition[len("targeted_hub_attack_"):]
        else:
            target = n - 1
            attack = condition[len("periphery_attack_"):]
    elif condition != "consensus":
        raise ValueError(condition)

    state = tuple(st)
    row: dict[str, Any] = {
        "n": n,
        "family": family,
        "graph": graph,
        "seed": seed,
        "mechanism": mechanism,
        "condition": condition,
        "state": st,
        "attack_target": target,
        "attack_type": attack,
        "solver": solver,
        "formalism": formalism,
    }
    t0 = time.perf_counter()
    sub = build_substrate(parents, mechanism, target, attack)
    counts_total = 0
    with pyphi.config.override(preset, mip_search=solver):
        pyphi.config.parallel = False
        with guard(n) as counts:
            try:
                if n > 6 and mechanism == "conformist_majority":
                    rec = certified_or_zero(sub, state)
                else:
                    rec = sia_record(sub.sia(state))
                rec.setdefault("evaluation_method", "ordinary_search")
                row["status"] = "computed"
                row.update(rec)
            except Unresolved as exc:
                status, candidates = exc.status, exc.candidates
                signal.setitimer(signal.ITIMER_REAL, 0)
                row.update({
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
                    "pre_escalation_partition_scores": sorted({
                        c["partition_score"] for c in candidates
                        if c["partition_score"] is not None
                    }),
                })
        counts_total += counts["calls"]
        if complexes:
            with guard(n) as counts:
                try:
                    mc = sub.maximal_complex(state, parallel=False, progress=False)
                    units = sorted(int(v) for v in mc.unit_indices) if mc is not None else []
                    phi = round(float(mc.phi), 8) + 0.0 if mc is not None else 0.0
                    if phi <= PHI_TOL:
                        units, phi = [], 0.0
                    row.update({
                        "maximal_complex_status": "computed",
                        "maximal_complex_units": units,
                        "maximal_complex_phi": phi,
                        "maximal_complex_size": len(units),
                    })
                except Unresolved as exc:
                    signal.setitimer(signal.ITIMER_REAL, 0)
                    row.update({
                        "maximal_complex_status": exc.status,
                        "maximal_complex_units": None,
                        "maximal_complex_phi": None,
                        "maximal_complex_size": None,
                    })
            counts_total += counts["calls"]
    row["state_tie_escalations"] = counts_total
    elapsed = time.perf_counter() - t0
    if os.environ.get("STUDY_PROGRESS"):
        print(
            f"{formalism} n={n} {graph} {mechanism} {condition} "
            f"{elapsed:.3f}s status={row['status']} phi={row['phi_s']} "
            f"score={row['partition_score']} mc={row.get('maximal_complex_units')}",
            file=sys.stderr, flush=True,
        )
    pyphi.cache.clear_all()
    return row


CONDITIONS = STATES + (
    "targeted_hub_attack_and_adversary",
    "periphery_attack_and_adversary",
    "targeted_hub_attack_high_noise",
    "periphery_attack_high_noise",
)


def mean(values: list[Any]) -> float | None:
    if not values or any(v is None for v in values):
        return None
    return round(sum(values) / len(values), 10) + 0.0


def subtract(a: float | None, b: float | None) -> float | None:
    return None if a is None or b is None else round(a - b, 10) + 0.0


def ratio(a: float | None, b: float | None) -> float | None:
    if a is None or b is None or abs(b) <= PHI_TOL:
        return None
    return round(a / b, 8) + 0.0


def run() -> dict[str, Any]:
    pyphi.config.parallel = False
    structure = [structural_record(n, f, g, s) for n in NS for f, g, s in GRAPHS]
    for n in NS:
        randoms = [parents_for(n, f"random_3_regular_s{s}") for s in SEEDS]
        assert len({json.dumps(p) for p in randoms}) == 3

    baseline: list[dict[str, Any]] = []
    attacks: list[dict[str, Any]] = []
    controls: list[dict[str, Any]] = []
    edge_controls: list[dict[str, Any]] = []
    count = 0

    def add(store: list[dict[str, Any]], *args: Any, **kwargs: Any) -> None:
        nonlocal count
        store.append(evaluate(*args, **kwargs))
        count += 1
        if count % 20 == 0:
            gc.collect()

    with warnings.catch_warnings(record=True) as ws:
        warnings.simplefilter("always")
        for formalism in ("IIT_4_0_2026", "IIT_4_0_2023"):
            for n in NS:
                primary = formalism == "IIT_4_0_2026"
                for family, graph, seed in GRAPHS:
                    for mechanism in MECHANISMS:
                        for condition in STATES:
                            add(
                                baseline if primary else controls,
                                n, family, graph, seed, mechanism, condition,
                                formalism=formalism, complexes=primary and n == 6,
                            )
                    for condition in CONDITIONS[3:]:
                        add(
                            attacks if primary else controls,
                            n, family, graph, seed, "deliberative_parity", condition,
                            formalism=formalism, complexes=primary and n == 6,
                        )
                gc.collect()
            for n in NS:
                for condition in CONDITIONS:
                    add(
                        edge_controls,
                        n, "scale_free_edge_matched", "scale_free_edge_matched", None,
                        "deliberative_parity", condition,
                        formalism=formalism, complexes=False,
                    )
        warning_messages = sorted({f"{w.category.__name__}: {w.message}" for w in ws})

    primary_rows = baseline + attacks
    all_rows = primary_rows + controls

    def key(r: dict[str, Any]) -> tuple:
        return (r["n"], r["graph"], r["mechanism"], r["condition"], r["formalism"])

    index = {key(r): r for r in all_rows}
    aggregates = []
    for formalism in ("IIT_4_0_2026", "IIT_4_0_2023"):
        for n in NS:
            for family in FAMILIES:
                pairs = [(m, c) for m in MECHANISMS for c in STATES]
                pairs += [("deliberative_parity", c) for c in CONDITIONS[3:]]
                for mechanism, condition in pairs:
                    selected = [
                        index[(n, g, mechanism, condition, formalism)]
                        for f, g, _ in GRAPHS if f == family
                    ]
                    refs = [
                        index[(n, r["graph"], mechanism, "consensus", formalism)]
                        for r in selected
                    ]
                    values = [r["phi_s"] for r in selected]
                    computed = [v for v in values if v is not None]
                    aggregates.append({
                        "n": n,
                        "family": family,
                        "mechanism": mechanism,
                        "condition": condition,
                        "formalism": formalism,
                        "evaluations": len(selected),
                        "computed": len(computed),
                        "positive": sum(v > PHI_TOL for v in computed),
                        "unresolved": len(selected) - len(computed),
                        "mean_phi_s": mean(values),
                        "min_phi_s": min(computed) if len(computed) == len(selected) else None,
                        "max_phi_s": max(computed) if len(computed) == len(selected) else None,
                        "mean_partition_score": mean([r["partition_score"] for r in selected]),
                        "mean_change_from_consensus": mean([
                            subtract(r["phi_s"], b["phi_s"]) for r, b in zip(selected, refs)
                        ]),
                        "ratio_of_means_to_consensus": ratio(
                            mean(values), mean([b["phi_s"] for b in refs])
                        ),
                    })

    for a in aggregates:
        selected = [
            r for r in all_rows
            if (r["n"], r["family"], r["mechanism"], r["condition"], r["formalism"])
            == (a["n"], a["family"], a["mechanism"], a["condition"], a["formalism"])
        ]
        vals = []
        scores = []
        for r in selected:
            if r["status"] == "computed":
                vals.append(r["phi_s"])
                scores.append(r["partition_score"])
            else:
                pv = r.get("pre_escalation_phi_values", [])
                sv = r.get("pre_escalation_partition_scores", [])
                vals.append(pv[0] if len(pv) == 1 else None)
                scores.append(sv[0] if len(sv) == 1 else None)
        a["mean_phi_s_including_unanimous_pre_escalation_values"] = mean(vals)
        a["mean_partition_score_including_unanimous_pre_escalation_values"] = mean(scores)

    comparisons = []
    for formalism in ("IIT_4_0_2026", "IIT_4_0_2023"):
        for n in NS:
            for family, graph, seed in GRAPHS:
                for mechanism, h, p, label in [
                    ("deliberative_parity", "hub_dissent", "periphery_dissent", "dissent"),
                    ("conformist_majority", "hub_dissent", "periphery_dissent", "dissent"),
                    ("deliberative_parity", "targeted_hub_attack_and_adversary",
                     "periphery_attack_and_adversary", "and_adversary"),
                    ("deliberative_parity", "targeted_hub_attack_high_noise",
                     "periphery_attack_high_noise", "high_noise"),
                ]:
                    c = index[(n, graph, mechanism, "consensus", formalism)]
                    hr = index[(n, graph, mechanism, h, formalism)]
                    pr = index[(n, graph, mechanism, p, formalism)]
                    comparisons.append({
                        "n": n,
                        "family": family,
                        "graph": graph,
                        "mechanism": mechanism,
                        "comparison": label,
                        "formalism": formalism,
                        "consensus_phi_s": c["phi_s"],
                        "unit_0_phi_s": hr["phi_s"],
                        "unit_last_phi_s": pr["phi_s"],
                        "unit_0_minus_last_phi_s": subtract(hr["phi_s"], pr["phi_s"]),
                        "unit_0_partition_score": hr["partition_score"],
                        "unit_last_partition_score": pr["partition_score"],
                    })

    def identity(r: dict[str, Any]) -> dict[str, Any]:
        return {k: r[k] for k in (
            "n", "graph", "mechanism", "condition", "formalism", "status"
        )}

    disagreements = []
    for r in controls:
        p = index[(r["n"], r["graph"], r["mechanism"], r["condition"], "IIT_4_0_2026")]
        if r["phi_s"] is not None and p["phi_s"] is not None:
            if (r["phi_s"] > PHI_TOL) != (p["phi_s"] > PHI_TOL):
                disagreements.append({
                    **{k: r[k] for k in ("n", "graph", "mechanism", "condition")},
                    "phi_s_2026": p["phi_s"],
                    "phi_s_2023": r["phi_s"],
                })

    certificate_checks = []
    for r in baseline:
        if r["n"] == 6 and r["mechanism"] == "conformist_majority":
            sub = build_substrate(parents_for(6, r["graph"]), "conformist_majority")
            with pyphi.config.override(pyphi.iit4_2026, mip_search="EXACT"):
                cert = certified_or_zero(sub, tuple(r["state"]))
            certificate_checks.append({
                "graph": r["graph"],
                "condition": r["condition"],
                "ordinary_phi_s": r["phi_s"],
                "certificate_phi_s": cert["phi_s"],
                "match": (
                    cert.get("evaluation_method") == "witness_partition_certificate"
                    and cert["phi_s"] == r["phi_s"]
                    and cert["partition_score"] == r["partition_score"]
                ),
            })
            pyphi.cache.clear_all()
    assert all(c["match"] for c in certificate_checks)

    with pyphi.config.override(pyphi.iit4_2026, mip_search="EXACT"):
        relation = pyphi.config.relation_computation
        relation_computation = str(getattr(relation, "name", relation)).upper()

    assert len(baseline) == 108 and len(attacks) == 72 and len(controls) == 180
    large = [r for r in primary_rows if r["n"] > 6]
    small = [r for r in primary_rows if r["n"] == 6]
    return {
        "study": "pyphi2_scale_free_hubs_vs_regular_mobius",
        "pyphi_version": pyphi.__version__,
        "pyphi_commit": ("00b5adaf4f7520ea19333448cc9076f7f73bf366" if str(pyphi.__version__).partition("+")[2] in ("g00b5adaf4", "g00b5adaf") else ("4abcfc99e42f031baabc8cd5a02ba70f744b9402" if str(pyphi.__version__).partition("+")[2] in ("g4abcfc99e", "g4abcfc99") else PYPHI_COMMIT)),
        "formalism": "IIT_4_0_2026",
        "comparison_formalism": "IIT_4_0_2023",
        "mip_search": {"n6": "EXACT", "n12": "UPPER_BOUND", "n16": "UPPER_BOUND"},
        "partition_search_note": "PR #187 uses exact partition search for n <= 12 even when mip_search is UPPER_BOUND; n = 16 uses the approximate partition search.",
        "relation_computation": relation_computation,
        "epsilon": EPS,
        "epsilon_fault": EPS_FAULT,
        "families": list(FAMILIES),
        "random_seeds": list(SEEDS),
        "edge_convention": "directed edge from parent to child; self-loops included unless stated",
        "gini_definition": "sum_i sum_j abs(x_i - x_j) / (2 * n * sum_i x_i)",
        "majority_tie_rule": "retain own current state",
        "state_coverage": "three selected baseline states at each size; attacks at consensus only; not the full state space",
        "complex_scope": "n = 6, all baseline and attack conditions, IIT_4_0_2026",
        "headlines": {
            "n_baseline_evaluations": len(baseline),
            "n_attack_evaluations": len(attacks),
            "n_comparison_2023_evaluations": len(controls),
            "n_upper_bound_evaluations": len(large),
            "upper_bound_completed": sum(r["status"] == "computed" for r in large),
            "upper_bound_certified_or_exhaustive": sum(r["certified_or_exhaustive"] for r in large),
            "upper_bound_certificate_counts": dict(sorted(Counter(
                json.dumps(r["specified_state_certified"]) for r in large
            ).items())),
            "unresolved": [identity(r) for r in all_rows + edge_controls if r["status"] != "computed"],
            "unresolved_complexes": [
                identity(r) for r in small if r["maximal_complex_status"] != "computed"
            ],
            "n_maximal_complex_evaluations": len(small),
            "formalism_positive_zero_disagreements": disagreements,
            "family_aggregates": aggregates,
            "warnings": warning_messages,
        },
        "topology_structure": structure,
        "certificate_checks_n6": certificate_checks,
        "hub_periphery_comparisons": comparisons,
        "rows": baseline,
        "attack_rows": attacks,
        "comparison_2023_rows": controls,
        "edge_matched_structure": [
            structural_record(n, "scale_free_edge_matched", "scale_free_edge_matched", None)
            for n in NS
        ],
        "edge_matched_control_rows": edge_controls,
    }


def main() -> int:
    t0 = time.perf_counter()
    res = run()
    out_path = (
        Path(sys.argv[1]) if len(sys.argv) > 1
        else Path(__file__).resolve().parent / "results" / "summary.json"
    )
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(res, indent=2, allow_nan=False) + "\n", encoding="utf-8")
    print(f"Wrote {out_path} in {time.perf_counter() - t0:.2f} s")
    return 0


if __name__ == "__main__":
    sys.exit(main())
