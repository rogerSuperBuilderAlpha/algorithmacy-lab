#!/usr/bin/env python3
"""Round 42 Track 1 & 2:
  Part A: Macro Coarse-Graining & Emergent Institutional Integration (n = 4, 6 -> macro n = 2, 3)
          across (a) singular GF(2) noisy-XOR (in im(M) vs out of im(M)),
                 (b) ferromagnetic Ising (d = 0 vs d = 1 dissent), and
                 (c) one-way cooptation vs reciprocal governance.
  Part B: Actual Causation (pyphi.actual.account) across the im(M) boundary and
          one-way cooptation vs reciprocal governance (n = 4).
"""

from __future__ import annotations

import itertools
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


def gf2_rank(mat: np.ndarray) -> int:
    A = (np.array(mat, dtype=int) & 1).copy()
    rows, cols = A.shape
    r = 0
    for c in range(cols):
        piv = None
        for i in range(r, rows):
            if A[i, c]:
                piv = i
                break
        if piv is None:
            continue
        if piv != r:
            A[[r, piv]] = A[[piv, r]]
        for i in range(rows):
            if i != r and A[i, c]:
                A[i] ^= A[r]
        r += 1
    return r


def in_image_gf2(M: np.ndarray, s: tuple[int, ...]) -> bool:
    rM = gf2_rank(M)
    aug = np.hstack([M & 1, np.array(s, dtype=int).reshape(-1, 1) & 1])
    return gf2_rank(aug) == rM


def build_xor_sub(M: np.ndarray, eps: float = 0.15) -> pyphi.Substrate:
    n = M.shape[0]
    factors, parents = [], []
    for i in range(n):
        pars = [j for j in range(n) if M[i, j] & 1]
        shape = (2,) * len(pars)
        p_on = np.empty(shape, dtype=np.float64)
        for idx in np.ndindex(*shape):
            p_on[idx] = (1.0 - eps) if (sum(idx) % 2 == 1) else eps
        factors.append(np.stack([1.0 - p_on, p_on], axis=-1))
        parents.append(pars)
    return pyphi.Substrate.from_factors(factors, parents)


def build_ising_ring_sub(n: int, beta: float = 1.0) -> pyphi.Substrate:
    factors, parents = [], []
    for i in range(n):
        par = sorted({(i - 1) % n, i, (i + 1) % n})
        shape = (2,) * len(par)
        p_on = np.empty(shape, dtype=np.float64)
        for idx in np.ndindex(*shape):
            h = sum(1.0 if b else -1.0 for b in idx)
            p_on[idx] = 1.0 / (1.0 + math.exp(-beta * h))
        factors.append(np.stack([1.0 - p_on, p_on], axis=-1))
        parents.append(par)
    return pyphi.Substrate.from_factors(factors, parents)


def build_governance_sub(n: int, reciprocal: bool, beta: float = 1.1) -> pyphi.Substrate:
    """Two-tier organization: leadership (0..n//2-1) and base (n//2..n-1).
    One-way cooptation: leadership -> base only; Reciprocal: leadership <-> base.
    """
    half = n // 2
    factors, parents = [], []
    for i in range(n):
        if i < half:
            pars = {i, (i + 1) % half}
            if reciprocal:
                pars.add(half + i)
        else:
            pars = {i, half + ((i - half + 1) % half), i - half}
        par = sorted(pars)
        shape = (2,) * len(par)
        p_on = np.empty(shape, dtype=np.float64)
        for idx in np.ndindex(*shape):
            h = sum(1.0 if b else -1.0 for b in idx)
            p_on[idx] = 1.0 / (1.0 + math.exp(-beta * h))
        factors.append(np.stack([1.0 - p_on, p_on], axis=-1))
        parents.append(par)
    return pyphi.Substrate.from_factors(factors, parents)


