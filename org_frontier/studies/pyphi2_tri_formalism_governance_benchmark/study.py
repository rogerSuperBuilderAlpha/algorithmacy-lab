#!/usr/bin/env python3
"""Parallel Wave 3C — Study 1:
Tri-Formalism Governance Benchmark: IIT_3_0 vs IIT_4_0_2023 vs IIT_4_0_2026.

Compares all three formalisms supported in PyPhi PR #187 (IIT_3_0, IIT_4_0_2023,
IIT_4_0_2026) on n = 4 across six canonical governance architectures:
  1. pure_threat         (one-way coercive top-down clamping)
  2. pure_blackmail      (state-dependent asymmetric leverage / lock-in)
  3. pure_inspiration    (symmetric conformist Ising alignment)
  4. pure_reason         (bidirectional deliberative parity cross-checking)
  5. majority_consensus  (monotone threshold majority voting)
  6. mobius_heterarchy   (cross-cutting Stark Mobius deliberative network)

Evaluates whole-system sia().phi, maximal_complex(), and analyze() (big_phi,
distinctions/CES count, relations count) at d = 0 (unanimous all-1) and d = 1
(single-worker dissent), computes pairwise Spearman rank correlations across the
three formalisms, and catalogs every ranking inversion and qualitative divergence.
"""

from __future__ import annotations

import json
import math
import os
import sys
from pathlib import Path
from typing import Any

os.environ.setdefault("PYPHI_WELCOME_OFF", "1")
import numpy as np
import pyphi

pyphi.config.progress_bars = False

ARCHITECTURES = (
    "pure_threat",
    "pure_blackmail",
    "pure_inspiration",
    "pure_reason",
    "majority_consensus",
    "mobius_heterarchy",
)

FORMALISMS: list[tuple[str, Any]] = [
    ("IIT_3_0", pyphi.iit3),
    ("IIT_4_0_2023", pyphi.iit4_2023),
    ("IIT_4_0_2026", pyphi.iit4_2026),
]


def _sigmoid(x: float) -> float:
    if x >= 0.0:
        return 1.0 / (1.0 + math.exp(-x))
    ex = math.exp(x)
    return ex / (1.0 + ex)


def _spin(b: int) -> float:
    return 1.0 if b == 1 else -1.0


def _mobius_in_neighbors(n: int) -> list[list[int]]:
    nbrs: list[set[int]] = [set() for _ in range(n)]

    def add_undir(a: int, b: int) -> None:
        if a != b:
            nbrs[a].add(b)
            nbrs[b].add(a)

    for i in range(n):
        add_undir(i, (i + 1) % n)
    half = n // 2
    for i in range(half):
        add_undir(i, (i + half) % n)
    if n >= 5:
        add_undir(0, 2)
        add_undir(1, 3)
        add_undir(2, 4)
    return [sorted(s) for s in nbrs]


def build_governance_substrate(arch: str, n: int) -> pyphi.Substrate:
    """Build a canonical n-unit governance Substrate (controllers [0, 1], workers [2..n-1])."""
    n_c = 2
    mob_nbrs = _mobius_in_neighbors(n)
    factors: list[np.ndarray] = []
    parents_list: list[list[int]] = []

    for u in range(n):
        if arch in ("pure_threat", "pure_blackmail"):
            if u < n_c:
                peer = 1 - u
                pars = sorted({u, peer})
            else:
                ctrl = (u - n_c) % n_c
                pars = sorted({u, ctrl})
        elif arch == "mobius_heterarchy":
            pars = sorted({u, *mob_nbrs[u]})
        else:
            # Bidirectional ring + self (3 parents per unit)
            pars = sorted({u, (u - 1) % n, (u + 1) % n})

        pos = {p: i for i, p in enumerate(pars)}
        shape = (2,) * len(pars)
        p_on = np.empty(shape, dtype=np.float64)

        for bits in np.ndindex(shape):
            b_self = bits[pos[u]]
            s_self = _spin(b_self)

            if arch == "pure_threat":
                if u < n_c:
                    peer = 1 - u
                    p_val = _sigmoid(1.4 * (s_self + _spin(bits[pos[peer]])))
                else:
                    ctrl = (u - n_c) % n_c
                    p_val = _sigmoid(2.2 * _spin(bits[pos[ctrl]]) + 0.4 * s_self)

            elif arch == "pure_blackmail":
                if u < n_c:
                    peer = 1 - u
                    p_val = _sigmoid(1.3 * (s_self + _spin(bits[pos[peer]])))
                else:
                    ctrl = (u - n_c) % n_c
                    if bits[pos[ctrl]] == 1:
                        p_val = 0.94
                    else:
                        p_val = 0.62 if b_self == 1 else 0.38

            elif arch == "pure_inspiration":
                s_sum = sum(_spin(bits[pos[p]]) for p in pars)
                p_val = _sigmoid(0.95 * s_sum)

            elif arch == "pure_reason":
                parity = sum(bits) % 2
                p_val = 0.85 if parity == 1 else 0.15

            elif arch == "majority_consensus":
                ones = sum(bits)
                p_val = 0.88 if (2 * ones > len(pars)) else 0.12

            elif arch == "mobius_heterarchy":
                nbrs = mob_nbrs[u]
                nbr_sum = sum(bits[pos[v]] for v in nbrs)
                target = 1 if (nbr_sum % 2 == len(nbrs) % 2) else 0
                p_par = 0.88 if target == 1 else 0.12
                p_self = 0.88 if b_self == 1 else 0.12
                p_val = 0.90 * p_par + 0.10 * p_self

            else:
                raise ValueError(f"Unknown architecture: {arch}")

            p_on[bits] = float(np.clip(p_val, 0.02, 0.98))

        factors.append(np.stack([1.0 - p_on, p_on], axis=-1))
        parents_list.append(pars)

    return pyphi.Substrate.from_factors(factors, parents_list)


