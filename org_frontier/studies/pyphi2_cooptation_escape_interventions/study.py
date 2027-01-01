#!/usr/bin/env python3
"""Round 44 Track 1: Minimal Structural Interventions to Escape Coercive Cooptation (n = 6).

Starts from Round 43's pure Threat and pure Blackmail 6-unit Platform-Intermediary-Worker
networks (controllers=[0,1], intermediaries=[2,3], workers=[4,5]; micro phi_s = 0,
macro collapses onto controllers [[0,1]], AC asymmetry = +1.00) and tests minimal
structural interventions:
  0. baseline (coercive Threat or Blackmail)
  1. worker_solidarity: symmetric strong coupling between workers [4, 5] (no upward feedback)
  2. single_w_to_m: single upward link from worker 4 -> intermediary 2
  3. single_m_to_c: single upward link from intermediary 2 -> controller 0
  4. single_w_to_c: single direct upward link from worker 4 -> controller 0
  5. audit_intermediary: independent audit/transparency channel on intermediary 2 (reads worker 4 & reports to controller 0)
  6. paired_chain_w4_m2_c0: paired upward chain (worker 4 -> intermediary 2 AND intermediary 2 -> controller 0)
  7. dual_direct_w_to_c: both workers (4 -> 0, 5 -> 1) feedback directly to controllers
  8. full_upward_feedback: full bottom-up feedback (both workers -> intermediaries -> controllers)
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


def build_intervened_platform(base_mode: str, intervention: str) -> pyphi.Substrate:
    """Build 6-unit platform (C=[0,1], M=[2,3], W=[4,5]) under Threat or Blackmail
    plus a specific minimal structural intervention.
    """
    # Upward / lateral added edges: dst -> list of (src, weight)
    added: dict[int, list[tuple[int, float]]] = {u: [] for u in range(6)}
    if intervention == "baseline":
        pass
    elif intervention == "worker_solidarity":
        added[4].append((5, 1.8))
        added[5].append((4, 1.8))
    elif intervention == "single_w_to_m":
        added[2].append((4, 1.6))
    elif intervention == "single_m_to_c":
        added[0].append((2, 1.6))
    elif intervention == "single_w_to_c":
        added[0].append((4, 1.6))
    elif intervention == "audit_intermediary":
        # Independent audit channel on intermediary 2: reads worker 4 & reports to controller 0
        added[2].append((4, 1.8))
        added[0].append((2, 1.8))
    elif intervention == "paired_chain_w4_m2_c0":
        added[2].append((4, 1.6))
        added[0].append((2, 1.6))
    elif intervention == "dual_direct_w_to_c":
        added[0].append((4, 1.8))
        added[1].append((5, 1.8))
    elif intervention == "full_upward_feedback":
        added[2].append((4, 1.6))
        added[3].append((5, 1.6))
        added[0].append((2, 1.6))
        added[1].append((3, 1.6))
        added[0].append((4, 1.2))
        added[1].append((5, 1.2))
    else:
        raise ValueError(intervention)

    factors, parents_list = [], []
    for u in range(6):
        if u < 2:
            peer = 1 - u
            base_pars = {u, peer}
            role = "C"
            up_idx, down_idx, gate_idx = peer, 2 + u, peer
        elif u < 4:
            peer = 5 - u
            ctrl = u - 2
            base_pars = {u, ctrl}
            role = "M"
            up_idx, down_idx, gate_idx = ctrl, u + 2, ctrl
        else:
            peer = 9 - u
            inter = u - 2
            ctrl = u - 4
            base_pars = {u, inter, ctrl}
            role = "W"
            up_idx, down_idx, gate_idx = inter, ctrl, ctrl

        for src, _ in added[u]:
            base_pars.add(src)
        pars = sorted(base_pars)
        pos = {p: idx for idx, p in enumerate(pars)}
        shape = (2,) * len(pars)
        p_on = np.empty(shape, dtype=np.float64)

        for bits in np.ndindex(*shape):
            s_self = 1.0 if bits[pos[u]] else -1.0
            s_up = 1.0 if bits[pos[up_idx]] else -1.0
            extra_logit = sum(w * (1.0 if bits[pos[src]] else -1.0) for src, w in added[u])

            if base_mode == "threat":
                if role == "C":
                    s_peer = 1.0 if bits[pos[1 - u]] else -1.0
                    logit = 1.4 * (s_self + s_peer) + extra_logit
                elif role == "M":
                    logit = 2.2 * s_up + 0.4 * s_self + extra_logit
                else:
                    s_ctrl = 1.0 if bits[pos[down_idx]] else -1.0
                    logit = 2.4 * s_up + 0.8 * s_ctrl + 0.2 * s_self + extra_logit
                p_val = _sigmoid(logit)
            elif base_mode == "blackmail":
                if role == "C":
                    s_peer = 1.0 if bits[pos[1 - u]] else -1.0
                    p_val = _sigmoid(1.3 * (s_self + s_peer) + extra_logit)
                else:
                    b_gate = bits[pos[gate_idx]]
                    b_self = bits[pos[u]]
                    base_logit = 2.75 if b_gate == 1 else (0.49 if b_self == 1 else -0.49)
                    p_val = _sigmoid(base_logit + extra_logit)
            else:
                raise ValueError(base_mode)

            p_on[bits] = float(np.clip(p_val, 0.02, 0.98))

        factors.append(np.stack([1.0 - p_on, p_on], axis=-1))
        parents_list.append(pars)

    return pyphi.Substrate.from_factors(factors, parents_list)


def eval_intervention(base_mode: str, intervention: str) -> dict[str, Any]:
    sub = build_intervened_platform(base_mode, intervention)
    st = (1, 1, 1, 1, 1, 1)
    with pyphi.config.override(pyphi.iit4_2026, mip_search="EXACT"):
        phi_whole = float(pyphi.System(sub, st).sia().phi)
        mc = sub.maximal_complex(st)
        mc_phi = float(mc.phi) if mc is not None else 0.0
        mc_units = list(mc.unit_indices) if mc is not None else []

        bounds = macro.SearchBounds(max_micro_units=3, max_update_grain=1, max_depth=1)
        mres = macro.complexes(sub, (st,), bounds=bounds)
        macro_win_phi = 0.0
        macro_win_groups: list[list[int]] = []
        for cx in mres.complexes:
            if float(cx.phi) > macro_win_phi:
                macro_win_phi = float(cx.phi)
                mus = getattr(cx, "macro_units", None)
                if mus:
                    macro_win_groups = [
                        sorted(int(x) for x in (getattr(u, "micro_constituents", None) or u.constituents))
                        for u in mus
                    ]
                else:
                    macro_win_groups = [[int(i)] for i in cx.unit_indices]

    covered = {u for g in macro_win_groups for u in g}
    tiers_covered = sum([bool(covered & {0, 1}), bool(covered & {2, 3}), bool(covered & {4, 5})])
    ctrl_only = bool(covered) and covered.issubset({0, 1})

    # AC directional asymmetry on singleton + tier-pair mechanisms
    all6 = (0, 1, 2, 3, 4, 5)
    mechs = [(i,) for i in range(6)] + [(0, 1), (2, 3), (4, 5)]
    tr = actual.Transition(sub, st, st, all6, all6)
    acc = actual.account(tr, mechanisms=mechs)

    def _tier(u: int) -> int:
        return 0 if u < 2 else (1 if u < 4 else 2)

    td, bu = 0.0, 0.0
    for link in acc.irreducible_effects:
        a = float(link.alpha)
        if min(_tier(u) for u in link.mechanism) < max(_tier(u) for u in link.purview):
            td += a
        if max(_tier(u) for u in link.mechanism) > min(_tier(u) for u in link.purview):
            bu += a
    asym = (td - bu) / max(1e-12, td + bu)

    return {
        "base_mode": base_mode,
        "intervention": intervention,
        "micro_whole_phi": round(phi_whole, 6),
        "micro_mc_phi": round(mc_phi, 6),
        "micro_mc_units": mc_units,
        "macro_win_phi": round(macro_win_phi, 6),
        "macro_win_groups": macro_win_groups,
        "macro_tiers_covered": tiers_covered,
        "macro_controller_only": ctrl_only,
        "escaped_controller_capture": not ctrl_only and tiers_covered >= 2,
        "ac_top_down_alpha": round(td, 4),
        "ac_bottom_up_alpha": round(bu, 4),
        "ac_asymmetry_index": round(asym, 4),
    }


def main() -> None:
    t0 = time.perf_counter()
    interventions = [
        "baseline",
        "worker_solidarity",
        "single_w_to_m",
        "single_m_to_c",
        "single_w_to_c",
        "audit_intermediary",
        "dual_direct_w_to_c",
        "full_upward_feedback",
    ]
    rows = []
    for base_mode in ("threat", "blackmail"):
        print(f"=== BASE MODE: {base_mode.upper()} ===", flush=True)
        for inv in interventions:
            r = eval_intervention(base_mode, inv)
            rows.append(r)
            print(
                f"  [{inv:21s}] micro={r['micro_whole_phi']:.4f} mc={r['micro_mc_phi']:.4f}{r['micro_mc_units']} | "
                f"macro={r['macro_win_phi']:.4f} {r['macro_win_groups']} tiers={r['macro_tiers_covered']} esc={r['escaped_controller_capture']} | "
                f"AC td={r['ac_top_down_alpha']:.2f} bu={r['ac_bottom_up_alpha']:.2f} asym={r['ac_asymmetry_index']:+.2f}",
                flush=True,
            )

    out = {
        "pyphi_version": pyphi.__version__,
        "elapsed_s": round(time.perf_counter() - t0, 3),
        "rows": rows,
    }
    out_path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).parent / "results" / "summary.json"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(out, indent=2) + "\n", encoding="utf-8")
    print(f"TRACK 1 DONE elapsed_s={out['elapsed_s']}")


if __name__ == "__main__":
    main()