def eval_micro_vs_macro(sub: pyphi.Substrate, state: tuple[int, ...], label: str) -> dict[str, Any]:
    n = len(state)
    with pyphi.config.override(pyphi.iit4_2026, mip_search="EXACT"):
        micro_whole = float(pyphi.System(sub, state).sia().phi)
        mc_micro = sub.maximal_complex(state)
        micro_mc_phi = float(mc_micro.phi) if mc_micro is not None else 0.0
        micro_mc_units = list(mc_micro.unit_indices) if mc_micro is not None else []

        # Search macro complexes via Marshall et al. (2026) intrinsic units (grain up to 3 micro units)
        bounds = macro.SearchBounds(max_micro_units=min(3, n), max_update_grain=1, max_depth=1)
        res = macro.complexes(sub, (state,), bounds=bounds)

    # Extract winning macro complex and best strictly coarse-grained (has >=1 macro unit of size >=2) system
    best_overall_phi = 0.0
    best_overall_units: list[list[int]] = []
    best_coarse_phi = 0.0
    best_coarse_units: list[list[int]] = []
    n_valid_macro_sys = len(res.records) if hasattr(res, "records") else 0

    def _groups_from_mus(mus: Any, fallback_indices: Any) -> list[list[int]]:
        if mus:
            out_g = []
            for u in mus:
                mc_attr = getattr(u, "micro_constituents", None)
                if mc_attr is not None:
                    out_g.append(sorted(int(x) for x in mc_attr))
                else:
                    out_g.append(sorted(int(x) for x in u.constituents))
            return out_g
        return [[int(i)] for i in fallback_indices]

    for cx in res.complexes:
        c_phi = float(cx.phi)
        groups = _groups_from_mus(getattr(cx, "macro_units", None), cx.unit_indices)
        if c_phi > best_overall_phi:
            best_overall_phi = c_phi
            best_overall_units = groups
        if any(len(g) >= 2 for g in groups) and c_phi > best_coarse_phi:
            best_coarse_phi = c_phi
            best_coarse_units = groups

    if hasattr(res, "records"):
        for rec in res.records:
            e_phi = float(getattr(rec, "phi", 0.0) or 0.0)
            mus = getattr(rec, "macro_units", None)
            if mus is None and hasattr(rec, "system"):
                mus = getattr(rec.system, "macro_units", None)
            if mus and len(mus) >= 2:
                groups = _groups_from_mus(mus, ())
                if any(len(g) >= 2 for g in groups) and e_phi > best_coarse_phi:
                    best_coarse_phi = e_phi
                    best_coarse_units = groups

    return {
        "label": label,
        "n": n,
        "state": list(state),
        "micro_whole_phi": round(micro_whole, 6),
        "micro_mc_phi": round(micro_mc_phi, 6),
        "micro_mc_units": micro_mc_units,
        "macro_winner_phi": round(best_overall_phi, 6),
        "macro_winner_groups": best_overall_units,
        "macro_coarse_best_phi": round(best_coarse_phi, 6),
        "macro_coarse_best_groups": best_coarse_units,
        "causal_emergence_over_whole": best_coarse_phi > micro_whole + 1e-9,
        "rescues_micro_zero": (micro_whole <= 1e-12) and (best_coarse_phi > 1e-9),
        "n_macro_evals": n_valid_macro_sys,
    }


def run_part_a_macro() -> list[dict[str, Any]]:
    rows = []
    # (a) Singular GF(2) noisy-XOR: n=4 (nullity=1) and n=6 (ring, nullity=2)
    M4 = np.array([
        [1, 1, 0, 0],
        [0, 1, 1, 0],
        [0, 0, 1, 1],
        [1, 0, 0, 1],
    ], dtype=int)  # rank 3? Check: sum of rows = 0 mod 2 => nullity = 1!
    sub_x4 = build_xor_sub(M4, eps=0.15)
    s4_in = next(s for s in itertools.product((0, 1), repeat=4) if in_image_gf2(M4, s) and sum(s) == 2)
    s4_out = next(s for s in itertools.product((0, 1), repeat=4) if not in_image_gf2(M4, s) and sum(s) == 1)
    rows.append(eval_micro_vs_macro(sub_x4, s4_in, "xor_n4_in_im"))
    rows.append(eval_micro_vs_macro(sub_x4, s4_out, "xor_n4_out_im"))

    M6 = np.zeros((6, 6), dtype=int)
    for i in range(6):
        M6[i, (i - 1) % 6] = 1
        M6[i, i] = 1
        M6[i, (i + 1) % 6] = 1
    sub_x6 = build_xor_sub(M6, eps=0.15)
    s6_in = (0, 0, 0, 0, 0, 0)
    s6_out = (1, 0, 0, 0, 0, 0)
    rows.append(eval_micro_vs_macro(sub_x6, s6_in, "xor_n6_in_im"))
    rows.append(eval_micro_vs_macro(sub_x6, s6_out, "xor_n6_out_im"))

    # (b) Ferromagnetic Ising: d=0 vs d=1 at n=4 and n=6
    for n in (4, 6):
        sub_is = build_ising_ring_sub(n, beta=1.0)
        rows.append(eval_micro_vs_macro(sub_is, (1,) * n, f"ising_n{n}_d0"))
        rows.append(eval_micro_vs_macro(sub_is, (0,) + (1,) * (n - 1), f"ising_n{n}_d1"))

    # (c) One-way cooptation vs reciprocal governance at n=4 and n=6
    for n in (4, 6):
        sub_one = build_governance_sub(n, reciprocal=False, beta=1.1)
        sub_rec = build_governance_sub(n, reciprocal=True, beta=1.1)
        rows.append(eval_micro_vs_macro(sub_one, (1,) * n, f"coopt_oneway_n{n}"))
        rows.append(eval_micro_vs_macro(sub_rec, (1,) * n, f"gov_reciprocal_n{n}"))

    return rows


