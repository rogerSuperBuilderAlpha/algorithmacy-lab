"""Round 34 Study D: Certified large-scale governance frontier at n = 26, 28, 30
(up to 2^30 = 1.07 billion states) using FactoredTPM + mip_search="UPPER_BOUND"
on wmayner/pyphi PR #187 (404a74b81).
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


def build_org_substrate(n: int, regime: str, seed: int = 345) -> pyphi.Substrate:
    rng = np.random.default_rng(seed + n)
    incoming: list[list[tuple[int, float]]] = [[] for _ in range(n)]

    def add(src: int, dst: int, w: float) -> None:
        if w == 0.0:
            return
        for idx, (s, ow) in enumerate(incoming[dst]):
            if s == src:
                incoming[dst][idx] = (s, ow + w)
                return
        incoming[dst].append((src, w))

    for i in range(n):
        add(i, i, float(rng.uniform(0.6, 0.9)))
    add(0, 1, 1.1)
    add(1, 0, 1.0)
    ring = list(range(2, n - 2))
    m = len(ring)
    for idx, u in enumerate(ring):
        add(u, ring[(idx + 1) % m], float(rng.uniform(0.9, 1.2)))
        add(u, ring[(idx - 1) % m], float(rng.uniform(0.5, 0.8)))
    a0, a1 = n - 2, n - 1
    add(a0, a1, 1.0)
    add(a1, a0, 1.0)

    mid = ring[m // 2]
    add(0, ring[0], 1.1)
    add(1, mid, 1.0)
    add(1, a0, 0.9)
    add(ring[-1], a0, 0.9)
    add(ring[m // 2 - 1], a1, 0.9)

    if regime == "one_way_cooptation":
        pass
    elif regime == "captured_auditor":
        add(ring[0], 0, 0.8)
        add(mid, 1, 0.8)
    elif regime == "reciprocal_return":
        add(ring[0], 0, 0.8)
        add(a1, ring[-1], 0.8)
    elif regime == "federated_resilient":
        add(ring[0], 0, 0.8)
        add(mid, 1, 0.8)
        add(a0, 0, 0.8)
        add(a1, ring[-1], 0.8)
    else:
        raise ValueError(regime)

    factors, parents = [], []
    for i in range(n):
        edges = sorted(incoming[i], key=lambda x: x[0])
        par = [s for s, _ in edges]
        ws = [w for _, w in edges]
        k = len(par)
        p_on = np.zeros((2,) * k, dtype=np.float64)
        bias = -0.35 * sum(ws)
        for state_idx in np.ndindex((2,) * k):
            logit = bias + sum(w * (1.0 if b else -0.3) for w, b in zip(ws, state_idx))
            p_on[state_idx] = 1.0 / (1.0 + np.exp(-logit))
        factors.append(np.stack([1.0 - p_on, p_on], axis=-1))
        parents.append(par)
    return pyphi.Substrate.from_factors(factors, parents)


def eval_sia(sub: pyphi.Substrate, st: tuple[int, ...], fm: str) -> dict:
    preset = pyphi.iit4_2026 if fm == "IIT_4_0_2026" else pyphi.iit4_2023
    with pyphi.config.override(preset, mip_search="UPPER_BOUND"):
        t0 = time.perf_counter()
        s = pyphi.System(sub, st).sia()
        dt = time.perf_counter() - t0
    return {
        "phi_s": float(s.phi),
        "partition_score": float(s.partition_score) if s.partition_score is not None else None,
        "mip_search": str(s.mip_search),
        "specified_state_certified": getattr(s, "specified_state_certified", None),
        "time_s": round(dt, 4),
    }


def main() -> None:
    t0 = time.perf_counter()
    sizes = [26, 28, 30]
    regimes = ["one_way_cooptation", "captured_auditor", "reciprocal_return", "federated_resilient"]
    formalisms = ["IIT_4_0_2023", "IIT_4_0_2026"]
    rows = []
    for n in sizes:
        st = (1,) * n
        for regime in regimes:
            sub = build_org_substrate(n, regime)
            res = {fm: eval_sia(sub, st, fm) for fm in formalisms}
            rows.append({"n": n, "state_space": 2**n, "regime": regime, "results": res})
            r26 = res["IIT_4_0_2026"]
            sc = "None" if r26["partition_score"] is None else f"{r26['partition_score']:.4e}"
            print(f"n={n:2d} (2^{n}={2**n:,}) {regime:20s} | 2026 phi={r26['phi_s']:.4e} score={sc} cert={r26['specified_state_certified']} ({r26['time_s']}s)", flush=True)

    def get(n, reg, fm):
        return next(r for r in rows if r["n"] == n and r["regime"] == reg)["results"][fm]

    h_d1 = all(get(n, reg, fm)["phi_s"] == 0.0 for n in sizes for reg in ("one_way_cooptation", "captured_auditor") for fm in formalisms)
    h_d2 = all(
        get(n, "federated_resilient", fm)["partition_score"] > get(n, "reciprocal_return", fm)["partition_score"] > 0.0
        for n in sizes
        for fm in formalisms
    )
    h_d3 = all(
        get(n, reg, fm)["specified_state_certified"] is True
        for n in sizes
        for reg in ("reciprocal_return", "federated_resilient")
        for fm in formalisms
    )
    out = {
        "study": "pyphi2_org_scale_n26_30_certified_frontier",
        "pyphi_version": pyphi.__version__,
        "hypotheses": {
            "H_D1_cooptation_and_captured_auditor_zero": h_d1,
            "H_D2_resilient_beats_reciprocal_n26_30": h_d2,
            "H_D3_all_strongly_connected_certified": h_d3,
        },
        "elapsed_s": round(time.perf_counter() - t0, 2),
        "rows": rows,
    }
    p = Path(__file__).parent / "results" / "summary.json"
    p.parent.mkdir(exist_ok=True)
    p.write_text(json.dumps(out, indent=2) + "\n")
    print("HYPOTHESES D:", json.dumps(out["hypotheses"]), "elapsed_s:", out["elapsed_s"])


if __name__ == "__main__":
    main()
