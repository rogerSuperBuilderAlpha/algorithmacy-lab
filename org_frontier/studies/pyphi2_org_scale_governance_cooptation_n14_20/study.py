"""Round 33: Large-scale multi-tier platform governance, federated oversight,
and cooptation at n = 14, 16, 18, 20 using PyPhi 2.0 (PR #187) FactoredTPM
and mip_search="UPPER_BOUND".

Tests whether core algorithmacy robustness findings hold at organizational
scale (n = 14..20), reporting both partition_score and phi_s under IIT_4_0_2023
and IIT_4_0_2026 plus specified_state_certified.
"""
from __future__ import annotations

import json
import os
import time
from pathlib import Path

os.environ.setdefault("PYPHI_WELCOME_OFF", "1")
import numpy as np
import pyphi

pyphi.config.progress_bars = False


def build_org_substrate(
    n: int,
    regime: str,
    *,
    w_return: float = 0.8,
    w_audit: float = 0.8,
    seed: int = 33,
) -> pyphi.Substrate:
    """Build a sparse factored multi-tier governance network of size n (even >= 14).

    Tiers:
      - Platform core: units 0, 1
      - Federated oversight ring: units 2 .. n-3
      - Auditor tier: units n-2, n-1

    Each unit has at most 4 binary parents so FactoredTPM stays compact (<= 16 rows/unit).
    """
    assert n >= 14 and n % 2 == 0
    rng = np.random.default_rng(seed + n)

    # Directed edge weights: incoming[target] = list of (source, weight)
    incoming: list[list[tuple[int, float]]] = [[] for _ in range(n)]

    def add_edge(src: int, dst: int, w: float) -> None:
        if w == 0.0:
            return
        # merge if already present
        for idx, (s, old_w) in enumerate(incoming[dst]):
            if s == src:
                incoming[dst][idx] = (s, old_w + w)
                return
        incoming[dst].append((src, w))

    # Self-coupling for all units
    for i in range(n):
        add_edge(i, i, float(rng.uniform(0.6, 0.9)))

    # Platform core internal bidirectional coupling (0 <-> 1)
    add_edge(0, 1, 1.1)
    add_edge(1, 0, 1.0)

    # Federated oversight ring (2 .. n-3): bidirectional ring
    ring = list(range(2, n - 2))
    m = len(ring)
    for idx, u in enumerate(ring):
        nxt = ring[(idx + 1) % m]
        prv = ring[(idx - 1) % m]
        add_edge(u, nxt, float(rng.uniform(0.9, 1.2)))
        add_edge(u, prv, float(rng.uniform(0.5, 0.8)))

    # Auditor tier internal bidirectional coupling (n-2 <-> n-1)
    a0, a1 = n - 2, n - 1
    add_edge(a0, a1, 1.0)
    add_edge(a1, a0, 1.0)

    # Downward platform -> ring & platform -> auditor links (always present)
    mid = ring[m // 2]
    add_edge(0, ring[0], 1.1)
    add_edge(1, mid, 1.0)
    add_edge(1, a0, 0.9)
    # Ring -> auditor observation links (always present)
    add_edge(ring[-1], a0, 0.9)
    add_edge(ring[m // 2 - 1], a1, 0.9)

    # Regime-specific return / enforcement channels
    if regime == "one_way_cooptation":
        # No return edges to platform core (0, 1), and no enforcement from auditors
        pass
    elif regime == "reciprocal_return":
        # Ring returns to platform, auditor enforces on ring
        add_edge(ring[0], 0, w_return)
        add_edge(a1, ring[-1], w_audit)
    elif regime == "captured_auditor":
        # Ring returns to platform, but auditor tier has NO outgoing enforcement edges
        add_edge(ring[0], 0, w_return)
        add_edge(mid, 1, w_return)
    elif regime == "federated_resilient":
        # Both ring return channels + active auditor enforcement onto platform and ring
        add_edge(ring[0], 0, w_return)
        add_edge(mid, 1, w_return)
        add_edge(a0, 0, w_audit)
        add_edge(a1, ring[-1], w_audit)
    else:
        raise ValueError(f"unknown regime {regime!r}")

    # Convert incoming weighted edges into logistic conditional probability factors
    factors = []
    parents = []
    for i in range(n):
        edges = sorted(incoming[i], key=lambda x: x[0])
        par = [s for s, _ in edges]
        ws = [w for _, w in edges]
        k = len(par)
        assert k <= 5, f"unit {i} has too many parents ({k})"
        p_on = np.zeros((2,) * k, dtype=np.float64)
        bias = -0.35 * sum(ws)
        for state_idx in np.ndindex((2,) * k):
            logit = bias + sum(w * (1.0 if bit else -0.3) for w, bit in zip(ws, state_idx))
            p_on[state_idx] = 1.0 / (1.0 + np.exp(-logit))
        factors.append(np.stack([1.0 - p_on, p_on], axis=-1))
        parents.append(par)

    return pyphi.Substrate.from_factors(factors, parents)


def eval_sia(sub: pyphi.Substrate, state: tuple[int, ...], formalism: str) -> dict:
    preset = pyphi.iit4_2026 if formalism == "IIT_4_0_2026" else pyphi.iit4_2023
    with pyphi.config.override(preset, mip_search="UPPER_BOUND"):
        t0 = time.perf_counter()
        s = pyphi.System(sub, state).sia()
        dt = time.perf_counter() - t0
    return {
        "formalism": formalism,
        "phi_s": float(s.phi),
        "partition_score": float(s.partition_score) if s.partition_score is not None else None,
        "normalized_phi": float(s.normalized_phi),
        "mip_search": str(s.mip_search),
        "specified_state_certified": getattr(s, "specified_state_certified", None),
        "time_s": round(dt, 4),
    }


def main() -> None:
    t0 = time.perf_counter()
    regimes = [
        "one_way_cooptation",
        "captured_auditor",
        "reciprocal_return",
        "federated_resilient",
    ]
    sizes = [14, 16, 18, 20]
    formalisms = ["IIT_4_0_2023", "IIT_4_0_2026"]

    matrix_rows = []
    for n in sizes:
        st = (1,) * n
        for regime in regimes:
            sub = build_org_substrate(n, regime)
            row = {"n": n, "regime": regime, "results": {}}
            for fm in formalisms:
                row["results"][fm] = eval_sia(sub, st, fm)
            matrix_rows.append(row)
            r23 = row["results"]["IIT_4_0_2023"]
            r26 = row["results"]["IIT_4_0_2026"]
            fmt = lambda v: "None" if v is None else f"{v:.6e}"
            print(
                f"n={n:2d} {regime:20s} | 2023 phi={r23['phi_s']:.6e} score={fmt(r23['partition_score'])} ({r23['time_s']}s) "
                f"| 2026 phi={r26['phi_s']:.6e} score={fmt(r26['partition_score'])} ({r26['time_s']}s)",
                flush=True,
            )

    # Cooptation return-strength sweep at n = 16 and n = 20
    sweep_rows = []
    for n in (16, 20):
        st = (1,) * n
        for w_ret in (0.0, 0.2, 0.5, 0.8, 1.2):
            sub = build_org_substrate(n, "federated_resilient", w_return=w_ret, w_audit=w_ret)
            entry = {"n": n, "w_return": w_ret, "results": {}}
            for fm in formalisms:
                entry["results"][fm] = eval_sia(sub, st, fm)
            sweep_rows.append(entry)

    # Check hypotheses
    h1_ok = all(
        r["results"][fm]["phi_s"] == 0.0 and r["results"][fm]["partition_score"] in (None, 0.0)
        for r in matrix_rows
        if r["regime"] == "one_way_cooptation"
        for fm in formalisms
    )
    h2_ok = all(
        r["results"][fm]["phi_s"] > 0.0 and (r["results"][fm]["partition_score"] or 0.0) > 0.0
        for r in matrix_rows
        if r["regime"] == "reciprocal_return"
        for fm in formalisms
    )
    h3_ok = all(
        r["results"][fm]["phi_s"] == 0.0 and r["results"][fm]["partition_score"] in (None, 0.0)
        for r in matrix_rows
        if r["regime"] == "captured_auditor"
        for fm in formalisms
    )
    h4_positive = all(
        r["results"][fm]["phi_s"] > 0.0 and (r["results"][fm]["partition_score"] or 0.0) > 0.0
        for r in matrix_rows
        if r["regime"] == "federated_resilient"
        for fm in formalisms
    )
    h4_ii_bound = all(
        r["results"]["IIT_4_0_2026"]["phi_s"] <= r["results"]["IIT_4_0_2023"]["phi_s"] + 1e-12
        for r in matrix_rows + sweep_rows
    )
    all_searched_ub = all(
        (r["results"][fm]["mip_search"] == "UPPER_BOUND")
        if r["results"][fm]["phi_s"] > 0.0
        else (r["results"][fm]["mip_search"] == "None")
        for r in matrix_rows + sweep_rows
        for fm in formalisms
    )
    h4_resilient_beats_single = all(
        next(x for x in matrix_rows if x["n"] == n and x["regime"] == "federated_resilient")["results"][fm]["partition_score"]
        > next(x for x in matrix_rows if x["n"] == n and x["regime"] == "reciprocal_return")["results"][fm]["partition_score"]
        for n in sizes
        for fm in formalisms
    )

    out = {
        "study": "pyphi2_org_scale_governance_cooptation_n14_20",
        "pyphi_version": pyphi.__version__,
        "hypotheses": {
            "H1_one_way_cooptation_zero": h1_ok,
            "H2_reciprocal_return_positive": h2_ok,
            "H3_captured_auditor_zero": h3_ok,
            "H4_federated_resilient_positive": h4_positive,
            "H4_iit2026_le_iit2023": h4_ii_bound,
            "H4_resilient_beats_reciprocal_score": h4_resilient_beats_single,
            "all_searched_recorded_UPPER_BOUND": all_searched_ub,
        },
        "elapsed_s": round(time.perf_counter() - t0, 2),
        "matrix": matrix_rows,
        "return_strength_sweep": sweep_rows,
    }
    path = Path(__file__).parent / "results" / "summary.json"
    path.parent.mkdir(exist_ok=True)
    path.write_text(json.dumps(out, indent=2) + "\n")
    print("HYPOTHESES:", json.dumps(out["hypotheses"], indent=2))
    print("elapsed_s:", out["elapsed_s"])


if __name__ == "__main__":
    main()
