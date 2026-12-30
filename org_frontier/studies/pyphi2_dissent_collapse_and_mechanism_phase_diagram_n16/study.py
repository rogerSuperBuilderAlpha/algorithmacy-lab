"""Round 36 Track 1: Diagnose the d=1 dissent collapse on ferromagnetic Ising
networks and map the continuous mechanism phase diagram (monotone consensus vs
synergistic parity) at n = 16 (plus n = 12 exact cross-check) on PR #187.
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


def build_blended_ring(
    n: int,
    *,
    base_rule: str,
    p_blend: float,
    beta: float = 1.0,
    eps: float = 0.15,
    seed: int = 361,
) -> pyphi.Substrate:
    """Interpolate each unit's conditional P(next=1 | parents) linearly between
    a monotone base rule (logistic_ising or threshold_majority) at p_blend=0.0
    and synergistic noisy_xor at p_blend=1.0.
    """
    rng = np.random.default_rng(seed + n)
    factors, parents = [], []
    for i in range(n):
        par = sorted({(i - 1) % n, i, (i + 1) % n})
        p_mono = np.zeros((2, 2, 2), dtype=np.float64)
        p_xor = np.zeros((2, 2, 2), dtype=np.float64)
        ws = rng.uniform(0.8, 1.2, size=3) * beta
        jit = rng.uniform(-0.015, 0.015, size=(2, 2, 2))
        for idx in np.ndindex((2, 2, 2)):
            if base_rule == "logistic_ising":
                # Centered Ising logit: +1 for on, -1 for off -> symmetric between (0,)*n and (1,)*n
                logit = sum(w * (1.0 if b else -1.0) for w, b in zip(ws, idx))
                p_mono[idx] = 1.0 / (1.0 + np.exp(-logit))
            elif base_rule == "logistic_ising_asymmetric":
                # Asymmetric bias from Round 35
                logit = -0.35 * float(ws.sum()) + sum(w * (1.0 if b else -0.3) for w, b in zip(ws, idx))
                p_mono[idx] = 1.0 / (1.0 + np.exp(-logit))
            elif base_rule == "threshold_majority":
                base = (1.0 - eps) if (sum(idx) >= 2) else eps
                p_mono[idx] = float(np.clip(base + jit[idx], 0.05, 0.95))
            else:
                raise ValueError(base_rule)
            xor_base = (1.0 - eps) if (sum(idx) % 2 == 1) else eps
            p_xor[idx] = float(np.clip(xor_base + jit[idx], 0.05, 0.95))
        p_on = (1.0 - p_blend) * p_mono + p_blend * p_xor
        factors.append(np.stack([1.0 - p_on, p_on], axis=-1))
        parents.append(par)
    return pyphi.Substrate.from_factors(factors, parents)


def diagnose_d1_collapse() -> dict:
    """Inspect why d=1 collapses phi_s to 0 on logistic_ising_asymmetric vs
    symmetric logistic_ising across coupling temperatures beta at n = 12 (EXACT) and n = 16 (UPPER_BOUND).
    """
    diag = []
    for n, mode in [(12, "EXACT"), (16, "UPPER_BOUND")]:
        st0 = (1,) * n
        st1 = (0,) + (1,) * (n - 1)  # single dissenting unit at index 0
        for rule in ("logistic_ising_asymmetric", "logistic_ising"):
            for beta in (0.4, 0.7, 1.0, 1.5):
                sub = build_blended_ring(n, base_rule=rule, p_blend=0.0, beta=beta)
                with pyphi.config.override(pyphi.iit4_2026, mip_search=mode):
                    s0 = pyphi.System(sub, st0).sia()
                    s1 = pyphi.System(sub, st1).sia()
                row = {
                    "n": n,
                    "mode": mode,
                    "rule": rule,
                    "beta": beta,
                    "d0_phi": float(s0.phi),
                    "d1_phi": float(s1.phi),
                    "d1_cause_phi": float(s1.cause.phi) if s1.cause is not None else None,
                    "d1_effect_phi": float(s1.effect.phi) if s1.effect is not None else None,
                    "d1_system_state": str(s1.system_state)[:80],
                    "d1_partition": str(s1.partition).split("\n")[1].strip() if s1.partition is not None and "\n" in str(s1.partition) else str(s1.partition)[:120],
                }
                diag.append(row)
                print(
                    f"diag n={n} {rule:25s} beta={beta:.1f} | d0={row['d0_phi']:.4e} "
                    f"d1={row['d1_phi']:.4e} (c={row['d1_cause_phi']} e={row['d1_effect_phi']}) part={row['d1_partition'][:60]}",
                    flush=True,
                )
    return diag


def phase_diagram_n16() -> dict:
    """Sweep p_blend in {0.0, 0.25, 0.5, 0.75, 1.0} for both logistic_ising and
    threshold_majority base rules at n = 16 across d = 0, 1, 2, 4 and 16 random states,
    under both IIT_4_0_2023 and IIT_4_0_2026.
    """
    n = 16
    rng = np.random.default_rng(36016)
    rand_states = [tuple(int(x) for x in rng.integers(0, 2, size=n)) for _ in range(16)]
    d_states = {0: [(1,) * n]}
    for d in (1, 2, 4):
        sts = []
        for _ in range(6):
            flips = rng.choice(n, size=d, replace=False)
            a = [1] * n
            for f in flips:
                a[int(f)] = 0
            sts.append(tuple(a))
        d_states[d] = sts

    rows = []
    for base_rule in ("logistic_ising", "threshold_majority"):
        for p_blend in (0.0, 0.25, 0.5, 0.75, 1.0):
            sub = build_blended_ring(n, base_rule=base_rule, p_blend=p_blend, beta=1.0)
            entry = {"base_rule": base_rule, "p_blend": p_blend, "by_formalism": {}}
            for fm in ("IIT_4_0_2023", "IIT_4_0_2026"):
                preset = pyphi.iit4_2026 if fm == "IIT_4_0_2026" else pyphi.iit4_2023
                with pyphi.config.override(preset, mip_search="UPPER_BOUND"):
                    by_d = {}
                    for d, sts in d_states.items():
                        phis = [float(pyphi.System(sub, st).sia().phi) for st in sts]
                        by_d[str(d)] = {
                            "n_pos": sum(p > 0 for p in phis),
                            "n": len(phis),
                            "mean_phi": float(np.mean(phis)),
                        }
                    r_phis = [float(pyphi.System(sub, st).sia().phi) for st in rand_states]
                    entry["by_formalism"][fm] = {
                        "by_d": by_d,
                        "random_16": {
                            "n_pos": sum(p > 0 for p in r_phis),
                            "n": len(r_phis),
                            "frac_pos": round(sum(p > 0 for p in r_phis) / len(r_phis), 4),
                            "mean_phi": float(np.mean(r_phis)),
                        },
                    }
            rows.append(entry)
            r26 = entry["by_formalism"]["IIT_4_0_2026"]
            d_str = " ".join(f"d={d}:{r26['by_d'][str(d)]['n_pos']}/{r26['by_d'][str(d)]['n']}" for d in (0, 1, 2, 4))
            print(
                f"phase {base_rule:18s} p={p_blend:.2f} | {d_str} | rand16={r26['random_16']['n_pos']:2d}/16 mean={r26['random_16']['mean_phi']:.4e}",
                flush=True,
            )
    return rows


def main() -> None:
    t0 = time.perf_counter()
    diag = diagnose_d1_collapse()
    phase = phase_diagram_n16()
    out = {
        "study": "pyphi2_dissent_collapse_and_mechanism_phase_diagram_n16",
        "pyphi_version": pyphi.__version__,
        "elapsed_s": round(time.perf_counter() - t0, 2),
        "d1_diagnosis": diag,
        "phase_diagram_n16": phase,
    }
    p = Path(__file__).parent / "results" / "summary.json"
    p.parent.mkdir(exist_ok=True)
    p.write_text(json.dumps(out, indent=2) + "\n")
    print("DONE elapsed_s:", out["elapsed_s"])


if __name__ == "__main__":
    main()
