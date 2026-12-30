#!/usr/bin/env python3
"""Round 45 Track 1: Large-n Accountability-Density Threshold (n = 12, 16, 20, 24).

Extends Round 44's minimal escape-intervention study to large 3-tier Mobius platforms
(controllers C = 0..m-1, intermediaries M = m..2m-1, workers W = 2m..4m-1, where m = n // 4)
under PR #187 mip_search="UPPER_BOUND" (recording specified_state_certified on every run).

Tests both Threat and Blackmail baselines across:
  1. Siloed channels (no cross-channel worker/intermediary solidarity):
     sweeps k = 0, 1, ..., m (f = k / m).
  2. Peer-connected channels (lateral worker & intermediary rings):
     sweeps k = 0, 1, ..., m (f = k / m).
  3. Independent audit across all controllers (audit_all_controllers):
     siloed baseline (f = 0) plus direct audit channel w_{i,0} -> c_i for all i = 0..m-1.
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

pyphi.config.progress_bars = False


def _sigmoid(x: float) -> float:
    if x >= 0:
        return 1.0 / (1.0 + math.exp(-x))
    ex = math.exp(x)
    return ex / (1.0 + ex)


def build_large_escape_substrate(
    n: int,
    k_acct: int,
    *,
    topology: str,
    mode: str,
    audit_all: bool = False,
) -> pyphi.Substrate:
    """Build an n-unit (n divisible by 4) 3-tier platform FactoredTPM.

    Tiers (m = n // 4):
      - Controllers C: 0 .. m-1 (ring coupled c_i <- c_{(i+1)%m})
      - Intermediaries M: m .. 2m-1 (top-down from c_i)
      - Workers W: 2m .. 4m-1 (two workers per channel i: 2m+2i, 2m+2i+1)
    """
    assert n % 4 == 0
    m = n // 4
    factors: list[np.ndarray] = []
    parents_list: list[list[int]] = []

    for u in range(n):
        if u < m:
            i = u
            peer = (i + 1) % m
            pars_set = {u, peer}
            if i < k_acct:
                pars_set.add(m + i)
            if audit_all:
                pars_set.add(2 * m + 2 * i)
            pars = sorted(pars_set)
            role = "C"
        elif u < 2 * m:
            i = u - m
            pars_set = {u, i}
            if topology == "ring_connected":
                pars_set.add(m + (i + 1) % m)
            if i < k_acct:
                pars_set.add(2 * m + 2 * i)
            pars = sorted(pars_set)
            role = "M"
        else:
            j = u - 2 * m
            i = j // 2
            peer_w = 2 * m + ((j ^ 1) if topology == "siloed" else (j + 1) % (2 * m))
            pars = sorted({u, m + i, peer_w})
            role = "W"

        shape = (2,) * len(pars)
        arr = np.empty(shape + (2,), dtype=float)
        idx_map = {p: idx for idx, p in enumerate(pars)}

        for tup in np.ndindex(shape):
            su = tup[idx_map[u]]
            if role == "C":
                i = u
                sp = tup[idx_map[(i + 1) % m]]
                z = 1.0 * (2 * su - 1) + 1.2 * (2 * sp - 1)
                if i < k_acct:
                    z += 1.6 * (2 * tup[idx_map[m + i]] - 1)
                if audit_all:
                    z += 1.8 * (2 * tup[idx_map[2 * m + 2 * i]] - 1)
            elif role == "M":
                i = u - m
                sc = tup[idx_map[i]]
                if mode == "threat":
                    z = 0.6 * (2 * su - 1) + 1.8 * (2 * sc - 1)
                elif mode == "blackmail":
                    z = 0.5 * (2 * su - 1) + 1.5 * (2 * sc - 1) - 1.2 * (1 - su) * sc
                else:
                    raise ValueError(mode)
                if topology == "ring_connected":
                    z += 0.8 * (2 * tup[idx_map[m + (i + 1) % m]] - 1)
                if i < k_acct:
                    z += 1.6 * (2 * tup[idx_map[2 * m + 2 * i]] - 1)
            else:
                j = u - 2 * m
                i = j // 2
                sm = tup[idx_map[m + i]]
                peer_w = 2 * m + ((j ^ 1) if topology == "siloed" else (j + 1) % (2 * m))
                swp = tup[idx_map[peer_w]]
                if mode == "threat":
                    z = 0.5 * (2 * su - 1) + 1.8 * (2 * sm - 1) + 0.9 * (2 * swp - 1)
                elif mode == "blackmail":
                    z = 0.4 * (2 * su - 1) + 1.5 * (2 * sm - 1) - 1.2 * (1 - su) * sm + 0.9 * (2 * swp - 1)
                else:
                    raise ValueError(mode)

            p = _sigmoid(z)
            arr[tup + (0,)] = 1.0 - p
            arr[tup + (1,)] = p

        factors.append(arr)
        parents_list.append(pars)

    return pyphi.Substrate(pyphi.FactoredTPM.from_factors(factors, parents_list))


def run() -> dict[str, Any]:
    t0 = time.perf_counter()
    ns = [12, 16, 20, 24]
    modes = ["threat", "blackmail"]
    topologies = ["siloed", "ring_connected"]

    sweep_records: list[dict[str, Any]] = []
    audit_records: list[dict[str, Any]] = []
    threshold_summary: list[dict[str, Any]] = []

    with pyphi.config.override(pyphi.iit4_2026, mip_search="UPPER_BOUND"):
        for n in ns:
            m = n // 4
            state = (1,) * n
            for mode in modes:
                for topo in topologies:
                    first_pos_k: int | None = None
                    first_pos_f: float | None = None
                    phi_at_full = 0.0
                    for k in range(m + 1):
                        f = round(k / m, 6)
                        sub = build_large_escape_substrate(n, k, topology=topo, mode=mode)
                        ts = time.perf_counter()
                        sia = sub.sia(state)
                        dt = round(time.perf_counter() - ts, 4)
                        phi_val = round(float(sia.phi), 6)
                        cert = sia.specified_state_certified
                        if phi_val > 0.0 and first_pos_k is None:
                            first_pos_k = k
                            first_pos_f = f
                        if k == m:
                            phi_at_full = phi_val
                        sweep_records.append({
                            "n": n,
                            "m_controllers": m,
                            "mode": mode,
                            "topology": topo,
                            "k_accountable": k,
                            "f_accountable": f,
                            "phi_s": phi_val,
                            "specified_state_certified": cert,
                            "runtime_s": dt,
                        })
                    threshold_summary.append({
                        "n": n,
                        "m_controllers": m,
                        "mode": mode,
                        "topology": topo,
                        "first_positive_k": first_pos_k,
                        "first_positive_f": first_pos_f,
                        "all_or_nothing": first_pos_k == m,
                        "phi_s_at_f1": phi_at_full,
                    })

                # Independent audit across all controllers on siloed f=0 baseline
                sub_aud = build_large_escape_substrate(
                    n, 0, topology="siloed", mode=mode, audit_all=True
                )
                ts = time.perf_counter()
                sia_aud = sub_aud.sia(state)
                dt = round(time.perf_counter() - ts, 4)
                audit_records.append({
                    "n": n,
                    "m_controllers": m,
                    "mode": mode,
                    "intervention": "audit_all_controllers",
                    "phi_s": round(float(sia_aud.phi), 6),
                    "specified_state_certified": sia_aud.specified_state_certified,
                    "runtime_s": dt,
                })

    siloed_all_or_nothing = all(
        r["all_or_nothing"] for r in threshold_summary if r["topology"] == "siloed"
    )
    ring_turns_on_at_single_link = all(
        r["first_positive_k"] == 1 for r in threshold_summary if r["topology"] == "ring_connected"
    )
    audit_restores_all = all(r["phi_s"] > 0.0 for r in audit_records)

    out = {
        "study": "pyphi2_cooptation_escape_scaling",
        "pyphi_version": pyphi.__version__,
        "formalism": "IIT_4_0_2026",
        "mip_search": "UPPER_BOUND",
        "n_values": ns,
        "headlines": {
            "siloed_all_or_nothing_f1_threshold": siloed_all_or_nothing,
            "ring_connected_turns_on_at_single_controller_link": ring_turns_on_at_single_link,
            "audit_all_controllers_restores_positive_phi_all_n": audit_restores_all,
            "n_sweep_runs": len(sweep_records),
            "n_audit_runs": len(audit_records),
        },
        "threshold_summary": threshold_summary,
        "audit_records": audit_records,
        "sweep_records": sweep_records,
        "elapsed_s": round(time.perf_counter() - t0, 3),
    }
    return out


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
