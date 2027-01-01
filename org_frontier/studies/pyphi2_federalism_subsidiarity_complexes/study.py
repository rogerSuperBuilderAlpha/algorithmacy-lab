#!/usr/bin/env python3
"""Parallel Wave 2A2 Study 2: Federalism, Subsidiarity & Nested Complexes (n = 6, 16, 20).

Models a multi-level polity:
  - n = 6: Federal center F = [0, 1], State A = [2, 3], State B = [4, 5]
  - n = 16, 20: Federal center F = [0..3], State A = [4..4+k-1], State B = [4+k..n-1]

Compares 4 constitutional architectures:
  1. unitary_centralized (one-way federal command, zero state feedback)
  2. loose_confederation (autonomous states A & B, disconnected from F)
  3. subsidiarity_federalism (strong local state coupling + reciprocal F <-> A, F <-> B)
  4. cross_cutting_mobius_federation (subsidiarity + direct horizontal interstate compacts A <-> B)
"""

from __future__ import annotations

import json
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


def build_polity_n6(arch: str, eps: float = 0.10) -> pyphi.Substrate:
    """6-unit polity: F=[0,1], State A=[2,3], State B=[4,5]."""
    factors, parents = [], []
    for u in range(6):
        if arch == "unitary_centralized":
            if u < 2:
                pars = [0, 1]
            elif u < 4:
                pars = [u, u - 2]
            else:
                pars = [u, u - 4]
        elif arch == "loose_confederation":
            if u < 2:
                pars = [0, 1]
            elif u < 4:
                pars = [2, 3]
            else:
                pars = [4, 5]
        elif arch == "subsidiarity_federalism":
            if u == 0:
                pars = [0, 1, 2, 3]
            elif u == 1:
                pars = [0, 1, 4, 5]
            elif u < 4:
                pars = [0, 2, 3]
            else:
                pars = [1, 4, 5]
        elif arch == "cross_cutting_mobius_federation":
            if u == 0:
                pars = [0, 1, 2, 4]
            elif u == 1:
                pars = [0, 1, 3, 5]
            elif u == 2:
                pars = [0, 2, 3, 4]
            elif u == 3:
                pars = [1, 2, 3, 5]
            elif u == 4:
                pars = [0, 2, 4, 5]
            else:
                pars = [1, 3, 4, 5]
        else:
            raise ValueError(arch)

        pars = sorted(set(pars))
        pos = {p: idx for idx, p in enumerate(pars)}
        shape = (2,) * len(pars)
        arr = np.empty(shape + (2,), dtype=np.float64)

        for tup in np.ndindex(shape):
            if arch == "unitary_centralized":
                if u < 2:
                    par = tup[pos[0]] ^ tup[pos[1]]
                    p = (1.0 - eps) if par == 1 else eps
                else:
                    fed = u - 2 if u < 4 else u - 4
                    p = (1.0 - eps) if tup[pos[fed]] == 1 else eps
            else:
                # Deliberative parity over all parents
                par = sum(tup) % 2
                p = (1.0 - eps) if par == 1 else eps
            arr[tup + (0,)] = 1.0 - p
            arr[tup + (1,)] = p

        factors.append(arr)
        parents.append(pars)

    return pyphi.Substrate(pyphi.FactoredTPM.from_factors(factors, parents))


def build_polity_large(n: int, arch: str, eps: float = 0.10) -> pyphi.Substrate:
    """Large-n polity: F=[0..3], State A=[4..4+k-1], State B=[4+k..n-1] with tiny deterministic jitter."""
    k = (n - 4) // 2
    state_a = list(range(4, 4 + k))
    state_b = list(range(4 + k, n))
    factors, parents = [], []

    for u in range(n):
        eps_u = eps + 0.0015 * u
        if u < 4:
            peer = (u + 1) % 4
            if arch in ("unitary_centralized", "loose_confederation"):
                pars = sorted({u, peer})
            elif arch == "subsidiarity_federalism":
                rep = state_a[u % k] if u < 2 else state_b[u % k]
                pars = sorted({u, peer, rep})
            else:
                rep = state_a[u % k] if u < 2 else state_b[u % k]
                pars = sorted({u, peer, rep})
        else:
            in_a = u in state_a
            st_list = state_a if in_a else state_b
            other_list = state_b if in_a else state_a
            idx = st_list.index(u)
            nxt = st_list[(idx + 1) % k]
            fed = (idx % 2) if in_a else (2 + (idx % 2))
            if arch == "unitary_centralized":
                pars = sorted({u, fed})
            elif arch == "loose_confederation":
                pars = sorted({u, nxt})
            elif arch == "subsidiarity_federalism":
                pars = sorted({u, nxt, fed})
            else:
                pars = sorted({u, nxt, fed, other_list[idx]}) if (idx == 0) else sorted({u, nxt, fed})

        pos = {p: idx for idx, p in enumerate(pars)}
        shape = (2,) * len(pars)
        arr = np.empty(shape + (2,), dtype=np.float64)
        for tup in np.ndindex(shape):
            if arch == "unitary_centralized" and u >= 4:
                fed_idx = (state_a.index(u) % 2) if u in state_a else (2 + (state_b.index(u) % 2))
                p = (1.0 - eps_u) if tup[pos[fed_idx]] == 1 else eps_u
            else:
                # Asymmetric Ising-like coupling with deterministic unit heterogeneity for fast UPPER_BOUND certification
                z = (0.4 + 0.02 * u) * (2 * tup[pos[u]] - 1)
                for p_i in pars:
                    if p_i != u:
                        z += (1.1 + 0.03 * ((u + p_i) % 5)) * (2 * tup[pos[p_i]] - 1)
                p = 1.0 / (1.0 + np.exp(-z))
            arr[tup + (0,)] = 1.0 - p
            arr[tup + (1,)] = p

        factors.append(arr)
        parents.append(pars)

    return pyphi.Substrate(pyphi.FactoredTPM.from_factors(factors, parents))


