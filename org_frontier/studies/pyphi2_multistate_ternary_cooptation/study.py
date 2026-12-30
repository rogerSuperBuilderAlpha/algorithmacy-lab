#!/usr/bin/env python3
"""Parallel Wave 5C Study: Multistate Ternary Cooptation (q = 3).

Tests whether the Cooptation Four-Mode Decomposition (Threat, Blackmail,
Inspiration, Reason) and the Mobius-vs-coercive separation generalize from
binary {0, 1} units to ternary q = 3 units {0, 1, 2} = (Oppose, Abstain,
Support), on PyPhi PR #187 (404a74b81), IIT_4_0_2026, mip_search = EXACT.

PR #187 has no pyphi.Network / pyphi.tpm module; non-binary units are native
through pyphi.Substrate / FactoredTPM with alphabet= (or state_space=).

Noise: eps = 0.05 removed from the target state, split 0.025 to each of the
two non-target states.

Modes (controller = u_0):
  threat       one-way dictation: the controller copies itself and every
               subordinate copies the controller.
  blackmail    asymmetric sanction: the controller copies itself; a subordinate
               keeps the controller's state when it agrees and is driven to
               Oppose (0) when it diverges.
  inspiration  symmetric plurality: each unit adopts the mode of
               {self, left, right}; a tie keeps its own state.
  reason       reciprocal GF(3) modular sum on the 3-parent Mobius heterarchy
               {u, (u + 1) % n, (u + n // 2) % n} (all three units at n = 3).

States:
  consensus           (2,) * n          unanimous Support
  abstention_dissent  (1, 2, ..., 2)    one Abstain
  polarized_dissent   (0, 2, ..., 2)    one Oppose
Diagnostic state:
  oppose_consensus    (0,) * n          unanimous Oppose (the GF(3) zero state)
"""

from __future__ import annotations

import itertools
import json
import os
import sys
from collections import Counter
from pathlib import Path
from typing import Any

os.environ.setdefault("PYPHI_WELCOME_OFF", "1")
import numpy as np
import pyphi

pyphi.config.progress_bars = False

Q = 3
EPS = 0.05
NS: tuple[int, ...] = (3, 4, 5)
MODES: tuple[str, ...] = ("threat", "blackmail", "inspiration", "reason")
STATE_NAMES: tuple[str, ...] = ("consensus", "abstention_dissent", "polarized_dissent")
DIAG_STATE = "oppose_consensus"


def ternary_dist(target: int, eps: float = EPS) -> list[float]:
    d = [eps / 2.0] * Q
    d[target] = 1.0 - eps
    return d


