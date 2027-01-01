#!/usr/bin/env python3
"""Parallel Stream A4 Study 2: Liquid Democracy & Proxy Delegation Concentration.

Part A (n = 6 exact, IIT_4_0_2023 & IIT_4_0_2026 + macro.complexes + actual.account):
  Compares 4 liquid-democracy delegation architectures on a 6-unit governance assembly
  (delegates=[0, 1], voters=[2, 3, 4, 5]):
    1. direct_deliberative: no delegation; reciprocal deliberative cross-checking
    2. super_delegate_capture: 4 voters passively delegate to super-delegate 0 & co-delegate 1 (no recall)
    3. competing_delegates_with_recall: 2 competing delegates with active voter recall/revocation feedback
    4. delegation_cycle: circular proxy chain (0 -> 1 -> 2 -> 3 -> 4 -> 5 -> 0)

Part B (n = 16, 20 under PR #187 UPPER_BOUND with specified_state_certified):
  Scales all 4 delegation architectures (m = 2 delegates at top or ring for cycle/direct)
  and measures whole-system phi_s at d=0 and d=1.
"""

from __future__ import annotations

import json
import math
import os
import sys
import time
from pathlib import Path
from typing import Any

os.environ.setdefault("PYPHI_WELCOME_OFF", "1")
import numpy as np
import pyphi
from pyphi import actual, macro

pyphi.config.progress_bars = False


def _sigmoid(x: float) -> float:
    if x >= 0:
        return 1.0 / (1.0 + math.exp(-x))
    ex = math.exp(x)
    return ex / (1.0 + ex)


