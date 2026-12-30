#!/usr/bin/env python3
"""Parallel Stream A Study 2: Hirschman's Exit-Voice-Loyalty as Ternary Governance.

Uses PR #187 native ternary FactoredTPM (state_space = (3,)*n) where each unit has
3 states:
  0 = Exit
  1 = Voice
  2 = Loyalty

Evaluates n = 4 (controllers=[0,1], workers=[2,3]) and n = 6 (controllers=[0,1],
intermediaries=[2,3], workers=[4,5]) across 4 Hirschman governance regimes:
  1. coercive_lockin: Exit suppressed & Voice suppressed (top-down clamping into Loyalty)
  2. exit_only_market: Credible Exit feeds back to controllers; Voice has no channel
  3. voice_enabled: Exit suppressed; Voice feeds back reciprocally to controllers
  4. full_evl_equilibrium: Full Exit + Voice + Loyalty bidirectional ternary governance

Measures exact phi_s, maximal_complex(), and (for n=4) full analyze() (big_phi,
distinctions) across 4 key states (all_loyalty, one_voice, one_exit, mixed_voice_loyalty)
under both IIT_4_0_2023 and IIT_4_0_2026.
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

pyphi.config.progress_bars = False


def _softmax3(logits: tuple[float, float, float]) -> np.ndarray:
    arr = np.array(logits, dtype=np.float64)
    arr -= np.max(arr)
    ex = np.exp(arr)
    p = ex / np.sum(ex)
    return np.clip(p, 0.01, 0.98) / np.sum(np.clip(p, 0.01, 0.98))


def build_evl_substrate(n: int, regime: str) -> pyphi.Substrate:
    """Build native ternary FactoredTPM for n=4 (C=[0,1], W=[2,3]) or
    n=6 (C=[0,1], M=[2,3], W=[4,5]) under Hirschman's Exit(0)/Voice(1)/Loyalty(2).
    """
    assert n in (4, 6)
    factors: list[np.ndarray] = []
    parents_list: list[list[int]] = []

    for u in range(n):
        if u < 2:
            role = "C"
            peer = 1 - u
            down = (2 + u) if n == 4 else (2 + u)
            wrk = (2 + u) if n == 4 else (4 + u)
            if regime == "coercive_lockin":
                pars = sorted({u, peer})
            else:
                pars = sorted({u, peer, down})
        elif n == 6 and u < 4:
            role = "M"
            ctrl = u - 2
            wrk = u + 2
            if regime == "coercive_lockin":
                pars = sorted({u, ctrl})
            else:
                pars = sorted({u, ctrl, wrk})
        else:
            role = "W"
            peer = (5 - u) if n == 4 else (9 - u)
            up = (u - 2)
            pars = sorted({u, peer, up})

        pos = {p: idx for idx, p in enumerate(pars)}
        shape = (3,) * len(pars)
        arr = np.empty(shape + (3,), dtype=np.float64)

        for tup in np.ndindex(*shape):
            s_self = tup[pos[u]]
            if role == "C":
                s_peer = tup[pos[1 - u]]
                s_dn = tup[pos[2 + u]] if (2 + u) in pos else 2
                if regime == "coercive_lockin":
                    # Controllers only talk to each other; bias strongly toward Loyalty(2)
                    l0 = 0.4 * (s_self == 0) + 0.4 * (s_peer == 0) - 1.2
                    l1 = 0.8 * (s_self == 1) + 0.8 * (s_peer == 1)
                    l2 = 1.6 * (s_self == 2) + 1.4 * (s_peer == 2) + 0.8
                elif regime == "exit_only_market":
                    # Controllers react ONLY to Exit(0) from below; Voice(1) and Loyalty(2) look identical
                    dn_exit = 1.0 if s_dn == 0 else 0.0
                    l0 = 1.8 * dn_exit + 0.5 * (s_self == 0) + 0.5 * (s_peer == 0)
                    l1 = 0.6 * (s_self == 1) + 0.6 * (s_peer == 1) - 0.3 * dn_exit
                    l2 = 1.4 * (1.0 - dn_exit) + 0.7 * (s_self == 2) + 0.7 * (s_peer == 2)
                elif regime == "voice_enabled":
                    # Controllers engage reciprocally with Voice(1) & Loyalty(2); Exit(0) suppressed
                    dn_voice = 1.0 if s_dn == 1 else 0.0
                    tgt = 1 if ((s_self == 1) ^ (s_dn == 1)) else 2
                    l0 = -2.2
                    l1 = 1.9 * (tgt == 1) + 0.7 * (s_peer == 1) + 0.5 * dn_voice
                    l2 = 1.9 * (tgt == 2) + 0.7 * (s_peer == 2)
                elif regime == "full_evl_equilibrium":
                    # Full ternary deliberative governance: distinguishes Exit(0), Voice(1), Loyalty(2)
                    tgt = (s_self + s_peer + s_dn) % 3
                    l0 = 2.1 * (tgt == 0) + 0.3 * (s_dn == 0)
                    l1 = 2.1 * (tgt == 1) + 0.3 * (s_dn == 1)
                    l2 = 2.1 * (tgt == 2) + 0.3 * (s_dn == 2)
                else:
                    raise ValueError(regime)
            elif role == "M":
                s_up = tup[pos[u - 2]]
                s_dn = tup[pos[u + 2]] if (u + 2) in pos else 2
                if regime == "coercive_lockin":
                    l0 = -2.0
                    l1 = 0.6 * (s_up == 1) - 0.8
                    l2 = 2.4 * (s_up == 2) + 0.6 * (s_self == 2) + 0.6
                elif regime == "exit_only_market":
                    dn_exit = 1.0 if s_dn == 0 else 0.0
                    l0 = 1.9 * dn_exit + 0.8 * (s_up == 0)
                    l1 = 0.4 * (s_self == 1) - 0.5
                    l2 = 1.7 * (1.0 - dn_exit) + 1.0 * (s_up == 2)
                elif regime == "voice_enabled":
                    tgt = 1 if ((s_up == 1) ^ (s_dn == 1)) else 2
                    l0 = -2.2
                    l1 = 2.0 * (tgt == 1) + 0.5 * (s_self == 1)
                    l2 = 2.0 * (tgt == 2) + 0.5 * (s_self == 2)
                elif regime == "full_evl_equilibrium":
                    tgt = (s_self + s_up + s_dn) % 3
                    l0 = 2.1 * (tgt == 0)
                    l1 = 2.1 * (tgt == 1)
                    l2 = 2.1 * (tgt == 2)
                else:
                    raise ValueError(regime)
            else:
                # Worker tier
                s_peer = tup[pos[(5 - u) if n == 4 else (9 - u)]]
                s_up = tup[pos[u - 2]]
                if regime == "coercive_lockin":
                    l0 = -2.2
                    l1 = -1.0 + 0.3 * (s_up == 1)
                    l2 = 2.4 * (s_up == 2) + 0.5 * (s_self == 2) + 0.8
                elif regime == "exit_only_market":
                    # Workers choose Exit(0) vs Loyalty(2) in response to upstream & peer
                    up_exit = 1.0 if s_up == 0 else 0.0
                    l0 = 1.8 * up_exit + 1.0 * (s_peer == 0) + 0.4 * (s_self == 0)
                    l1 = -1.4
                    l2 = 1.8 * (1.0 - up_exit) + 0.9 * (s_peer == 2) + 0.4 * (s_self == 2)
                elif regime == "voice_enabled":
                    tgt = 1 if ((s_up == 1) ^ (s_peer == 1)) else 2
                    l0 = -2.2
                    l1 = 2.0 * (tgt == 1) + 0.4 * (s_self == 1)
                    l2 = 2.0 * (tgt == 2) + 0.4 * (s_self == 2)
                elif regime == "full_evl_equilibrium":
                    tgt = (s_self + s_up + s_peer) % 3
                    l0 = 2.1 * (tgt == 0)
                    l1 = 2.1 * (tgt == 1)
                    l2 = 2.1 * (tgt == 2)
                else:
                    raise ValueError(regime)

            arr[tup] = _softmax3((l0, l1, l2))

        factors.append(arr)
        parents_list.append(pars)

    return pyphi.Substrate(pyphi.FactoredTPM.from_factors(factors, parents_list))


def run() -> dict[str, Any]:
    t0 = time.perf_counter()
    regimes = [
        "coercive_lockin",
        "exit_only_market",
        "voice_enabled",
        "full_evl_equilibrium",
    ]
    states_by_n: dict[int, dict[str, tuple[int, ...]]] = {
        4: {
            "all_loyalty": (2, 2, 2, 2),
            "one_voice": (2, 2, 2, 1),
            "one_exit": (2, 2, 2, 0),
            "mixed_voice_loyalty": (2, 1, 1, 2),
        },
        6: {
            "all_loyalty": (2, 2, 2, 2, 2, 2),
            "one_voice": (2, 2, 2, 2, 2, 1),
            "one_exit": (2, 2, 2, 2, 2, 0),
            "mixed_voice_loyalty": (2, 1, 2, 1, 1, 2),
        },
    }

    records: list[dict[str, Any]] = []
    for n in (4, 6):
        for regime in regimes:
            sub = build_evl_substrate(n, regime)
            for sname, st in states_by_n[n].items():
                for vname, preset in [("IIT_4_0_2023", pyphi.iit4_2023), ("IIT_4_0_2026", pyphi.iit4_2026)]:
                    with pyphi.config.override(preset, mip_search="EXACT"):
                        sia = sub.sia(st)
                        mc = sub.maximal_complex(st)
                        rec: dict[str, Any] = {
                            "n": n,
                            "regime": regime,
                            "state_name": sname,
                            "state": list(st),
                            "formalism": vname,
                            "phi_s": round(float(sia.phi), 6),
                            "mc_units": list(mc.unit_indices) if mc is not None else [],
                            "mc_phi_s": round(float(mc.phi), 6) if mc is not None else 0.0,
                        }
                        if n == 4:
                            if sia.phi > 0.0:
                                an = pyphi.analyze(sub, st)
                                rec["big_phi"] = round(float(an.big_phi), 6)
                                rec["n_distinctions"] = len(an.distinctions)
                            else:
                                rec["big_phi"] = 0.0
                                rec["n_distinctions"] = 0
                        records.append(rec)

    # Build clean regime summary under IIT_4_0_2026
    summary_2026: dict[str, Any] = {}
    for n in (4, 6):
        summary_2026[f"n{n}"] = {}
        for regime in regimes:
            sub_recs = [r for r in records if r["n"] == n and r["regime"] == regime and r["formalism"] == "IIT_4_0_2026"]
            summary_2026[f"n{n}"][regime] = {
                "mean_phi_s": round(float(np.mean([r["phi_s"] for r in sub_recs])), 6),
                "by_state_phi_s": {r["state_name"]: r["phi_s"] for r in sub_recs},
                "n_positive_states": sum(1 for r in sub_recs if r["phi_s"] > 0.0),
            }

    headlines = {
        "coercive_lockin_zero_everywhere": all(
            r["phi_s"] == 0.0 for r in records if r["regime"] == "coercive_lockin"
        ),
        "full_evl_highest_mean_phi_n4_2026": (
            summary_2026["n4"]["full_evl_equilibrium"]["mean_phi_s"]
            > max(
                summary_2026["n4"]["coercive_lockin"]["mean_phi_s"],
                summary_2026["n4"]["exit_only_market"]["mean_phi_s"],
                summary_2026["n4"]["voice_enabled"]["mean_phi_s"],
            )
        ),
        "full_evl_highest_mean_phi_n6_2026": (
            summary_2026["n6"]["full_evl_equilibrium"]["mean_phi_s"]
            > max(
                summary_2026["n6"]["coercive_lockin"]["mean_phi_s"],
                summary_2026["n6"]["exit_only_market"]["mean_phi_s"],
                summary_2026["n6"]["voice_enabled"]["mean_phi_s"],
            )
        ),
        "summary_2026": summary_2026,
        "n_evaluations": len(records),
    }

    return {
        "study": "pyphi2_exit_voice_loyalty_ternary",
        "pyphi_version": pyphi.__version__,
        "state_labels": {"0": "Exit", "1": "Voice", "2": "Loyalty"},
        "headlines": headlines,
        "records": records,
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
