#!/usr/bin/env python3
"""Parallel Wave 3C — Study 2:
High-Resolution Bifurcation & Critical-Exponent Sweep (n = 6).

Performs three fine-resolution sweeps on 6-unit governance architectures under
both IIT_4_0_2023 and IIT_4_0_2026 (mip_search="EXACT"):
  1. Threat -> Reason reciprocity sweep: 26 fine steps w in {0.00, 0.04, ..., 1.00}
  2. Blackmail -> Reason reciprocity sweep: 26 fine steps w in {0.00, 0.04, ..., 1.00}
  3. Revolving-door capture sweep: 21 fine steps r in {0.00, 0.05, ..., 1.00}
     (micro phi_s at d=0 and d=1, maximal_complex(), and macro.complexes() cartel flip)

For each onset transition, pinpoints:
  - Grid threshold w_c (to 0.04 precision; r_c to 0.05 precision)
  - Bisected exact threshold w_c_refined (to 1e-4 precision)
  - Continuity vs first-order jump classification by probing w_c + {1e-4, 1e-3, 1e-2}
  - Log-log OLS critical exponent beta and R^2 for phi_s(w) ~ A * (w - w_c)^beta
"""

from __future__ import annotations

import json
import math
import os
import sys
from pathlib import Path
from typing import Any, Callable

os.environ.setdefault("PYPHI_WELCOME_OFF", "1")
import numpy as np
import pyphi
from pyphi import macro

pyphi.config.progress_bars = False

W_STEPS = [round(0.04 * i, 2) for i in range(26)]
R_STEPS = [round(0.05 * i, 2) for i in range(21)]
PARITY_EPS = 0.12
SELF_BLEND = 0.10


def _sigmoid(x: float) -> float:
    if x >= 0.0:
        return 1.0 / (1.0 + math.exp(-x))
    ex = math.exp(x)
    return ex / (1.0 + ex)


def _spin(bit: int) -> float:
    return 1.0 if bit == 1 else -1.0


def build_platform_blend_n6(coercive_mode: str, w_reason: float) -> pyphi.Substrate:
    """Canonical 6-unit Mobius platform blending Threat or Blackmail (1 - w) with Reason (w)."""
    n = 6
    n_c, n_m, n_w = 2, 2, 2
    w_c = 1.0 - w_reason
    w_r = w_reason
    factors: list[np.ndarray] = []
    parents_list: list[list[int]] = []

    for u in range(n):
        if u < n_c:
            peer = (u + 1) % n_c
            inter = n_c + (u % n_m)
            wrk = n_c + n_m + (u % n_w)
            pars = sorted({u, peer, inter, wrk})
            role = "C"
            up_idx, down_idx, peer_idx, gate_idx = wrk, inter, peer, wrk
        elif u < n_c + n_m:
            local = u - n_c
            peer = n_c + ((local + 1) % n_m)
            ctrl = local % n_c
            wrk = n_c + n_m + (local % n_w)
            pars = sorted({u, peer, ctrl, wrk})
            role = "M"
            up_idx, down_idx, peer_idx, gate_idx = ctrl, wrk, peer, ctrl
        else:
            local = u - n_c - n_m
            peer = n_c + n_m + ((local + 1) % n_w)
            inter = n_c + (local % n_m)
            ctrl = local % n_c
            pars = sorted({u, peer, inter, ctrl})
            role = "W"
            up_idx, down_idx, peer_idx, gate_idx = inter, ctrl, peer, ctrl

        pos = {p: idx for idx, p in enumerate(pars)}
        shape = (2,) * len(pars)
        p_on = np.empty(shape, dtype=np.float64)

        for bits in np.ndindex(*shape):
            s_self = _spin(bits[pos[u]])
            s_peer = _spin(bits[pos[peer_idx]])
            s_up = _spin(bits[pos[up_idx]])
            s_down = _spin(bits[pos[down_idx]])
            b_gate = bits[pos[gate_idx]]
            b_self = bits[pos[u]]

            if coercive_mode == "threat":
                if role == "C":
                    p_coerc = _sigmoid(1.4 * (s_self + s_peer))
                elif role == "M":
                    p_coerc = _sigmoid(2.2 * s_up + 0.4 * s_self)
                else:
                    p_coerc = _sigmoid(2.4 * s_up + 0.8 * s_down + 0.2 * s_self)
            elif coercive_mode == "blackmail":
                if role == "C":
                    p_coerc = _sigmoid(1.3 * (s_self + s_peer))
                else:
                    if b_gate == 1:
                        p_coerc = 0.94
                    else:
                        p_coerc = 0.62 if b_self == 1 else 0.38
            else:
                raise ValueError(f"Unknown mode: {coercive_mode}")

            parity = sum(bits) % 2
            p_reason = 0.85 if parity == 1 else 0.15
            p_val = w_c * p_coerc + w_r * p_reason
            p_on[bits] = float(np.clip(p_val, 0.02, 0.98))

        factors.append(np.stack([1.0 - p_on, p_on], axis=-1))
        parents_list.append(pars)

    return pyphi.Substrate.from_factors(factors, parents_list)


