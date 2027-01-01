"""Round 34 Study B: Mixed-arity / non-binary organizational governance at
n = 8, 9, 10 using FactoredTPM under EXACT search on PR #187 (404a74b81).

Compares binary vs ternary governance units ({0: exit/ignore, 1: comply/flag,
2: voice/sanction}) under IIT_4_0_2023 and IIT_4_0_2026, and checks unit-
permutation and cyclic ternary state-relabeling invariance.
"""
from __future__ import annotations

import json
import os
import time
from pathlib import Path

os.environ.setdefault("PYPHI_WELCOME_OFF", "1")
import numpy as np
import pyphi

pyphi.config.progress_bars = False


def build_mixed_gov(n: int, alphabet: tuple[int, ...], seed: int = 340):
    rng = np.random.default_rng(seed + n)
    factors, parents = [], []
    for i in range(n):
        # Sparse bidirectional ring + cross-tier bridge (degree 3)
        par = sorted({(i - 1) % n, i, (i + 1) % n})
        k_in = tuple(alphabet[p] for p in par)
        k_out = alphabet[i]
        table = np.zeros(k_in + (k_out,), dtype=np.float64)
        ws = [float(rng.uniform(0.6, 1.1)) for _ in par]
        for idx in np.ndindex(k_in):
            # Map each parent state s in {0..a-1} to centered signal in [-1, +1]
            sig = sum(w * (2.0 * s / (alphabet[p] - 1) - 1.0) for w, p, s in zip(ws, par, idx))
            if k_out == 2:
                logits = np.array([-0.5 * sig, 0.5 * sig + 0.15])
            else:
                # 3-state ordinal governance response: 0 (exit), 1 (comply), 2 (voice)
                logits = np.array([-0.8 * sig, 0.25, 0.8 * sig + 0.1])
            ex = np.exp(logits - np.max(logits))
            table[idx] = ex / ex.sum()
        factors.append(table)
        parents.append(par)
    return factors, parents


def eval_exact(sub: pyphi.Substrate, st: tuple[int, ...], fm: str) -> dict:
    preset = pyphi.iit4_2026 if fm == "IIT_4_0_2026" else pyphi.iit4_2023
    with pyphi.config.override(preset, mip_search="EXACT"):
        t0 = time.perf_counter()
        s = pyphi.System(sub, st).sia()
        dt = time.perf_counter() - t0
    return {
        "phi_s": float(s.phi),
        "normalized_phi": float(s.normalized_phi),
        "mip_search": str(s.mip_search),
        "time_s": round(dt, 4),
    }


