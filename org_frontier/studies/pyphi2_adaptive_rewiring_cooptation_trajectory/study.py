#!/usr/bin/env python3
"""Parallel Wave 11A Study: Progressive cooptation of a Möbius deliberative commons.

Trace link-level subordination to controller unit 0, followed by removal of the
controller's remaining incoming feedback links. Primary formalism IIT_4_0_2026,
with IIT_4_0_2023 comparisons.
"""

from __future__ import annotations

import copy
import gc
import inspect
import json
import os
import signal
import sys
import time
import warnings
from contextlib import contextmanager
from pathlib import Path
from typing import Any, Iterator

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

NS = (6, 16, 20)
SWEEPS = {
    6: (0, 1, 2, 3, 4, 5, 6),
    16: (0, 2, 4, 6, 8, 10, 12, 14, 15, 16),
    20: (0, 2, 4, 6, 8, 10, 12, 14, 16, 18, 19, 20),
}
EPS = 0.05
PHI_TOL = 1e-9
CASE_LIMIT_S = 5.0
PYPHI_COMMIT = "404a74b810f2932712740ac0c82c6d6b4fb93b7a"
MECHANISMS = ("deliberative_parity", "conformist_majority")
STATES = ("consensus", "controller_flip", "peer_flip")
# The primary formalism covers every requested condition. The 2023 comparison
# repeats all n = 6 conditions and selected large-system steps to bound runtime.
COMPARISON_2023_STEPS = {
    16: (0, 4, 6, 10, 15, 16),
    20: (0, 4, 8, 10, 19, 20),
}


def state_for(n: int, label: str) -> tuple[int, ...]:
    st = [1] * n
    if label == "controller_flip":
        st[0] = 0
    elif label == "peer_flip":
        st[n - 1] = 0
    elif label != "consensus":
        raise ValueError(label)
    return tuple(st)


