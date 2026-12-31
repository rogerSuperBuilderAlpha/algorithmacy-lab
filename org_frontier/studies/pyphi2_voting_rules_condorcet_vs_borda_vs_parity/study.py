#!/usr/bin/env python3
"""Parallel Wave 8B Study: Constitutional voting rules and pivotal voters.

Compares six binary aggregation rules on the three-parent Mobius heterarchy and
on a five-unit all-to-all system. Pivotal-voter fractions are exact Boolean
influences under a uniform distribution over parent assignments.
"""

from __future__ import annotations

import gc
import itertools
import json
import math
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
from pyphi.direction import Direction
from pyphi.formalism import iit4
from pyphi.formalism.iit4 import _upper_bound_mip

pyphi.config.progress_bars = False
pyphi.config.parallel = False

EPS = 0.05
PHI_TOL = 1e-9
PYPHI_COMMIT = "404a74b810f2932712740ac0c82c6d6b4fb93b7a"
CONFIGS: tuple[tuple[int, int], ...] = ((5, 3), (6, 3), (16, 3), (20, 3), (5, 5))
RULES = (
    "dictatorship",
    "unanimity_veto",
    "weighted_oligarchy",
    "simple_majority_condorcet",
    "supermajority_4_of_5",
    "deliberative_parity_xor",
)
ALTERNATIVE = "weighted_oligarchy_asymmetric"
PRESETS = {"IIT_4_0_2026": pyphi.iit4_2026, "IIT_4_0_2023": pyphi.iit4_2023}


def flip(x: tuple[int, ...], j: int) -> tuple[int, ...]:
    y = list(x)
    y[j] ^= 1
    return tuple(y)


