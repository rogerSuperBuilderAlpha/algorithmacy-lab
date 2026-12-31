#!/usr/bin/env python3
"""Tsebelis veto players and coalition checks in PyPhi 2.0."""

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


NS = (6, 16, 20)
EPS = 0.05
PHI_TOL = 1e-9
PYPHI_COMMIT = "404a74b810f2932712740ac0c82c6d6b4fb93b7a"
PRESETS = {"IIT_4_0_2026": pyphi.iit4_2026, "IIT_4_0_2023": pyphi.iit4_2023}
REGIMES = (
    "no_veto_mobius",
    "single_unilateral_veto",
    "multi_veto_gridlock",
    "reciprocal_suspensive_veto",
    "symmetric_coalition_veto_blocks",
)
# (condition, regime, number of veto players, variant)
CONDITIONS = (
    ("baseline", "no_veto_mobius", 0, "primary"),
    ("unilateral_v1", "single_unilateral_veto", 1, "primary"),
    ("unilateral_v2", "multi_veto_gridlock", 2, "primary"),
    ("unilateral_v3", "multi_veto_gridlock", 3, "primary"),
    ("suspensive_v1", "reciprocal_suspensive_veto", 1, "primary"),
    ("suspensive_v2", "reciprocal_suspensive_veto", 2, "primary"),
    ("suspensive_v3", "reciprocal_suspensive_veto", 3, "primary"),
    ("coalition_parity", "symmetric_coalition_veto_blocks", 0, "primary"),
    ("coalition_agreement", "symmetric_coalition_veto_blocks", 0, "control"),
    ("suspensive_v1_global", "reciprocal_suspensive_veto", 1, "control"),
    ("coalition_unbridged", "symmetric_coalition_veto_blocks", 0, "control"),
)