def _mobius_nbrs_6() -> list[list[int]]:
    n = 6
    in_nbrs: list[set[int]] = [set() for _ in range(n)]

    def add_undir(a: int, b: int) -> None:
        if a != b:
            in_nbrs[a].add(b)
            in_nbrs[b].add(a)

    for i in range(n):
        add_undir(i, (i + 1) % n)
    for i in range(3):
        add_undir(i, i + 3)
    for i in range(0, 6, 2):
        add_undir(i, (i + 2) % n)
    return [sorted(s) for s in in_nbrs]


def build_regulatory_n6(r_capture: float) -> pyphi.Substrate:
    """Canonical 6-unit regulatory triangle at revolving-door capture r."""
    mob_nbrs = _mobius_nbrs_6()
    factors: list[np.ndarray] = []
    parents_list: list[list[int]] = []

    for u in range(6):
        if u < 2:
            role = "I"
            peer = 1 - u
            agency = 2 + u
            ind = u
            cap_pars = {u, peer, agency}
        elif u < 4:
            role = "A"
            local = u - 2
            peer = 2 + (1 - local)
            ind = local
            agency = u
            cap_pars = {u, ind, peer}
        else:
            role = "P"
            local = u - 4
            agency = 2 + local
            ind = local
            cap_pars = {u, agency, ind}

        pub_nbrs = mob_nbrs[u]
        if r_capture <= 0.0:
            pars = sorted({u, *pub_nbrs})
        elif r_capture >= 1.0:
            pars = sorted(cap_pars)
        else:
            pars = sorted({u, *pub_nbrs} | cap_pars)

        k = len(pars)
        f = np.zeros((2,) * k + (2,), dtype=np.float64)
        idx_map = {p: i for i, p in enumerate(pars)}
        deg = len(pub_nbrs)

        for bits in np.ndindex((2,) * k):
            s_self = _spin(bits[idx_map[u]])
            if r_capture < 1.0:
                nbr_sum = sum(bits[idx_map[v]] for v in pub_nbrs)
                target = 1 if (nbr_sum % 2 == deg % 2) else 0
                p_par = (1.0 - PARITY_EPS) if target == 1 else PARITY_EPS
                p_self = (1.0 - PARITY_EPS) if bits[idx_map[u]] == 1 else PARITY_EPS
                p_pub = (1.0 - SELF_BLEND) * p_par + SELF_BLEND * p_self
            else:
                p_pub = 0.0

            if r_capture > 0.0:
                if role == "I":
                    p_cap = _sigmoid(
                        0.5 * s_self
                        + 1.5 * _spin(bits[idx_map[peer]])
                        + 1.3 * _spin(bits[idx_map[agency]])
                    )
                elif role == "A":
                    p_cap = _sigmoid(
                        0.4 * s_self
                        + 1.9 * _spin(bits[idx_map[ind]])
                        + 0.6 * _spin(bits[idx_map[peer]])
                    )
                else:
                    p_cap = _sigmoid(
                        0.2 * s_self
                        + 1.6 * _spin(bits[idx_map[agency]])
                        + 1.6 * _spin(bits[idx_map[ind]])
                    )
            else:
                p_cap = 0.0

            p1 = (1.0 - r_capture) * p_pub + r_capture * p_cap
            f[bits + (0,)] = 1.0 - p1
            f[bits + (1,)] = p1

        factors.append(f)
        parents_list.append(pars)

    return pyphi.Substrate.from_factors(factors, parents_list)