def _rankdata(xs: list[float]) -> list[float]:
    """Average-tie ranks (1-based) without external scipy dependency."""
    n = len(xs)
    order = sorted(range(n), key=lambda i: xs[i])
    ranks = [0.0] * n
    i = 0
    while i < n:
        j = i
        while j + 1 < n and abs(xs[order[j + 1]] - xs[order[i]]) <= 1e-12:
            j += 1
        avg_rank = 0.5 * (i + j) + 1.0
        for k in range(i, j + 1):
            ranks[order[k]] = avg_rank
        i = j + 1
    return ranks


def spearman_rho(xs: list[float], ys: list[float]) -> float | None:
    if len(xs) != len(ys) or len(xs) < 2:
        return None
    rx = _rankdata(xs)
    ry = _rankdata(ys)
    mx = sum(rx) / len(rx)
    my = sum(ry) / len(ry)
    num = sum((a - mx) * (b - my) for a, b in zip(rx, ry))
    dx = math.sqrt(sum((a - mx) ** 2 for a in rx))
    dy = math.sqrt(sum((b - my) ** 2 for b in ry))
    if dx == 0.0 or dy == 0.0:
        return None
    return round(num / (dx * dy), 6)


def eval_formalism(
    sub: pyphi.Substrate,
    state: tuple[int, ...],
    fname: str,
    preset: Any,
) -> dict[str, Any]:
    with pyphi.config.override(preset):
        sys_obj = pyphi.System(sub, state)
        sia = sys_obj.sia()
        mc = sub.maximal_complex(state)
        an = pyphi.analyze(sub, state)

    sys_phi = round(float(sia.phi), 6)
    mc_units = [int(i) for i in mc.unit_indices] if mc is not None else []
    mc_phi = round(float(mc.phi), 6) if mc is not None else 0.0
    an_phi_raw = getattr(an, "phi", None)
    an_big_raw = getattr(an, "big_phi", None)
    an_phi = round(float(an_phi_raw), 6) if an_phi_raw is not None else 0.0
    an_big_phi = round(float(an_big_raw), 6) if an_big_raw is not None else 0.0

    dists = getattr(an, "distinctions", None)
    ces = getattr(an, "ces", None)
    rels = getattr(an, "relations", None)
    n_dist = len(dists) if dists is not None else (len(ces) if ces is not None else 0)
    if rels is None:
        n_rel = 0
    elif hasattr(rels, "__len__"):
        n_rel = len(rels)
    elif hasattr(rels, "num_relations"):
        nr = rels.num_relations
        n_rel = int(nr() if callable(nr) else nr)
    elif hasattr(rels, "count"):
        c_val = rels.count
        n_rel = int(c_val() if callable(c_val) else c_val)
    else:
        n_rel = sum(1 for _ in rels)

    return {
        "formalism": fname,
        "sys_phi": sys_phi,
        "mc_units": mc_units,
        "mc_phi": mc_phi,
        "mc_whole_system": len(mc_units) == len(state) and mc_phi > 0.0,
        "an_phi": an_phi,
        "an_big_phi": an_big_phi,
        "n_distinctions": int(n_dist),
        "n_relations": int(n_rel),
    }


def _ranking(rows: list[dict[str, Any]], fname: str, metric: str) -> list[str]:
    ordered = sorted(
        rows,
        key=lambda r: (-r["formalisms"][fname][metric], r["architecture"]),
    )
    return [r["architecture"] for r in ordered]