def invariance_checks() -> dict:
    n = 8
    alpha = (2, 2, 2, 2, 2, 2, 3, 3)
    factors, parents = build_mixed_gov(n, alpha, seed=340)
    st = (1, 1, 1, 1, 1, 1, 2, 2)
    sub0 = pyphi.Substrate.from_factors(factors, parents, alphabet=list(alpha))
    ref = {fm: eval_exact(sub0, st, fm) for fm in ("IIT_4_0_2023", "IIT_4_0_2026")}

    # 1. Unit-permutation invariance
    perm = [3, 6, 0, 7, 2, 4, 1, 5]  # new_idx -> old_idx
    inv = {old: new for new, old in enumerate(perm)}
    p_alpha = [alpha[old] for old in perm]
    p_factors, p_parents = [], []
    for new_i, old_i in enumerate(perm):
        old_par = parents[old_i]
        new_par = [inv[p] for p in old_par]
        order = np.argsort(new_par)
        sorted_par = [new_par[j] for j in order]
        axes = list(order) + [len(old_par)]
        p_factors.append(np.transpose(factors[old_i], axes))
        p_parents.append(sorted_par)
    p_st = tuple(st[old] for old in perm)
    sub_p = pyphi.Substrate.from_factors(p_factors, p_parents, alphabet=p_alpha)
    got_p = {fm: eval_exact(sub_p, p_st, fm) for fm in ("IIT_4_0_2023", "IIT_4_0_2026")}
    perm_max_diff = max(
        max(abs(ref[fm]["phi_s"] - got_p[fm]["phi_s"]), abs(ref[fm]["normalized_phi"] - got_p[fm]["normalized_phi"]))
        for fm in ("IIT_4_0_2023", "IIT_4_0_2026")
    )

    # 2. Cyclic state-relabeling (0->1->2->0) on ternary units (6, 7)
    r_factors = []
    for i, (fac, par) in enumerate(zip(factors, parents)):
        arr = fac.copy()
        for ax, p in enumerate(par):
            if alpha[p] == 3:
                arr = np.roll(arr, 1, axis=ax)
        if alpha[i] == 3:
            arr = np.roll(arr, 1, axis=-1)
        r_factors.append(arr)
    r_st = tuple((s + 1) % 3 if a == 3 else s for s, a in zip(st, alpha))
    sub_r = pyphi.Substrate.from_factors(r_factors, parents, alphabet=list(alpha))
    got_r = {fm: eval_exact(sub_r, r_st, fm) for fm in ("IIT_4_0_2023", "IIT_4_0_2026")}
    relabel_max_diff = max(
        max(abs(ref[fm]["phi_s"] - got_r[fm]["phi_s"]), abs(ref[fm]["normalized_phi"] - got_r[fm]["normalized_phi"]))
        for fm in ("IIT_4_0_2023", "IIT_4_0_2026")
    )

    return {
        "perm_max_diff": perm_max_diff,
        "relabel_max_diff": relabel_max_diff,
        "perm_invariant": perm_max_diff < 1e-12,
        "relabel_invariant": relabel_max_diff < 1e-12,
    }


def main() -> None:
    t0 = time.perf_counter()
    formalisms = ["IIT_4_0_2023", "IIT_4_0_2026"]
    rows = []
    for n in (8, 9, 10):
        configs = [
            ("all_binary", (2,) * n),
            ("ternary_auditor", (2,) * (n - 2) + (3, 3)),
            ("ternary_cohort_and_auditor", (2, 2, 3, 3) + (2,) * (n - 6) + (3, 3)),
        ]
        for label, alpha in configs:
            factors, parents = build_mixed_gov(n, alpha)
            sub = pyphi.Substrate.from_factors(factors, parents, alphabet=list(alpha))
            st = tuple(a - 1 for a in alpha)
            res = {fm: eval_exact(sub, st, fm) for fm in formalisms}
            rows.append({"n": n, "arch": label, "alphabet": list(alpha), "results": res})
            r23, r26 = res["IIT_4_0_2023"], res["IIT_4_0_2026"]
            print(f"n={n:2d} {label:26s} | 2023 phi={r23['phi_s']:.5f} ({r23['time_s']}s) | 2026 phi={r26['phi_s']:.5f} ({r26['time_s']}s)", flush=True)

    inv = invariance_checks()
    h_b1 = all(
        r["results"][fm]["phi_s"] > 0.0 and r["results"][fm]["mip_search"] == "EXACT"
        for r in rows
        for fm in formalisms
    )
    out = {
        "study": "pyphi2_mixed_arity_governance_n8_10",
        "pyphi_version": pyphi.__version__,
        "hypotheses": {
            "H_B1_all_exact_and_positive": h_b1,
            "H_B2_unit_permutation_invariant": inv["perm_invariant"],
            "H_B3_cyclic_state_relabel_invariant": inv["relabel_invariant"],
        },
        "invariance": inv,
        "elapsed_s": round(time.perf_counter() - t0, 2),
        "rows": rows,
    }
    p = Path(__file__).parent / "results" / "summary.json"
    p.parent.mkdir(exist_ok=True)
    p.write_text(json.dumps(out, indent=2) + "\n")
    print("HYPOTHESES B:", json.dumps(out["hypotheses"]), "inv:", json.dumps(inv), "elapsed_s:", out["elapsed_s"])


if __name__ == "__main__":
    main()
