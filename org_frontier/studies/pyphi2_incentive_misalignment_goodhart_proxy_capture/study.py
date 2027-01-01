#!/usr/bin/env python3
"""PyPhi 2.0 study: Goodhart's law and metric or proxy capture.

Compares direct peer accountability, single and dual KPI bottlenecks, complete
KPI saturation, and a hybrid KPI with horizontal peer deliberation.
"""

from __future__ import annotations

import gc
import inspect
import json
import math
import os
import signal
import sys
import time
import warnings
from contextlib import contextmanager
from pathlib import Path
from typing import Any

os.environ.setdefault("PYPHI_WELCOME_OFF", "1")
for _var in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ[_var] = "1"

import numpy as np
import pyphi
from pyphi.conf import presets
from pyphi.formalism import iit4

pyphi.config.progress_bars = False
pyphi.config.parallel = False

NAME = "pyphi2_incentive_misalignment_goodhart_proxy_capture"
NS = (6, 12, 16)
EPS = 0.05
PHI_TOL = 1e-9
PYPHI_COMMIT = "404a74b810f2932712740ac0c82c6d6b4fb93b7a"
DIRECT = "direct_mobius_peer_accountability"
PARITY = "single_kpi_bottleneck_parity"
MAJORITY = "single_kpi_bottleneck_majority_goodhart"
GAMED = "gamed_kpi_constant_saturation"
DUAL = "dual_kpi_balanced_scorecard"
HYBRID = "hybrid_kpi_plus_peer_backchannel"
CONTROL = "control_gamed_kpi_plus_peer_backchannel"
REGIMES = (DIRECT, PARITY, MAJORITY, GAMED, DUAL, HYBRID)
ALL_REGIMES = REGIMES + (CONTROL,)
STATES = ("consensus", "worker_dissent", "kpi_dissent", "paired_worker_dissent", "paired_worker_kpi_dissent")
PRESETS = {"IIT_4_0_2026": pyphi.iit4_2026, "IIT_4_0_2023": pyphi.iit4_2023}


def kpis_for(regime: str) -> list[int]:
    if regime == DIRECT:
        return []
    if regime == DUAL:
        return [0, 1]
    return [0]


def groups_for(n: int) -> tuple[list[int], list[int]]:
    peers = list(range(2, n))
    cut = (len(peers) + 1) // 2
    return peers[:cut], peers[cut:]


