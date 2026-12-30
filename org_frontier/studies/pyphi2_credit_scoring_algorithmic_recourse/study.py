#!/usr/bin/env python3
"""Algorithmic Credit Scoring & Adverse-Action Recourse (n = 6 Micro/Macro/AC + n = 16, 20 Scaling).

Models a 3-tier credit-allocation system:
  - Tier 0 (Lender risk-model controllers): [0, 1] at n=6 (~1/3 at large n)
  - Tier 1 (Credit-bureau / scoring pipes): [2, 3] at n=6 (~1/3 at large n)
  - Tier 2 (Loan applicants):               [4, 5] at n=6 (~1/3 at large n)

Compares three recourse regimes:
  1. blackbox_redlining: opaque scoring, zero applicant recourse
  2. explanation_without_recourse: disclosure only, no binding error correction or model update
  3. binding_contestation_retraining: adverse-action dispute + binding correction & model retraining feedback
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


def build_credit_factors(
    n: int,
    regime: str,
    scale_3parent: bool = False,
) -> tuple[list[np.ndarray], list[list[int]], dict[str, list[int]]]:
    n_l = max(2, n // 3)
    n_b = max(2, (n - n_l) // 2)
    n_a = n - n_l - n_b
    tiers = {
        "lenders": list(range(0, n_l)),
        "bureaus": list(range(n_l, n_l + n_b)),
        "applicants": list(range(n_l + n_b, n)),
    }

    factors: list[np.ndarray] = []
    parents_list: list[list[int]] = []

    for u in range(n):
        if u < n_l:
            peer = (u + 1) % n_l
            bu = n_l + (u % n_b)
            ap = n_l + n_b + (u % n_a)
            pars = sorted({u, peer, ap}) if scale_3parent else sorted({u, peer, bu, ap})
            role = "L"
            l_idx, b_idx, a_idx, peer_idx = u, bu, ap, peer
        elif u < n_l + n_b:
            local = u - n_l
            peer = n_l + ((local + 1) % n_b)
            ln = local % n_l
            ap = n_l + n_b + (local % n_a)
            pars = sorted({u, ln, ap}) if scale_3parent else sorted({u, peer, ln, ap})
            role = "B"
            l_idx, b_idx, a_idx, peer_idx = ln, u, ap, peer
        else:
            local = u - n_l - n_b
            peer = n_l + n_b + ((local + 1) % n_a)
            bu = n_l + (local % n_b)
            ln = local % n_l
            pars = sorted({u, peer, bu}) if scale_3parent else sorted({u, peer, bu, ln})
            role = "A"
            l_idx, b_idx, a_idx, peer_idx = ln, bu, u, peer

        pos = {q: idx for idx, q in enumerate(pars)}
        shape = (2,) * len(pars)
        p_on = np.empty(shape, dtype=np.float64)
        rng_u = np.random.default_rng(51000 + 100 * n + u)
        jit = rng_u.uniform(-0.004, 0.004, size=shape) if scale_3parent else np.zeros(shape)

        for bits in np.ndindex(*shape):
            s_self = 1.0 if bits[pos[u]] else -1.0
            s_peer = (1.0 if bits[pos[peer_idx]] else -1.0) if peer_idx in pos else 0.0
            s_l = (1.0 if bits[pos[l_idx]] else -1.0) if l_idx in pos else 0.0
            s_b = (1.0 if bits[pos[b_idx]] else -1.0) if b_idx in pos else 0.0
            s_a = (1.0 if bits[pos[a_idx]] else -1.0) if a_idx in pos else 0.0

            if regime == "blackbox_redlining":
                if role == "L":
                    p_val = _sigmoid(1.6 * (s_self + s_peer))
                elif role == "B":
                    p_val = _sigmoid(2.3 * s_l + 0.4 * s_self)
                else:
                    p_val = _sigmoid(2.3 * s_b + 0.7 * s_l + 0.2 * s_self)
            elif regime == "explanation_without_recourse":
                if role == "L":
                    # Disclosure only: lenders never retrain on applicant disputes
                    p_val = _sigmoid(1.6 * (s_self + s_peer))
                elif role == "B":
                    # Bureau logs explanation request weakly, dominated by lender rule
                    p_val = _sigmoid(2.1 * s_l + 0.25 * s_a + 0.3 * s_self)
                else:
                    # Applicant receives transparent adverse-action explanation
                    p_val = _sigmoid(1.5 * s_b + 1.2 * s_l + 0.5 * s_self)
            elif regime == "binding_contestation_retraining":
                parity = sum(bits) % 2
                p_val = 0.85 if parity == 1 else 0.15
            else:
                raise ValueError(f"Unknown regime: {regime}")

            p_on[bits] = float(np.clip(p_val + jit[bits], 0.02, 0.98))

        factors.append(np.stack([1.0 - p_on, p_on], axis=-1))
        parents_list.append(pars)

    return factors, parents_list, tiers


def _eval_formalism_n6(sub: pyphi.Substrate, st_all1: tuple[int, ...], st_d1: tuple[int, ...], preset: Any) -> dict[str, Any]:
    with pyphi.config.override(preset, mip_search="EXACT"):
        phi_all1 = float(pyphi.System(sub, st_all1).sia().phi)
        phi_d1 = float(pyphi.System(sub, st_d1).sia().phi)
        mc = sub.maximal_complex(st_all1)
        mc_phi = float(mc.phi) if mc is not None else 0.0
        mc_units = [int(i) for i in mc.unit_indices] if mc is not None else []

        bounds = macro.SearchBounds(max_micro_units=3, max_update_grain=1, max_depth=1)
        mres = macro.complexes(sub, (st_all1,), bounds=bounds)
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
    return {
        "phi_all1": round(phi_all1, 6),
        "phi_d1_applicant_dispute": round(phi_d1, 6),
        "mc_phi": round(mc_phi, 6),
        "mc_units": mc_units,
        "macro_win_phi": round(macro_win_phi, 6),
        "macro_win_groups": macro_win_groups,
        "macro_lender_only": bool(covered) and covered.issubset({0, 1}),
        "macro_includes_applicants": bool(covered & {4, 5}),
        "macro_unifies_all_tiers": bool(covered & {0, 1}) and bool(covered & {2, 3}) and bool(covered & {4, 5}),
    }


def eval_regime_n6(regime: str) -> dict[str, Any]:
    factors, parents, _ = build_credit_factors(6, regime, scale_3parent=False)
    sub = pyphi.Substrate.from_factors(factors, parents)
    st_all1 = (1, 1, 1, 1, 1, 1)
    st_d1 = (1, 1, 1, 1, 1, 0)

    r2026 = _eval_formalism_n6(sub, st_all1, st_d1, pyphi.iit4_2026)
    r2023 = _eval_formalism_n6(sub, st_all1, st_d1, pyphi.iit4_2023)

    all6 = (0, 1, 2, 3, 4, 5)
    mechs = [(i,) for i in range(6)] + [(0, 1), (2, 3), (4, 5)]
    tr = actual.Transition(sub, st_all1, st_all1, all6, all6)
    acc = actual.account(tr, mechanisms=mechs)

    def _tier_of(u: int) -> int:
        return 0 if u < 2 else (1 if u < 4 else 2)

    td, bu, tot_eff = 0.0, 0.0, 0.0
    tot_cau = float(sum(link.alpha for link in acc.irreducible_causes))
    for link in acc.irreducible_effects:
        a = float(link.alpha)
        tot_eff += a
        if min(_tier_of(u) for u in link.mechanism) < max(_tier_of(u) for u in link.purview):
            td += a
        if max(_tier_of(u) for u in link.mechanism) > min(_tier_of(u) for u in link.purview):
            bu += a

    asym = (td - bu) / max(1e-12, td + bu)
    return {
        "regime": regime,
        "iit4_2026": r2026,
        "iit4_2023": r2023,
        "ac_total_cause_alpha": round(tot_cau, 6),
        "ac_total_effect_alpha": round(tot_eff, 6),
        "ac_top_down_alpha": round(td, 6),
        "ac_bottom_up_alpha": round(bu, 6),
        "ac_asymmetry_index": round(asym, 4),
    }


def run_large_n() -> list[dict[str, Any]]:
    rows = []
    regimes = (
        "blackbox_redlining",
        "explanation_without_recourse",
        "binding_contestation_retraining",
    )
    for n in (16, 20):
        st_all1 = (1,) * n
        st_d1 = (1,) * (n - 1) + (0,)
        for regime in regimes:
            factors, parents, tiers = build_credit_factors(n, regime, scale_3parent=True)
            sub = pyphi.Substrate.from_factors(factors, parents)
            t0 = time.perf_counter()
            with pyphi.config.override(pyphi.iit4_2026, mip_search="UPPER_BOUND"):
                sia1 = pyphi.System(sub, st_all1).sia()
                siad = pyphi.System(sub, st_d1).sia()
            dt = time.perf_counter() - t0
            row = {
                "n": n,
                "regime": regime,
                "tier_sizes": [len(tiers["lenders"]), len(tiers["bureaus"]), len(tiers["applicants"])],
                "phi_all1": round(float(sia1.phi), 6),
                "specified_state_certified_all1": bool(getattr(sia1, "specified_state_certified", False)),
                "phi_d1_applicant_dispute": round(float(siad.phi), 6),
                "specified_state_certified_d1": bool(getattr(siad, "specified_state_certified", False)),
                "time_s": round(dt, 4),
            }
            rows.append(row)
            print(
                f"  [CRED n={n:2d} {regime:32s}] phi1={row['phi_all1']:.4f} (cert={row['specified_state_certified_all1']}) "
                f"d1={row['phi_d1_applicant_dispute']:.4f} (cert={row['specified_state_certified_d1']}) t={row['time_s']:.3f}s",
                flush=True,
            )
    return rows


def main() -> None:
    t0 = time.perf_counter()
    print("=== CREDIT SCORING RECOURSE PART A (n=6) ===", flush=True)
    part_a = []
    for regime in (
        "blackbox_redlining",
        "explanation_without_recourse",
        "binding_contestation_retraining",
    ):
        r = eval_regime_n6(regime)
        part_a.append(r)
        r26, r23 = r["iit4_2026"], r["iit4_2023"]
        print(
            f"  [{regime:32s}] 2026: phi={r26['phi_all1']:.4f} d1={r26['phi_d1_applicant_dispute']:.4f} "
            f"mc={r26['mc_phi']:.4f}{r26['mc_units']} macro={r26['macro_win_phi']:.4f}{r26['macro_win_groups']} | "
            f"2023: phi={r23['phi_all1']:.4f} macro={r23['macro_win_phi']:.4f}{r23['macro_win_groups']} | "
            f"AC td={r['ac_top_down_alpha']:.2f} bu={r['ac_bottom_up_alpha']:.2f} asym={r['ac_asymmetry_index']:+.2f}",
            flush=True,
        )

    print("=== CREDIT SCORING RECOURSE PART B (n=16, 20) ===", flush=True)
    part_b = run_large_n()

    out = {
        "study": "pyphi2_credit_scoring_algorithmic_recourse",
        "pyphi_version": pyphi.__version__,
        "elapsed_s": round(time.perf_counter() - t0, 3),
        "part_a_n6_regimes": part_a,
        "part_b_large_n_scaling": part_b,
    }
    out_path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).parent / "results" / "summary.json"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(out, indent=2) + "\n", encoding="utf-8")
    print(f"CRED DONE elapsed_s={out['elapsed_s']}")


if __name__ == "__main__":
    main()