def mobius_parents(u: int, n: int) -> list[int]:
    if n == 3:
        return [0, 1, 2]
    return sorted({u, (u + 1) % n, (u + n // 2) % n})


def parents_for(n: int, mode: str, u: int) -> list[int]:
    if mode == "threat":
        return [0]
    if mode == "blackmail":
        return [0] if u == 0 else sorted({0, u})
    if mode == "inspiration":
        return sorted({u, (u - 1) % n, (u + 1) % n})
    if mode == "reason":
        return mobius_parents(u, n)
    raise ValueError(mode)


def plurality(vals: list[int], own: int) -> int:
    counts = Counter(vals)
    top = max(counts.values())
    winners = [v for v, k in counts.items() if k == top]
    return winners[0] if len(winners) == 1 else own


def target_state(mode: str, u: int, s: tuple[int, ...], pars: list[int]) -> int:
    if mode == "threat":
        return s[0]
    if mode == "blackmail":
        if u == 0:
            return s[0]
        return s[0] if s[u] == s[0] else 0
    if mode == "inspiration":
        return plurality([s[p] for p in pars], s[u])
    return sum(s[p] for p in pars) % Q


def build(n: int, mode: str) -> tuple[pyphi.Substrate, list[list[int]]]:
    factors: list[np.ndarray] = []
    parents: list[list[int]] = []
    for u in range(n):
        pars = parents_for(n, mode, u)
        shape = (Q,) * len(pars)
        arr = np.empty(shape + (Q,), dtype=np.float64)
        for tup in itertools.product(range(Q), repeat=len(pars)):
            full = [0] * n
            for p, v in zip(pars, tup):
                full[p] = v
            tgt = target_state(mode, u, tuple(full), pars)
            arr[tup] = ternary_dist(tgt)
        factors.append(arr)
        parents.append(pars)
    return pyphi.Substrate.from_factors(factors, parents, alphabet=Q), parents


def states_for(n: int) -> dict[str, tuple[int, ...]]:
    return {
        "consensus": (2,) * n,
        "abstention_dissent": (1,) + (2,) * (n - 1),
        "polarized_dissent": (0,) + (2,) * (n - 1),
        DIAG_STATE: (0,) * n,
    }


def deterministic_image(n: int, mode: str, parents: list[list[int]]) -> set[tuple[int, ...]]:
    img: set[tuple[int, ...]] = set()
    for s in itertools.product(range(Q), repeat=n):
        img.add(tuple(target_state(mode, u, s, parents[u]) for u in range(n)))
    return img


def gf3_rank(n: int, parents: list[list[int]]) -> int:
    m = np.zeros((n, n), dtype=int)
    for u in range(n):
        for p in parents[u]:
            m[u, p] = 1
    a = m % Q
    rank = 0
    for c in range(n):
        piv = next((i for i in range(rank, n) if a[i, c] % Q), None)
        if piv is None:
            continue
        a[[rank, piv]] = a[[piv, rank]]
        a[rank] = (a[rank] * pow(int(a[rank, c]), -1, Q)) % Q
        for i in range(n):
            if i != rank and a[i, c] % Q:
                a[i] = (a[i] - a[i, c] * a[rank]) % Q
        rank += 1
    return rank


def why_zero(sia: Any) -> str | None:
    if float(sia.phi) > 0:
        return None
    text = repr(sia).encode("ascii", "replace").decode()
    for line in text.splitlines():
        if "Why" in line:
            cells = [c.strip(" ?") for c in line.split("  ") if c.strip(" ?")]
            if len(cells) >= 2:
                return cells[-1]
    return None


def eval_state(sub: pyphi.Substrate, st: tuple[int, ...], img: set[tuple[int, ...]]) -> dict[str, Any]:
    sia = sub.sia(st)
    mc = sub.maximal_complex(st)
    an = pyphi.analyze(sub, st)
    mc_units = list(mc.unit_indices) if mc is not None else []
    return {
        "state": list(st),
        "phi_s": round(float(sia.phi), 8),
        "sia_type": type(sia).__name__,
        "why_phi_zero": why_zero(sia),
        "in_deterministic_image": tuple(st) in img,
        "mc_units": mc_units,
        "mc_phi": round(float(mc.phi), 8) if mc is not None else 0.0,
        "big_phi": round(float(an.big_phi), 6),
        "n_distinctions": len(an.distinctions),
    }


def scan_all_states(n: int, sub: pyphi.Substrate) -> dict[str, Any]:
    positive: list[dict[str, Any]] = []
    best_state: tuple[int, ...] | None = None
    best_phi = 0.0
    for s in itertools.product(range(Q), repeat=n):
        p = float(sub.sia(s).phi)
        if p > 1e-12:
            positive.append({"state": list(s), "phi_s": round(p, 8)})
            if p > best_phi:
                best_phi, best_state = p, s
    return {
        "n_states": Q**n,
        "n_positive_phi_s": len(positive),
        "max_phi_s": round(best_phi, 8),
        "max_phi_s_state": list(best_state) if best_state is not None else None,
        "positive_states": positive,
    }


def run() -> dict[str, Any]:
    rows: list[dict[str, Any]] = []
    with pyphi.config.override(pyphi.iit4_2026, mip_search="EXACT"):
        for n in NS:
            for mode in MODES:
                sub, parents = build(n, mode)
                img = deterministic_image(n, mode, parents)
                row: dict[str, Any] = {
                    "n": n,
                    "mode": mode,
                    "parents": parents,
                    "alphabet_sizes": [int(a) for a in sub.tpm.alphabet_sizes],
                    "image_size": len(img),
                    "n_total_states": Q**n,
                }
                if mode == "reason":
                    row["gf3_rank"] = gf3_rank(n, parents)
                for sname, st in states_for(n).items():
                    row[sname] = eval_state(sub, st, img)
                row["all_states_scan"] = scan_all_states(n, sub)
                rows.append(row)

    by = {(r["n"], r["mode"]): r for r in rows}
    table = {
        str(n): {mode: {s: by[(n, mode)][s]["phi_s"] for s in STATE_NAMES} for mode in MODES}
        for n in NS
    }
    diag = {
        str(n): {mode: by[(n, mode)][DIAG_STATE]["phi_s"] for mode in MODES}
        for n in NS
    }
    scan = {
        str(n): {
            mode: {
                "n_positive_phi_s": by[(n, mode)]["all_states_scan"]["n_positive_phi_s"],
                "n_states": by[(n, mode)]["all_states_scan"]["n_states"],
                "max_phi_s": by[(n, mode)]["all_states_scan"]["max_phi_s"],
            }
            for mode in MODES
        }
        for n in NS
    }
    headlines = {
        "phi_s_table": table,
        "oppose_consensus_phi_s": diag,
        "all_states_scan": scan,
        "threat_blackmail_zero_every_state": all(
            by[(n, m)]["all_states_scan"]["n_positive_phi_s"] == 0 for n in NS for m in ("threat", "blackmail")
        ),
        "reason_positive_on_some_state_every_n": all(
            by[(n, "reason")]["all_states_scan"]["n_positive_phi_s"] > 0 for n in NS
        ),
        "reason_beats_inspiration_max_phi_every_n": all(
            by[(n, "reason")]["all_states_scan"]["max_phi_s"] > by[(n, "inspiration")]["all_states_scan"]["max_phi_s"]
            for n in NS
        ),
        "support_consensus_in_reason_image": {
            str(n): by[(n, "reason")]["consensus"]["in_deterministic_image"] for n in NS
        },
        "macro_complexes_supports_ternary": False,
    }
    return {
        "study": "pyphi2_multistate_ternary_cooptation",
        "pyphi_version": pyphi.__version__,
        "alphabet": Q,
        "eps": EPS,
        "noise_split_per_non_target": EPS / 2.0,
        "formalism": "IIT_4_0_2026",
        "mip_search": "EXACT",
        "n_values": list(NS),
        "headlines": headlines,
        "rows": rows,
    }


def main() -> int:
    out_dir = Path(__file__).resolve().parent / "results"
    out_dir.mkdir(parents=True, exist_ok=True)
    res = run()
    out_path = out_dir / "summary.json"
    out_path.write_text(json.dumps(res, indent=2) + "\n")
    print(json.dumps(res["headlines"], indent=2))
    print(f"Wrote {out_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