def define_model(n: int, regime: str, kpi_memory: bool = False) -> tuple[list[list[int]], list[str]]:
    if regime not in ALL_REGIMES:
        raise ValueError(regime)
    kpis = kpis_for(regime)
    peers = [u for u in range(n) if u not in kpis]
    parents: list[list[int]] = [[] for _ in range(n)]
    rules = ["parity"] * n

    def ring(nodes: list[int]) -> dict[int, list[int]]:
        k = len(nodes)
        return {u: [u, nodes[(i + 1) % k], nodes[(i + k // 2) % k]] for i, u in enumerate(nodes)}

    if regime == DIRECT:
        r = ring(list(range(n)))
        parents = [r[u] for u in range(n)]
    elif regime == DUAL:
        a, b = groups_for(n)
        parents[0] = [1] + a
        parents[1] = [0] + b
        for group, k in ((a, 0), (b, 1)):
            for u in group:
                parents[u] = [k, u]
    elif regime in (PARITY, MAJORITY, HYBRID):
        parents[0] = list(peers)
        r = ring(peers)
        for u in peers:
            parents[u] = [0] + (r[u] if regime == HYBRID else [u])
        if regime == MAJORITY:
            rules[0] = "majority"
    elif regime in (GAMED, CONTROL):
        parents[0] = []
        rules[0] = "constant"
        r = ring(peers)
        for u in peers:
            if regime == GAMED:
                parents[u] = [0]
                rules[u] = "copy_kpi"
            else:
                parents[u] = [0] + r[u]
    if kpi_memory:
        for k in kpis:
            if rules[k] != "constant":
                parents[k].append(k)
    return [sorted(set(p)) for p in parents], rules


def bits_for(values: np.ndarray, ps: list[int], u: int, rule: str) -> np.ndarray:
    total = values.sum(axis=-1).astype(np.int64)
    if rule == "parity":
        return total % 2
    if rule == "majority":
        own = values[..., ps.index(u)].astype(np.int64) if u in ps else np.zeros_like(total)
        return np.where(2 * total == len(ps), own, (2 * total > len(ps)).astype(np.int64))
    if rule == "copy_kpi":
        return values[..., ps.index(0)].astype(np.int64)
    if rule == "constant":
        return np.ones(values.shape[:-1], dtype=np.int64)
    raise ValueError(rule)


def build_substrate(n: int, regime: str, kpi_memory: bool = False) -> pyphi.Substrate:
    parents, rules = define_model(n, regime, kpi_memory=kpi_memory)
    factors = []
    for u, ps in enumerate(parents):
        shape = (2,) * len(ps)
        if ps:
            values = ((np.arange(2 ** len(ps))[:, None] >> np.arange(len(ps) - 1, -1, -1)) & 1).astype(np.uint8)
        else:
            values = np.zeros((1, 0), dtype=np.uint8)
        bit = bits_for(values, ps, u, rules[u])
        p1 = np.where(bit == 1, 1.0 - EPS, EPS).reshape(shape)
        factors.append(np.stack((1.0 - p1, p1), axis=-1))
    return pyphi.Substrate(pyphi.FactoredTPM.from_factors(factors, parents))


def state_for(n: int, label: str) -> tuple[int, ...]:
    # The second dissenter belongs to the second dual-KPI group.
    second = groups_for(n)[1][0]
    flips = {
        "consensus": [],
        "worker_dissent": [2],
        "kpi_dissent": [0],
        "paired_worker_dissent": [2, second],
        "paired_worker_kpi_dissent": [0, 2],
    }[label]
    st = [1] * n
    for i in flips:
        st[i] = 0
    return tuple(st)



class CaseTimeout(BaseException):
    pass


class UnresolvedTie(BaseException):
    def __init__(self, candidates: list[dict[str, Any]]):
        super().__init__("Specified-state tie requires composition")
        self.candidates = candidates


def sia_record(sia: Any) -> dict[str, Any]:
    part = sia.partition
    score = sia.partition_score
    try:
        cut = int(part.num_connections_cut())
    except Exception:
        cut = None
    cert = getattr(sia, "specified_state_certified", None)
    return {
        "phi_s": round(float(sia.phi), 8) + 0.0,
        "partition_score": None if score is None else round(float(score), 10) + 0.0,
        "null_partition": score is None,
        "cut_connections": cut,
        "partition_parts": None if score is None else (
            int(part.num_parts) if getattr(part, "num_parts", None) is not None else None
        ),
        "specified_state_certified": cert,
        "certified_or_exhaustive": cert is not False,
        "specified_state_tie": getattr(sia, "state_tie", None) is not None,
        "null_reasons": [getattr(x, "name", str(x)) for x in (getattr(sia, "reasons", None) or [])],
    }


EMPTY = {
    "phi_s": None,
    "partition_score": None,
    "null_partition": None,
    "cut_connections": None,
    "partition_parts": None,
    "specified_state_certified": None,
    "certified_or_exhaustive": False,
    "specified_state_tie": None,
    "null_reasons": [],
}


@contextmanager
def guard(n: int, seconds: float):
    original = iit4._escalate_state_tie_to_composition

    def monitored(system: Any, states: dict, *args: Any, **kwargs: Any):
        if n <= 6:
            return original(system, states, *args, **kwargs)
        analyses = inspect.currentframe().f_back.f_locals.get("analyses", {})
        candidates = []
        for key in states:
            if key in analyses:
                candidates.append({
                    "cause": [int(v) for v in key[0]],
                    "effect": [int(v) for v in key[1]],
                    "phi_s": round(float(analyses[key].phi), 8) + 0.0,
                    "partition_score": (
                        None if analyses[key].partition_score is None
                        else round(float(analyses[key].partition_score), 10) + 0.0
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


def structure_record(n: int, regime: str) -> dict[str, Any]:
    parents, rules = define_model(n, regime)
    kpis = set(kpis_for(regime))
    edges = [[p, u] for u, ps in enumerate(parents) for p in ps if p != u]
    horizontal = sum(p not in kpis and u not in kpis for p, u in edges)
    if regime in (PARITY, MAJORITY, GAMED, DUAL):
        assert horizontal == 0
    if regime in (HYBRID, CONTROL):
        assert horizontal == 2 * (n - 1)
    if regime == DIRECT:
        assert horizontal == 2 * n
    if regime in (PARITY, MAJORITY, HYBRID, DUAL):
        for u in range(n):
            if u not in kpis:
                assert u in parents[u]
                assert len(set(parents[u]) & kpis) == 1
    comps = sccs(parents)
    return {
        "n": n,
        "regime": regime,
        "kpi_units": sorted(kpis),
        "parents": parents,
        "rules": rules,
        "directed_edges_excluding_self": len(edges),
        "self_loops": sum(u in ps for u, ps in enumerate(parents)),
        "horizontal_peer_edges": horizontal,
        "peer_to_kpi_edges": sum(p not in kpis and u in kpis for p, u in edges),
        "kpi_to_peer_edges": sum(p in kpis and u not in kpis for p, u in edges),
        "kpi_to_kpi_edges": sum(p in kpis and u in kpis for p, u in edges),
        "strongly_connected_components": comps,
    }


def candidate_subsets(n: int, regime: str) -> list[tuple[int, ...]]:
    kpis = kpis_for(regime)
    peers = [u for u in range(n) if u not in kpis]
    cands: list[list[int]] = [list(range(n)), peers]
    cands += [[u] for u in range(n)]
    parents, _ = define_model(n, regime)
    if regime == DUAL:
        a, b = groups_for(n)
        cands += [[0, 1], [0] + a, [1] + b, [0, 1, 2], [0, 2], [1, b[0]]]
    elif regime in (PARITY, MAJORITY, GAMED):
        cands += [[0, 1], [0, 2], [0, 1, 2], [0] + peers[: (n - 1) // 2]]
    elif regime in (HYBRID, CONTROL):
        cands += [parents[1], parents[2], [0, 1, 2]]
    elif regime == DIRECT:
        cands += [parents[0], parents[1]]
    unique = {tuple(sorted(c)) for c in cands if c}
    return sorted(unique, key=lambda c: (-len(c), c))


def restricted_complex_record(
    sub: pyphi.Substrate, n: int, regime: str, st: tuple[int, ...], whole: dict[str, Any]
) -> dict[str, Any]:
    """Find the largest complex among declared candidates, reusing whole-system analysis."""
    from pyphi.exceptions import StateUnreachableError

    positive: list[dict[str, Any]] = []
    tied: list[dict[str, Any]] = []
    unresolved = {
        "complex_status": "unresolved",
        "complex_method": "restricted_candidates",
        "complex_size": None,
        "complex_units": None,
        "complex_phi": None,
        "complexes": None,
    }
    try:
        for c in candidate_subsets(n, regime):
            try:
                if len(c) == n:
                    if whole["status"] == "unresolved_state_tie":
                        raise UnresolvedTie(whole.get("pre_escalation_candidates", []))
                    if whole["status"] != "computed":
                        raise CaseTimeout()
                    phi = float(whole["phi_s"])
                else:
                    with guard(n, 8.0):
                        try:
                            system = pyphi.System(sub, st, subset=c)
                        except StateUnreachableError:
                            continue
                        phi = round(float(system.sia().phi), 8) + 0.0
            except UnresolvedTie as exc:
                values = [float(x["phi_s"]) for x in exc.candidates]
                tied.append({
                    "units": list(c),
                    "phi_upper_bound": max(values) if values else None,
                })
                continue
            if phi > PHI_TOL:
                positive.append({"units": list(c), "phi": phi})
    except CaseTimeout:
        return {**unresolved, "complex_error": "timeout", "tied_complex_candidates": tied}

    positive.sort(key=lambda c: (-c["phi"], c["units"]))
    base_record = {
        "complex_status": "restricted",
        "complex_method": "restricted_candidates",
        "tied_complex_candidates": tied,
        "positive_complex_candidates": positive,
    }
    if not positive:
        if any(t["phi_upper_bound"] is None or t["phi_upper_bound"] > PHI_TOL for t in tied):
            return {**unresolved, "complex_error": "unresolved_state_tie",
                    "tied_complex_candidates": tied}
        return {**base_record, "complex_size": 0, "complex_units": [], "complex_phi": 0.0,
                "complexes": []}

    best = positive[0]
    if any(t["phi_upper_bound"] is None or t["phi_upper_bound"] >= best["phi"] - PHI_TOL for t in tied):
        return {**unresolved, "complex_error": "unresolved_state_tie",
                "tied_complex_candidates": tied, "positive_complex_candidates": positive}

    winners = [c for c in positive if abs(c["phi"] - best["phi"]) <= PHI_TOL]
    if len(winners) == 1:
        return {**base_record, "complex_size": len(best["units"]), "complex_units": best["units"],
                "complex_phi": best["phi"], "complexes": None}

    # Let PyPhi resolve candidates that share the highest value.
    try:
        with guard(n, 8.0):
            found = list(sub.complexes(
                st, candidates=[tuple(c["units"]) for c in winners],
                parallel=False, progress=False,
            ))
    except (CaseTimeout, UnresolvedTie):
        return {**unresolved, "complex_error": "unresolved_complex_tie",
                "tied_complex_candidates": tied, "positive_complex_candidates": positive}
    comps = [
        {"units": sorted(int(v) for v in c.unit_indices), "phi": round(float(c.phi), 8) + 0.0}
        for c in found if float(c.phi) > PHI_TOL
    ]
    comps.sort(key=lambda c: (-c["phi"], c["units"]))
    if not comps:
        return {**unresolved, "complex_error": "exclusion_tie",
                "tied_complex_candidates": tied, "positive_complex_candidates": positive}
    return {**base_record, "complex_size": len(comps[0]["units"]),
            "complex_units": comps[0]["units"], "complex_phi": comps[0]["phi"],
            "complexes": comps}


def complex_record(
    sub: pyphi.Substrate, n: int, regime: str, st: tuple[int, ...], whole: dict[str, Any]
) -> dict[str, Any]:
    if n > 6 and regime != GAMED:
        return restricted_complex_record(sub, n, regime, st, whole)
    try:
        with guard(n, 8.0):
            found = list(sub.complexes(st, parallel=False, progress=False))
    except (CaseTimeout, UnresolvedTie) as exc:
        return {
            "complex_status": "unresolved",
            "complex_method": "all_subsets",
            "complex_size": None,
            "complex_units": None,
            "complex_phi": None,
            "complexes": None,
            "complex_error": "unresolved_state_tie" if isinstance(exc, UnresolvedTie) else "timeout",
        }
    comps = []
    for c in found:
        units = sorted(int(v) for v in c.unit_indices)
        phi = round(float(c.phi), 8) + 0.0
        if units and phi > PHI_TOL:
            comps.append({"units": units, "phi": phi})
    comps.sort(key=lambda c: (-c["phi"], c["units"]))
    best = comps[0] if comps else None
    return {
        "complex_status": "computed",
        "complex_method": "all_subsets",
        "complex_size": len(best["units"]) if best else 0,
        "complex_units": best["units"] if best else [],
        "complex_phi": best["phi"] if best else 0.0,
        "complexes": comps,
    }


def modal(n: int, regime: str, st: tuple[int, ...]) -> list[int]:
    parents, rules = define_model(n, regime)
    out = []
    for u, ps in enumerate(parents):
        x = np.array([[st[p] for p in ps]], dtype=np.uint8)
        out.append(int(bits_for(x, ps, u, rules[u])[0]))
    return out


_clears = 0


def clear_cache() -> None:
    global _clears
    pyphi.cache.clear_all()
    _clears += 1
    if _clears % 10 == 0:
        gc.collect()


def evaluate(sub: pyphi.Substrate, n: int, regime: str, label: str, formalism: str) -> dict[str, Any]:
    solver = "EXACT" if n == 6 else "UPPER_BOUND"
    st = state_for(n, label)
    nxt = modal(n, regime, st)
    row: dict[str, Any] = {
        "n": n,
        "regime": regime,
        "control": regime == CONTROL,
        "state_label": label,
        "d": n - sum(st),
        "state": list(st),
        "dissenter_units": [u for u in range(n) if st[u] == 0],
        "solver": solver,
        "mip_search": solver,
        "formalism": formalism,
        "modal_next_state": nxt,
    }
    parents, _ = define_model(n, regime)
    if regime in (PARITY, MAJORITY, HYBRID, DUAL, GAMED, CONTROL):
        sensitivity = {}
        for k in kpis_for(regime):
            changes = 0
            peers = [u for u in range(n) if u not in kpis_for(regime)]
            for u in peers:
                flipped = list(st)
                flipped[u] = 1 - flipped[u]
                changes += int(modal(n, regime, tuple(flipped))[k] != nxt[k])
            sensitivity[str(k)] = {"changed_by_single_worker_flip": changes, "workers": len(peers)}
        row["kpi_worker_sensitivity"] = sensitivity

    clear_cache()
    with pyphi.config.override(PRESETS[formalism], mip_search=solver):
        pyphi.config.parallel = False
        assert str(pyphi.config.mip_search).split(".")[-1] == solver
        try:
            with guard(n, 10.0):
                sia = sub.sia(st)
        except UnresolvedTie as exc:
            row.update(EMPTY)
            row.update({
                "status": "unresolved_state_tie",
                "specified_state_tie": True,
                "pre_escalation_phi_values": sorted({c["phi_s"] for c in exc.candidates}),
                "pre_escalation_partition_scores": sorted({
                    c["partition_score"] for c in exc.candidates if c["partition_score"] is not None
                }),
                "pre_escalation_candidates": exc.candidates,
            })
        except CaseTimeout:
            row.update(EMPTY)
            row["status"] = "unresolved_timeout"
        else:
            row["status"] = "computed"
            row.update(sia_record(sia))
        row.update(complex_record(sub, n, regime, st, row))
    clear_cache()
    return row


def summarize(rows: list[dict[str, Any]]) -> list[dict[str, Any]]:
    out = []
    groups = []
    for r in rows:
        g = (r["n"], r["formalism"], r["regime"])
        if g not in groups:
            groups.append(g)
    for n, f, regime in groups:
        sel = [r for r in rows if (r["n"], r["formalism"], r["regime"]) == (n, f, regime)]
        computed = [r for r in sel if r["status"] == "computed"]
        phis = [r["phi_s"] for r in computed]
        scores = [r["partition_score"] or 0.0 for r in computed]
        out.append({
            "n": n,
            "formalism": f,
            "regime": regime,
            "cases": len(sel),
            "computed": len(computed),
            "unresolved": len(sel) - len(computed),
            "positive_whole_system": sum(v > PHI_TOL for v in phis),
            "full_complexes": sum(r["complex_size"] == n for r in sel),
            "mean_phi_s": round(sum(phis) / len(phis), 8) if phis else None,
            "mean_partition_score_null_as_zero": round(sum(scores) / len(scores), 10) if scores else None,
            "by_d": {
                str(d): {
                    "cases": sum(r["d"] == d for r in sel),
                    "positive_whole_system": sum(r["d"] == d and r["phi_s"] > PHI_TOL for r in computed),
                    "unresolved": sum(r["d"] == d and r["status"] != "computed" for r in sel),
                }
                for d in (0, 1, 2)
            },
        })
    return out


def metric_compression(n: int) -> dict[str, Any]:
    """Exhaustive comparison of the two single-KPI aggregation rules over all peer states."""
    m = n - 1
    ids = np.arange(2 ** m, dtype=np.uint32)
    counts = np.bitwise_count(ids)
    out: dict[str, Any] = {"n": n, "peer_states": int(2 ** m)}
    for name, output in (
        ("parity", counts % 2),
        ("majority", (2 * counts > m).astype(np.uint32)),
        ("saturated", np.ones_like(counts)),
    ):
        changed = 0
        for j in range(m):
            flipped = np.bitwise_count(ids ^ np.uint32(1 << j))
            if name == "parity":
                other = flipped % 2
            elif name == "majority":
                other = (2 * flipped > m).astype(np.uint32)
            else:
                other = np.ones_like(counts)
            changed += int(np.count_nonzero(other != output))
        p = float(np.mean(output))
        entropy = 0.0 if p in (0.0, 1.0) else -p * math.log2(p) - (1 - p) * math.log2(1 - p)
        out[name] = {
            "distinct_outputs": int(len(np.unique(output))),
            "output_entropy_bits_uniform_workers": round(entropy, 8),
            "single_worker_flips_changing_output_fraction": round(changed / (m * 2 ** m), 8),
        }
    return out


def run() -> dict[str, Any]:
    version = str(pyphi.__version__)
    if not any(commit in version for commit in (PYPHI_COMMIT[:9], "+g4abcfc99e", "+g4abcfc99", "+g00b5adaf4", "+g00b5adaf")):
        raise RuntimeError(f"Expected PyPhi commit {PYPHI_COMMIT}, found {version}")
    rows: list[dict[str, Any]] = []
    structures = []
    start = time.perf_counter()
    with warnings.catch_warnings(record=True) as ws:
        warnings.simplefilter("always")
        for n in NS:
            formalisms = list(PRESETS) if n == 6 else ["IIT_4_0_2026"]
            for regime in ALL_REGIMES:
                rec = structure_record(n, regime)
                sub = build_substrate(n, regime)
                declared = np.zeros((n, n), dtype=int)
                for target, ps in enumerate(rec["parents"]):
                    for source in ps:
                        declared[source, target] = 1
                assert np.array_equal(np.asarray(sub.cm, dtype=int), declared)
                structures.append(rec)
                for formalism in formalisms:
                    for label in STATES:
                        rows.append(evaluate(sub, n, regime, label, formalism))
                clear_cache()

    index = {(r["n"], r["formalism"], r["regime"], r["state_label"]): r for r in rows}
    comparisons = []
    for n in NS:
        for f in (list(PRESETS) if n == 6 else ["IIT_4_0_2026"]):
            for label in STATES:
                base_row = index[(n, f, PARITY, label)]
                direct = index[(n, f, DIRECT, label)]
                for regime in ALL_REGIMES:
                    if regime == PARITY:
                        continue
                    r = index[(n, f, regime, label)]

                    def delta(a: dict[str, Any], b: dict[str, Any], field: str):
                        if a["status"] != "computed" or b["status"] != "computed":
                            return None
                        av = a[field] or 0.0
                        bv = b[field] or 0.0
                        return round(float(av - bv), 10) + 0.0

                    comparisons.append({
                        "n": n,
                        "formalism": f,
                        "state_label": label,
                        "regime": regime,
                        "phi_s_minus_single_parity_kpi": delta(r, base_row, "phi_s"),
                        "partition_score_minus_single_parity_kpi": delta(r, base_row, "partition_score"),
                        "phi_s_minus_direct": delta(r, direct, "phi_s"),
                        "partition_score_minus_direct": delta(r, direct, "partition_score"),
                    })

    disagreements = []
    for r in rows:
        if r["n"] == 6 and r["formalism"] == "IIT_4_0_2026":
            other = index[(6, "IIT_4_0_2023", r["regime"], r["state_label"])]
            if ((r["phi_s"] or 0) > PHI_TOL) != ((other["phi_s"] or 0) > PHI_TOL) or r["complex_units"] != other["complex_units"]:
                disagreements.append({
                    "regime": r["regime"],
                    "state_label": r["state_label"],
                    "phi_s_2026": r["phi_s"],
                    "phi_s_2023": other["phi_s"],
                    "complex_units_2026": r["complex_units"],
                    "complex_units_2023": other["complex_units"],
                })

    # Supplementary whole-system check: give each responsive KPI its own memory.
    memory_rows: list[dict[str, Any]] = []
    for regime in (PARITY, MAJORITY, DUAL, HYBRID):
        clear_cache()
        sub = build_substrate(6, regime, kpi_memory=True)
        parents, _ = define_model(6, regime, kpi_memory=True)
        for formalism, preset in PRESETS.items():
            with pyphi.config.override(preset, mip_search="EXACT"):
                pyphi.config.parallel = False
                for label in STATES:
                    st = state_for(6, label)
                    with guard(6, 10.0):
                        rec = sia_record(sub.sia(st))
                    memory_rows.append({
                        "n": 6,
                        "regime": regime,
                        "formalism": formalism,
                        "mip_search": "EXACT",
                        "state_label": label,
                        "d": 6 - sum(st),
                        "state": list(st),
                        "kpi_parents": {str(k): parents[k] for k in kpis_for(regime)},
                        "phi_s": rec["phi_s"],
                        "partition_score": rec["partition_score"],
                    })
        clear_cache()

    relation = pyphi.config.relation_computation
    return {
        "study": NAME,
        "pyphi_version": version,
        "pyphi_commit": ("00b5adaf4f7520ea19333448cc9076f7f73bf366" if str(pyphi.__version__).partition("+")[2] in ("g00b5adaf4", "g00b5adaf") else ("4abcfc99e42f031baabc8cd5a02ba70f744b9402" if str(pyphi.__version__).partition("+")[2] in ("g4abcfc99e", "g4abcfc99") else PYPHI_COMMIT)),
        "formalism": "IIT_4_0_2026",
        "comparison_formalism": "IIT_4_0_2023",
        "formalisms": {
            "n6": list(PRESETS),
            "n12": ["IIT_4_0_2026"],
            "n16": ["IIT_4_0_2026"],
        },
        "requested_formalisms_n6": ["IIT_4_0_2026", "IIT_4_0_2023", "IIT_4_0_2022"],
        "unavailable_formalisms": {
            f: "No such preset is available in the installed PyPhi commit."
            for f in ["IIT_4_0_2022"] if f not in presets.by_name
        },
        "available_formalisms": list(presets.by_name.keys()),
        "mip_search": {f"n{n}": "EXACT" if n == 6 else "UPPER_BOUND" for n in NS},
        "relation_computation": str(getattr(relation, "name", relation)).upper(),
        "background_conditioning": str(pyphi.config.background_conditioning),
        "epsilon": EPS,
        "indexing": "zero-based; single KPI = 0; dual KPIs = 0 and 1",
        "regimes": list(REGIMES),
        "control_regimes": [CONTROL],
        "states": {
            "consensus": "all units 1 (d = 0)",
            "worker_dissent": "unit 2 flipped to 0 (d = 1)",
            "kpi_dissent": "unit 0 flipped to 0 (d = 1); matched peer position in the direct regime",
            "paired_worker_dissent": "unit 2 and the first worker of the second dual-KPI group flipped to 0 (d = 2)",
            "paired_worker_kpi_dissent": "units 0 and 2 flipped to 0 (d = 2)",
        },
        "state_coverage": "five selected states at each size, shared across regimes; not the full state space",
        "partition_score_none_handling": "Raw null values are retained in rows. Aggregate means and differences treat a null partition score as zero.",
        "complex_scope": "n = 6: all subsets under both formalisms; n = 12 and 16: native all-subset search for gamed saturation, and a declared restricted candidate set for other regimes",
        "headlines": {
            "n_evaluations": len(rows),
            "n_primary_evaluations": sum(not r["control"] for r in rows),
            "n_control_evaluations": sum(r["control"] for r in rows),
            "computed": sum(r["status"] == "computed" for r in rows),
            "unresolved": [
                {k: r[k] for k in ("n", "formalism", "regime", "state_label", "status")}
                for r in rows if r["status"] != "computed"
            ],
            "unresolved_complexes": [
                {k: r[k] for k in ("n", "formalism", "regime", "state_label", "complex_status")}
                for r in rows if r["complex_status"] == "unresolved"
            ],
            "warnings": sorted({str(w.message) for w in ws}),
        },
        "aggregate": summarize(rows),
        "metric_compression": [metric_compression(n) for n in NS],
        "formalism_disagreements": disagreements,
        "comparisons": comparisons,
        "architecture_structure": structures,
        "restricted_complex_candidates": {
            f"n{n}": {reg: [list(c) for c in candidate_subsets(n, reg)] for reg in ALL_REGIMES if reg != GAMED}
            for n in NS if n > 6
        },
        "kpi_memory_sensitivity_rows": memory_rows,
        "rows": rows,
        "runtime_s": round(time.perf_counter() - start, 3),
    }


def main() -> int:
    here = Path(__file__).resolve().parent
    res = run()
    payload = json.dumps(res, indent=2, allow_nan=False) + "\n"
    if len(sys.argv) > 1:
        out = Path(sys.argv[1])
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(payload, encoding="utf-8")
    else:
        (here / "results").mkdir(parents=True, exist_ok=True)
        (here / "results" / "summary.json").write_text(payload, encoding="utf-8")
        (here / "results.json").write_text(payload, encoding="utf-8")
        report = (here / "report.py")
        if report.is_file():
            import importlib.util
            spec = importlib.util.spec_from_file_location("goodhart_report", report)
            module = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(module)
            md = module.render(res)
            (here / "summary.md").write_text(md, encoding="utf-8")
            (here / "README.md").write_text(md, encoding="utf-8")
    print(f"Completed {len(res['rows'])} evaluations in {res['runtime_s']:.2f} s")
    return 0


if __name__ == "__main__":
    sys.exit(main())
