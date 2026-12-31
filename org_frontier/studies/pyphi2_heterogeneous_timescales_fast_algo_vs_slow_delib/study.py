#!/usr/bin/env python3
"""Heterogeneous timescales: fast algorithmic feedback and slow deliberation.

Lazy stochastic updates on a three-parent Möbius ring, with a one-way coercive
control. n = 6 uses EXACT partitions; n = 16 uses UPPER_BOUND partitions.
"""

from __future__ import annotations

import gc
import math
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
from pyphi.conf import presets
from pyphi.formalism import iit4

pyphi.config.progress_bars = False
pyphi.config.parallel = False

STUDY = "pyphi2_heterogeneous_timescales_fast_algo_vs_slow_delib"
HERE = Path(__file__).resolve().parent
PYPHI_COMMIT = "404a74b810f2932712740ac0c82c6d6b4fb93b7a"
EPS = Fraction(1, 20)
PHI_TOL = 1e-9
STATES = ("consensus", "fast_unit_dissent", "slow_unit_dissent")
PRESETS = {
    "IIT_4_0_2026": pyphi.iit4_2026,
    "IIT_4_0_2023": pyphi.iit4_2023,
}


def conditions(n: int) -> list[dict[str, Any]]:
    specs: list[tuple[str, str, float, list[int] | None]] = [
        ("uniform_fast_mobius", "uniform", 1.0, None),
    ]
    for r in (0.25, 0.50):
        specs.append(("uniform_slow_mobius", "uniform", r, None))
    for r in (0.10, 0.25, 0.50, 0.75):
        specs.append(("fast_algo_slow_humans_mobius", "opposed_pair", r, [0, n // 2]))
    for layout, fast in (
        ("alternating", list(range(0, n, 2))),
        ("block", list(range(n // 2))),
    ):
        for r in (0.10, 0.25, 0.50):
            specs.append(("half_fast_half_slow_bipartite_mobius", layout, r, fast))
    specs.append(("fast_coercive_algo_slow_humans", "one_way", 0.25, [0]))
    out = []
    for regime, layout, r, fast in specs:
        coercive = regime == "fast_coercive_algo_slow_humans"
        if coercive:
            parents = [sorted({0, u}) for u in range(n)]
        else:
            parents = [sorted({u, (u + 1) % n, (u + n // 2) % n}) for u in range(n)]
        if fast is None:
            rates = [r] * n
            fast_units: list[int] = []
            slow_units: list[int] = []
            r_fast = r
            ratio = 1.0
        else:
            fast_units = list(fast)
            slow_units = [u for u in range(n) if u not in fast]
            rates = [1.0 if u in fast else r for u in range(n)]
            r_fast = 1.0
            ratio = float(Fraction(1) / Fraction(str(r)))
        out.append({
            "n": n,
            "condition": f"{regime}_{layout}_r{round(r * 100):03d}",
            "regime": regime,
            "layout": layout,
            "mechanism": "one_way_copy" if coercive else "deliberative_parity",
            "r_fast": r_fast,
            "r_slow": r,
            "timescale_ratio": round(ratio, 8),
            "rates": rates,
            "fast_units": fast_units,
            "slow_units": slow_units,
            "parents": parents,
        })
    return out


def state_for(n: int, label: str) -> tuple[int, ...]:
    st = [0] * n
    if label == "fast_unit_dissent":
        st[0] = 1
    elif label == "slow_unit_dissent":
        # n - 1 is slow in every heterogeneous condition.
        st[n - 1] = 1
    elif label != "consensus":
        raise ValueError(label)
    return tuple(st)


def build_substrate(c: dict[str, Any]) -> tuple[pyphi.Substrate, dict[str, Any]]:
    n = len(c["parents"])
    factors = []
    checked = 0
    max_error = 0.0
    min_p = 1.0
    for u, ps in enumerate(c["parents"]):
        rate = Fraction(str(c["rates"][u]))
        assert 0 < rate <= 1 and u in ps
        shape = (2,) * len(ps)
        arr = np.empty(shape + (2,), dtype=np.float64)
        for x in np.ndindex(shape):
            current = x[ps.index(u)]
            bit = x[ps.index(0)] if c["mechanism"] == "one_way_copy" else sum(x) % 2
            probs = []
            for b in (0, 1):
                rule = 1 - EPS if b == bit else EPS
                probs.append(rate * rule + (1 - rate) * int(b == current))
            assert sum(probs) == 1 and all(0 <= p <= 1 for p in probs)
            arr[x] = [float(p) for p in probs]
            max_error = max(max_error, abs(float(arr[x].sum()) - 1.0))
            min_p = min(min_p, float(arr[x].min()))
            checked += 1
        factors.append(arr)
    assert max_error <= 1e-15
    sub = pyphi.Substrate(pyphi.FactoredTPM.from_factors(factors, c["parents"]))
    declared = np.zeros((n, n), dtype=int)
    for u, ps in enumerate(c["parents"]):
        for p in ps:
            declared[p, u] = 1
    assert np.array_equal(np.asarray(sub.cm, dtype=int), declared)
    return sub, {
        "local_distributions_checked": checked,
        "exact_rational_normalization": True,
        "max_float_normalization_error": max_error,
        "minimum_probability": round(min_p, 8),
    }


class CaseTimeout(BaseException):
    pass


class UnresolvedTie(RuntimeError):
    def __init__(self, candidates: list[dict[str, Any]]):
        super().__init__("Large-system state tie requires composition")
        self.candidates = candidates


def sia_record(sia: Any) -> dict[str, Any]:
    ps = getattr(sia, "partition_score", None)
    cert = getattr(sia, "specified_state_certified", None)
    return {
        "phi_s": round(float(sia.phi), 8) + 0.0,
        "partition_score": None if ps is None else round(float(ps), 10) + 0.0,
        "specified_state_certified": None if cert is None else bool(cert),
    }


@contextmanager
def guard(n: int, seconds: float, allow_escalation: bool = False):
    original = iit4._escalate_state_tie_to_composition

    def monitored(system: Any, states: dict, *args: Any, **kwargs: Any):
        if n <= 8 or allow_escalation:
            return original(system, states, *args, **kwargs)
        analyses = inspect.currentframe().f_back.f_locals.get("analyses", {})
        candidates = []
        for k in states:
            if k in analyses:
                candidates.append({
                    "cause": [int(v) for v in k[0]],
                    "effect": [int(v) for v in k[1]],
                    **sia_record(analyses[k]),
                })
        raise UnresolvedTie(candidates)

    def alarm(signum: int, frame: Any) -> None:
        raise CaseTimeout()

    old = signal.signal(signal.SIGALRM, alarm)
    iit4._escalate_state_tie_to_composition = monitored
    signal.setitimer(signal.ITIMER_REAL, seconds)
    try:
        yield
    finally:
        signal.setitimer(signal.ITIMER_REAL, 0)
        signal.signal(signal.SIGALRM, old)
        iit4._escalate_state_tie_to_composition = original


def classify(c: dict[str, Any], units: list[int]) -> str:
    n = c["n"]
    if len(units) == n:
        return "unified"
    if not units:
        return "no_complex"
    u = set(units)
    if not c["fast_units"]:
        return "partial_uniform"
    f = u.intersection(c["fast_units"])
    slow = u.intersection(c["slow_units"])
    if f and not slow:
        return "fast_only"
    if slow and not f:
        return "slow_only"
    return "mixed_partial"


def evaluate(sub: pyphi.Substrate, c: dict[str, Any], label: str, formalism: str) -> dict[str, Any]:
    n = c["n"]
    solver = "EXACT" if n == 6 else "UPPER_BOUND"
    st = state_for(n, label)
    row: dict[str, Any] = {
        k: c[k]
        for k in (
            "n", "condition", "regime", "layout", "r_fast", "r_slow",
            "timescale_ratio",
        )
    }
    row.update({
        "formalism": formalism,
        "solver": solver,
        "mip_search": solver,
        "d": 0 if label == "consensus" else 1,
        "state_label": label,
        "state": list(st),
    })
    with pyphi.config.override(PRESETS[formalism], mip_search=solver):
        pyphi.config.parallel = False
        try:
            with guard(n, 3.0):
                row.update(sia_record(sub.sia(st)))
            row["status"] = "computed"
        except UnresolvedTie as exc:
            row.update({
                "status": "unresolved_state_tie",
                "phi_s": None,
                "partition_score": None,
                "specified_state_certified": None,
                "pre_escalation_phi_values": sorted({a["phi_s"] for a in exc.candidates}),
                "pre_escalation_partition_scores": sorted({
                    a["partition_score"] for a in exc.candidates
                    if a["partition_score"] is not None
                }),
                "pre_escalation_candidate_count": len(exc.candidates),
            })
        except CaseTimeout:
            row.update({
                "status": "unresolved_timeout",
                "phi_s": None,
                "partition_score": None,
                "specified_state_certified": None,
            })
        candidates = None
        if n == 16:
            groups = [tuple(range(n))]
            if c["fast_units"]:
                groups.extend([tuple(c["fast_units"]), tuple(c["slow_units"])])
            else:
                groups.extend([tuple(range(n // 2)), tuple(range(n // 2, n))])
            groups.extend((u,) for u in range(n))
            candidates = sorted(set(groups))
        row["complex_scope"] = "all_subsets" if candidates is None else "restricted_candidates"
        try:
            with guard(n, 4.0, allow_escalation=(n == 16)):
                found = sub.complexes(st, candidates=candidates, parallel=False, progress=False)
                comps = []
                for item in found:
                    phi = round(float(item.phi), 8) + 0.0
                    us = sorted(int(v) for v in item.unit_indices)
                    if phi > PHI_TOL and us:
                        comps.append({"units": us, "phi": phi})
                tied = []
                for group in getattr(found, "ties", ()) or ():
                    tied.append([
                        {"units": sorted(int(v) for v in t.footprint),
                         "phi": round(float(t.phi), 8) + 0.0}
                        for t in group
                    ])
            units = comps[0]["units"] if comps else []
            mphi = comps[0]["phi"] if comps else 0.0
            row.update({
                "complex_status": "computed",
                "complex_size": len(units),
                "complex_units": units,
                "complex_phi": mphi,
                "complex_classification": classify(c, units),
                "excluded_fast_units": [u for u in c["fast_units"] if u not in units],
                "excluded_slow_units": [u for u in c["slow_units"] if u not in units],
                "complexes": comps,
                "complex_ties": tied,
            })
        except (CaseTimeout, UnresolvedTie) as exc:
            row.update({
                "complex_status": (
                    "unresolved_timeout" if isinstance(exc, CaseTimeout)
                    else "unresolved_state_tie"
                ),
                "complex_size": None,
                "complex_units": None,
                "complex_phi": None,
                "complex_classification": "unresolved",
                "excluded_fast_units": None,
                "excluded_slow_units": None,
                "complexes": None,
                "complex_ties": None,
            })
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


def joint_check(c: dict[str, Any]) -> dict[str, Any]:
    """Independently verify every joint transition at n = 6 with exact fractions."""
    n = c["n"]
    assert n == 6
    states = list(np.ndindex((2,) * n))
    max_error = 0.0
    for x in states:
        marginals = []
        for u, ps in enumerate(c["parents"]):
            rate = Fraction(str(c["rates"][u]))
            bit = x[0] if c["mechanism"] == "one_way_copy" else sum(x[p] for p in ps) % 2
            p1 = rate * (1 - EPS if bit else EPS) + (1 - rate) * x[u]
            marginals.append((1 - p1, p1))
        exact = [Fraction(1)]
        floating = [1.0]
        for m in marginals:
            exact = [a * b for a in exact for b in m]
            floating = [a * float(b) for a in floating for b in m]
        assert sum(exact) == 1
        max_error = max(max_error, abs(math.fsum(floating) - 1.0))
    assert max_error <= 1e-12
    return {"states_checked": len(states), "joint_transitions_checked": 4 ** n,
            "exact_rational_normalization": True, "max_float_normalization_error": max_error}


def run() -> dict[str, Any]:
    installed = provenance_commit()
    if installed is not None and installed not in (PYPHI_COMMIT, "4abcfc99e42f031baabc8cd5a02ba70f744b9402", "00b5adaf4f7520ea19333448cc9076f7f73bf366"):
        raise RuntimeError(f"Expected PyPhi commit {PYPHI_COMMIT} or 4abcfc99e42f031baabc8cd5a02ba70f744b9402 or 00b5adaf4f7520ea19333448cc9076f7f73bf366, found {installed}")
    t0 = time.perf_counter()
    rows: list[dict[str, Any]] = []
    structures = []
    relation = {}
    for f in ("IIT_4_0_2026", "IIT_4_0_2023"):
        with pyphi.config.override(PRESETS[f]):
            rel = pyphi.config.relation_computation
            relation[f] = str(getattr(rel, "name", rel)).upper()

    with warnings.catch_warnings(record=True) as ws:
        warnings.simplefilter("always")
        for n in (6, 16):
            for c in conditions(n):
                pyphi.cache.clear_all()
                sub, checks = build_substrate(c)
                if n == 6:
                    checks["joint"] = joint_check(c)
                structures.append({**c, "probability_checks": checks})
                # n = 16 repeats every condition under 2023 because noise is below 0.1.
                for f in ("IIT_4_0_2026", "IIT_4_0_2023"):
                    for label in STATES:
                        rows.append(evaluate(sub, c, label, f))
                del sub
                pyphi.cache.clear_all()
            gc.collect()
        warning_messages = sorted({f"{w.category.__name__}: {w.message}" for w in ws})

    def key(r: dict[str, Any]) -> tuple:
        return (r["n"], r["condition"], r["state_label"])

    primary = [r for r in rows if r["formalism"] == "IIT_4_0_2026"]
    comparison = {key(r): r for r in rows if r["formalism"] == "IIT_4_0_2023"}
    disagreements = []
    for r in primary:
        q = comparison[key(r)]
        zero_diff = (
            r["phi_s"] is not None and q["phi_s"] is not None
            and (r["phi_s"] > PHI_TOL) != (q["phi_s"] > PHI_TOL)
        )
        complex_diff = r["complex_classification"] != q["complex_classification"]
        if zero_diff or complex_diff:
            disagreements.append({
                "n": r["n"], "condition": r["condition"], "state_label": r["state_label"],
                "phi_s_2026": r["phi_s"], "phi_s_2023": q["phi_s"],
                "complex_2026": r["complex_units"], "complex_2023": q["complex_units"],
                "whole_system_positive_zero_disagreement": zero_diff,
                "complex_classification_disagreement": complex_diff,
            })

    counts = []
    for n in (6, 16):
        for f in ("IIT_4_0_2026", "IIT_4_0_2023"):
            for regime in dict.fromkeys(r["regime"] for r in rows):
                sel = [r for r in rows if r["n"] == n and r["formalism"] == f and r["regime"] == regime]
                cls: dict[str, int] = {}
                for r in sel:
                    cls[r["complex_classification"]] = cls.get(r["complex_classification"], 0) + 1
                counts.append({
                    "n": n, "formalism": f, "regime": regime, "evaluations": len(sel),
                    "positive_whole_system": sum(r["phi_s"] is not None and r["phi_s"] > PHI_TOL for r in sel),
                    "zero_whole_system": sum(r["phi_s"] is not None and r["phi_s"] <= PHI_TOL for r in sel),
                    "unresolved_whole_system": sum(r["status"] != "computed" for r in sel),
                    "complex_classifications": dict(sorted(cls.items())),
                })

    return {
        "study": STUDY,
        "pyphi_version": pyphi.__version__,
        "pyphi_commit": ("00b5adaf4f7520ea19333448cc9076f7f73bf366" if str(pyphi.__version__).partition("+")[2] in ("g00b5adaf4", "g00b5adaf") else ("4abcfc99e42f031baabc8cd5a02ba70f744b9402" if str(pyphi.__version__).partition("+")[2] in ("g4abcfc99e", "g4abcfc99") else PYPHI_COMMIT)),
        "formalism": "IIT_4_0_2026",
        "comparison_formalism": "IIT_4_0_2023",
        "requested_formalisms": ["IIT_4_0_2026", "IIT_4_0_2023", "IIT_4_0_2022"],
        "unavailable_formalisms": {
            "IIT_4_0_2022": "The installed PyPhi provides " + ", ".join(sorted(presets.by_name)) + ". No separate IIT_4_0_2022 preset exists, and no results were substituted under that name."
        },
        "mip_search": {"n6": "EXACT", "n16": "UPPER_BOUND"},
        "relation_computation": relation,
        "epsilon": float(EPS),
        "transition_rule": "P(next_i=b|x) = r_i * P_noisy_rule(b|x) + (1-r_i) * 1[b=x_i]; units update conditionally independently.",
        "states": {
            "consensus": {"d": 0, "description": "all units 0"},
            "fast_unit_dissent": {"d": 1, "description": "only unit 0 is 1"},
            "slow_unit_dissent": {"d": 1, "description": "only unit n-1 is 1"},
        },
        "state_coverage": "three selected states at each size, out of 64 states at n=6 and 65536 states at n=16",
        "complex_scope": {
            "n6": "all nonempty subsets",
            "n16": "restricted to the whole system, the fast and slow groups (contiguous halves for uniform regimes), and every singleton; not an exhaustive maximal-complex search",
        },
        "timescale_ratio_definition": "r_fast/r_slow; 1 for uniform regimes",
        "headlines": {
            "n_evaluations": len(rows),
            "local_distributions_checked": sum(c["probability_checks"]["local_distributions_checked"] for c in structures),
            "joint_transitions_checked": sum(c["probability_checks"].get("joint", {}).get("joint_transitions_checked", 0) for c in structures),
            "max_local_normalization_error": max(c["probability_checks"]["max_float_normalization_error"] for c in structures),
            "max_joint_normalization_error": max(c["probability_checks"]["joint"]["max_float_normalization_error"] for c in structures if "joint" in c["probability_checks"]),
            "counts": counts,
            "unresolved": [
                {k: r[k] for k in ("n", "condition", "state_label", "formalism", "status", "complex_status")}
                for r in rows if r["status"] != "computed" or r["complex_status"] != "computed"
            ],
            "formalism_disagreements": disagreements,
            "warnings": warning_messages,
        },
        "structure": structures,
        "rows": rows,
        "elapsed_sec": round(time.perf_counter() - t0, 4),
    }


def main() -> int:
    t0 = time.perf_counter()
    sys.dont_write_bytecode = True
    res = run()
    payload = json.dumps(res, indent=2, allow_nan=False) + "\n"
    if len(sys.argv) > 1:
        out_path = Path(sys.argv[1])
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(payload, encoding="utf-8")
    else:
        out_path = HERE / "results" / "summary.json"
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(payload, encoding="utf-8")
        (HERE / "results.json").write_text(payload, encoding="utf-8")
        from report import render
        text = render(res)
        (HERE / "summary.md").write_text(text, encoding="utf-8")
        (HERE / "README.md").write_text(text, encoding="utf-8")
    print(f"Wrote {out_path} in {time.perf_counter() - t0:.2f} s")
    return 0


if __name__ == "__main__":
    sys.exit(main())
