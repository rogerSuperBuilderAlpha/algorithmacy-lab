"""Round 34 Study A: Stark's Mobius cooptation and 4-mode blend (threat,
blackmail, inspiration, reason, mobius_blend) at organizational scale
n = 16, 20, 24 using FactoredTPM + mip_search="UPPER_BOUND" on PR #187.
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


MODES = {
    "threat": dict(w_down=1.6, w_ring=0.7, w_return=0.0, w_audit=0.0, extra_return=False, bias_shift=-0.2),
    "blackmail_captured": dict(w_down=1.4, w_ring=0.7, w_return=0.25, w_audit=0.0, extra_return=False, bias_shift=-0.1),
    "blackmail_weak": dict(w_down=1.4, w_ring=0.7, w_return=0.20, w_audit=0.15, extra_return=False, bias_shift=-0.1),
    "inspiration": dict(w_down=1.1, w_ring=1.0, w_return=0.60, w_audit=0.50, extra_return=True, bias_shift=0.0),
    "mobius_blend": dict(w_down=1.1, w_ring=0.85, w_return=0.65, w_audit=0.65, extra_return=True, bias_shift=0.0),
    "reason": dict(w_down=0.85, w_ring=0.85, w_return=0.85, w_audit=0.85, extra_return=True, bias_shift=0.0),
}


def build_mode_substrate(n: int, mode: str, seed: int = 34) -> pyphi.Substrate:
    cfg = MODES[mode]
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
        add(i, i, float(rng.uniform(0.6, 0.85)))
    # Platform core 0 <-> 1
    add(0, 1, 1.0)
    add(1, 0, 1.0)
    # Cohort ring 2 .. n-3
    ring = list(range(2, n - 2))
    m = len(ring)
    for idx, u in enumerate(ring):
        add(u, ring[(idx + 1) % m], cfg["w_ring"] * float(rng.uniform(0.9, 1.1)))
        add(u, ring[(idx - 1) % m], 0.65 * cfg["w_ring"] * float(rng.uniform(0.9, 1.1)))
    # Auditors n-2 <-> n-1
    a0, a1 = n - 2, n - 1
    add(a0, a1, 1.0)
    add(a1, a0, 1.0)

    # Downward platform -> cohort & platform/cohort -> auditors
    mid = ring[m // 2]
    add(0, ring[0], cfg["w_down"])
    add(1, mid, cfg["w_down"])
    add(1, a0, 0.85 * cfg["w_down"])
    add(ring[-1], a0, 0.85)
    add(ring[m // 2 - 1], a1, 0.85)

    # Return and enforcement channels
    add(ring[0], 0, cfg["w_return"])
    if cfg["extra_return"]:
        add(mid, 1, cfg["w_return"])
    add(a1, ring[-1], cfg["w_audit"])
    if cfg["extra_return"]:
        add(a0, 0, cfg["w_audit"])

    factors, parents = [], []
    for i in range(n):
        edges = sorted(incoming[i], key=lambda x: x[0])
        par = [s for s, _ in edges]
        ws = [w for _, w in edges]
        k = len(par)
        p_on = np.zeros((2,) * k, dtype=np.float64)
        bias = -0.35 * sum(ws) + cfg["bias_shift"]
        for state_idx in np.ndindex((2,) * k):
            logit = bias + sum(w * (1.0 if b else -0.3) for w, b in zip(ws, state_idx))
            p_on[state_idx] = 1.0 / (1.0 + np.exp(-logit))
        factors.append(np.stack([1.0 - p_on, p_on], axis=-1))
        parents.append(par)
    return pyphi.Substrate.from_factors(factors, parents)


def eval_one(sub: pyphi.Substrate, st: tuple[int, ...], fm: str) -> dict:
    preset = pyphi.iit4_2026 if fm == "IIT_4_0_2026" else pyphi.iit4_2023
    with pyphi.config.override(preset, mip_search="UPPER_BOUND"):
        t0 = time.perf_counter()
        s = pyphi.System(sub, st).sia()
        dt = time.perf_counter() - t0
    return {
        "phi_s": float(s.phi),
        "partition_score": float(s.partition_score) if s.partition_score is not None else None,
        "normalized_phi": float(s.normalized_phi),
        "mip_search": str(s.mip_search),
        "specified_state_certified": getattr(s, "specified_state_certified", None),
        "time_s": round(dt, 4),
    }


def main() -> None:
    t0 = time.perf_counter()
    sizes = [16, 20, 24]
    formalisms = ["IIT_4_0_2023", "IIT_4_0_2026"]
    rows = []
    for n in sizes:
        st = (1,) * n
        for mode in MODES:
            sub = build_mode_substrate(n, mode)
            res = {fm: eval_one(sub, st, fm) for fm in formalisms}
            rows.append({"n": n, "mode": mode, "results": res})
            r26 = res["IIT_4_0_2026"]
            sc = "None" if r26["partition_score"] is None else f"{r26['partition_score']:.4e}"
            print(f"n={n:2d} {mode:18s} | 2026 phi={r26['phi_s']:.4e} score={sc} cert={r26['specified_state_certified']} ({r26['time_s']}s)", flush=True)

    def get(n, mode, fm):
        return next(r for r in rows if r["n"] == n and r["mode"] == mode)["results"][fm]

    h_a1 = all(
        get(n, "threat", fm)["phi_s"] == 0.0
        and (get(n, "blackmail_weak", fm)["partition_score"] or 0.0) > 0.0
        and (get(n, "reason", fm)["partition_score"] or 0.0) > (get(n, "blackmail_weak", fm)["partition_score"] or 0.0)
        and (get(n, "inspiration", fm)["partition_score"] or 0.0) > (get(n, "blackmail_weak", fm)["partition_score"] or 0.0)
        and (get(n, "mobius_blend", fm)["partition_score"] or 0.0) > (get(n, "blackmail_weak", fm)["partition_score"] or 0.0)
        for n in sizes
        for fm in formalisms
    )
    h_a2 = all(
        get(n, "blackmail_captured", fm)["phi_s"] == 0.0
        for n in sizes
        for fm in formalisms
    )
    h_a3 = all(
        get(24, mode, fm)["specified_state_certified"] is True
        for mode in ("blackmail_weak", "inspiration", "mobius_blend", "reason")
        for fm in formalisms
    ) and all(
        get(n, mode, fm)["specified_state_certified"] is None
        for n in (16, 20)
        for mode in MODES
        for fm in formalisms
    )

    out = {
        "study": "pyphi2_mobius_four_mode_cooptation_n16_24",
        "pyphi_version": pyphi.__version__,
        "hypotheses": {
            "H_A1_mode_ordering_score": h_a1,
            "H_A2_blackmail_captured_zero": h_a2,
            "H_A3_n24_certified_and_n16_20_exact_state": h_a3,
        },
        "elapsed_s": round(time.perf_counter() - t0, 2),
        "rows": rows,
    }
    p = Path(__file__).parent / "results" / "summary.json"
    p.parent.mkdir(exist_ok=True)
    p.write_text(json.dumps(out, indent=2) + "\n")
    print("HYPOTHESES A:", json.dumps(out["hypotheses"]), "elapsed_s:", out["elapsed_s"])


if __name__ == "__main__":
    main()
