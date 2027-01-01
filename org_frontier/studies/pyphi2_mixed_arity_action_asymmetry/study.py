#!/usr/bin/env python3
"""Parallel Wave 2A Study 2: Mixed-Arity Institutional Action-Space Asymmetry.

Uses PR #187's native mixed-arity FactoredTPM support to compare:
  1. 5-unit platform (1 controller + 4 workers):
     - mixed_4_2222: state_space = (4, 2, 2, 2, 2)
     - binary_2_2222: state_space = (2, 2, 2, 2, 2)
  2. 6-unit 3-tier platform (2 controllers + 2 intermediaries + 2 workers):
     - mixed_33_2222: state_space = (3, 3, 2, 2, 2, 2)
     - binary_22_2222: state_space = (2, 2, 2, 2, 2, 2)

For each architecture, compares:
  - one_way_asymmetric_leverage (controllers act downward with zero upward feedback)
  - reciprocal_cross_arity (controllers and lower tiers couple bidirectionally across arities)

Evaluates exact phi_s, maximal_complex(), and actual.account() directional asymmetry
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
from pyphi import actual

pyphi.config.progress_bars = False


def _softmax(logits: list[float]) -> np.ndarray:
    a = np.array(logits, dtype=np.float64)
    a -= np.max(a)
    ex = np.exp(a)
    p = ex / np.sum(ex)
    p = np.clip(p, 0.015, 0.985)
    return p / np.sum(p)


def build_5unit(ctrl_arity: int, mode: str) -> pyphi.Substrate:
    """5-unit platform: controller 0 (arity 4 or 2), binary workers 1..4."""
    arities = [ctrl_arity, 2, 2, 2, 2]
    factors: list[np.ndarray] = []
    parents_list: list[list[int]] = []

    for u in range(5):
        if u == 0:
            if mode == "one_way_asymmetric_leverage":
                pars = [0]
            else:
                # Reciprocal: controller 0 reads self + workers 1, 2, 3, 4 (or 1, 2, 3) -> 4 parents
                pars = [0, 1, 2, 3, 4]
        else:
            peer = 1 + (u % 4)
            pars = sorted({0, u, peer})

        pos = {p: idx for idx, p in enumerate(pars)}
        shape = tuple(arities[p] for p in pars)
        arr = np.empty(shape + (arities[u],), dtype=np.float64)

        for tup in np.ndindex(shape):
            if u == 0:
                s0 = tup[pos[0]]
                if mode == "one_way_asymmetric_leverage":
                    # Controller cycles/persists independently of workers
                    logits = [2.2 if k == s0 else 0.3 for k in range(ctrl_arity)]
                else:
                    # Reciprocal cross-arity: worker bits select controller's next lever modulo ctrl_arity
                    w_sum = tup[pos[1]] + 2 * tup[pos[2]] + tup[pos[3]] + 2 * tup[pos[4]]
                    tgt = (s0 + w_sum) % ctrl_arity
                    logits = [2.4 if k == tgt else 0.1 for k in range(ctrl_arity)]
                arr[tup] = _softmax(logits)
            else:
                s0 = tup[pos[0]]
                su = tup[pos[u]]
                sp = tup[pos[1 + (u % 4)]]
                if mode == "one_way_asymmetric_leverage":
                    # Controller's rich action space strongly clamps workers
                    ctrl_drive = 1 if (s0 >= ctrl_arity // 2) else 0
                    tgt = ctrl_drive if (s0 % 2 == 1 or ctrl_arity == 2) else (1 - ctrl_drive)
                    logits = [2.5 if k == tgt else 0.2 * (k == su) for k in range(2)]
                else:
                    # Reciprocal deliberative cross-arity: worker integrates controller lever + peer
                    ctrl_bit = (s0 + u) % 2
                    tgt = (ctrl_bit ^ su ^ sp) % 2
                    logits = [2.3 if k == tgt else 0.1 for k in range(2)]
                arr[tup] = _softmax(logits)

        factors.append(arr)
        parents_list.append(pars)

    return pyphi.Substrate(pyphi.FactoredTPM.from_factors(factors, parents_list))


def build_6unit(ctrl_arity: int, mode: str) -> pyphi.Substrate:
    """6-unit 3-tier platform: controllers [0,1] (arity 3 or 2), binary M=[2,3], W=[4,5]."""
    arities = [ctrl_arity, ctrl_arity, 2, 2, 2, 2]
    factors: list[np.ndarray] = []
    parents_list: list[list[int]] = []

    for u in range(6):
        if u < 2:
            peer = 1 - u
            pars = [0, 1] if mode == "one_way_asymmetric_leverage" else sorted({0, 1, 2 + u, 4 + u})
        elif u < 4:
            ctrl = u - 2
            pars = sorted({u, ctrl}) if mode == "one_way_asymmetric_leverage" else sorted({u, ctrl, u + 2})
        else:
            inter = u - 2
            peer_w = 9 - u
            pars = sorted({u, inter, peer_w})

        pos = {p: idx for idx, p in enumerate(pars)}
        shape = tuple(arities[p] for p in pars)
        arr = np.empty(shape + (arities[u],), dtype=np.float64)

        for tup in np.ndindex(shape):
            if u < 2:
                su = tup[pos[u]]
                sp = tup[pos[1 - u]]
                if mode == "one_way_asymmetric_leverage":
                    tgt = (su + sp) % ctrl_arity
                    logits = [2.2 if k == tgt else 0.2 for k in range(ctrl_arity)]
                else:
                    sm = tup[pos[2 + u]]
                    sw = tup[pos[4 + u]]
                    tgt = (su + sp + sm + 2 * sw) % ctrl_arity
                    logits = [2.3 if k == tgt else 0.1 for k in range(ctrl_arity)]
                arr[tup] = _softmax(logits)
            elif u < 4:
                su = tup[pos[u]]
                sc = tup[pos[u - 2]]
                if mode == "one_way_asymmetric_leverage":
                    tgt = 1 if sc >= 1 else 0
                    logits = [2.4 if k == tgt else 0.2 * (k == su) for k in range(2)]
                else:
                    sw = tup[pos[u + 2]]
                    tgt = ((sc % 2) ^ su ^ sw) % 2
                    logits = [2.3 if k == tgt else 0.1 for k in range(2)]
                arr[tup] = _softmax(logits)
            else:
                su = tup[pos[u]]
                sm = tup[pos[u - 2]]
                swp = tup[pos[9 - u]]
                if mode == "one_way_asymmetric_leverage":
                    tgt = sm
                    logits = [2.4 if k == tgt else 0.2 * (k == su) for k in range(2)]
                else:
                    tgt = (sm ^ su ^ swp) % 2
                    logits = [2.3 if k == tgt else 0.1 for k in range(2)]
                arr[tup] = _softmax(logits)

        factors.append(arr)
        parents_list.append(pars)

    return pyphi.Substrate(pyphi.FactoredTPM.from_factors(factors, parents_list))


def eval_case(name: str, sub: pyphi.Substrate, state: tuple[int, ...], ctrl_set: set[int]) -> dict[str, Any]:
    n = len(state)
    res: dict[str, Any] = {
        "case": name,
        "n": n,
        "state_space": list(sub.tpm.alphabet_sizes),
        "state": list(state),
    }

    for vname, preset in [("IIT_4_0_2023", pyphi.iit4_2023), ("IIT_4_0_2026", pyphi.iit4_2026)]:
        with pyphi.config.override(preset, mip_search="EXACT"):
            phi_s = round(float(sub.sia(state).phi), 6)
            mc = sub.maximal_complex(state)
            res[vname] = {
                "phi_s": phi_s,
                "mc_units": list(mc.unit_indices) if mc is not None else [],
                "mc_phi_s": round(float(mc.phi), 6) if mc is not None else 0.0,
                "mc_controller_only": bool(mc is not None and set(mc.unit_indices).issubset(ctrl_set)),
            }

    # Actual causation directional asymmetry (controllers vs non-controllers)
    all_u = tuple(range(n))
    mechs = [(i,) for i in range(n)]
    tr = actual.Transition(sub, state, state, all_u, all_u)
    acc = actual.account(tr, mechanisms=mechs)
    td_a, bu_a = 0.0, 0.0
    for link in acc.irreducible_effects:
        a = float(link.alpha)
        src_c = any(u in ctrl_set for u in link.mechanism)
        src_w = any(u not in ctrl_set for u in link.mechanism)
        dst_c = any(u in ctrl_set for u in link.purview)
        dst_w = any(u not in ctrl_set for u in link.purview)
        if src_c and dst_w:
            td_a += a
        if src_w and dst_c:
            bu_a += a
    res["ac_ctrl_to_lower_alpha"] = round(td_a, 4)
    res["ac_lower_to_ctrl_alpha"] = round(bu_a, 4)
    res["ac_asymmetry"] = round((td_a - bu_a) / max(1e-12, td_a + bu_a), 4)
    return res


def run() -> dict[str, Any]:
    t0 = time.perf_counter()
    cases = [
        ("n5_binary_one_way", build_5unit(2, "one_way_asymmetric_leverage"), (1, 1, 1, 1, 1), {0}),
        ("n5_mixed4_one_way", build_5unit(4, "one_way_asymmetric_leverage"), (3, 1, 1, 1, 1), {0}),
        ("n5_binary_reciprocal", build_5unit(2, "reciprocal_cross_arity"), (1, 1, 1, 1, 1), {0}),
        ("n5_mixed4_reciprocal", build_5unit(4, "reciprocal_cross_arity"), (3, 1, 1, 1, 1), {0}),
        ("n6_binary_one_way", build_6unit(2, "one_way_asymmetric_leverage"), (1, 1, 1, 1, 1, 1), {0, 1}),
        ("n6_mixed33_one_way", build_6unit(3, "one_way_asymmetric_leverage"), (2, 2, 1, 1, 1, 1), {0, 1}),
        ("n6_binary_reciprocal", build_6unit(2, "reciprocal_cross_arity"), (1, 1, 1, 1, 1, 1), {0, 1}),
        ("n6_mixed33_reciprocal", build_6unit(3, "reciprocal_cross_arity"), (2, 2, 1, 1, 1, 1), {0, 1}),
    ]
    rows = [eval_case(name, sub, st, cset) for name, sub, st, cset in cases]
    by_name = {r["case"]: r for r in rows}

    headlines = {
        "one_way_all_zero_phi_s": all(
            by_name[k]["IIT_4_0_2026"]["phi_s"] == 0.0 and by_name[k]["ac_asymmetry"] == 1.0
            for k in ("n5_binary_one_way", "n5_mixed4_one_way", "n6_binary_one_way", "n6_mixed33_one_way")
        ),
        "n5_one_way_mc_phi_mixed4_vs_binary": [
            by_name["n5_mixed4_one_way"]["IIT_4_0_2026"]["mc_phi_s"],
            by_name["n5_binary_one_way"]["IIT_4_0_2026"]["mc_phi_s"],
        ],
        "n5_reciprocal_phi_mixed4_vs_binary": [
            by_name["n5_mixed4_reciprocal"]["IIT_4_0_2026"]["phi_s"],
            by_name["n5_binary_reciprocal"]["IIT_4_0_2026"]["phi_s"],
        ],
        "n6_one_way_mc_phi_mixed33_vs_binary": [
            by_name["n6_mixed33_one_way"]["IIT_4_0_2026"]["mc_phi_s"],
            by_name["n6_binary_one_way"]["IIT_4_0_2026"]["mc_phi_s"],
        ],
        "n6_reciprocal_phi_mixed33_vs_binary": [
            by_name["n6_mixed33_reciprocal"]["IIT_4_0_2026"]["phi_s"],
            by_name["n6_binary_reciprocal"]["IIT_4_0_2026"]["phi_s"],
        ],
    }

    return {
        "study": "pyphi2_mixed_arity_action_asymmetry",
        "pyphi_version": pyphi.__version__,
        "headlines": headlines,
        "rows": rows,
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