def _pairwise_inversions(
    rows: list[dict[str, Any]], f1: str, f2: str, metric: str
) -> list[dict[str, Any]]:
    invs: list[dict[str, Any]] = []
    eps = 1e-9
    for i in range(len(rows)):
        for j in range(i + 1, len(rows)):
            a, b = rows[i], rows[j]
            v1a = a["formalisms"][f1][metric]
            v1b = b["formalisms"][f1][metric]
            v2a = a["formalisms"][f2][metric]
            v2b = b["formalisms"][f2][metric]
            d1 = v1a - v1b
            d2 = v2a - v2b
            if (d1 > eps and d2 < -eps) or (d1 < -eps and d2 > eps):
                invs.append(
                    {
                        "pair": [a["architecture"], b["architecture"]],
                        f1: [v1a, v1b],
                        f2: [v2a, v2b],
                    }
                )
    return invs


def run() -> dict[str, Any]:
    cases: list[dict[str, Any]] = []
    for n in (4,):
        states = [
            ("d0_unanimous", (1,) * n),
            ("d1_worker_dissent", (1,) * (n - 1) + (0,)),
        ]
        for arch in ARCHITECTURES:
            sub = build_governance_substrate(arch, n)
            for st_label, state in states:
                f_res: dict[str, Any] = {}
                for fname, preset in FORMALISMS:
                    f_res[fname] = eval_formalism(sub, state, fname, preset)
                cases.append(
                    {
                        "n": n,
                        "architecture": arch,
                        "state_label": st_label,
                        "state": list(state),
                        "formalisms": f_res,
                    }
                )

    pairs = [
        ("IIT_3_0", "IIT_4_0_2023"),
        ("IIT_3_0", "IIT_4_0_2026"),
        ("IIT_4_0_2023", "IIT_4_0_2026"),
    ]
    metrics = ("sys_phi", "mc_phi", "an_big_phi")

    slices: dict[str, Any] = {}
    for n in (4,):
        for st_label in ("d0_unanimous", "d1_worker_dissent"):
            sub_rows = [c for c in cases if c["n"] == n and c["state_label"] == st_label]
            key = f"n{n}_{st_label}"
            corrs: dict[str, Any] = {}
            invs: dict[str, Any] = {}
            rankings: dict[str, Any] = {}
            for m in metrics:
                rankings[m] = {fn: _ranking(sub_rows, fn, m) for fn, _ in FORMALISMS}
                corrs[m] = {
                    f"{f1}_vs_{f2}": spearman_rho(
                        [r["formalisms"][f1][m] for r in sub_rows],
                        [r["formalisms"][f2][m] for r in sub_rows],
                    )
                    for f1, f2 in pairs
                }
                invs[m] = {
                    f"{f1}_vs_{f2}": _pairwise_inversions(sub_rows, f1, f2, m)
                    for f1, f2 in pairs
                }
            slices[key] = {
                "rankings": rankings,
                "spearman_rho": corrs,
                "inversions": invs,
            }

    pooled_corrs: dict[str, Any] = {}
    for m in metrics:
        pooled_corrs[m] = {
            f"{f1}_vs_{f2}": spearman_rho(
                [r["formalisms"][f1][m] for r in cases],
                [r["formalisms"][f2][m] for r in cases],
            )
            for f1, f2 in pairs
        }

    # Qualitative divergences: positive vs zero sys_phi, or different mc_whole_system
    qualitative_divergences: list[dict[str, Any]] = []
    for c in cases:
        pos_flags = {fn: (c["formalisms"][fn]["sys_phi"] > 0.0) for fn, _ in FORMALISMS}
        ws_flags = {fn: c["formalisms"][fn]["mc_whole_system"] for fn, _ in FORMALISMS}
        if len(set(pos_flags.values())) > 1 or len(set(ws_flags.values())) > 1:
            qualitative_divergences.append(
                {
                    "n": c["n"],
                    "architecture": c["architecture"],
                    "state_label": c["state_label"],
                    "sys_phi": {fn: c["formalisms"][fn]["sys_phi"] for fn, _ in FORMALISMS},
                    "mc_units": {fn: c["formalisms"][fn]["mc_units"] for fn, _ in FORMALISMS},
                    "mc_whole_system": ws_flags,
                }
            )

    return {
        "study": "pyphi2_tri_formalism_governance_benchmark",
        "architectures": list(ARCHITECTURES),
        "sizes": [4],
        "formalisms": [fn for fn, _ in FORMALISMS],
        "n_cases": len(cases),
        "pooled_spearman_rho": pooled_corrs,
        "slice_comparisons": slices,
        "n_qualitative_divergences": len(qualitative_divergences),
        "qualitative_divergences": qualitative_divergences,
        "cases": cases,
    }


def main() -> int:
    out_path = (
        Path(sys.argv[1])
        if len(sys.argv) > 1
        else Path(__file__).resolve().parent / "results" / "summary.json"
    )
    out_path.parent.mkdir(parents=True, exist_ok=True)
    summary = run()
    out_path.write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
    print(f"Wrote {out_path} ({summary['n_cases']} cases, {summary['n_qualitative_divergences']} qualitative divergences)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