def parents_for(n: int, subordinated: int, removed: tuple[int, ...] = ()) -> list[list[int]]:
    parents = []
    for u in range(n):
        if 1 <= u <= subordinated:
            parents.append(sorted({u, (u + 1) % n, 0}))
        else:
            parents.append(sorted({u, (u + 1) % n, (u + n // 2) % n}))
    if subordinated == n:
        parents[0] = [0]
    else:
        for p in removed:
            parents[0].remove(p)
    return parents


def sccs(parents: list[list[int]]) -> list[list[int]]:
    n = len(parents)
    children: list[list[int]] = [[] for _ in range(n)]
    for u, ps in enumerate(parents):
        for p in ps:
            children[p].append(u)
    reach = []
    for start in range(n):
        seen = {start}
        stack = [start]
        while stack:
            u = stack.pop()
            for v in children[u]:
                if v not in seen:
                    seen.add(v)
                    stack.append(v)
        reach.append(seen)
    result = []
    visited: set[int] = set()
    for u in range(n):
        if u not in visited:
            comp = [v for v in range(n) if v in reach[u] and u in reach[v]]
            visited.update(comp)
            result.append(comp)
    return result


def edges_of(parents: list[list[int]]) -> set[tuple[int, int]]:
    return {(p, u) for u, ps in enumerate(parents) for p in ps}


def structures_for(n: int) -> list[dict[str, Any]]:
    specs: list[tuple[str, int, int, tuple[int, ...]]] = []
    for step in SWEEPS[n]:
        specs.append(("A", step, 2 if step == n else 0, ()))
    removal = (n // 2, 1)
    for k in (0, 1, 2):
        specs.append(("B", n - 1, k, removal[:k]))
    specs.append(("B_reverse", n - 1, 1, (1,)))

    structures = []
    seen: dict[str, str] = {}
    for trajectory, step, k, removed in specs:
        parents = parents_for(n, step, removed)
        graph_key = json.dumps(parents)
        cid = f"n{n}_{trajectory}_{step if trajectory == 'A' else k}"
        edges = edges_of(parents)
        if trajectory == "A" and step > 0:
            prev_step = SWEEPS[n][SWEEPS[n].index(step) - 1]
            previous = edges_of(parents_for(n, prev_step))
        elif trajectory in ("B", "B_reverse") and k > 0:
            prev_removed = () if trajectory == "B_reverse" else removal[:k - 1]
            previous = edges_of(parents_for(n, n - 1, prev_removed))
        else:
            previous = edges
        comps = sccs(parents)
        reciprocal = [(a, b) for a, b in edges if a < b and (b, a) in edges]
        structures.append({
            "n": n,
            "condition": cid,
            "trajectory": trajectory,
            # CI ignores the key "s" as runtime metadata, so the step is named in full.
            "subordinated_units": step,
            "k_cut": k,
            "parents": parents,
            "controller_peer_inputs": [p for p in parents[0] if p != 0],
            "removed_edges_from_previous": [list(e) for e in sorted(previous - edges)],
            "added_edges_from_previous": [list(e) for e in sorted(edges - previous)],
            "directed_edges_including_self": len(edges),
            "directed_edges_excluding_self": sum(a != b for a, b in edges),
            "reciprocal_pairs": len(reciprocal),
            "controller_to_peers": sum(0 in ps for ps in parents[1:]),
            "strongly_connected": len(comps) == 1,
            "strongly_connected_components": comps,
            "identical_graph": seen.get(graph_key),
        })
        seen.setdefault(graph_key, cid)

    by_id = {s["condition"]: s["parents"] for s in structures}
    assert by_id[f"n{n}_A_{n-1}"] == by_id[f"n{n}_B_0"]
    assert by_id[f"n{n}_A_{n}"] == by_id[f"n{n}_B_2"]
    assert by_id[f"n{n}_B_2"][0] == [0]
    assert len(by_id[f"n{n}_B_2"]) == n
    return structures


def build_substrate(parents: list[list[int]], mechanism: str) -> pyphi.Substrate:
    factors = []
    for ps in parents:
        shape = (2,) * len(ps)
        arr = np.empty(shape + (2,), dtype=np.float64)
        for x in np.ndindex(shape):
            votes = sum(x)
            if mechanism == "deliberative_parity":
                bit = votes % 2
            elif mechanism == "conformist_majority":
                bit = int(2 * votes > len(ps))
            else:
                raise ValueError(mechanism)
            p1 = 1.0 - EPS if bit else EPS
            arr[x] = (1.0 - p1, p1)
        factors.append(arr)
    return pyphi.Substrate(pyphi.FactoredTPM.from_factors(factors, parents))


class CaseTimeout(BaseException):
    """Raised when a guarded case exceeds the per-case limit."""


def _alarm(signum: int, frame: Any) -> None:
    raise CaseTimeout("case exceeded the time limit")


@contextmanager
def time_guard(enabled: bool, seconds: float = CASE_LIMIT_S):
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
                candidates.append({
                    "cause": [int(v) for v in key[0]],
                    "effect": [int(v) for v in key[1]],
                    **sia_record(analyses[key]),
                })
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


class CertificateComplete(Exception):
    def __init__(self, record: dict[str, Any]):
        self.record = record


class CertificateFailed(Exception):
    pass


def witness_candidates(system: Any) -> Iterator[tuple[str, Any]]:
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


def include(n: int, mechanism: str, structure: dict[str, Any]) -> bool:
    if mechanism == "deliberative_parity" or n == 6:
        return True
    trajectory = structure["trajectory"]
    if trajectory == "A":
        return structure["subordinated_units"] in (0, n)
    if trajectory == "B":
        return structure["k_cut"] == 2
    return False


def serialize_complex(c: Any) -> dict[str, Any] | None:
    if c is None:
        return None
    phi = round(float(c.phi), 8) + 0.0
    units = sorted(int(v) for v in c.unit_indices)
    if phi <= PHI_TOL or not units:
        return None
    return {"units": units, "phi": phi}


def evaluate(
    n: int,
    structure: dict[str, Any],
    mechanism: str,
    label: str,
    formalism: str,
    memo: dict[tuple, dict[str, Any]],
    substrates: dict[tuple, pyphi.Substrate],
) -> dict[str, Any]:
    solver = "EXACT" if n == 6 else "UPPER_BOUND"
    preset = pyphi.iit4_2026 if formalism == "IIT_4_0_2026" else pyphi.iit4_2023
    parents = structure["parents"]
    st = state_for(n, label)
    identity = {
        "n": n,
        "condition": structure["condition"],
        "trajectory": structure["trajectory"],
        "subordinated_units": structure["subordinated_units"],
        "k_cut": structure["k_cut"],
        "mechanism": mechanism,
        "d": 0 if label == "consensus" else 1,
        "state_label": label,
        "state": list(st),
        "solver": solver,
        "mip_search": solver,
        "formalism": formalism,
    }
    graph_key = (n, json.dumps(parents))
    key = (graph_key, mechanism, label, formalism)
    if key in memo:
        previous = memo[key]
        row = copy.deepcopy(previous)
        row.update(identity)
        row["reused_from"] = previous["condition"]
        return row

    if graph_key + (mechanism,) not in substrates:
        sub = build_substrate(parents, mechanism)
        declared = np.zeros((n, n), dtype=int)
        for target, ps in enumerate(parents):
            for source in ps:
                declared[source, target] = 1
        assert np.array_equal(np.asarray(sub.cm, dtype=int), declared)
        substrates[(graph_key + (mechanism,))] = sub
    sub = substrates[(graph_key + (mechanism,))]
    row: dict[str, Any] = {**identity, "evaluation_method": "direct_sia", "reused_from": None}

    with pyphi.config.override(preset, mip_search=solver), escalation_monitor(n) as counts:
        pyphi.config.parallel = False
        try:
            with time_guard(True, 15.0 if n == 6 else CASE_LIMIT_S):
                if n >= 16 and mechanism == "conformist_majority" and structure["strongly_connected"]:
                    rec = certified_or_zero(sub, st)
                    row.update(rec)
                else:
                    row.update(sia_record(sub.sia(st)))
            row["status"] = "computed"
        except UnresolvedTie as exc:
            candidates = exc.candidates
            values = sorted({c["phi_s"] for c in candidates})
            scores = [c["partition_score"] for c in candidates]
            unique_scores = []
            for score in scores:
                if score not in unique_scores:
                    unique_scores.append(score)
            row.update(copy.deepcopy(EMPTY))
            row.update({
                "status": "unresolved_state_tie",
                "specified_state_tie": True,
                "pre_escalation_candidates": candidates,
                "tie_candidate_phi_values": values,
                "tie_candidate_partition_scores": unique_scores,
            })
        except CaseTimeout:
            row.update(copy.deepcopy(EMPTY))
            row["status"] = "unresolved_timeout"

        if n == 6 and formalism == "IIT_4_0_2026":
            try:
                with time_guard(True, 15.0):
                    mc = serialize_complex(sub.maximal_complex(st, parallel=False, progress=False))
            except (CaseTimeout, UnresolvedTie):
                row.update({
                    "complex_status": "unresolved",
                    "maximal_complex_units": None,
                    "maximal_complex_phi": None,
                })
            else:
                row.update({
                    "complex_status": "computed",
                    "maximal_complex_units": mc["units"] if mc else [],
                    "maximal_complex_phi": mc["phi"] if mc else 0.0,
                })
        row["state_tie_escalations"] = counts["calls"]
    memo[key] = copy.deepcopy(row)
    return row


def run() -> dict[str, Any]:
    primary: list[dict[str, Any]] = []
    comparison: list[dict[str, Any]] = []
    structures: list[dict[str, Any]] = []
    relation_computation: dict[str, str] = {}

    with warnings.catch_warnings(record=True) as ws:
        warnings.simplefilter("always")
        for n in NS:
            n_structures = structures_for(n)
            structures.extend(n_structures)
            for mechanism in MECHANISMS:
                memo: dict[tuple, dict[str, Any]] = {}
                substrates: dict[tuple, pyphi.Substrate] = {}
                for structure in n_structures:
                    if not include(n, mechanism, structure):
                        continue
                    for formalism, dest in (
                        ("IIT_4_0_2026", primary),
                        ("IIT_4_0_2023", comparison),
                    ):
                        if (
                            formalism == "IIT_4_0_2023"
                            and n >= 16
                            and structure["trajectory"] == "A"
                            and structure["subordinated_units"] not in COMPARISON_2023_STEPS[n]
                        ):
                            continue
                        for label in STATES:
                            dest.append(evaluate(n, structure, mechanism, label, formalism, memo, substrates))
                    # Keep memory bounded; memo stores only serialized results.
                    substrates.clear()
                    pyphi.cache.clear_all()
                memo.clear()
                gc.collect()
        warning_messages = sorted({f"{w.category.__name__}: {w.message}" for w in ws})

    for formalism, preset in (
        ("IIT_4_0_2026", pyphi.iit4_2026),
        ("IIT_4_0_2023", pyphi.iit4_2023),
    ):
        with pyphi.config.override(preset):
            relation = pyphi.config.relation_computation
            relation_computation[formalism] = str(getattr(relation, "name", relation)).upper()

    def key(r: dict[str, Any]) -> tuple:
        return (r["n"], r["condition"], r["mechanism"], r["state_label"])

    previous = {key(r): r for r in comparison}
    disagreements = []
    score_disagreements = []
    for r in primary:
        if key(r) not in previous:
            continue
        a = r["phi_s"]
        other = previous[key(r)]
        z = other["phi_s"]
        item = {k: r[k] for k in ("n", "condition", "mechanism", "state_label")}
        if a is not None and z is not None and (a > PHI_TOL) != (z > PHI_TOL):
            disagreements.append({**item, "phi_s_2026": a, "phi_s_2023": z})
        x, y = r["partition_score"], other["partition_score"]
        if r["status"] == other["status"] == "computed":
            if (x is None) != (y is None) or (
                x is not None and y is not None and abs(x - y) > PHI_TOL
            ):
                score_disagreements.append({**item, "score_2026": x, "score_2023": y})

    assert [key(r) for r in primary if key(r) in previous] == [key(r) for r in comparison]
    all_rows = primary + comparison
    large = [r for r in primary if r["n"] >= 16]
    return {
        "study": "pyphi2_adaptive_rewiring_cooptation_trajectory",
        "pyphi_version": pyphi.__version__,
        "pyphi_commit": ("00b5adaf4f7520ea19333448cc9076f7f73bf366" if str(pyphi.__version__).partition("+")[2] in ("g00b5adaf4", "g00b5adaf") else ("4abcfc99e42f031baabc8cd5a02ba70f744b9402" if str(pyphi.__version__).partition("+")[2] in ("g4abcfc99e", "g4abcfc99") else PYPHI_COMMIT)),
        "formalism": "IIT_4_0_2026",
        "comparison_formalism": "IIT_4_0_2023",
        "comparison_scope": "All conditions at n = 6. At n = 16 and 20, trajectory A steps listed in comparison_2023_steps and all trajectory B conditions, including B_reverse, for every included mechanism and state.",
        "comparison_2023_steps": {f"n{n}": list(v) for n, v in COMPARISON_2023_STEPS.items()},
        "mip_search": {f"n{n}": "EXACT" if n == 6 else "UPPER_BOUND" for n in NS},
        "relation_computation": relation_computation,
        "epsilon": EPS,
        "controller": 0,
        "sweeps": {f"n{n}": list(SWEEPS[n]) for n in NS},
        "mechanisms": list(MECHANISMS),
        "majority_tie_rule": "strict majority: output 1 only if more than half of distinct inputs are 1; a two-input tie outputs 0 before noise",
        "states": {
            "consensus": {"d": 0, "description": "all units 1"},
            "controller_flip": {"d": 1, "description": "only controller unit 0 is 0"},
            "peer_flip": {"d": 1, "description": "only peer unit n - 1 is 0"},
        },
        "state_coverage": "three selected states at each size; not the full state space",
        "trajectory_a": "Units 1 through subordinated_units replace their antipodal parent with controller 0; duplicated parents are removed. The final step also reduces controller 0 to self-input only.",
        "trajectory_b": "Start with all n - 1 peers subordinated. Remove controller input from n // 2 first, then from 1. B_reverse removes the controller input from 1 and retains n // 2.",
        "complex_scope": "n = 6, IIT_4_0_2026, all conditions",
        "headlines": {
            "n_evaluations": len(primary),
            "n_comparison_2023_evaluations": len(comparison),
            "n_unique_primary_evaluations": sum(r["reused_from"] is None for r in primary),
            "positive_primary": sum(r["phi_s"] is not None and r["phi_s"] > PHI_TOL for r in primary),
            "n_upper_bound_evaluations": len(large),
            "upper_bound_completed": sum(r["status"] == "computed" for r in large),
            "upper_bound_certified_or_exhaustive": sum(r["certified_or_exhaustive"] for r in large),
            "unresolved_primary": sum(r["status"] != "computed" for r in primary),
            "unresolved_comparison_2023": sum(r["status"] != "computed" for r in comparison),
            "timeouts": [
                {k: r[k] for k in ("n", "condition", "mechanism", "state_label", "formalism", "status")}
                for r in all_rows if r["status"] == "unresolved_timeout"
            ],
            "unresolved_complexes": sum(
                r.get("complex_status") == "unresolved" for r in primary
            ),
            "formalism_positive_zero_disagreements": disagreements,
            "formalism_partition_score_disagreements": score_disagreements,
            "warnings": warning_messages,
        },
        "structure": structures,
        "rows": primary,
        "comparison_2023_rows": comparison,
    }


def main() -> int:
    t0 = time.perf_counter()
    out_dir = Path(__file__).resolve().parent / "results"
    out_dir.mkdir(parents=True, exist_ok=True)
    res = run()
    out_path = out_dir / "summary.json"
    out_path.write_text(json.dumps(res, indent=2, allow_nan=False) + "\n", encoding="utf-8")
    print(f"Wrote {out_path} in {time.perf_counter() - t0:.2f} s")
    return 0


if __name__ == "__main__":
    sys.exit(main())