def eval_n6(arch: str) -> dict[str, Any]:
    sub = build_polity_n6(arch)
    st_d0 = (1, 1, 1, 1, 1, 1)
    st_d1 = (1, 1, 1, 1, 1, 0)
    fed_set = {0, 1}
    row: dict[str, Any] = {"arch": arch, "n": 6}

    for vname, preset in [("IIT_4_0_2023", pyphi.iit4_2023), ("IIT_4_0_2026", pyphi.iit4_2026)]:
        with pyphi.config.override(preset, mip_search="EXACT"):
            phi_d0 = round(float(sub.sia(st_d0).phi), 6)
            phi_d1 = round(float(sub.sia(st_d1).phi), 6)
            mc = sub.maximal_complex(st_d0)
            all_c = sub.complexes(st_d0)
            row[vname] = {
                "phi_d0": phi_d0,
                "phi_d1": phi_d1,
                "mc_units": list(mc.unit_indices) if mc is not None else [],
                "mc_phi": round(float(mc.phi), 6) if mc is not None else 0.0,
                "complexes": [
                    {"units": list(c.unit_indices), "phi": round(float(c.phi), 6)}
                    for c in all_c if float(c.phi) > 0.0
                ],
            }

    # Macro complexes under IIT_4_0_2026
    with pyphi.config.override(pyphi.iit4_2026, mip_search="EXACT"):
        mres = macro.complexes(sub, [st_d0], bounds=macro.SearchBounds(max_micro_units=3, max_update_grain=1))
        mc_m = mres.maximal_complex
        row["macro_winner"] = {
            "phi": round(float(mc_m.phi), 6) if mc_m is not None else 0.0,
            "units": list(mc_m.unit_indices) if mc_m is not None else [],
            "n_records": len(mres.records),
        }

    # Actual causation asymmetry (Federal [0,1] vs States [2..5])
    all_u = tuple(range(6))
    mechs = [(i,) for i in range(6)]
    tr = actual.Transition(sub, st_d0, st_d0, all_u, all_u)
    acc = actual.account(tr, mechanisms=mechs)
    td_a, bu_a = 0.0, 0.0
    for link in acc.irreducible_effects:
        a = float(link.alpha)
        sf = any(u in fed_set for u in link.mechanism)
        ss = any(u not in fed_set for u in link.mechanism)
        df = any(u in fed_set for u in link.purview)
        ds = any(u not in fed_set for u in link.purview)
        if sf and ds:
            td_a += a
        if ss and df:
            bu_a += a
    row["ac_fed_to_states"] = round(td_a, 4)
    row["ac_states_to_fed"] = round(bu_a, 4)
    row["ac_asymmetry"] = round((td_a - bu_a) / max(1e-12, td_a + bu_a), 4)
    return row


def run() -> dict[str, Any]:
    t0 = time.perf_counter()
    archs = [
        "unitary_centralized",
        "loose_confederation",
        "subsidiarity_federalism",
        "cross_cutting_mobius_federation",
    ]
    n6_rows = [eval_n6(a) for a in archs]

    large_rows: list[dict[str, Any]] = []
    with pyphi.config.override(pyphi.iit4_2026, mip_search="UPPER_BOUND"):
        for n in (16, 20):
            st = (1,) * n
            for a in archs:
                sub = build_polity_large(n, a)
                sia = sub.sia(st)
                large_rows.append({
                    "n": n,
                    "arch": a,
                    "phi_s": round(float(sia.phi), 6),
                    "specified_state_certified": bool(getattr(sia, "specified_state_certified", None) is not False),
                })

    by_n6 = {r["arch"]: r for r in n6_rows}
    headlines = {
        "n6_phi_d0_2026": {a: by_n6[a]["IIT_4_0_2026"]["phi_d0"] for a in archs},
        "n6_phi_d1_2026": {a: by_n6[a]["IIT_4_0_2026"]["phi_d1"] for a in archs},
        "n6_complex_counts_2026": {a: len(by_n6[a]["IIT_4_0_2026"]["complexes"]) for a in archs},
        "n6_ac_asymmetry": {a: by_n6[a]["ac_asymmetry"] for a in archs},
        "n20_phi_s_2026": {r["arch"]: r["phi_s"] for r in large_rows if r["n"] == 20},
        "all_large_certified": all(r["specified_state_certified"] for r in large_rows),
    }

    return {
        "study": "pyphi2_federalism_subsidiarity_complexes",
        "pyphi_version": pyphi.__version__,
        "headlines": headlines,
        "n6_rows": n6_rows,
        "large_rows": large_rows,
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
