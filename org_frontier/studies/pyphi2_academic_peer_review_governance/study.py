#!/usr/bin/env python3
"""Parallel Stream B3 — Study 2:
Academic Journal & Peer-Review Governance
(n = 6 Exact IIT_4_0_2023 & IIT_4_0_2026 + n = 16, 20 UPPER_BOUND Scaling).

6-unit scholarly journal system:
  [0, 1] editors           (editorial tier)
  [2, 3] peer reviewers    (review tier)
  [4, 5] authors / readers (author/community tier)

Three governance models:
  1. closed_editorial_gatekeeping : unidirectional editorial acceptance/rejection without rebuttal feedback
  2. blind_review_with_rebuttal   : reviewers and authors exchange rebuttal feedback mediated by editors
  3. open_living_benchmark_review : transparent cross-cutting deliberative feedback between authors,
                                    reviewers, editors, and open replication checks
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

MODELS = [
    "closed_editorial_gatekeeping",
    "blind_review_with_rebuttal",
    "open_living_benchmark_review",
]


def _sigmoid(x: float) -> float:
    if x >= 0:
        return 1.0 / (1.0 + math.exp(-x))
    ex = math.exp(x)
    return ex / (1.0 + ex)


def _spin(bit: int) -> float:
    return 1.0 if bit == 1 else -1.0


def build_journal_factors(
    n: int,
    model: str,
    scale_3parent: bool = False,
) -> tuple[list[np.ndarray], list[list[int]], dict[str, list[int]]]:
    assert model in MODELS, f"Unknown model: {model}"
    if n == 6:
        n_e, n_r, n_a = 2, 2, 2
    else:
        n_e = max(2, n // 4)
        n_r = max(2, n // 4)
        n_a = n - n_e - n_r

    tiers = {
        "editors": list(range(0, n_e)),
        "reviewers": list(range(n_e, n_e + n_r)),
        "authors": list(range(n_e + n_r, n)),
    }

    factors: list[np.ndarray] = []
    parents_list: list[list[int]] = []

    for u in range(n):
        if u < n_e:
            role = "E"
            local = u
            peer = (local + 1) % n_e
            rev = n_e + (local % n_r)
            aut = n_e + n_r + (local % n_a)
            if model == "closed_editorial_gatekeeping":
                pars = sorted({u, peer})
            elif model == "blind_review_with_rebuttal":
                # Editors read peer editors and reviewer reports (no direct author channel)
                pars = sorted({u, peer, rev})
            else:  # open_living_benchmark_review
                pars = sorted({u, rev, aut}) if scale_3parent else sorted({u, peer, rev, aut})

        elif u < n_e + n_r:
            role = "R"
            local = u - n_e
            peer = n_e + ((local + 1) % n_r)
            ed = local % n_e
            aut = n_e + n_r + (local % n_a)
            if model == "closed_editorial_gatekeeping":
                pars = sorted({u, ed, peer})
            elif model == "blind_review_with_rebuttal":
                # Reviewers respond to editor assignment and author rebuttal (isolated from other reviewers)
                pars = sorted({u, ed, aut})
            else:  # open_living_benchmark_review
                pars = sorted({u, ed, aut}) if scale_3parent else sorted({u, peer, ed, aut})

        else:
            role = "A"
            local = u - n_e - n_r
            peer = n_e + n_r + ((local + 1) % n_a)
            rev = n_e + (local % n_r)
            ed = local % n_e
            if model == "closed_editorial_gatekeeping":
                pars = sorted({u, rev, ed})
            elif model == "blind_review_with_rebuttal":
                pars = sorted({u, peer, rev}) if scale_3parent else sorted({u, rev, ed})
            else:  # open_living_benchmark_review
                pars = sorted({u, peer, rev}) if scale_3parent else sorted({u, peer, rev, ed})

        k = len(pars)
        f = np.zeros((2,) * k + (2,), dtype=np.float64)
        idx_map = {p: i for i, p in enumerate(pars)}

        for bits in np.ndindex((2,) * k):
            s_self = _spin(bits[idx_map[u]])
            if model == "closed_editorial_gatekeeping":
                if role == "E":
                    p1 = _sigmoid(0.6 * s_self + 2.0 * _spin(bits[idx_map[peer]]))
                elif role == "R":
                    p1 = _sigmoid(0.4 * s_self + 2.1 * _spin(bits[idx_map[ed]]) + 0.4 * _spin(bits[idx_map[peer]]))
                else:
                    p1 = _sigmoid(0.2 * s_self + 1.6 * _spin(bits[idx_map[rev]]) + 1.6 * _spin(bits[idx_map[ed]]))

            elif model == "blind_review_with_rebuttal":
                if role == "E":
                    p1 = _sigmoid(0.5 * s_self + 1.2 * _spin(bits[idx_map[peer]]) + 1.0 * _spin(bits[idx_map[rev]]))
                elif role == "R":
                    p1 = _sigmoid(0.4 * s_self + 1.3 * _spin(bits[idx_map[ed]]) + 0.9 * _spin(bits[idx_map[aut]]))
                else:
                    ed_t = 0.9 * _spin(bits[idx_map[ed]]) if ed in idx_map else 0.0
                    pt = 0.7 * _spin(bits[idx_map[peer]]) if peer in idx_map else 0.0
                    p1 = _sigmoid(0.4 * s_self + 1.2 * _spin(bits[idx_map[rev]]) + ed_t + pt)

            else:  # open_living_benchmark_review
                other_bits = [bits[idx_map[p]] for p in pars if p != u]
                target = 1 if (sum(other_bits) % 2 == len(other_bits) % 2) else 0
                p_par = 0.88 if target == 1 else 0.12
                mean_spin = sum(_spin(b) for b in other_bits) / max(1, len(other_bits))
                p_align = _sigmoid(0.4 * s_self + 1.6 * mean_spin)
                p1 = 0.75 * p_par + 0.25 * p_align

            f[bits + (0,)] = 1.0 - p1
            f[bits + (1,)] = p1

        factors.append(f)
        parents_list.append(pars)

    return factors, parents_list, tiers


def _extract_macro(sub: pyphi.Substrate, state: tuple[int, ...]) -> dict[str, Any]:
    bounds = macro.SearchBounds(max_micro_units=3, max_update_grain=1, max_depth=1)
    mres = macro.complexes(sub, (state,), bounds=bounds)

    def _groups_of(cx: Any) -> list[list[int]]:
        mus = getattr(cx, "macro_units", None)
        if mus:
            return [
                sorted(int(x) for x in (getattr(u, "micro_constituents", None) or u.constituents))
                for u in mus
            ]
        return [[int(i)] for i in cx.unit_indices]

    def _tier_of(u: int) -> int:
        return 0 if u < 2 else (1 if u < 4 else 2)

    win_phi, win_groups = 0.0, []
    tr_phi, tr_groups = 0.0, []
    for cx in mres.complexes:
        phi = float(cx.phi)
        groups = _groups_of(cx)
        if phi > win_phi:
            win_phi, win_groups = phi, groups
        if all(len({_tier_of(u) for u in g}) == 1 for g in groups) and phi > tr_phi:
            tr_phi, tr_groups = phi, groups

    covered = {u for g in win_groups for u in g}
    return {
        "win_phi": round(win_phi, 6),
        "win_groups": win_groups,
        "unifies_all_tiers": bool(covered & {0, 1}) and bool(covered & {2, 3}) and bool(covered & {4, 5}),
        "tier_respecting_win_phi": round(tr_phi, 6),
        "tier_respecting_win_groups": tr_groups,
    }


def eval_model_n6(model: str) -> dict[str, Any]:
    factors, parents, tiers = build_journal_factors(6, model, scale_3parent=False)
    sub = pyphi.Substrate.from_factors(factors, parents)
    st_all1 = (1, 1, 1, 1, 1, 1)
    st_d1 = (1, 1, 1, 1, 1, 0)

    by_formalism: dict[str, Any] = {}
    for fname, preset in (("IIT_4_0_2023", pyphi.iit4_2023), ("IIT_4_0_2026", pyphi.iit4_2026)):
        with pyphi.config.override(preset, mip_search="EXACT"):
            phi_all1 = float(pyphi.System(sub, st_all1).sia().phi)
            phi_d1 = float(pyphi.System(sub, st_d1).sia().phi)
            mc = sub.maximal_complex(st_all1)
            mc_phi = float(mc.phi) if mc is not None else 0.0
            mc_units = [int(i) for i in mc.unit_indices] if mc is not None else []
            macro_info = _extract_macro(sub, st_all1)
        by_formalism[fname] = {
            "phi_all1": round(phi_all1, 6),
            "phi_d1": round(phi_d1, 6),
            "mc_phi": round(mc_phi, 6),
            "mc_units": mc_units,
            "macro": macro_info,
        }

    all6 = (0, 1, 2, 3, 4, 5)
    mechs = [(i,) for i in range(6)] + [(0, 1), (2, 3), (4, 5)]
    tr = actual.Transition(sub, st_all1, st_all1, all6, all6)
    acc = actual.account(tr, mechanisms=mechs)

    def _tier_of(u: int) -> int:
        return 0 if u < 2 else (1 if u < 4 else 2)

    td, bu, ea, ae = 0.0, 0.0, 0.0, 0.0
    total_cause = float(sum(link.alpha for link in acc.irreducible_causes))
    total_effect = 0.0
    for link in acc.irreducible_effects:
        a = float(link.alpha)
        total_effect += a
        ms, ps = set(link.mechanism), set(link.purview)
        if (ms & {0, 1}) and (ps & {4, 5}):
            ea += a
        if (ms & {4, 5}) and (ps & {0, 1}):
            ae += a
        if min(_tier_of(u) for u in link.mechanism) < max(_tier_of(u) for u in link.purview):
            td += a
        if max(_tier_of(u) for u in link.mechanism) > min(_tier_of(u) for u in link.purview):
            bu += a

    td_asym = (td - bu) / max(1e-12, td + bu) if (td + bu) > 0 else 0.0
    return {
        "model": model,
        "tiers": tiers,
        "formalisms": by_formalism,
        "actual_causation": {
            "total_cause_alpha": round(total_cause, 6),
            "total_effect_alpha": round(total_effect, 6),
            "editors_to_authors_alpha": round(ea, 6),
            "authors_to_editors_alpha": round(ae, 6),
            "top_down_alpha": round(td, 6),
            "bottom_up_alpha": round(bu, 6),
            "td_asymmetry_index": round(td_asym, 4),
        },
    }


def run_large_n_scaling() -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    for n in (16, 20):
        st_all1 = (1,) * n
        st_d1 = (1,) * (n - 1) + (0,)
        for model in MODELS:
            factors, parents, tiers = build_journal_factors(n, model, scale_3parent=True)
            sub = pyphi.Substrate.from_factors(factors, parents)
            t0 = time.perf_counter()
            with pyphi.config.override(pyphi.iit4_2026, mip_search="UPPER_BOUND"):
                sia1 = pyphi.System(sub, st_all1).sia()
                siad = pyphi.System(sub, st_d1).sia()
            dt = time.perf_counter() - t0
            row = {
                "n": n,
                "model": model,
                "phi_all1": round(float(sia1.phi), 6),
                "certified_all1": bool(getattr(sia1, "specified_state_certified", False)),
                "phi_d1": round(float(siad.phi), 6),
                "certified_d1": bool(getattr(siad, "specified_state_certified", False)),
                "time_s": round(dt, 4),
            }
            rows.append(row)
            print(
                f"  [PEER SCALE n={n:2d} {model:29s}] phi={row['phi_all1']:.4f}(cert={row['certified_all1']}) "
                f"d1={row['phi_d1']:.4f}(cert={row['certified_d1']}) t={row['time_s']:.3f}s",
                flush=True,
            )
    return rows


def main() -> None:
    t0 = time.perf_counter()
    print("=== ACADEMIC JOURNAL & PEER-REVIEW GOVERNANCE (n=6) ===", flush=True)
    part_a = []
    for model in MODELS:
        r = eval_model_n6(model)
        part_a.append(r)
        f26 = r["formalisms"]["IIT_4_0_2026"]
        ac = r["actual_causation"]
        print(
            f"  [{model:29s}] phi26={f26['phi_all1']:.4f} d1={f26['phi_d1']:.4f} | "
            f"mc={f26['mc_phi']:.4f}{f26['mc_units']} | macro={f26['macro']['win_phi']:.4f}{f26['macro']['win_groups']} | "
            f"AC asym={ac['td_asymmetry_index']:+.2f} ea=({ac['editors_to_authors_alpha']:.2f},{ac['authors_to_editors_alpha']:.2f})",
            flush=True,
        )

    print("=== ACADEMIC PEER-REVIEW LARGE-N SCALING (n=16, 20) ===", flush=True)
    part_b = run_large_n_scaling()

    out = {
        "study": "pyphi2_academic_peer_review_governance",
        "pyphi_version": pyphi.__version__,
        "elapsed_s": round(time.perf_counter() - t0, 3),
        "part_a_n6_models": part_a,
        "part_b_large_n_scaling": part_b,
    }
    out_path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).parent / "results" / "summary.json"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(out, indent=2) + "\n", encoding="utf-8")
    print(f"PEER REVIEW STUDY DONE elapsed_s={out['elapsed_s']}")


if __name__ == "__main__":
    main()