def run_part_b_actual_causation() -> dict[str, Any]:
    # Singular GF(2) n=4 matrix (nullity = 1)
    M4 = np.array([
        [1, 1, 0, 0],
        [0, 1, 1, 0],
        [0, 0, 1, 1],
        [1, 0, 0, 1],
    ], dtype=int)
    sub_x4 = build_xor_sub(M4, eps=0.15)
    idx4 = (0, 1, 2, 3)

    in_ac, out_ac = [], []
    # Pick 8 transitions into im(M) (matching prev -> M prev) and 8 transitions into out-of-im(M)
    in_targets = [s for s in itertools.product((0, 1), repeat=4) if in_image_gf2(M4, s)]
    out_targets = [s for s in itertools.product((0, 1), repeat=4) if not in_image_gf2(M4, s)]
    prev_state = (0, 0, 0, 0)

    def _eval_ac(sub: pyphi.Substrate, before: tuple[int, ...], after: tuple[int, ...]) -> dict[str, Any]:
        with pyphi.config.override(pyphi.iit4_2026, mip_search="EXACT"):
            phi_s = float(pyphi.System(sub, after).sia().phi)
        tr = actual.Transition(sub, before, after, idx4, idx4)
        acc = actual.account(tr)
        dc = acc.irreducible_causes
        de = acc.irreducible_effects
        c_alpha = float(sum(link.alpha for link in dc))
        e_alpha = float(sum(link.alpha for link in de))
        return {
            "after": list(after),
            "phi_s": round(phi_s, 6),
            "n_causes": len(dc),
            "n_effects": len(de),
            "sum_cause_alpha": round(c_alpha, 6),
            "sum_effect_alpha": round(e_alpha, 6),
            "irreducible_ac_phi": round(float(acc.irreducible_account().phi) if hasattr(acc, "irreducible_account") else (c_alpha + e_alpha), 6),
        }

    for st in in_targets:
        in_ac.append(_eval_ac(sub_x4, prev_state, st))
    for st in out_targets:
        out_ac.append(_eval_ac(sub_x4, prev_state, st))

    # One-way cooptation vs reciprocal governance (n = 4)
    sub_one = build_governance_sub(4, reciprocal=False, beta=1.1)
    sub_rec = build_governance_sub(4, reciprocal=True, beta=1.1)
    ac_oneway = _eval_ac(sub_one, (1, 1, 1, 1), (1, 1, 1, 1))
    ac_recip = _eval_ac(sub_rec, (1, 1, 1, 1), (1, 1, 1, 1))

    def _agg_ac(items: list[dict[str, Any]]) -> dict[str, Any]:
        return {
            "count": len(items),
            "mean_phi_s": round(float(np.mean([x["phi_s"] for x in items])), 6),
            "mean_n_causes": round(float(np.mean([x["n_causes"] for x in items])), 3),
            "mean_n_effects": round(float(np.mean([x["n_effects"] for x in items])), 3),
            "mean_cause_alpha": round(float(np.mean([x["sum_cause_alpha"] for x in items])), 6),
            "mean_effect_alpha": round(float(np.mean([x["sum_effect_alpha"] for x in items])), 6),
            "all_ac_nonzero": all((x["sum_cause_alpha"] + x["sum_effect_alpha"]) > 0 for x in items),
        }

    return {
        "xor_n4_in_im": _agg_ac(in_ac),
        "xor_n4_out_im": _agg_ac(out_ac),
        "coopt_oneway_n4": ac_oneway,
        "gov_reciprocal_n4": ac_recip,
    }


def main() -> None:
    t0 = time.perf_counter()
    part_a = run_part_a_macro()
    print("=== PART A: MACRO COARSE-GRAINING & CAUSAL EMERGENCE ===")
    for r in part_a:
        print(
            f"  [{r['label']:18s}] micro_whole={r['micro_whole_phi']:.4f} micro_mc={r['micro_mc_phi']:.4f} | "
            f"macro_win={r['macro_winner_phi']:.4f} {r['macro_winner_groups']} | "
            f"coarse_best={r['macro_coarse_best_phi']:.4f} {r['macro_coarse_best_groups']} | "
            f"rescue={r['rescues_micro_zero']} emerge={r['causal_emergence_over_whole']}",
            flush=True,
        )

    part_b = run_part_b_actual_causation()
    print("=== PART B: ACTUAL CAUSATION ACROSS im(M) & COOPTATION ===")
    print(json.dumps(part_b, indent=2), flush=True)

    out = {
        "pyphi_version": pyphi.__version__,
        "elapsed_s": round(time.perf_counter() - t0, 3),
        "part_a_macro_emergence": part_a,
        "part_b_actual_causation": part_b,
    }
    out_path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).parent / "results" / "summary.json"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(out, indent=2) + "\n", encoding="utf-8")
    print(f"TRACK 1+2 DONE elapsed_s={out['elapsed_s']}")


if __name__ == "__main__":
    main()
