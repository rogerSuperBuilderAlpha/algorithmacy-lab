#!/usr/bin/env python3
"""Round 45 Track 2: Multi-Speed Governance & Optimal Cadence (tau = 1, 2, 3, 4).

Models multi-speed platform organizations where algorithmic intermediaries respond
rapidly (low inertia) and human governance/controllers respond slowly (high inertia
or delayed consensus feedback):
  1. exact_delay_consensus_n4: deterministic 4-unit delayed-governance consensus
     network evaluated via exact pyphi.timescale.run_tpm(tpm, tau) for tau=1..4
     under both IIT_4_0_2023 and IIT_4_0_2026 (including full analyze() big_phi).
  2. stochastic_multispeed_n4: 4-unit platform (u0 slow human controller, u1..u3
     fast algorithmic/worker loop) comparing uniform-speed control (p_stay=0.05)
     vs high-inertia human governance (p_stay_slow=0.88) across tau=1..4 under
     both IIT_4_0_2023 and IIT_4_0_2026 (measuring phi_s, maximal_complex, big_phi).
     Records whether pyphi.timescale.run_tpm raises ConditionallyDependentError
     at tau >= 2 and uses exact state-by-state dense_time marginalization.
  3. stochastic_multispeed_n6: 6-unit 3-tier platform (C=[0,1] slow human controllers,
     M=[2,3] fast algorithmic intermediaries, W=[4,5] fast workers) comparing
     uniform-speed control vs slow-controller governance across tau=1..4 under
     both IIT_4_0_2023 and IIT_4_0_2026 (measuring phi_s and maximal_complex).
  4. macro_temporal_coarse_grain_n4: pyphi.macro.complexes(..., SearchBounds(
     max_micro_units=2, max_update_grain=3)) on stochastic_multispeed_n4 to test
     whether PyPhi's own macro search selects temporal grain > 1 on the slow controller.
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
from pyphi import convert, macro, timescale

pyphi.config.progress_bars = False


def _sigmoid(x: float) -> float:
    if x >= 0:
        return 1.0 / (1.0 + math.exp(-x))
    ex = math.exp(x)
    return ex / (1.0 + ex)


def build_exact_delay_consensus_n4() -> np.ndarray:
    """4-unit deterministic delayed-governance consensus loop (exact run_tpm for all tau)."""
    tpm = np.zeros((16, 4), dtype=float)
    for idx in range(16):
        s = convert.le_index2state(idx, 4)
        # u0: slow human controller (flips only upon 3-unit algorithmic consensus)
        u0 = s[1] if (s[1] == s[2] and s[2] == s[3]) else s[0]
        # u1, u2, u3: fast algorithmic pipeline
        u1 = s[0] ^ s[3]
        u2 = s[1] ^ s[2]
        u3 = s[2] ^ s[0]
        tpm[idx] = [float(u0), float(u1), float(u2), float(u3)]
    return tpm


def build_stochastic_multispeed_n4(p_stay_slow: float, p_stay_fast: float = 0.05) -> np.ndarray:
    """4-unit ring: u0 is human controller (p_stay_slow), u1..u3 are fast algorithmic/worker units."""
    tpm = np.zeros((16, 4), dtype=float)
    for idx in range(16):
        s = convert.le_index2state(idx, 4)
        for u in range(4):
            prev_u = (u - 1) % 4
            p_target = _sigmoid(2.4 * (2 * s[prev_u] - 1))
            p_stay = p_stay_slow if u == 0 else p_stay_fast
            tpm[idx, u] = p_stay * s[u] + (1.0 - p_stay) * p_target
    return tpm


def build_stochastic_multispeed_n6(p_stay_slow: float, p_stay_fast: float = 0.05) -> np.ndarray:
    """6-unit 3-tier platform: C=[0,1] slow human controllers, M=[2,3] fast intermediaries,
    W=[4,5] fast workers in parallel feedback loops C_i -> M_i -> W_i -> C_i plus peer links.
    """
    tpm = np.zeros((64, 6), dtype=float)
    for idx in range(64):
        s = convert.le_index2state(idx, 6)
        for u in range(6):
            if u < 2:
                # Controller u reads peer controller (1-u) and upward worker (4+u)
                peer = 1 - u
                wrk = 4 + u
                z = 1.1 * (2 * s[peer] - 1) + 2.0 * (2 * s[wrk] - 1)
                p_stay = p_stay_slow
            elif u < 4:
                # Fast intermediary reads controller (u-2)
                ctrl = u - 2
                z = 2.4 * (2 * s[ctrl] - 1)
                p_stay = p_stay_fast
            else:
                # Fast worker reads intermediary (u-2) and peer worker (9-u)
                inter = u - 2
                peer_w = 9 - u
                z = 2.0 * (2 * s[inter] - 1) + 0.8 * (2 * s[peer_w] - 1)
                p_stay = p_stay_fast
            p_target = _sigmoid(z)
            tpm[idx, u] = p_stay * s[u] + (1.0 - p_stay) * p_target
    return tpm


def step_tpm(tpm_sbu: np.ndarray, tau: int) -> tuple[np.ndarray, str]:
    """Advance SBU TPM by tau steps: exact timescale.run_tpm if conditionally independent,
    else exact state-by-state dense_time followed by marginal SBU projection.
    """
    try:
        out = timescale.run_tpm(tpm_sbu, tau)
        return out, "exact_run_tpm"
    except pyphi.exceptions.ConditionallyDependentError:
        sbs = timescale.dense_time(convert.state_by_unit2state_by_state(tpm_sbu), tau)
        return convert.state_by_state2state_by_unit(sbs), "dense_time_marginal"


def eval_timescale_sweep(
    label: str,
    tpm_sbu: np.ndarray,
    state: tuple[int, ...],
    *,
    compute_big_phi: bool,
) -> dict[str, Any]:
    taus = [1, 2, 3, 4]
    by_version: dict[str, list[dict[str, Any]]] = {}
    tau_star: dict[str, int] = {}

    for vname, preset in [("IIT_4_0_2023", pyphi.iit4_2023), ("IIT_4_0_2026", pyphi.iit4_2026)]:
        rows: list[dict[str, Any]] = []
        with pyphi.config.override(preset, mip_search="EXACT"):
            for tau in taus:
                t_tpm, method = step_tpm(tpm_sbu, tau)
                sub = pyphi.Substrate(t_tpm)
                sia = sub.sia(state)
                mc = sub.maximal_complex(state)
                row: dict[str, Any] = {
                    "tau": tau,
                    "method": method,
                    "phi_s": round(float(sia.phi), 6),
                    "mc_units": list(mc.unit_indices),
                    "mc_phi_s": round(float(mc.phi), 6),
                }
                if compute_big_phi:
                    if sia.phi > 0.0:
                        an = pyphi.analyze(sub, state)
                        row["big_phi"] = round(float(an.big_phi), 6)
                        row["n_distinctions"] = len(an.distinctions)
                    else:
                        row["big_phi"] = 0.0
                        row["n_distinctions"] = 0
                rows.append(row)
        by_version[vname] = rows
        best = max(rows, key=lambda r: (r["phi_s"], -r["tau"]))
        tau_star[vname] = int(best["tau"]) if best["phi_s"] > 0.0 else 0

    return {
        "label": label,
        "n": len(state),
        "state": list(state),
        "tau_star": tau_star,
        "versions_agree_on_tau_star": tau_star["IIT_4_0_2023"] == tau_star["IIT_4_0_2026"],
        "by_version": by_version,
    }


def eval_macro_temporal_grain_n4(tpm_sbu: np.ndarray, state: tuple[int, ...]) -> dict[str, Any]:
    """Run pyphi.macro.complexes with max_update_grain=3 on n=4 under both formalisms."""
    sub = pyphi.Substrate(tpm_sbu)
    hist = [state] * 4
    bounds = macro.SearchBounds(max_micro_units=2, max_update_grain=3)
    out: dict[str, Any] = {}
    for vname, preset in [("IIT_4_0_2023", pyphi.iit4_2023), ("IIT_4_0_2026", pyphi.iit4_2026)]:
        with pyphi.config.override(preset, mip_search="EXACT"):
            res = macro.complexes(sub, hist, bounds=bounds)
            mc = res.maximal_complex
            mus = getattr(mc, "macro_units", None) or ()
            units_desc = [
                {
                    "constituents": [int(i) for i in u.constituents],
                    "update_grain": int(u.update_grain),
                }
                for u in mus
            ]
            max_grain = max((u["update_grain"] for u in units_desc), default=1)
            out[vname] = {
                "winner_phi_s": round(float(mc.phi), 6),
                "winner_macro_units": units_desc,
                "max_update_grain_selected": max_grain,
                "n_complexes": len(res.complexes),
            }
    return out


def run() -> dict[str, Any]:
    t0 = time.perf_counter()

    sweeps = [
        eval_timescale_sweep(
            "exact_delay_consensus_n4",
            build_exact_delay_consensus_n4(),
            (1, 0, 1, 0),
            compute_big_phi=True,
        ),
        eval_timescale_sweep(
            "uniform_fast_control_n4",
            build_stochastic_multispeed_n4(p_stay_slow=0.05, p_stay_fast=0.05),
            (1, 1, 1, 1),
            compute_big_phi=True,
        ),
        eval_timescale_sweep(
            "slow_human_governance_n4",
            build_stochastic_multispeed_n4(p_stay_slow=0.88, p_stay_fast=0.05),
            (1, 1, 1, 1),
            compute_big_phi=True,
        ),
        eval_timescale_sweep(
            "uniform_fast_control_n6",
            build_stochastic_multispeed_n6(p_stay_slow=0.05, p_stay_fast=0.05),
            (1, 1, 1, 1, 1, 1),
            compute_big_phi=False,
        ),
        eval_timescale_sweep(
            "slow_human_governance_n6",
            build_stochastic_multispeed_n6(p_stay_slow=0.88, p_stay_fast=0.05),
            (1, 1, 1, 1, 1, 1),
            compute_big_phi=False,
        ),
    ]

    macro_temporal_n4 = {
        "uniform_fast_control_n4": eval_macro_temporal_grain_n4(
            build_stochastic_multispeed_n4(p_stay_slow=0.05, p_stay_fast=0.05),
            (1, 1, 1, 1),
        ),
        "slow_human_governance_n4": eval_macro_temporal_grain_n4(
            build_stochastic_multispeed_n4(p_stay_slow=0.88, p_stay_fast=0.05),
            (1, 1, 1, 1),
        ),
    }

    by_label = {s["label"]: s for s in sweeps}
    headlines = {
        "exact_delay_consensus_n4_tau_star": by_label["exact_delay_consensus_n4"]["tau_star"],
        "uniform_fast_control_n4_tau_star": by_label["uniform_fast_control_n4"]["tau_star"],
        "slow_human_governance_n4_tau_star": by_label["slow_human_governance_n4"]["tau_star"],
        "uniform_fast_control_n6_tau_star": by_label["uniform_fast_control_n6"]["tau_star"],
        "slow_human_governance_n6_tau_star": by_label["slow_human_governance_n6"]["tau_star"],
        "macro_n4_slow_human_selected_grain_2026": macro_temporal_n4["slow_human_governance_n4"]["IIT_4_0_2026"]["max_update_grain_selected"],
    }

    return {
        "study": "pyphi2_multispeed_governance_timescale",
        "pyphi_version": pyphi.__version__,
        "headlines": headlines,
        "sweeps": sweeps,
        "macro_temporal_coarse_grain_n4": macro_temporal_n4,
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