def _ols_power_law(xs: list[float], ys: list[float]) -> dict[str, Any]:
    """Fit log(y) = log(A) + beta * log(x) by OLS."""
    pts = [(x, y) for x, y in zip(xs, ys) if x > 0.0 and y > 0.0]
    if len(pts) < 3:
        return {"n_points": len(pts), "beta": None, "amplitude": None, "r2": None}
    lx = [math.log(p[0]) for p in pts]
    ly = [math.log(p[1]) for p in pts]
    mx = sum(lx) / len(lx)
    my = sum(ly) / len(ly)
    sxx = sum((a - mx) ** 2 for a in lx)
    sxy = sum((a - mx) * (b - my) for a, b in zip(lx, ly))
    syy = sum((b - my) ** 2 for b in ly)
    if sxx == 0.0:
        return {"n_points": len(pts), "beta": None, "amplitude": None, "r2": None}
    beta = sxy / sxx
    intercept = my - beta * mx
    ss_res = sum((b - (intercept + beta * a)) ** 2 for a, b in zip(lx, ly))
    r2 = 1.0 - (ss_res / syy) if syy > 0.0 else 1.0
    return {
        "n_points": len(pts),
        "beta": round(beta, 6),
        "amplitude": round(math.exp(intercept), 6),
        "r2": round(r2, 6),
    }


def _bisect_threshold(
    eval_phi: Callable[[float], float], lo: float, hi: float, iters: int = 12
) -> float:
    """Bisect exact onset threshold where eval_phi crosses from 0 to > 0."""
    for _ in range(iters):
        mid = 0.5 * (lo + hi)
        if eval_phi(mid) > 0.0:
            hi = mid
        else:
            lo = mid
    return round(hi, 6)


def analyze_onset(
    grid_rows: list[dict[str, Any]],
    col: str,
    eval_phi: Callable[[float], float],
) -> dict[str, Any]:
    w_zero_max = None
    w_pos_min = None
    for row in grid_rows:
        if row[col] > 0.0:
            w_pos_min = row["w"]
            break
        w_zero_max = row["w"]

    if w_pos_min is None:
        return {
            "w_zero_max": w_zero_max,
            "w_pos_min": None,
            "w_c_refined": None,
            "transition_type": "never_positive",
        }

    if w_zero_max is None:
        w_c_ref = 0.0
    else:
        w_c_ref = _bisect_threshold(eval_phi, w_zero_max, w_pos_min, iters=12)

    # Probe right above w_c_refined to distinguish continuous power-law vs first-order jump
    probes: dict[str, float] = {}
    for delta in (1e-4, 5e-4, 1e-3, 5e-3, 1e-2):
        wp = min(1.0, w_c_ref + delta)
        probes[f"+{delta:g}"] = round(eval_phi(wp), 8)

    p_near = probes["+0.0001"]
    p_far = probes["+0.01"]
    if p_near > 0.005 and (p_far / max(p_near, 1e-12)) < 2.0:
        ttype = "first_order_discontinuous_jump"
    else:
        ttype = "continuous_power_law"

    # Fit log-log exponent on grid points above w_c_refined AND on local window [w_c + 1e-4 .. w_c + 0.25]
    dx_grid = [r["w"] - w_c_ref for r in grid_rows if r["w"] > w_c_ref and r[col] > 0.0]
    dy_grid = [r[col] for r in grid_rows if r["w"] > w_c_ref and r[col] > 0.0]
    fit_all = _ols_power_law(dx_grid, dy_grid)

    local_deltas = [0.001, 0.002, 0.005, 0.01, 0.02, 0.04, 0.08, 0.12]
    dx_loc: list[float] = []
    dy_loc: list[float] = []
    for d in local_deltas:
        if w_c_ref + d <= 1.0:
            v = eval_phi(w_c_ref + d)
            if v > 0.0:
                dx_loc.append(d)
                dy_loc.append(v)
    fit_local = _ols_power_law(dx_loc, dy_loc)

    return {
        "w_zero_max": w_zero_max,
        "w_pos_min": w_pos_min,
        "w_c_refined": w_c_ref,
        "near_threshold_probes": probes,
        "transition_type": ttype,
        "fit_grid_above_wc": fit_all,
        "fit_local_window": fit_local,
    }