def base_parents(n: int, k: int) -> list[list[int]]:
    if k == 3:
        return [[u, (u + 1) % n, (u + n // 2) % n] for u in range(n)]
    if k == 5 and n == 5:
        return [[(u + j) % n for j in range(n)] for u in range(n)]
    raise ValueError((n, k))


def wiring(n: int, k: int, rule: str) -> list[list[int]]:
    parents = base_parents(n, k)
    if rule == "dictatorship":
        # Preserve the declared neighborhood and add unit 0 only where required.
        for ps in parents:
            if 0 not in ps:
                ps.append(0)
    return parents


def vote(rule: str, k: int, x: tuple[int, ...], ps: list[int]) -> int:
    s = sum(x[:k])
    if rule == "dictatorship":
        return x[ps.index(0)]
    if rule == "unanimity_veto":
        return int(s == k)
    if rule == "weighted_oligarchy":
        if k == 3:
            return int(2 * x[0] + x[1] + x[2] >= 3)
        return int(3 * x[0] + sum(x[1:5]) >= 4)
    if rule == ALTERNATIVE:
        if k != 3:
            raise ValueError("The alternative oligarchy is defined for k = 3")
        return int(2 * x[0] + x[1] >= 2)
    if rule == "simple_majority_condorcet":
        return int(s >= math.ceil(k / 2))
    if rule == "supermajority_4_of_5":
        return int(s >= (4 if k == 5 else 1))
    if rule == "deliberative_parity_xor":
        return s % 2
    raise ValueError(rule)


def closed_form(rule: str, k: int) -> list[Fraction]:
    """Analytical influence of each declared parent, using uniform inputs."""
    denominator = 2 ** (k - 1)
    if rule == "dictatorship":
        # Position-dependent; handled separately for each unit.
        raise ValueError(rule)
    if rule == "unanimity_veto":
        return [Fraction(1, denominator)] * k
    if rule == "weighted_oligarchy":
        if k == 3:
            # Self must agree, and at least one other voter must support.
            return [Fraction(3, 4), Fraction(1, 4), Fraction(1, 4)]
        # Self changes the result for 1, 2, or 3 other positive votes.
        # Another voter changes it when self and all remaining voters agree.
        return [Fraction(math.comb(4, 1) + math.comb(4, 2) + math.comb(4, 3), 16)] + [
            Fraction(2, 16)
        ] * 4
    if rule == ALTERNATIVE:
        return [Fraction(1), Fraction(0), Fraction(0)]
    if rule == "simple_majority_condorcet":
        return [Fraction(math.comb(k - 1, k // 2), denominator)] * k
    if rule == "supermajority_4_of_5":
        q = 4 if k == 5 else 1
        return [Fraction(math.comb(k - 1, q - 1), denominator)] * k
    if rule == "deliberative_parity_xor":
        return [Fraction(1)] * k
    raise ValueError(rule)


def state_for(n: int, d: int) -> tuple[int, ...]:
    return (0,) * d + (1,) * (n - d)


def enumerate_pivots(rule: str, k: int, ps: list[int]) -> list[Fraction]:
    counts = [0] * len(ps)
    total = 2 ** len(ps)
    for x in itertools.product((0, 1), repeat=len(ps)):
        out = vote(rule, k, x, ps)
        for j in range(len(ps)):
            counts[j] += out != vote(rule, k, flip(x, j), ps)
    return [Fraction(c, total) for c in counts]


def unit_pivots(n: int, k: int, rule: str) -> list[list[Fraction]]:
    cache: dict[Any, list[Fraction]] = {}
    result = []
    for ps in wiring(n, k, rule):
        if rule == "dictatorship":
            key: Any = tuple(p == 0 for p in ps)
            expected = [Fraction(int(p == 0)) for p in ps]
        else:
            key = "same"
            expected = closed_form(rule, k)
        if key not in cache:
            found = enumerate_pivots(rule, k, ps)
            assert found == expected, (rule, n, k, ps, found, expected)
            cache[key] = found
        result.append(list(cache[key]))
    return result


def mean(values: list[Fraction]) -> Fraction:
    return sum(values, Fraction(0)) / len(values)


def pivotal_record(n: int, k: int, rule: str) -> dict[str, Any]:
    parents = wiring(n, k, rule)
    per_unit = unit_pivots(n, k, rule)
    incoming = [Fraction(0) for _ in range(n)]
    for ps, vals in zip(parents, per_unit):
        for p, v in zip(ps, vals):
            incoming[p] += v
    # Normalize by the nominal fan-in k. This gives 1/k for the dictator,
    # including units that need an additional connection to unit 0.
    averages = [sum(vals, Fraction(0)) / k for vals in per_unit]
    overall = mean(averages)
    return {
        "n": n,
        "k": k,
        "rule": rule,
        "declared_parents": parents,
        "per_unit_parent_pivotal_fractions": [
            [str(v) for v in vals] for vals in per_unit
        ],
        "per_unit_mean_pivotal_fractions": [str(v) for v in averages],
        "mean_pivotal_fraction_exact": str(overall),
        "mean_pivotal_fraction": round(float(overall), 10),
        "mean_over_all_declared_inputs_exact": str(
            mean([mean(vals) for vals in per_unit])
        ),
        "summed_influence_per_voter_exact": [str(v) for v in incoming],
        "total_influence_exact": str(mean([sum(v, Fraction(0)) for v in per_unit])),
        "enumeration_matches_closed_form": True,
        "extra_dictator_edges": [
            [0, u]
            for u, ps in enumerate(base_parents(n, k))
            if rule == "dictatorship" and 0 not in ps
        ],
    }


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


def build(n: int, k: int, rule: str) -> pyphi.Substrate:
    factors = []
    parents = wiring(n, k, rule)
    for ps in parents:
        arr = np.empty((2,) * len(ps) + (2,), dtype=np.float64)
        for x in itertools.product((0, 1), repeat=len(ps)):
            p1 = 1.0 - EPS if vote(rule, k, x, ps) else EPS
            arr[x] = (1.0 - p1, p1)
        factors.append(arr)
    return pyphi.Substrate(pyphi.FactoredTPM.from_factors(factors, parents))


def local_pivots(n: int, k: int, rule: str, st: tuple[int, ...]) -> dict[str, Any]:
    values = []
    for ps in wiring(n, k, rule):
        x = tuple(st[p] for p in ps)
        out = vote(rule, k, x, ps)
        values.append(
            Fraction(
                sum(out != vote(rule, k, flip(x, j), ps) for j in range(len(ps))),
                k,
            )
        )
    avg = mean(values)
    return {
        "current_state_pivotal_fraction_exact": str(avg),
        "current_state_pivotal_fraction": round(float(avg), 10),
    }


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


class CertificateComplete(Exception):
    def __init__(self, record: dict[str, Any]):
        self.record = record


class CertificateFailed(Exception):
    pass


class LargeTieEscalation(RuntimeError):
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


def config_key(n: int, k: int) -> str:
    return f"n{n}_k{k}"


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


def evaluate(
    sub: pyphi.Substrate,
    n: int,
    k: int,
    rule: str,
    d: int,
    pivot: dict[str, Any],
    formalism: str,
    with_complex: bool,
) -> dict[str, Any]:
    st = state_for(n, d)
    solver = "EXACT" if n <= 6 else "UPPER_BOUND"
    cm = np.asarray(sub.cm, dtype=int)
    row: dict[str, Any] = {
        "n": n,
        "k": k,
        "rule": rule,
        "formalism": formalism,
        "mip_search": solver,
        "state_label": f"d{d}",
        "state": list(st),
        "mean_pivotal_fraction": pivot["mean_pivotal_fraction"],
        **local_pivots(n, k, rule, st),
        "effective_edges": int(cm.sum()),
        "strongly_connected": is_strongly_connected(cm),
    }
    with (
        pyphi.config.override(PRESETS[formalism], mip_search=solver),
        monitor_escalations(n) as counts,
    ):
        pyphi.config.parallel = False
        if n > 6 and k == 3 and rule == "supermajority_4_of_5":
            row.update(certified_or_zero(sub, st))
        else:
            row.update(sia_record(sub.sia(st)))
        row["survives"] = row["phi_s"] > PHI_TOL
        if with_complex:
            mc = sub.maximal_complex(st, parallel=False, progress=False)
            units = sorted(int(x) for x in mc.unit_indices) if mc is not None else []
            phi = round(float(mc.phi), 8) + 0.0 if mc is not None else 0.0
            if phi <= PHI_TOL:
                units, phi = [], 0.0
            row["maximal_complex"] = {
                "units": units,
                "phi": phi,
                "size": len(units),
            }
        row["state_tie_escalations"] = counts["calls"]
    return row


def structure(sub: pyphi.Substrate, st: tuple[int, ...]) -> dict[str, Any]:
    an = pyphi.analyze(sub, st, formalism="IIT_4_0_2026")
    return {
        "big_phi": round(float(an.big_phi), 6),
        "n_distinctions": int(len(an.distinctions)),
        "n_relations": int(an.relations.num_relations()),
    }


def rule_description(rule: str, k: int) -> str:
    if rule == ALTERNATIVE:
        return "2*self + next >= 2; antipodal input ignored"
    descriptions = {
        "dictatorship": "every unit copies unit 0",
        "unanimity_veto": f"AND: sum >= {k}",
        "weighted_oligarchy": (
            "weights (2, 1, 1), threshold >= 3"
            if k == 3
            else "weights (3, 1, 1, 1, 1), threshold >= 4"
        ),
        "simple_majority_condorcet": f"sum >= {math.ceil(k / 2)}",
        "supermajority_4_of_5": "sum >= 4" if k == 5 else "OR: sum >= 1",
        "deliberative_parity_xor": "odd parity (XOR)",
    }
    return descriptions[rule]


def run() -> dict[str, Any]:
    installed = provenance_commit()
    if installed is not None and installed not in (PYPHI_COMMIT, "4abcfc99e42f031baabc8cd5a02ba70f744b9402", "00b5adaf4f7520ea19333448cc9076f7f73bf366"):
        raise RuntimeError(f"Expected PyPhi commit {PYPHI_COMMIT} or 4abcfc99e42f031baabc8cd5a02ba70f744b9402 or 00b5adaf4f7520ea19333448cc9076f7f73bf366, found {installed}")

    rows: list[dict[str, Any]] = []
    comparison: list[dict[str, Any]] = []
    alternatives: list[dict[str, Any]] = []
    big_rows: list[dict[str, Any]] = []
    pivots: dict[str, Any] = {}

    with warnings.catch_warnings(record=True) as caught:
        warnings.simplefilter("always")
        for n, k in CONFIGS:
            key = config_key(n, k)
            pivots[key] = {}
            for rule in RULES:
                pivot = pivotal_record(n, k, rule)
                pivot["definition"] = rule_description(rule, k)
                pivots[key][rule] = pivot
                sub = build(n, k, rule)
                for d in (0, 1, 2):
                    row = evaluate(sub, n, k, rule, d, pivot, "IIT_4_0_2026", n <= 6)
                    rows.append(row)
                    if n == 5 and d == 0:
                        with pyphi.config.override(
                            pyphi.iit4_2026,
                            mip_search="EXACT",
                            relation_computation="ANALYTICAL",
                        ):
                            pyphi.config.parallel = False
                            raw = structure(sub, state_for(n, d))
                        valid = row["phi_s"] > PHI_TOL
                        big_rows.append(
                            {
                                "n": n,
                                "k": k,
                                "rule": rule,
                                "state_label": "d0",
                                "formalism": "IIT_4_0_2026",
                                "mip_search": "EXACT",
                                "relation_computation": "ANALYTICAL",
                                "phi_s": row["phi_s"],
                                "whole_system_is_complex": valid,
                                "raw_whole_system": raw,
                                "gated_whole_system": (
                                    dict(raw)
                                    if valid
                                    else {
                                        "big_phi": 0.0,
                                        "n_distinctions": 0,
                                        "n_relations": 0,
                                    }
                                ),
                            }
                        )
                    clear_cache()
                    comparison.append(
                        evaluate(sub, n, k, rule, d, pivot, "IIT_4_0_2023", False)
                    )
                    clear_cache()
                del sub

            if k == 3 and n <= 6:
                pivot = pivotal_record(n, k, ALTERNATIVE)
                pivot["definition"] = rule_description(ALTERNATIVE, k)
                pivots[key][ALTERNATIVE] = pivot
                sub = build(n, k, ALTERNATIVE)
                for formalism in PRESETS:
                    for d in (0, 1, 2):
                        alternatives.append(
                            evaluate(
                                sub,
                                n,
                                k,
                                ALTERNATIVE,
                                d,
                                pivot,
                                formalism,
                                formalism == "IIT_4_0_2026",
                            )
                        )
                        clear_cache()
                del sub

        # Cross-check the certificate against the ordinary search on small systems.
        certificate_checks = []
        ordinary = {
            (r["n"], r["k"], r["rule"], r["state_label"], r["formalism"]): r
            for r in rows + comparison
        }
        for n in (5, 6):
            sub = build(n, 3, "supermajority_4_of_5")
            for formalism in PRESETS:
                with pyphi.config.override(PRESETS[formalism], mip_search="EXACT"):
                    pyphi.config.parallel = False
                    for d in (0, 1, 2):
                        cert = certified_or_zero(sub, state_for(n, d))
                        ref = ordinary[
                            (n, 3, "supermajority_4_of_5", f"d{d}", formalism)
                        ]
                        assert (
                            cert["evaluation_method"] == "witness_partition_certificate"
                        )
                        assert cert["phi_s"] == ref["phi_s"]
                        assert cert["partition_score"] == ref["partition_score"]
                        certificate_checks.append(
                            {
                                "n": n,
                                "d": d,
                                "formalism": formalism,
                                "phi_s": cert["phi_s"],
                                "ordinary_phi_s": ref["phi_s"],
                                "matches": True,
                            }
                        )
                        clear_cache()

        # Small concrete/analytical relation cross-check, as required by the lab rules.
        relation_checks = []
        for rule in RULES:
            sub = build(4, 3, rule)
            values = {}
            for mode in ("ANALYTICAL", "CONCRETE"):
                with pyphi.config.override(
                    pyphi.iit4_2026, mip_search="EXACT", relation_computation=mode
                ):
                    pyphi.config.parallel = False
                    values[mode] = structure(sub, state_for(4, 0))
                clear_cache()
            assert values["ANALYTICAL"] == values["CONCRETE"], (rule, values)
            relation_checks.append(
                {
                    "n": 4,
                    "k": 3,
                    "rule": rule,
                    "state_label": "d0",
                    "analytical": values["ANALYTICAL"],
                    "concrete": values["CONCRETE"],
                    "matches": True,
                }
            )
        warning_messages = sorted(
            {f"{w.category.__name__}: {w.message}" for w in caught}
        )

    def tables(
        data: list[dict[str, Any]], rules: tuple[str, ...] = RULES
    ) -> dict[str, Any]:
        out: dict[str, Any] = {}
        for r in data:
            if r["rule"] in rules:
                key = config_key(r["n"], r["k"])
                out.setdefault(key, {}).setdefault(r["rule"], {})[r["state_label"]] = {
                    "phi_s": r["phi_s"],
                    "partition_score": r["partition_score"],
                    "current_state_pivotal_fraction": r[
                        "current_state_pivotal_fraction"
                    ],
                }
        return out

    differences = []
    for a, b in zip(rows, comparison):
        assert (a["n"], a["k"], a["rule"], a["state_label"]) == (
            b["n"],
            b["k"],
            b["rule"],
            b["state_label"],
        )
        if a["survives"] != b["survives"]:
            differences.append(
                {
                    "n": a["n"],
                    "k": a["k"],
                    "rule": a["rule"],
                    "state_label": a["state_label"],
                    "phi_s_2026": a["phi_s"],
                    "phi_s_2023": b["phi_s"],
                }
            )

    survival: dict[str, Any] = {}
    for rule in RULES:
        selected = [r for r in rows if r["rule"] == rule]
        survival[rule] = {
            "positive": sum(r["survives"] for r in selected),
            "evaluations": len(selected),
            **{
                f"d{d}": {
                    "positive": sum(
                        r["survives"] for r in selected if r["state_label"] == f"d{d}"
                    ),
                    "evaluations": sum(r["state_label"] == f"d{d}" for r in selected),
                }
                for d in (0, 1, 2)
            },
        }

    all_rows = rows + comparison + alternatives
    assert len(rows) == len(CONFIGS) * len(RULES) * 3
    assert len(big_rows) == 12
    large = [r for r in all_rows if r["mip_search"] == "UPPER_BOUND"]
    with pyphi.config.override(pyphi.iit4_2026):
        relation_mode = pyphi.config.relation_computation
    return {
        "study": "pyphi2_voting_rules_condorcet_vs_borda_vs_parity",
        "pyphi_version": pyphi.__version__,
        "pyphi_commit": ("00b5adaf4f7520ea19333448cc9076f7f73bf366" if str(pyphi.__version__).partition("+")[2] in ("g00b5adaf4", "g00b5adaf") else ("4abcfc99e42f031baabc8cd5a02ba70f744b9402" if str(pyphi.__version__).partition("+")[2] in ("g4abcfc99e", "g4abcfc99") else PYPHI_COMMIT)),
        "formalism": "IIT_4_0_2026",
        "comparison_formalism": "IIT_4_0_2023",
        "mip_search": {
            config_key(n, k): "EXACT" if n <= 6 else "UPPER_BOUND" for n, k in CONFIGS
        },
        "relation_computation": str(getattr(relation_mode, "name", relation_mode)),
        "epsilon": EPS,
        "rules": list(RULES),
        "topology": {
            "k3": "(u, (u + 1) mod n, (u + n//2) mod n)",
            "k5": "all five units at n = 5, ordered starting with u",
            "dictatorship_exception": "unit 0 is appended to units whose declared neighborhood excludes it",
        },
        "states": {
            "d0": "all-1",
            "d1": "unit 0 flipped to 0",
            "d2": "units 0 and 1 flipped to 0",
        },
        "coverage": "three selected states per system and rule; not the full state space",
        "pivotal_fraction_definition": (
            "sum of single-input Boolean influences for each unit, divided by the nominal "
            "fan-in k, then averaged over units; inputs are uniformly distributed"
        ),
        "headlines": {
            "n_evaluations": len(rows),
            "n_comparison_2023_evaluations": len(comparison),
            "n_alternative_oligarchy_evaluations": len(alternatives),
            "n_upper_bound_evaluations": len(large),
            "upper_bound_certified_or_exhaustive": sum(
                r["certified_or_exhaustive"] for r in large
            ),
            "all_certified_or_exhaustive": all(
                r["certified_or_exhaustive"] for r in all_rows
            ),
            "survival": survival,
            "tables": tables(rows),
            "tables_2023": tables(comparison),
            "alternative_oligarchy_tables": {
                f: tables(
                    [r for r in alternatives if r["formalism"] == f], (ALTERNATIVE,)
                )
                for f in PRESETS
            },
            "formalism_survival_differences": differences,
            "warnings": warning_messages,
        },
        "pivotal_fractions": pivots,
        "rows": rows,
        "comparison_2023_rows": comparison,
        "alternative_oligarchy_rows": alternatives,
        "big_phi_rows": big_rows,
        "certificate_checks": certificate_checks,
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
