#!/usr/bin/env python3
"""Hirschman exit, voice, and loyalty under cooptation in PyPhi 2.0."""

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

NS = (6, 16, 20)
EPS = 0.05
PHI_TOL = 1e-9
PYPHI_COMMIT = "404a74b810f2932712740ac0c82c6d6b4fb93b7a"
SINGLETON_EXITS = {6: (1, 2), 16: (1, 2, 4, 8), 20: (1, 2, 4, 8)}
ENCLAVE_EXITS = {6: (3,), 16: (4, 8), 20: (4, 10)}
PRESETS = {
    "IIT_4_0_2026": pyphi.iit4_2026,
    "IIT_4_0_2023": pyphi.iit4_2023,
}
HERE = Path(__file__).resolve().parent
sys.dont_write_bytecode = True


def ring(group: list[int]) -> dict[int, list[int]]:
    """Each member reads itself, the next member, and the member halfway around."""
    m = len(group)
    if m == 3:
        # Three members have no distinct antipode, so each reads both peers.
        return {u: sorted(group) for u in group}
    return {
        u: sorted({u, group[(i + 1) % m], group[(i + m // 2) % m]})
        for i, u in enumerate(group)
    }


def structures_for(n: int) -> list[dict[str, Any]]:
    all_units = list(range(n))
    out: list[dict[str, Any]] = []

    def add(
        regime: str,
        variant: str,
        parents: dict[int, list[int]] | list[list[int]],
        rules: list[str] | None = None,
        k: int = 0,
        bridge: bool = False,
    ) -> None:
        ps = [sorted(set(parents[u])) for u in range(n)]
        rs = rules if rules is not None else ["parity"] * n
        main = list(range(n - k))
        exited = list(range(n - k, n))
        edges = {(p, u) for u in range(n) for p in ps[u]}
        cross = sorted([a, b] for a, b in edges if (a in exited) != (b in exited))
        expected_bridge = sorted([[0, n - k], [n - k, 0]]) if bridge else []
        if k:
            assert cross == expected_bridge, (regime, n, k, cross)
        cid = f"{regime}_{variant}" + (f"_k{k}" if k else "")
        out.append(
            {
                "n": n,
                "condition": cid,
                "regime": regime,
                "variant": variant,
                "k_exit": k,
                "bridged": bridge,
                "parents": ps,
                "rules": rs,
                "main_units": main,
                "exiting_units": exited,
                "cross_edges": cross,
                "directed_edges_including_self": len(edges),
            }
        )

    base = ring(all_units)
    add("voice_reciprocal_mobius", "parity", base)
    add("loyalty_silent_majority", "conformist_majority", base, ["majority"] * n)

    obedience = [([0] if u == 0 else [0]) for u in range(n)]
    add("loyalty_silent_majority", "one_way_obedience", obedience)

    # Two designated speakers retain their own opinions and transmit them upward.
    # The hierarchy never sends a signal back to either speaker.
    speakers = [n - 2, n - 1]
    upward: dict[int, list[int]] = {0: [1, n - 1, n - 2]}
    for u in range(1, n - 2):
        upward[u] = [u, u + 1] if u + 1 < n - 2 else [u]
    # Give the last official a direct report from the first speaker.
    upward[n - 3] = [n - 3, n - 2]
    for u in speakers:
        upward[u] = [u]
    add("voice_suppressed_oneway", "upward_out_only", upward)

    # The three governing members form a reciprocal majority. Two speakers can
    # send votes to the leader, but three governing members outvote them when
    # the governing members agree.
    suppressed = {u: [0] for u in range(n)}
    for u in (0, 1, 2):
        suppressed[u] = [0, 1, 2]
    add(
        "voice_suppressed_oneway",
        "majority_overridden",
        {**suppressed, 0: [0, 1, 2, n - 2, n - 1], n - 2: [n - 2], n - 1: [n - 1]},
        ["majority"] * n,
    )

    for k in SINGLETON_EXITS[n]:
        ps = ring(list(range(n - k)))
        for u in range(n - k, n):
            ps[u] = [u]
        add("exit_isolated_singletons", "singletons", ps, k=k)

    for k in ENCLAVE_EXITS[n]:
        for bridge in (False, True):
            ps = {**ring(list(range(n - k))), **ring(list(range(n - k, n)))}
            if bridge:
                ps[0] = sorted(ps[0] + [n - k])
                ps[n - k] = sorted(ps[n - k] + [0])
            add(
                "exit_counterpublic_enclave",
                "bridged" if bridge else "unbridged",
                ps,
                k=k,
                bridge=bridge,
            )
    return out


def states_for(n: int) -> list[tuple[str, int, tuple[int, ...]]]:
    specs = [
        ("consensus", ()),
        ("main_dissenter", (0,)),
        ("exiting_dissenter", (n - 1,)),
        ("paired_cross_dissent", (0, n - 1)),
    ]
    result = []
    for label, flipped in specs:
        st = [1] * n
        for u in flipped:
            st[u] = 0
        result.append((label, len(flipped), tuple(st)))
    return result


def build_substrate(
    s: dict[str, Any], group: list[int] | None = None
) -> pyphi.Substrate:
    units = list(range(s["n"])) if group is None else group
    local = {u: i for i, u in enumerate(units)}
    factors = []
    parents = []
    for u in units:
        ps = s["parents"][u]
        assert all(p in local for p in ps)
        arr = np.empty((2,) * len(ps) + (2,), dtype=np.float64)
        for x in np.ndindex((2,) * len(ps)):
            values = dict(zip(ps, x, strict=True))
            votes = sum(x)
            if s["rules"][u] == "parity":
                bit = votes % 2
            elif s["rules"][u] == "majority":
                if 2 * votes != len(ps):
                    bit = int(2 * votes > len(ps))
                elif u in values:
                    bit = values[u]
                else:
                    bit = 0
            else:
                raise ValueError(s["rules"][u])
            p1 = 1.0 - EPS if bit else EPS
            arr[x] = (1.0 - p1, p1)
        factors.append(arr)
        parents.append([local[p] for p in ps])
    sub = pyphi.Substrate(pyphi.FactoredTPM.from_factors(factors, parents))
    declared = np.zeros((len(units), len(units)), dtype=int)
    for target, ps in enumerate(parents):
        for source in ps:
            declared[source, target] = 1
    assert np.array_equal(np.asarray(sub.cm, dtype=int), declared)
    return sub


def serialize_complex(
    c: Any, mapping: list[int] | None = None
) -> dict[str, Any] | None:
    if c is None:
        return None
    phi = round(float(c.phi), 8) + 0.0
    units = sorted(int(v) for v in c.unit_indices)
    if phi <= PHI_TOL or not units:
        return None
    if mapping is not None:
        units = sorted(mapping[u] for u in units)
    return {"units": units, "phi": phi}


def compute_complexes(
    sub: pyphi.Substrate,
    s: dict[str, Any],
    st: tuple[int, ...],
    whole: dict[str, Any],
) -> dict[str, Any]:
    """Apply PyPhi exclusion, exhaustively at n = 6 and to named groups above it."""
    n = s["n"]
    found: list[dict[str, Any]] = []
    tie_count = 0
    try:
        with time_guard(True, 5.0):
            if n == 6:
                cs = sub.complexes(st, parallel=False, progress=False)
                method = "exhaustive"
                candidate_count = None
            else:
                candidates: set[tuple[int, ...]] = {tuple(range(n))}
                for group in (s["main_units"], s["exiting_units"]):
                    if group:
                        candidates.add(tuple(group))
                candidates.update((u,) for u in s["exiting_units"][:1])
                candidates.add((0,))
                if s["regime"] in (
                    "loyalty_silent_majority",
                    "voice_suppressed_oneway",
                ):
                    candidates.update((u,) for u in range(n))
                    candidates.add((0, 1, 2))
                ordered = sorted(candidates, key=lambda c: (len(c), c))
                cs = sub.complexes(
                    st, candidates=ordered, parallel=False, progress=False
                )
                method = "restricted_candidates"
                candidate_count = len(ordered)
            found = [r for c in cs if (r := serialize_complex(c)) is not None]
            tie_count = len(getattr(cs, "ties", ()) or ())
    except (CaseTimeout, UnresolvedTie) as exc:
        return {
            "complex_status": "unresolved_timeout"
            if isinstance(exc, CaseTimeout)
            else "unresolved_state_tie",
            "complex_method": "exhaustive" if n == 6 else "restricted_candidates",
            "complex_size": None,
            "complex_units": None,
            "complex_phi": None,
            "complexes": None,
            "complex_tie_count": None,
        }
    found.sort(key=lambda c: (-c["phi"], c["units"]))
    top = found[0] if found else {"units": [], "phi": 0.0}
    return {
        "complex_status": "computed" if method == "exhaustive" else "restricted",
        "complex_method": method,
        "complex_candidate_count": candidate_count,
        "complex_size": len(top["units"]),
        "complex_units": top["units"],
        "complex_phi": top["phi"],
        "complexes": found,
        "complex_tie_count": tie_count,
    }


def evaluate_sia(
    sub: pyphi.Substrate,
    st: tuple[int, ...],
    subset: list[int] | None = None,
) -> dict[str, Any]:
    try:
        with time_guard(True, 5.0):
            if subset is None:
                rec = sia_record(sub.sia(st))
            else:
                rec = sia_record(sub.sia(st, subset=subset))
        rec.setdefault("evaluation_method", "direct_sia")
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


STANDALONE_CACHE: dict[str, dict[str, Any]] = {}


def standalone_sia(
    s: dict[str, Any], members: list[int], st: tuple[int, ...], formalism: str
) -> dict[str, Any]:
    """Reuse a computed result only for an identical disconnected subsystem."""
    local = {u: i for i, u in enumerate(members)}
    key = json.dumps(
        [
            [[local[p] for p in s["parents"][u]] for u in members],
            [s["rules"][u] for u in members],
            [st[u] for u in members],
            formalism,
            "EXACT" if s["n"] == 6 else "UPPER_BOUND",
        ]
    )
    if key not in STANDALONE_CACHE:
        STANDALONE_CACHE[key] = evaluate_sia(
            build_substrate(s, members), tuple(st[u] for u in members)
        )
    return copy.deepcopy(STANDALONE_CACHE[key])


def evaluate(
    sub: pyphi.Substrate,
    s: dict[str, Any],
    label: str,
    d: int,
    st: tuple[int, ...],
    formalism: str,
) -> dict[str, Any]:
    n = s["n"]
    solver = "EXACT" if n == 6 else "UPPER_BOUND"
    with pyphi.config.override(PRESETS[formalism], mip_search=solver):
        pyphi.config.parallel = False
        with escalation_monitor(n if formalism != "IIT_3_0" else 6):
            whole = evaluate_sia(sub, st)
            row: dict[str, Any] = {
                "n": n,
                "condition": s["condition"],
                "regime": s["regime"],
                "variant": s["variant"],
                "k_exit": s["k_exit"],
                "bridged": s["bridged"],
                "d": d,
                "state_label": label,
                "state": list(st),
                "formalism": formalism,
                "mip_search": solver,
                "relation_computation": str(pyphi.config.relation_computation),
                **whole,
            }
            whole_summary = {
                k: whole.get(k) for k in ("status", "phi_s", "partition_score")
            }
            groups = []
            if s["k_exit"] == 0:
                groups.append(
                    {"group": "main", "units": s["main_units"], **whole_summary}
                )
            else:
                # Standalone evaluation is exact for each disconnected group.
                # Bridged groups use conditioned subsystems of the full substrate.
                for name, members in (
                    ("main", s["main_units"]),
                    (
                        "enclave",
                        s["exiting_units"]
                        if s["regime"] == "exit_counterpublic_enclave"
                        else [],
                    ),
                ):
                    if not members:
                        continue
                    if s["bridged"]:
                        rec = evaluate_sia(sub, st, subset=members)
                    else:
                        rec = standalone_sia(s, members, st, formalism)
                    groups.append(
                        {
                            "group": name,
                            "units": members,
                            **{
                                k: rec.get(k)
                                for k in ("status", "phi_s", "partition_score")
                            },
                            **{
                                k: v
                                for k, v in rec.items()
                                if k.startswith("tie_candidate")
                            },
                        }
                    )
                if s["regime"] == "exit_isolated_singletons":
                    for u in s["exiting_units"]:
                        rec = standalone_sia(s, [u], st, formalism)
                        groups.append(
                            {
                                "group": "exited_singleton",
                                "units": [u],
                                **{
                                    k: rec.get(k)
                                    for k in ("status", "phi_s", "partition_score")
                                },
                            }
                        )
            row["subsystems"] = groups
            row.update(compute_complexes(sub, s, st, whole))
    return row


def run() -> dict[str, Any]:
    STANDALONE_CACHE.clear()
    structures = [s for n in NS for s in structures_for(n)]
    rows: list[dict[str, Any]] = []
    with warnings.catch_warnings(record=True) as ws:
        warnings.simplefilter("always")
        for s in structures:
            sub = build_substrate(s)
            formalisms = (
                ("IIT_4_0_2026", "IIT_4_0_2023") if s["n"] == 6 else ("IIT_4_0_2026",)
            )
            for formalism in formalisms:
                pyphi.cache.clear_all()
                for label, d, st in states_for(s["n"]):
                    row = evaluate(sub, s, label, d, st, formalism)
                    rows.append(row)
            pyphi.cache.clear_all()
            gc.collect()
        warning_messages = sorted({f"{w.category.__name__}: {w.message}" for w in ws})
    return {
        "study": "pyphi2_exit_voice_loyalty_hirschman_dynamics",
        "unavailable_formalisms": {
            "IIT_4_0_2022": "No such preset exists in the installed PyPhi; no substitute was evaluated."
        },
        "pyphi_version": pyphi.__version__,
        "pyphi_commit": ("00b5adaf4f7520ea19333448cc9076f7f73bf366" if str(pyphi.__version__).partition("+")[2] in ("g00b5adaf4", "g00b5adaf") else ("4abcfc99e42f031baabc8cd5a02ba70f744b9402" if str(pyphi.__version__).partition("+")[2] in ("g4abcfc99e", "g4abcfc99") else PYPHI_COMMIT)),
        "formalism": "IIT_4_0_2026",
        "formalisms": {
            "n6": ["IIT_4_0_2026", "IIT_4_0_2023"],
            "n16": ["IIT_4_0_2026"],
            "n20": ["IIT_4_0_2026"],
        },
        "mip_search": {"n6": "EXACT", "n16": "UPPER_BOUND", "n20": "UPPER_BOUND"},
        "relation_computation": str(pyphi.config.relation_computation),
        "epsilon": EPS,
        "headlines": summarize_counts(rows),
        "structure": structures,
        "rows": rows,
        "warnings": warning_messages,
    }


def summarize_counts(rows: list[dict[str, Any]]) -> dict[str, Any]:
    return {
        "n_evaluations": len(rows),
        "computed": sum(r["status"] == "computed" for r in rows),
        "unresolved": sum(r["status"] != "computed" for r in rows),
        "positive": sum(r["phi_s"] is not None and r["phi_s"] > PHI_TOL for r in rows),
        "exhaustive_complexes": sum(r["complex_status"] == "computed" for r in rows),
        "restricted_complexes": sum(r["complex_status"] == "restricted" for r in rows),
        "unresolved_complexes": sum(
            str(r["complex_status"]).startswith("unresolved") for r in rows
        ),
    }


def main() -> int:
    start = time.perf_counter()
    res = run()
    payload = json.dumps(res, indent=2, allow_nan=False) + "\n"
    (HERE / "results").mkdir(parents=True, exist_ok=True)
    (HERE / "results" / "summary.json").write_text(payload, encoding="utf-8")
    (HERE / "results.json").write_text(payload, encoding="utf-8")
    from report import render

    report = render(res)
    (HERE / "summary.md").write_text(report, encoding="utf-8")
    (HERE / "README.md").write_text(report, encoding="utf-8")
    print(
        f"Wrote {len(res['rows'])} evaluations in {time.perf_counter() - start:.2f} s"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
