"""Round 34 Study C: Adversarial falsification at organizational scale
n = 16, 18, 20 on PR #187 (404a74b81) using FactoredTPM + UPPER_BOUND.

Tests three adversarial questions from earlier n=6 studies at n=16..20:
1. Subsystem autonomy under one-way cooptation: whole-system phi_s == 0 while
   internal cohort ring subsystem (subset = 2..n-3) retains phi_s > 0.
2. Antagonistic / frustrated reciprocity: cooperative (+0.8/+0.8) vs
   inhibitory (-0.8/-0.8) vs mixed frustrated (+0.8/-0.8) return channels.
3. State-space sparsity across 32 random states at n = 16 and n = 20.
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


def build_org(
    n: int,
    *,
    w_return: float,
    w_audit: float,
    seed: int = 3400,
) -> pyphi.Substrate:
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
    add(0, 1, 1.0)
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

    # Return / enforcement channels (may be 0, positive, or negative/antagonistic)
    add(ring[0], 0, w_return)
    add(mid, 1, w_return)
    add(a0, 0, w_audit)
    add(a1, ring[-1], w_audit)

    factors, parents = [], []
    for i in range(n):
        edges = sorted(incoming[i], key=lambda x: x[0])
        par = [s for s, _ in edges]
        ws = [w for _, w in edges]
        k = len(par)
        p_on = np.zeros((2,) * k, dtype=np.float64)
        bias = -0.35 * sum(abs(w) for w in ws)
        for state_idx in np.ndindex((2,) * k):
            logit = bias + sum(w * (1.0 if b else -0.3) for w, b in zip(ws, state_idx))
            p_on[state_idx] = 1.0 / (1.0 + np.exp(-logit))
        factors.append(np.stack([1.0 - p_on, p_on], axis=-1))
        parents.append(par)
    return pyphi.Substrate.from_factors(factors, parents)


def eval_sia(sub: pyphi.Substrate, st: tuple[int, ...], fm: str, subset=None) -> dict:
    preset = pyphi.iit4_2026 if fm == "IIT_4_0_2026" else pyphi.iit4_2023
    with pyphi.config.override(preset, mip_search="UPPER_BOUND"):
        t0 = time.perf_counter()
        sys = pyphi.System(sub, st, subset=subset) if subset is not None else pyphi.System(sub, st)
        s = sys.sia()
        dt = time.perf_counter() - t0
    return {
        "phi_s": float(s.phi),
        "partition_score": float(s.partition_score) if s.partition_score is not None else None,
        "mip_search": str(s.mip_search),
        "time_s": round(dt, 4),
    }


def main() -> None:
    t0 = time.perf_counter()
    formalisms = ["IIT_4_0_2023", "IIT_4_0_2026"]

    # 1. Subsystem autonomy under one-way cooptation (n = 16, 18, 20)
    autonomy = []
    for n in (16, 18, 20):
        sub = build_org(n, w_return=0.0, w_audit=0.0)
        st = (1,) * n
        ring_subset = tuple(range(2, n - 2))
        row = {
            "n": n,
            "ring_size": len(ring_subset),
            "whole": {fm: eval_sia(sub, st, fm) for fm in formalisms},
            "ring_subsystem": {fm: eval_sia(sub, st, fm, subset=ring_subset) for fm in formalisms},
        }
        autonomy.append(row)
        print(
            f"autonomy n={n}: whole_26={row['whole']['IIT_4_0_2026']['phi_s']:.4e} "
            f"ring({len(ring_subset)})_26={row['ring_subsystem']['IIT_4_0_2026']['phi_s']:.4e}",
            flush=True,
        )

    # 2. Antagonistic / frustrated reciprocity (n = 16, 18, 20)
    frustration = []
    for n in (16, 18, 20):
        st = (1,) * n
        row = {"n": n, "variants": {}}
        for label, wr, wa in [
            ("cooperative_pos_pos", 0.8, 0.8),
            ("frustrated_pos_neg", 0.8, -0.8),
            ("antagonistic_neg_neg", -0.8, -0.8),
        ]:
            sub = build_org(n, w_return=wr, w_audit=wa)
            row["variants"][label] = {fm: eval_sia(sub, st, fm) for fm in formalisms}
        frustration.append(row)
        v = row["variants"]
        print(
            f"frustration n={n}: coop={v['cooperative_pos_pos']['IIT_4_0_2026']['phi_s']:.4e} "
            f"pos_neg={v['frustrated_pos_neg']['IIT_4_0_2026']['phi_s']:.4e} "
            f"neg_neg={v['antagonistic_neg_neg']['IIT_4_0_2026']['phi_s']:.4e}",
            flush=True,
        )

    # 3. State-space sparsity across 32 random states at n = 16 and n = 20
    sparsity = []
    for n in (16, 20):
        sub = build_org(n, w_return=0.8, w_audit=0.8)
        rng = np.random.default_rng(34000 + n)
        states = [tuple(int(x) for x in rng.integers(0, 2, size=n)) for _ in range(32)]
        entry = {"n": n, "n_states": len(states), "by_formalism": {}}
        for fm in formalisms:
            phis = [eval_sia(sub, st, fm)["phi_s"] for st in states]
            pos = [p for p in phis if p > 0.0]
            entry["by_formalism"][fm] = {
                "n_positive": len(pos),
                "frac_positive": round(len(pos) / len(phis), 4),
                "max_phi": max(phis),
                "mean_phi_positive": float(np.mean(pos)) if pos else 0.0,
            }
        sparsity.append(entry)
        s26 = entry["by_formalism"]["IIT_4_0_2026"]
        print(f"sparsity n={n}: {s26['n_positive']}/{entry['n_states']} positive ({s26['frac_positive']}), max_phi={s26['max_phi']:.4e}", flush=True)

    h_c1 = all(
        r["whole"][fm]["phi_s"] == 0.0 and r["ring_subsystem"][fm]["phi_s"] > 0.0
        for r in autonomy
        for fm in formalisms
    )
    h_c2 = all(
        r["variants"]["antagonistic_neg_neg"][fm]["phi_s"] < r["variants"]["cooperative_pos_pos"][fm]["phi_s"]
        for r in frustration
        for fm in formalisms
    )
    h_c3 = all(
        e["by_formalism"][fm]["frac_positive"] < 0.5
        for e in sparsity
        for fm in formalisms
    )

    out = {
        "study": "pyphi2_adversarial_falsification_n16_20",
        "pyphi_version": pyphi.__version__,
        "hypotheses": {
            "H_C1_subsystem_autonomy_under_cooptation": h_c1,
            "H_C2_antagonistic_below_cooperative": h_c2,
            "H_C3_state_space_sparsity_lt_50pct": h_c3,
        },
        "elapsed_s": round(time.perf_counter() - t0, 2),
        "autonomy": autonomy,
        "frustration": frustration,
        "sparsity": sparsity,
    }
    p = Path(__file__).parent / "results" / "summary.json"
    p.parent.mkdir(exist_ok=True)
    p.write_text(json.dumps(out, indent=2) + "\n")
    print("HYPOTHESES C:", json.dumps(out["hypotheses"]), "elapsed_s:", out["elapsed_s"])


if __name__ == "__main__":
    main()