def build_delegation_substrate(n: int, arch: str, eps: float = 0.12) -> pyphi.Substrate:
    """Build FactoredTPM (max <= 4 parents per unit) for liquid-democracy architectures."""
    factors: list[np.ndarray] = []
    parents_list: list[list[int]] = []

    for u in range(n):
        rng_u = np.random.default_rng(45400 + 100 * n + u)
        if arch == "direct_deliberative":
            # Symmetric reciprocal deliberative ring + chord (3 parents -> full rank parity)
            p_prev = (u - 1) % n
            p_next = (u + 1) % n
            p_chord = (u + 2) % n
            pars = sorted({u, p_prev, p_next} if u == 0 else {p_prev, p_next, p_chord})
            shape = (2,) * len(pars)
            arr = np.empty(shape + (2,), dtype=np.float64)
            for tup in np.ndindex(shape):
                p = (1.0 - eps) if (sum(tup) % 2 == 1) else eps
                arr[tup + (0,)] = 1.0 - p
                arr[tup + (1,)] = p

        elif arch == "super_delegate_capture":
            # Delegates [0, 1] couple only to each other; voters [2..n-1] passively copy delegate
            if u < 2:
                pars = [0, 1]
                shape = (2, 2)
                arr = np.empty(shape + (2,), dtype=np.float64)
                for tup in np.ndindex(shape):
                    z = 1.2 * (2 * tup[0] - 1) + 1.2 * (2 * tup[1] - 1)
                    p = _sigmoid(z)
                    arr[tup + (0,)] = 1.0 - p
                    arr[tup + (1,)] = p
            else:
                # 75% delegate to super-delegate 0, 25% to co-delegate 1
                dlg = 0 if (u < n - max(1, (n - 2) // 4)) else 1
                pars = sorted({u, dlg})
                pos = {p: idx for idx, p in enumerate(pars)}
                shape = (2,) * len(pars)
                arr = np.empty(shape + (2,), dtype=np.float64)
                for tup in np.ndindex(shape):
                    z = 0.3 * (2 * tup[pos[u]] - 1) + 2.3 * (2 * tup[pos[dlg]] - 1)
                    p = _sigmoid(z)
                    arr[tup + (0,)] = 1.0 - p
                    arr[tup + (1,)] = p

        elif arch == "competing_delegates_with_recall":
            # 2 competing delegates [0, 1] each with half the voters + active recall feedback
            # To keep parents <= 4 at n=16, 20, voters form a ring & representative recall channels feed delegates
            if u < 2:
                peer = 1 - u
                rep1 = 2 + u
                rep2 = 2 + u + 2
                pars = sorted({u, peer, rep1, rep2})
                pos = {p: idx for idx, p in enumerate(pars)}
                shape = (2,) * len(pars)
                arr = np.empty(shape + (2,), dtype=np.float64)
                for tup in np.ndindex(shape):
                    z = (
                        0.6 * (2 * tup[pos[u]] - 1)
                        + 0.9 * (2 * tup[pos[peer]] - 1)
                        + 1.3 * (2 * tup[pos[rep1]] - 1)
                        + 1.3 * (2 * tup[pos[rep2]] - 1)
                    )
                    p = _sigmoid(z)
                    arr[tup + (0,)] = 1.0 - p
                    arr[tup + (1,)] = p
            else:
                dlg = (u - 2) % 2
                # Voter ring among 2..n-1 so every voter's recall signal reaches delegate reps
                m_v = n - 2
                v_idx = u - 2
                v_next = 2 + ((v_idx + 1) % m_v)
                pars = sorted({u, dlg, v_next})
                pos = {p: idx for idx, p in enumerate(pars)}
                shape = (2,) * len(pars)
                arr = np.empty(shape + (2,), dtype=np.float64)
                for tup in np.ndindex(shape):
                    z = (
                        0.5 * (2 * tup[pos[u]] - 1)
                        + 1.5 * (2 * tup[pos[dlg]] - 1)
                        + 1.1 * (2 * tup[pos[v_next]] - 1)
                    )
                    p = _sigmoid(z)
                    arr[tup + (0,)] = 1.0 - p
                    arr[tup + (1,)] = p

        elif arch == "delegation_cycle":
            # Circular proxy chain: each member delegates vote to (u - 1) % n with weak self-inertia
            proxy = (u - 1) % n
            pars = sorted({u, proxy})
            pos = {p: idx for idx, p in enumerate(pars)}
            shape = (2,) * len(pars)
            arr = np.empty(shape + (2,), dtype=np.float64)
            for tup in np.ndindex(shape):
                z = 0.25 * (2 * tup[pos[u]] - 1) + 2.2 * (2 * tup[pos[proxy]] - 1)
                p = _sigmoid(z)
                arr[tup + (0,)] = 1.0 - p
                arr[tup + (1,)] = p
        else:
            raise ValueError(arch)

        if n >= 16:
            jit = rng_u.uniform(-0.003, 0.003, size=arr.shape[:-1])
            p1 = np.clip(arr[..., 1] + jit, 0.02, 0.98)
            arr = np.stack([1.0 - p1, p1], axis=-1)
        factors.append(arr)
        parents_list.append(pars)

    return pyphi.Substrate(pyphi.FactoredTPM.from_factors(factors, parents_list))


def eval_n6(arch: str) -> dict[str, Any]:
    sub = build_delegation_substrate(6, arch)
    st_d0 = (1, 1, 1, 1, 1, 1)
    st_d1 = (1, 1, 1, 1, 1, 0)

    out: dict[str, Any] = {"architecture": arch}
    for vname, preset in [("IIT_4_0_2023", pyphi.iit4_2023), ("IIT_4_0_2026", pyphi.iit4_2026)]:
        with pyphi.config.override(preset, mip_search="EXACT"):
            phi_d0 = round(float(sub.sia(st_d0).phi), 6)
            phi_d1 = round(float(sub.sia(st_d1).phi), 6)
            mc = sub.maximal_complex(st_d0)
            out[vname] = {
                "phi_s_d0": phi_d0,
                "phi_s_d1": phi_d1,
                "mc_units": list(mc.unit_indices) if mc is not None else [],
                "mc_phi_s": round(float(mc.phi), 6) if mc is not None else 0.0,
            }

    with pyphi.config.override(pyphi.iit4_2026, mip_search="EXACT"):
        mres = macro.complexes(
            sub, [st_d0], bounds=macro.SearchBounds(max_micro_units=3, max_update_grain=1)
        )
        mw = mres.maximal_complex
        mus = getattr(mw, "macro_units", None) or ()
        macro_groups = [[int(i) for i in u.constituents] for u in mus] if mus else [[int(i)] for i in mw.unit_indices]
        covered = {u for g in macro_groups for u in g}
        out["macro_win_phi"] = round(float(mw.phi), 6)
        out["macro_win_groups"] = macro_groups
        out["macro_delegates_only"] = bool(covered) and covered.issubset({0, 1})
        out["macro_covers_voters"] = bool(covered & {2, 3, 4, 5})

    # Actual causation directional asymmetry: delegates {0,1} vs voters {2,3,4,5}
    all6 = (0, 1, 2, 3, 4, 5)
    mechs = [(i,) for i in range(6)] + [(0, 1), (2, 3), (4, 5)]
    tr = actual.Transition(sub, st_d0, st_d0, all6, all6)
    acc = actual.account(tr, mechanisms=mechs)
    td_a, bu_a = 0.0, 0.0
    for link in acc.irreducible_effects:
        a = float(link.alpha)
        src_d = any(u < 2 for u in link.mechanism)
        src_v = any(u >= 2 for u in link.mechanism)
        dst_d = any(u < 2 for u in link.purview)
        dst_v = any(u >= 2 for u in link.purview)
        if src_d and dst_v:
            td_a += a
        if src_v and dst_d:
            bu_a += a
    out["ac_delegate_to_voter_alpha"] = round(td_a, 4)
    out["ac_voter_to_delegate_alpha"] = round(bu_a, 4)
    out["ac_asymmetry"] = round((td_a - bu_a) / max(1e-12, td_a + bu_a), 4)
    return out


def run() -> dict[str, Any]:
    t0 = time.perf_counter()
    archs = [
        "direct_deliberative",
        "super_delegate_capture",
        "competing_delegates_with_recall",
        "delegation_cycle",
    ]
    part_a = [eval_n6(a) for a in archs]

    part_b: list[dict[str, Any]] = []
    with pyphi.config.override(pyphi.iit4_2026, mip_search="UPPER_BOUND"):
        for n in (16, 20):
            st_d0 = (1,) * n
            st_d1 = (1,) * (n - 1) + (0,)
            for a in archs:
                sub = build_delegation_substrate(n, a)
                ts = time.perf_counter()
                sia0 = sub.sia(st_d0)
                sia1 = sub.sia(st_d1)
                dt = round(time.perf_counter() - ts, 4)
                part_b.append({
                    "n": n,
                    "architecture": a,
                    "phi_s_d0": round(float(sia0.phi), 6),
                    "cert_d0": sia0.specified_state_certified,
                    "phi_s_d1": round(float(sia1.phi), 6),
                    "cert_d1": sia1.specified_state_certified,
                    "runtime_s": dt,
                })

    by_a = {r["architecture"]: r for r in part_a}
    headlines = {
        "super_delegate_capture_collapses_phi_and_macro": (
            by_a["super_delegate_capture"]["IIT_4_0_2026"]["phi_s_d0"] == 0.0
            and by_a["super_delegate_capture"]["macro_delegates_only"]
            and by_a["super_delegate_capture"]["ac_asymmetry"] == 1.0
        ),
        "recall_restores_positive_phi_and_voter_macro": (
            by_a["competing_delegates_with_recall"]["IIT_4_0_2026"]["phi_s_d0"] > 0.0
            and not by_a["competing_delegates_with_recall"]["macro_delegates_only"]
        ),
        "direct_deliberative_survives_dissent_n6": (
            by_a["direct_deliberative"]["IIT_4_0_2026"]["phi_s_d1"] > 0.0
        ),
        "n6_summary_2026": {
            a: {
                "phi_d0": by_a[a]["IIT_4_0_2026"]["phi_s_d0"],
                "phi_d1": by_a[a]["IIT_4_0_2026"]["phi_s_d1"],
                "macro_delegates_only": by_a[a]["macro_delegates_only"],
                "ac_asym": by_a[a]["ac_asymmetry"],
            }
            for a in archs
        },
    }

    return {
        "study": "pyphi2_liquid_democracy_delegation",
        "pyphi_version": pyphi.__version__,
        "headlines": headlines,
        "part_a_n6": part_a,
        "part_b_large_n": part_b,
        "elapsed_s": round(time.perf_counter() - t0, 3),
    }


def main() -> int:
    out_dir = Path(__file__).resolve().parent / "results"
    out_dir.mkdir(parents=True, exist_ok=True)
    res = run()
    out_path = out_dir / "summary.json"
    out_path.write_text(json.dumps(res, indent=2) + "\n")
    print(json.dumps(res["headlines"], indent=2))
    print(f"Wrote {out_path} in {res['elapsed_s']}s")
    return 0


if __name__ == "__main__":
    sys.exit(main())