def _macro_winner(sub: pyphi.Substrate, state: tuple[int, ...]) -> tuple[list[list[int]], float, bool]:
    bounds = macro.SearchBounds(max_micro_units=3, max_update_grain=1, max_depth=1)
    mres = macro.complexes(sub, (state,), bounds=bounds)
    best_phi = 0.0
    best_groups: list[list[int]] = []
    for cx in mres.complexes:
        p = float(cx.phi)
        if p > best_phi:
            best_phi = p
            mus = getattr(cx, "macro_units", None)
            if mus:
                best_groups = sorted(
                    [
                        sorted(int(x) for x in (getattr(u, "micro_constituents", None) or u.constituents))
                        for u in mus
                    ]
                )
            else:
                best_groups = [[int(i)] for i in sorted(cx.unit_indices)]
    covered = {u for g in best_groups for u in g}
    excludes_public = bool(covered) and covered.issubset({0, 1, 2, 3})
    return best_groups, round(best_phi, 6), excludes_public


def run() -> dict[str, Any]:
    st_d0 = (1, 1, 1, 1, 1, 1)
    st_d1 = (1, 1, 1, 1, 1, 0)

    reciprocity_sweeps: dict[str, Any] = {}
    for mode in ("threat", "blackmail"):
        rows: list[dict[str, Any]] = []
        for w in W_STEPS:
            sub = build_platform_blend_n6(mode, w)
            row: dict[str, Any] = {"w": w}
            for fname, preset in (("IIT_4_0_2023", pyphi.iit4_2023), ("IIT_4_0_2026", pyphi.iit4_2026)):
                with pyphi.config.override(preset, mip_search="EXACT"):
                    row[f"{fname}_d0"] = round(float(pyphi.System(sub, st_d0).sia().phi), 6)
                    row[f"{fname}_d1"] = round(float(pyphi.System(sub, st_d1).sia().phi), 6)
            rows.append(row)

        onsets: dict[str, Any] = {}
        for fname, preset in (("IIT_4_0_2023", pyphi.iit4_2023), ("IIT_4_0_2026", pyphi.iit4_2026)):
            for st_key, st in (("d0", st_d0), ("d1", st_d1)):
                col = f"{fname}_{st_key}"

                def _make_eval(m: str, pr: Any, state: tuple[int, ...]) -> Callable[[float], float]:
                    def _ev(w_val: float) -> float:
                        s_obj = build_platform_blend_n6(m, w_val)
                        with pyphi.config.override(pr, mip_search="EXACT"):
                            return float(pyphi.System(s_obj, state).sia().phi)

                    return _ev

                onsets[col] = analyze_onset(rows, col, _make_eval(mode, preset, st))

        reciprocity_sweeps[f"{mode}_to_reason"] = {
            "grid": rows,
            "onsets": onsets,
        }

    # Revolving-door capture sweep: 21 fine steps r in 0.00..1.00
    reg_rows: list[dict[str, Any]] = []
    for r in R_STEPS:
        sub = build_regulatory_n6(r)
        row_r: dict[str, Any] = {"r": r}
        for fname, preset in (("IIT_4_0_2023", pyphi.iit4_2023), ("IIT_4_0_2026", pyphi.iit4_2026)):
            with pyphi.config.override(preset, mip_search="EXACT"):
                row_r[f"{fname}_d0"] = round(float(pyphi.System(sub, st_d0).sia().phi), 6)
                row_r[f"{fname}_d1"] = round(float(pyphi.System(sub, st_d1).sia().phi), 6)
                if fname == "IIT_4_0_2026":
                    mc = sub.maximal_complex(st_d0)
                    row_r["mc_units_2026"] = [int(i) for i in mc.unit_indices] if mc is not None else []
                    row_r["mc_phi_2026"] = round(float(mc.phi), 6) if mc is not None else 0.0
                    mgroups, mphi, cartel = _macro_winner(sub, st_d0)
                    row_r["macro_groups_2026"] = mgroups
                    row_r["macro_phi_2026"] = mphi
                    row_r["macro_excludes_public_2026"] = cartel
        reg_rows.append(row_r)

    # Identify exact revolving-door cartel flip threshold r_c_macro and micro collapse threshold r_c_micro
    r_macro_flip = next((row["r"] for row in reg_rows if row["macro_excludes_public_2026"]), None)
    r_micro_zero_2026 = next((row["r"] for row in reg_rows if row["IIT_4_0_2026_d0"] == 0.0), None)
    r_micro_zero_2023 = next((row["r"] for row in reg_rows if row["IIT_4_0_2023_d0"] == 0.0), None)

    # Fit extinction exponent as u = 1 - r -> 0+ for micro phi_s (d=0)
    u_rows = [{"w": round(1.0 - row["r"], 2), "IIT_4_0_2023_d0": row["IIT_4_0_2023_d0"], "IIT_4_0_2026_d0": row["IIT_4_0_2026_d0"]} for row in reversed(reg_rows)]
    reg_extinction: dict[str, Any] = {}
    for fname, preset in (("IIT_4_0_2023", pyphi.iit4_2023), ("IIT_4_0_2026", pyphi.iit4_2026)):
        col = f"{fname}_d0"

        def _make_reg_eval(pr: Any) -> Callable[[float], float]:
            def _ev(u_val: float) -> float:
                s_obj = build_regulatory_n6(max(0.0, min(1.0, 1.0 - u_val)))
                with pyphi.config.override(pr, mip_search="EXACT"):
                    return float(pyphi.System(s_obj, st_d0).sia().phi)

            return _ev

        reg_extinction[col] = analyze_onset(u_rows, col, _make_reg_eval(preset))

    return {
        "study": "pyphi2_reciprocity_bifurcation_exponents",
        "n": 6,
        "w_steps": W_STEPS,
        "r_steps": R_STEPS,
        "reciprocity_sweeps": reciprocity_sweeps,
        "revolving_door_sweep": {
            "grid": reg_rows,
            "r_c_macro_cartel_flip_2026": r_macro_flip,
            "r_c_micro_zero_2026": r_micro_zero_2026,
            "r_c_micro_zero_2023": r_micro_zero_2023,
            "extinction_as_u_1_minus_r_to_0": reg_extinction,
        },
    }


def main() -> int:
    out_path = (
        Path(sys.argv[1])
        if len(sys.argv) > 1
        else Path(__file__).resolve().parent / "results" / "summary.json"
    )
    out_path.parent.mkdir(parents=True, exist_ok=True)
    summary = run()
    out_path.write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
    print(f"Wrote {out_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