def veto_positions(n: int, v: int) -> list[int]:
    if v == 0:
        return []
    if v == 1:
        return [0]
    if v == 2:
        return [0, n // 2]
    if v == 3:
        return [0, n // 3, 2 * n // 3]
    raise ValueError(v)


def ring(group: list[int]) -> dict[int, list[int]]:
    m = len(group)
    if m == 3:
        return {u: sorted(group) for u in group}
    return {
        u: sorted({u, group[(i + 1) % m], group[(i + m // 2) % m]})
        for i, u in enumerate(group)
    }


def structure_for(n: int, condition: str) -> dict[str, Any]:
    _, regime, v, variant = next(c for c in CONDITIONS if c[0] == condition)
    units = list(range(n))
    h = n // 2
    veto = veto_positions(n, v)
    cosigners = (
        [(p - 1) % n for p in veto] if regime == "reciprocal_suspensive_veto" else []
    )
    boundaries = [[0, h], [h - 1, n - 1]]
    parity = ring(units)
    parents = {u: set(parity[u]) for u in units}
    blocks: list[list[dict[str, Any]]] = [[] for _ in units]

    if regime in ("single_unilateral_veto", "multi_veto_gridlock"):
        for u in units:
            if u in veto:
                parity[u] = [u]
                parents[u] = {u}
                continue
            for p in veto:
                blocks[u].append({"kind": "all_on", "signals": [p]})

    elif regime == "reciprocal_suspensive_veto":
        # A limited suspensive veto applies only to the two units that jointly issue it.
        # The global control applies the same co-signed veto to every unit.
        for p, c in zip(veto, cosigners, strict=True):
            if c not in parity[p]:
                parity[p] = sorted(parity[p] + [c])
            targets = units if condition == "suspensive_v1_global" else [p, c]
            for u in targets:
                blocks[u].append({"kind": "all_on", "signals": [p, c]})

    elif regime == "symmetric_coalition_veto_blocks":
        parity = {**ring(units[:h]), **ring(units[h:])}
        parity = {u: list(ps) for u, ps in parity.items()}
        if condition != "coalition_unbridged":
            for a, b in boundaries:
                parity[a] = sorted(parity[a] + [b])
                parity[b] = sorted(parity[b] + [a])
        if condition == "coalition_agreement":
            # Disagreement between a corresponding pair of boundary representatives
            # suspends those two representatives.
            for a, b in boundaries:
                for u, other in ((a, b), (b, a)):
                    blocks[u].append({"kind": "different", "signals": [u, other]})
        parents = {u: set(parity[u]) for u in units}

    for u in units:
        parents[u].update(parity[u])
        for b in blocks[u]:
            parents[u].update(b["signals"])

    ps = [sorted(parents[u]) for u in units]
    rule = {
        "n": n,
        "condition": condition,
        "regime": regime,
        "variant": variant,
        "v": v,
        "veto_players": veto,
        "cosigners": cosigners,
        "coalitions": [units[:h], units[h:]],
        "boundary_pairs": boundaries
        if regime == "symmetric_coalition_veto_blocks"
        else [],
        "parents": ps,
        "parity_parents": [sorted(parity[u]) for u in units],
        "block_conditions": blocks,
        "directed_edges_excluding_self": sum(
            p != u for u, q in enumerate(ps) for p in q
        ),
    }
    components = sccs(ps)
    rule["strongly_connected"] = len(components) == 1
    rule["strongly_connected_components"] = components
    if regime == "reciprocal_suspensive_veto":
        assert not set(veto) & set(cosigners)
        assert len(set(cosigners)) == v
        for p, c in zip(veto, cosigners, strict=True):
            assert c in ps[p] and p in ps[c]
    return rule


def block_active(block: dict[str, Any], x: Any) -> bool:
    a = [int(x[p]) for p in block["signals"]]
    if block["kind"] == "all_on":
        return all(a)
    if block["kind"] == "different":
        return a[0] != a[1]
    raise ValueError(block)


def next_bit(s: dict[str, Any], u: int, x: Any) -> int:
    if any(block_active(b, x) for b in s["block_conditions"][u]):
        return 0
    return sum(int(x[p]) for p in s["parity_parents"][u]) % 2


def build_substrate(s: dict[str, Any]) -> pyphi.Substrate:
    n = s["n"]
    factors = []
    for u, ps in enumerate(s["parents"]):
        arr = np.empty((2,) * len(ps) + (2,), dtype=np.float64)
        for bits in np.ndindex((2,) * len(ps)):
            local = dict(zip(ps, bits, strict=True))
            bit = next_bit(s, u, local)
            p1 = 1.0 - EPS if bit else EPS
            arr[bits] = (1.0 - p1, p1)
        factors.append(arr)
    sub = pyphi.Substrate(pyphi.FactoredTPM.from_factors(factors, s["parents"]))
    declared = np.zeros((n, n), dtype=int)
    for u, ps in enumerate(s["parents"]):
        for p in ps:
            declared[p, u] = 1
    assert np.array_equal(np.asarray(sub.cm, dtype=int), declared)
    return sub


def state_specs(n: int) -> list[tuple[str, int, tuple[int, ...]]]:
    specs = [
        ("consensus", ()),
        ("veto_active", (0,)),
        ("peer_dissent", (1,)),
        ("paired_veto_cosigner", (0, n - 1)),
        ("paired_peers", (1, n - 1)),
    ]
    out = []
    for label, flipped in specs:
        st = [0] * n
        for u in flipped:
            st[u] = 1
        out.append((label, len(flipped), tuple(st)))
    return out


def identity(r: dict[str, Any]) -> dict[str, Any]:
    return {
        k: r[k]
        for k in ("n", "condition", "regime", "v", "state_label", "d", "formalism")
    }


def complex_record(
    sub: pyphi.Substrate,
    s: dict[str, Any],
    st: tuple[int, ...],
    skip_whole: bool = False,
    restricted: bool = False,
) -> dict[str, Any]:
    n = s["n"]
    candidates = None
    method = "exhaustive"
    if n > 6 or restricted:
        groups: set[tuple[int, ...]] = set() if skip_whole else {tuple(range(n))}
        groups.update(tuple(g) for g in s["coalitions"])
        # Use the same kinds of named candidates in every regime.
        groups.update((u,) for u in s["veto_players"])
        groups.update({(0,), (1,)})
        candidates = sorted(groups, key=lambda g: (len(g), g))
        method = "restricted_candidates"
    with case_guard(n, 4.0 if n == 6 else 2.0):
        try:
            kwargs = {} if candidates is None else {"candidates": candidates}
            mc = serialize_complex(
                sub.maximal_complex(st, parallel=False, progress=False, **kwargs)
            )
        except (CaseTimeout, UnresolvedTie) as exc:
            return {
                "complex_status": "unresolved_timeout"
                if isinstance(exc, CaseTimeout)
                else "unresolved_state_tie",
                "complex_method": method,
                "complex_size": None,
                "complex_units": None,
                "complex_phi": None,
            }
    return {
        "complex_status": "restricted" if n > 6 or restricted else "computed",
        "complex_method": method,
        "complex_candidates": None
        if candidates is None
        else [list(c) for c in candidates],
        "complex_size": len(mc["units"]) if mc else 0,
        "complex_units": mc["units"] if mc else [],
        "complex_phi": mc["phi"] if mc else 0.0,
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
    solver = "EXACT" if n == 6 else "UPPER_BOUND"
    blocked = [
        u
        for u in range(n)
        if any(block_active(b, st) for b in s["block_conditions"][u])
    ]
    row: dict[str, Any] = {
        "n": n,
        "condition": s["condition"],
        "regime": s["regime"],
        "variant": s["variant"],
        "v": s["v"],
        "d": d,
        "state_label": label,
        "state": list(st),
        "solver": solver,
        "mip_search": solver,
        "formalism": formalism,
        "relation_computation": relation_name(),
        "blocked_units": blocked,
        "veto_triggered": bool(blocked),
        "modal_next_state": [next_bit(s, u, st) for u in range(n)],
    }
    with pyphi.config.override(PRESETS[formalism], mip_search=solver):
        pyphi.config.parallel = False
        with case_guard(n, 6.0 if n == 6 else 2.0) as counts:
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
        row.update(
            complex_record(
                sub,
                s,
                st,
                skip_whole=(n > 6 and row["status"] != "computed"),
                restricted=(formalism == "IIT_4_0_2023"),
            )
        )
    row["whole_system_collapsed"] = (
        None if row["phi_s"] is None else bool(row["phi_s"] <= PHI_TOL)
    )
    return row


def relation_name() -> str:
    relation = pyphi.config.relation_computation
    return str(getattr(relation, "name", relation)).upper()


def count_rows(rows: list[dict[str, Any]]) -> dict[str, Any]:
    return {
        "evaluations": len(rows),
        "computed": sum(r["status"] == "computed" for r in rows),
        "positive": sum(r["phi_s"] is not None and r["phi_s"] > PHI_TOL for r in rows),
        "collapsed": sum(r["whole_system_collapsed"] is True for r in rows),
        "unresolved": sum(r["status"] != "computed" for r in rows),
        "veto_triggered": sum(r["veto_triggered"] for r in rows),
        "triggered_and_collapsed": sum(
            r["veto_triggered"] and r["whole_system_collapsed"] is True for r in rows
        ),
        "untriggered_and_collapsed": sum(
            not r["veto_triggered"] and r["whole_system_collapsed"] is True
            for r in rows
        ),
        "full_complexes": sum(r["complex_size"] == r["n"] for r in rows),
        "unresolved_complexes": sum(r["complex_size"] is None for r in rows),
    }


def verify_rules(s: dict[str, Any]) -> None:
    """Check blocking and release behavior on representative and exhaustive inputs."""
    n = s["n"]
    for v in (1, 2, 3):
        assert not ({1, n - 1} & set(veto_positions(n, v)))
    states = [st for _, _, st in state_specs(n)]
    if n == 6:
        states = list(np.ndindex((2,) * n))
    for st in states:
        for u in range(n):
            bit = next_bit(s, u, st)
            assert bit in (0, 1)
            if s["regime"] in ("single_unilateral_veto", "multi_veto_gridlock"):
                veto = s["veto_players"]
                if u in veto:
                    assert bit == st[u]
                    continue
                others = veto
                if any(st[p] for p in others):
                    assert bit == 0
                else:
                    assert bit == sum(st[p] for p in s["parity_parents"][u]) % 2
            elif s["regime"] == "reciprocal_suspensive_veto":
                active = any(
                    st[p]
                    and st[c]
                    and (s["condition"] == "suspensive_v1_global" or u in (p, c))
                    for p, c in zip(s["veto_players"], s["cosigners"], strict=True)
                )
                expected = (
                    0 if active else sum(st[p] for p in s["parity_parents"][u]) % 2
                )
                assert bit == expected


def run() -> dict[str, Any]:
    installed = provenance_commit()
    if installed is not None and installed not in (PYPHI_COMMIT, "4abcfc99e42f031baabc8cd5a02ba70f744b9402", "00b5adaf4f7520ea19333448cc9076f7f73bf366"):
        raise RuntimeError(f"Expected PyPhi commit {PYPHI_COMMIT} or 4abcfc99e42f031baabc8cd5a02ba70f744b9402 or 00b5adaf4f7520ea19333448cc9076f7f73bf366, found {installed}")
    structures = [structure_for(n, c[0]) for n in NS for c in CONDITIONS]
    primary: list[dict[str, Any]] = []
    comparison: list[dict[str, Any]] = []
    with warnings.catch_warnings(record=True) as ws:
        warnings.simplefilter("always")
        for s in structures:
            verify_rules(s)
            if s["variant"] == "control" and s["n"] > 6:
                continue
            sub = build_substrate(s)
            formalisms = (
                ("IIT_4_0_2026", "IIT_4_0_2023") if s["n"] == 6 else ("IIT_4_0_2026",)
            )
            for formalism in formalisms:
                if s["variant"] == "control" and s["n"] > 6:
                    continue
                dest = primary if formalism == "IIT_4_0_2026" else comparison
                pyphi.cache.clear_all()
                for label, d, st in state_specs(s["n"]):
                    row = evaluate(sub, s, label, d, st, formalism)
                    dest.append(row)
            pyphi.cache.clear_all()
            gc.collect()
        warning_messages = sorted({f"{w.category.__name__}: {w.message}" for w in ws})

    rows = primary + comparison
    expected = sum(
        5 * (2 if n == 6 else 1)
        for n in NS
        for c in CONDITIONS
        if n == 6 or c[3] == "primary"
    )
    assert len(rows) == expected
    groups: dict[str, dict[str, Any]] = {}
    for r in rows:
        family = (
            "unilateral"
            if r["regime"] in ("single_unilateral_veto", "multi_veto_gridlock")
            else r["regime"]
        )
        k = f"{r['variant']}_{family}"
        groups.setdefault(k, []).append(r)
    per_condition = {}
    for r in rows:
        k = f"n{r['n']}_{r['formalism']}_{r['condition']}"
        per_condition.setdefault(k, []).append(r)

    def key(r: dict[str, Any]) -> tuple:
        return (r["n"], r["condition"], r["state_label"])

    old = {key(r): r for r in comparison}
    disagreements = []
    for r in primary:
        if r["n"] != 6:
            continue
        o = old[key(r)]
        if r["whole_system_collapsed"] != o["whole_system_collapsed"]:
            disagreements.append(
                {
                    **identity(r),
                    "phi_s_2026": r["phi_s"],
                    "phi_s_2023": o["phi_s"],
                }
            )

    tables: dict[str, dict[str, Any]] = {
        "phi_s": {},
        "partition_score": {},
        "complex_size": {},
    }
    for r in rows:
        k = f"n{r['n']}_{r['formalism']}_{r['condition']}"
        for field in tables:
            tables[field].setdefault(k, {})[r["state_label"]] = r[field]

    return {
        "study": "pyphi2_coalition_formation_and_veto_players",
        "pyphi_version": pyphi.__version__,
        "pyphi_commit": installed or PYPHI_COMMIT,
        "formalism": "IIT_4_0_2026",
        "comparison_formalism": "IIT_4_0_2023",
        "comparison_scope": "all conditions and selected states at n = 6",
        "formalisms": {
            "n6": ["IIT_4_0_2026", "IIT_4_0_2023"],
            "n16": ["IIT_4_0_2026"],
            "n20": ["IIT_4_0_2026"],
        },
        "mip_search": {"n6": "EXACT", "n16": "UPPER_BOUND", "n20": "UPPER_BOUND"},
        "relation_computation": relation_name(),
        "epsilon": EPS,
        "regimes": list(REGIMES),
        "states": [
            {
                "state_label": label,
                "d": d,
                "description": description,
            }
            for label, d, description in (
                ("consensus", 0, "all units 0"),
                ("veto_active", 1, "only unit 0 is 1"),
                ("peer_dissent", 1, "only unit 1 is 1"),
                ("paired_veto_cosigner", 2, "units 0 and n-1 are 1"),
                ("paired_peers", 2, "units 1 and n-1 are 1"),
            )
        ],
        "state_coverage": "five selected states per condition; not the full state space",
        "complex_scope": "maximal_complex exhaustive at n = 6 under IIT_4_0_2026; restricted named candidates for n = 6 under IIT_4_0_2023 and for n = 16, 20; unresolved large whole systems are omitted from candidates",
        "control_scope": "n = 6 only, both formalisms",
        "collapse_definition": "whole-system phi_s <= 1e-9; unresolved evaluations remain null",
        "headlines": {
            **count_rows(rows),
            "n_evaluations": len(rows),
            "by_family": {k: count_rows(v) for k, v in groups.items()},
            "by_condition": {k: count_rows(v) for k, v in per_condition.items()},
            **tables,
            "formalism_positive_zero_disagreements": disagreements,
            "unresolved_evaluations": [
                identity(r) for r in rows if r["status"] != "computed"
            ],
            "warnings": warning_messages,
        },
        "structure": structures,
        "rows": primary,
        "comparison_2023_rows": comparison,
    }


def main() -> int:
    t0 = time.perf_counter()
    res = run()
    out_path = (
        Path(sys.argv[1])
        if len(sys.argv) > 1
        else Path(__file__).resolve().parent / "results" / "summary.json"
    )
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(
        json.dumps(res, indent=2, allow_nan=False) + "\n", encoding="utf-8"
    )
    print(f"Wrote {out_path} in {time.perf_counter() - t0:.2f} s")
    return 0


if __name__ == "__main__":
    sys.exit(main())
