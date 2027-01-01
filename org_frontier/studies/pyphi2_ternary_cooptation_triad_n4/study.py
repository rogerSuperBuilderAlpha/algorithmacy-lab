"""Study 35: Ternary (3-State) Cooptation and Triadic Deliberation (n = 4, 81 States)."""
from __future__ import annotations

import itertools
import json
import sys
import time
import tracemalloc
from pathlib import Path

import numpy as np
import pyphi

REGIMES = ("threat_clamp", "blackmail_gate", "inspiration_broadcast", "reason_mod3")
NOISES = (0.06, 0.15)
STATES = ((0, 0, 0, 0), (0, 1, 2, 0), (1, 2, 1, 2), (2, 2, 2, 2))
FORMALISMS = ("IIT_4_0_2023", "IIT_4_0_2026")


def _ternary_dist(target: int, eps: float) -> list[float]:
    d = [eps / 2.0, eps / 2.0, eps / 2.0]
    d[target] = 1.0 - eps
    return d


def build_marginals(regime: str, eps: float) -> list[np.ndarray]:
    # 4 arrays, each of shape (3, 3, 3, 3, 3) = (*alphabet_sizes, k_i)
    margs = [np.zeros((3, 3, 3, 3, 3), dtype=float) for _ in range(4)]
    for b in itertools.product((0, 1, 2), repeat=4):
        for u in range(4):
            l = b[(u - 1) % 4]
            r = b[(u + 1) % 4]
            if regime == "threat_clamp":
                p0 = np.array(_ternary_dist(0, eps))
                p1 = np.array(_ternary_dist(l, eps))
                margs[u][b] = 0.8 * p0 + 0.2 * p1
            elif regime == "blackmail_gate":
                tgt = 2 if (l > 0 and r > 0) else (1 if (l > 0 or r > 0) else 0)
                margs[u][b] = _ternary_dist(tgt, eps)
            elif regime == "inspiration_broadcast":
                tgt = max(l, r)
                margs[u][b] = _ternary_dist(tgt, eps)
            elif regime == "reason_mod3":
                tgt = (l + r + (b[2] if u == 0 else 0)) % 3
                margs[u][b] = _ternary_dist(tgt, eps)
            else:
                raise ValueError(regime)
    return margs


def cyclic_relabel_marginals(margs: list[np.ndarray], unit: int) -> list[np.ndarray]:
    # Relabel state s_u -> (s_u + 1) % 3 on `unit`
    out = []
    for u, arr in enumerate(margs):
        # Roll input axis `unit` by +1 so new[s_u] = old[(s_u - 1) % 3]
        rolled = np.roll(arr, shift=1, axis=unit)
        if u == unit:
            # Also roll output axis -1 by +1
            rolled = np.roll(rolled, shift=1, axis=-1)
        out.append(rolled)
    return out


def run(out_path: Path) -> dict:
    tracemalloc.start()
    t0 = time.perf_counter()
    rows = []
    summary = {}
    for reg in REGIMES:
        summary[reg] = {}
        for eps in NOISES:
            margs = build_marginals(reg, eps)
            sub = pyphi.Substrate(marginals=margs, alphabet=(3, 3, 3, 3))
            summary[reg][str(eps)] = {}
            for form in FORMALISMS:
                preset = pyphi.iit4_2023 if form == "IIT_4_0_2023" else pyphi.iit4_2026
                phis = []
                with pyphi.config.override(**preset):
                    for st in STATES:
                        phi_s = float(pyphi.System(sub, st).sia().phi)
                        phis.append(phi_s)
                        rows.append({"regime": reg, "eps": eps, "formalism": form, "state": list(st), "phi_s": phi_s})
                summary[reg][str(eps)][form] = {
                    "mean_phi_s": float(np.mean(phis)),
                    "max_phi_s": float(np.max(phis)),
                }

    # 4 cyclic 3-state relabeling invariance checks (eps=0.15, state=(0,1,2,0), IIT_4_0_2026, relabel unit 1)
    inv = []
    st = (0, 1, 2, 0)
    st_r = (0, 2, 2, 0)
    with pyphi.config.override(**pyphi.iit4_2026):
        for reg in REGIMES:
            margs = build_marginals(reg, 0.15)
            margs_r = cyclic_relabel_marginals(margs, 1)
            p0 = float(pyphi.System(pyphi.Substrate(marginals=margs, alphabet=(3, 3, 3, 3)), st).sia().phi)
            p1 = float(pyphi.System(pyphi.Substrate(marginals=margs_r, alphabet=(3, 3, 3, 3)), st_r).sia().phi)
            inv.append({"regime": reg, "phi0": p0, "phi1": p1, "diff": abs(p0 - p1)})

    elapsed = round(time.perf_counter() - t0, 3)
    _, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()
    res = {
        "study": "pyphi2_ternary_cooptation_triad_n4",
        "pyphi_version": getattr(pyphi, "__version__", "unknown"),
        "elapsed_s": elapsed,
        "peak_memory_mb": round(peak / (1024 * 1024), 3),
        "n_evaluations": len(rows),
        "n_inv_checks": len(inv),
        "max_inv_diff": max(c["diff"] for c in inv),
        "summary": summary,
        "grid": rows,
        "invariance": inv,
    }
    out_path.write_text(json.dumps(res, indent=2))
    print(f"Study 35 ({out_path.name}): elapsed={elapsed}s peak={res['peak_memory_mb']}MB max_inv={res['max_inv_diff']:.2e}")
    return res


if __name__ == "__main__":
    run(Path(sys.argv[1]))
