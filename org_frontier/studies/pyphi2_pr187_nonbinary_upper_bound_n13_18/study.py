"""Round 35 Track 1: Non-binary / mixed-arity FactoredTPM + mip_search="UPPER_BOUND"
at n = 13..18 on wmayner/pyphi PR #187 (404a74b81).

Tests an untested regime:
1. Differential UPPER_BOUND vs EXACT checks at n = 13, 14 across mixed-arity
   and all-ternary FactoredTPM rings (verifying partition_score_ub >= partition_score_exact).
2. Scaling of mixed-arity and ternary FactoredTPM + UPPER_BOUND at n = 15, 16, 18.
3. Unit-permutation and cyclic ternary state-relabeling invariance under UPPER_BOUND
   at n = 13 (and EXACT cross-check).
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


def build_nonbinary_ring(n: int, alphabet: tuple[int, ...], seed: int):
    rng = np.random.default_rng(seed)
    factors, parents = [], []
    for i in range(n):
        par = sorted({(i - 1) % n, i, (i + 1) % n})
        k_in = tuple(alphabet[p] for p in par)
        k_out = alphabet[i]
        table = np.zeros(k_in + (k_out,), dtype=np.float64)
        ws = [float(rng.uniform(0.7, 1.3)) for _ in par]
        for idx in np.ndindex(k_in):
            sig = sum(w * (2.0 * s / (alphabet[p] - 1) - 1.0) for w, p, s in zip(ws, par, idx))
            if k_out == 2:
                logits = np.array([-0.55 * sig, 0.55 * sig + 0.15])
            else:
                logits = np.array([-0.85 * sig, 0.20, 0.85 * sig + 0.15])
            ex = np.exp(logits - np.max(logits))
            table[idx] = ex / ex.sum()
        factors.append(table)
        parents.append(par)
    return factors, parents


def eval_sia(sub: pyphi.Substrate, st: tuple[int, ...], fm: str, mode: str) -> dict:
    preset = pyphi.iit4_2026 if fm == "IIT_4_0_2026" else pyphi.iit4_2023
    with pyphi.config.override(preset, mip_search=mode):
        t0 = time.perf_counter()
        s = pyphi.System(sub, st).sia()
        dt = time.perf_counter() - t0
    return {
        "phi_s": float(s.phi),
        "normalized_phi": float(s.normalized_phi),
        "partition_score": float(s.partition_score) if s.partition_score is not None else None,
        "mip_search": str(s.mip_search),
        "specified_state": str(s.system_state),
        "specified_state_certified": getattr(s, "specified_state_certified", None),
        "time_s": round(dt, 4),
    }


def main() -> None:
    t0 = time.perf_counter()

    # 1. Differential UPPER_BOUND vs EXACT at n = 13, 14 (20 checks across mixed-arity & all-ternary)
    diff_rows = []
    specs = [
        (13, "mixed_2_3", (3, 3) + (2,) * 9 + (3, 3), 6),
        (13, "all_ternary", (3,) * 13, 4),
        (14, "mixed_2_3", (3, 3) + (2,) * 10 + (3, 3), 6),
        (14, "all_ternary", (3,) * 14, 4),
    ]
    for n, kind, alpha, count in specs:
        for k in range(count):
            seed = 35000 + 100 * n + (0 if kind == "mixed_2_3" else 50) + k
            factors, parents = build_nonbinary_ring(n, alpha, seed)
            sub = pyphi.Substrate.from_factors(factors, parents, alphabet=list(alpha))
            st = tuple(a - 1 for a in alpha)
            ex = eval_sia(sub, st, "IIT_4_0_2026", "EXACT")
            ub = eval_sia(sub, st, "IIT_4_0_2026", "UPPER_BOUND")
            same_state = ex["specified_state"] == ub["specified_state"]
            score_viol = (
                same_state
                and ex["partition_score"] is not None
                and ub["partition_score"] is not None
                and ub["partition_score"] < ex["partition_score"] - 1e-12
            )
            norm_viol = same_state and ub["normalized_phi"] < ex["normalized_phi"] - 1e-12
            rec_ok = (ex["mip_search"] == "EXACT" and ub["mip_search"] == "UPPER_BOUND") if ex["phi_s"] > 0 else True
            row = {
                "n": n,
                "kind": kind,
                "seed": seed,
                "same_state": same_state,
                "phi_exact": ex["phi_s"],
                "phi_ub": ub["phi_s"],
                "score_exact": ex["partition_score"],
                "score_ub": ub["partition_score"],
                "score_violation": score_viol,
                "norm_violation": norm_viol,
                "rec_ok": rec_ok,
                "t_exact_s": ex["time_s"],
                "t_ub_s": ub["time_s"],
                "ub_certified": ub["specified_state_certified"],
            }
            diff_rows.append(row)
            print(
                f"diff n={n} {kind:11s} s={seed} | ex={ex['phi_s']:.5e} ({ex['time_s']}s) "
                f"ub={ub['phi_s']:.5e} ({ub['time_s']}s) viol={score_viol} cert={ub['specified_state_certified']}",
                flush=True,
            )

    # 2. Scaling at n = 15, 16, 18 (mixed-arity & all-ternary under UPPER_BOUND)
    scale_rows = []
    for n, kind, alpha in [
        (15, "mixed_2_3", (3, 3) + (2,) * 11 + (3, 3)),
        (15, "all_ternary", (3,) * 15),
        (16, "mixed_2_3", (3, 3) + (2,) * 12 + (3, 3)),
        (16, "all_ternary", (3,) * 16),
        (18, "mixed_2_3", (3, 3) + (2,) * 14 + (3, 3)),
        (18, "all_ternary", (3,) * 18),
    ]:
        factors, parents = build_nonbinary_ring(n, alpha, 35900 + n)
        sub = pyphi.Substrate.from_factors(factors, parents, alphabet=list(alpha))
        st = tuple(a - 1 for a in alpha)
        res = {fm: eval_sia(sub, st, fm, "UPPER_BOUND") for fm in ("IIT_4_0_2023", "IIT_4_0_2026")}
        scale_rows.append({"n": n, "kind": kind, "state_space": int(np.prod(alpha)), "results": res})
        r26 = res["IIT_4_0_2026"]
        print(
            f"scale n={n} {kind:11s} (|S|={int(np.prod(alpha)):,}) | 2026 phi={r26['phi_s']:.5e} "
            f"mode={r26['mip_search']} cert={r26['specified_state_certified']} ({r26['time_s']}s)",
            flush=True,
        )

    # 3. Invariance checks at n = 13 mixed-arity under EXACT and UPPER_BOUND
    n = 13
    alpha = (3, 3) + (2,) * 9 + (3, 3)
    factors, parents = build_nonbinary_ring(n, alpha, 35000 + 1300)
    st = tuple(a - 1 for a in alpha)
    sub0 = pyphi.Substrate.from_factors(factors, parents, alphabet=list(alpha))

    # Cyclic ternary state relabeling (0 -> 1 -> 2 -> 0)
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

    # Unit permutation
    perm = [11, 2, 0, 9, 12, 4, 7, 1, 6, 10, 3, 5, 8]
    inv = {old: new for new, old in enumerate(perm)}
    p_alpha = [alpha[old] for old in perm]
    p_factors, p_parents = [], []
    for old_i in perm:
        old_par = parents[old_i]
        new_par = [inv[p] for p in old_par]
        order = np.argsort(new_par)
        p_factors.append(np.transpose(factors[old_i], list(order) + [len(old_par)]))
        p_parents.append([new_par[j] for j in order])
    p_st = tuple(st[old] for old in perm)
    sub_p = pyphi.Substrate.from_factors(p_factors, p_parents, alphabet=p_alpha)

    invariance = {}
    for mode in ("EXACT", "UPPER_BOUND"):
        base_r = eval_sia(sub0, st, "IIT_4_0_2026", mode)
        rel_r = eval_sia(sub_r, r_st, "IIT_4_0_2026", mode)
        perm_r = eval_sia(sub_p, p_st, "IIT_4_0_2026", mode)
        invariance[mode] = {
            "base_phi": base_r["phi_s"],
            "relabel_diff": abs(base_r["phi_s"] - rel_r["phi_s"]),
            "perm_diff": abs(base_r["phi_s"] - perm_r["phi_s"]),
        }

    out = {
        "study": "pyphi2_pr187_nonbinary_upper_bound_n13_18",
        "pyphi_version": pyphi.__version__,
        "summary": {
            "n_diff": len(diff_rows),
            "n_nonzero": sum(r["phi_exact"] > 0 for r in diff_rows),
            "n_same_state": sum(r["same_state"] for r in diff_rows),
            "n_score_violations": sum(r["score_violation"] for r in diff_rows),
            "n_norm_violations": sum(r["norm_violation"] for r in diff_rows),
            "n_exact_match": sum(abs(r["phi_exact"] - r["phi_ub"]) <= 1e-12 for r in diff_rows),
            "n_rec_ok": sum(r["rec_ok"] for r in diff_rows),
        },
        "invariance": invariance,
        "elapsed_s": round(time.perf_counter() - t0, 2),
        "diff_rows": diff_rows,
        "scale_rows": scale_rows,
    }
    p = Path(__file__).parent / "results" / "summary.json"
    p.parent.mkdir(exist_ok=True)
    p.write_text(json.dumps(out, indent=2) + "\n")
    print("SUMMARY:", json.dumps(out["summary"]), "INV:", json.dumps(invariance), "elapsed_s:", out["elapsed_s"])


if __name__ == "__main__":
    main()
