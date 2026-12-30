"""Round 35 Track 2: Mapping the positive-integration manifold at organizational
scale (n = 16, 20) on wmayner/pyphi PR #187 (404a74b81).

Part 1: Hamming-distance profile from the aligned consensus state (1,)*n
        (d = 0, 1, 2, 3, 4, n//2) across reason, inspiration,
        federated_resilient, and blackmail_weak at n = 16 and n = 20.
Part 2: Mechanism comparison across 32 random states at n = 16 and n = 20:
        logistic_ising vs noisy_xor vs threshold_majority under both
        IIT_4_0_2023 and IIT_4_0_2026.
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
    "blackmail_weak": dict(w_down=1.4, w_ring=0.7, w_return=0.20, w_audit=0.15, extra_return=False, bias_shift=-0.1),
    "inspiration": dict(w_down=1.1, w_ring=1.0, w_return=0.60, w_audit=0.50, extra_return=True, bias_shift=0.0),
    "reason": dict(w_down=0.85, w_ring=0.85, w_return=0.85, w_audit=0.85, extra_return=True, bias_shift=0.0),
    "federated_resilient": dict(w_down=1.0, w_ring=0.9, w_return=0.80, w_audit=0.80, extra_return=True, bias_shift=0.0),
}


def build_governance(n: int, mode: str, seed: int = 35) -> pyphi.Substrate:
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
    add(0, 1, 1.0)
    add(1, 0, 1.0)
    ring = list(range(2, n - 2))
    m = len(ring)
    for idx, u in enumerate(ring):
        add(u, ring[(idx + 1) % m], cfg["w_ring"] * float(rng.uniform(0.9, 1.1)))
        add(u, ring[(idx - 1) % m], 0.65 * cfg["w_ring"] * float(rng.uniform(0.9, 1.1)))
    a0, a1 = n - 2, n - 1
    add(a0, a1, 1.0)
    add(a1, a0, 1.0)
    mid = ring[m // 2]
    add(0, ring[0], cfg["w_down"])
    add(1, mid, cfg["w_down"])
    add(1, a0, 0.85 * cfg["w_down"])
    add(ring[-1], a0, 0.85)
    add(ring[m // 2 - 1], a1, 0.85)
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
        for idx in np.ndindex((2,) * k):
            logit = bias + sum(w * (1.0 if b else -0.3) for w, b in zip(ws, idx))
            p_on[idx] = 1.0 / (1.0 + np.exp(-logit))
        factors.append(np.stack([1.0 - p_on, p_on], axis=-1))
        parents.append(par)
    return pyphi.Substrate.from_factors(factors, parents)


def build_mechanism_ring(n: int, mech: str, eps: float = 0.15, seed: int = 351) -> pyphi.Substrate:
    rng = np.random.default_rng(seed + n)
    factors, parents = [], []
    for i in range(n):
        par = sorted({(i - 1) % n, i, (i + 1) % n})
        p_on = np.zeros((2, 2, 2), dtype=np.float64)
        if mech == "logistic_ising":
            ws = rng.uniform(0.8, 1.2, size=3)
            for idx in np.ndindex((2, 2, 2)):
                logit = -0.35 * float(ws.sum()) + sum(w * (1.0 if b else -0.3) for w, b in zip(ws, idx))
                p_on[idx] = 1.0 / (1.0 + np.exp(-logit))
        elif mech == "noisy_xor":
            jitter = rng.uniform(-0.02, 0.02, size=(2, 2, 2))
            for idx in np.ndindex((2, 2, 2)):
                base = (1.0 - eps) if (sum(idx) % 2 == 1) else eps
                p_on[idx] = float(np.clip(base + jitter[idx], 0.05, 0.95))
        elif mech == "threshold_majority":
            jitter = rng.uniform(-0.02, 0.02, size=(2, 2, 2))
            for idx in np.ndindex((2, 2, 2)):
                base = (1.0 - eps) if (sum(idx) >= 2) else eps
                p_on[idx] = float(np.clip(base + jitter[idx], 0.05, 0.95))
        else:
            raise ValueError(mech)
        factors.append(np.stack([1.0 - p_on, p_on], axis=-1))
        parents.append(par)
    return pyphi.Substrate.from_factors(factors, parents)


def eval_ub(sub: pyphi.Substrate, st: tuple[int, ...], fm: str = "IIT_4_0_2026") -> tuple[float, float | None]:
    preset = pyphi.iit4_2026 if fm == "IIT_4_0_2026" else pyphi.iit4_2023
    with pyphi.config.override(preset, mip_search="UPPER_BOUND"):
        s = pyphi.System(sub, st).sia()
    return float(s.phi), (float(s.partition_score) if s.partition_score is not None else None)


def sample_hamming_states(n: int, d: int, k: int, rng: np.random.Generator) -> list[tuple[int, ...]]:
    if d == 0:
        return [(1,) * n]
    seen = set()
    states = []
    while len(states) < k:
        flips = tuple(sorted(int(x) for x in rng.choice(n, size=d, replace=False)))
        if flips in seen:
            continue
        seen.add(flips)
        arr = [1] * n
        for idx in flips:
            arr[idx] = 0
        states.append(tuple(arr))
    return states


def main() -> None:
    t0 = time.perf_counter()

    # Part 1: Hamming distance profile from (1,)*n
    hamming_results = []
    for n in (16, 20):
        distances = [0, 1, 2, 3, 4, n // 2]
        for mode in ("blackmail_weak", "inspiration", "reason", "federated_resilient"):
            sub = build_governance(n, mode)
            rng = np.random.default_rng(3500 + n)
            profile = []
            for d in distances:
                states = sample_hamming_states(n, d, 8, rng)
                vals = [eval_ub(sub, st, "IIT_4_0_2026") for st in states]
                phis = [v[0] for v in vals]
                scores = [v[1] for v in vals if v[1] is not None]
                n_pos = sum(p > 0.0 for p in phis)
                profile.append({
                    "d": d,
                    "n_samples": len(states),
                    "n_positive": n_pos,
                    "frac_positive": round(n_pos / len(states), 4),
                    "mean_phi": float(np.mean(phis)),
                    "max_phi": float(np.max(phis)),
                    "mean_score": float(np.mean(scores)) if scores else 0.0,
                })
            hamming_results.append({"n": n, "mode": mode, "profile": profile})
            summary_str = " ".join(f"d={p['d']}:{p['n_positive']}/{p['n_samples']}" for p in profile)
            print(f"hamming n={n:2d} {mode:20s} | {summary_str}", flush=True)

    # Part 2: Mechanism comparison across 32 random states at n = 16 and n = 20
    mech_results = []
    for n in (16, 20):
        rng = np.random.default_rng(35500 + n)
        rand_states = [tuple(int(x) for x in rng.integers(0, 2, size=n)) for _ in range(32)]
        for mech in ("logistic_ising", "threshold_majority", "noisy_xor"):
            sub = build_mechanism_ring(n, mech)
            by_fm = {}
            for fm in ("IIT_4_0_2023", "IIT_4_0_2026"):
                vals = [eval_ub(sub, st, fm) for st in rand_states]
                phis = [v[0] for v in vals]
                pos = [p for p in phis if p > 0.0]
                by_fm[fm] = {
                    "n_positive": len(pos),
                    "frac_positive": round(len(pos) / len(phis), 4),
                    "mean_phi": float(np.mean(phis)),
                    "max_phi": float(np.max(phis)),
                }
            mech_results.append({"n": n, "mechanism": mech, "n_states": 32, "by_formalism": by_fm})
            r23, r26 = by_fm["IIT_4_0_2023"], by_fm["IIT_4_0_2026"]
            print(
                f"mech n={n:2d} {mech:18s} | 2023 {r23['n_positive']:2d}/32 (mean={r23['mean_phi']:.4e}) "
                f"| 2026 {r26['n_positive']:2d}/32 (mean={r26['mean_phi']:.4e})",
                flush=True,
            )

    out = {
        "study": "pyphi2_positive_manifold_hamming_mechanisms_n16_20",
        "pyphi_version": pyphi.__version__,
        "elapsed_s": round(time.perf_counter() - t0, 2),
        "hamming_profiles": hamming_results,
        "mechanism_comparison": mech_results,
    }
    p = Path(__file__).parent / "results" / "summary.json"
    p.parent.mkdir(exist_ok=True)
    p.write_text(json.dumps(out, indent=2) + "\n")
    print("DONE elapsed_s:", out["elapsed_s"])


if __name__ == "__main__":
    main()
