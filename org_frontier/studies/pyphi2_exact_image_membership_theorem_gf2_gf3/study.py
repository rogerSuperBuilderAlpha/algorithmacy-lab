#!/usr/bin/env python3
"""Round 40: Exhaustive test of the Exact Image-Membership Theorem
    phi_s(s) > 0  <==>  s in im(M)
across GF(2) binary graphs (n = 4, 5, 6; IIT_4_0_2023 & IIT_4_0_2026; eps = 0.05, 0.15),
GF(3) ternary graphs (n = 4; all 3^4 = 81 states), and nonlinear AND/OR perturbations.
"""

from __future__ import annotations

import itertools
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


def gf_rank(mat: np.ndarray, p: int) -> int:
    A = (np.array(mat, dtype=int) % p).copy()
    rows, cols = A.shape
    r = 0
    for c in range(cols):
        piv = None
        for i in range(r, rows):
            if A[i, c] % p != 0:
                piv = i
                break
        if piv is None:
            continue
        if piv != r:
            A[[r, piv]] = A[[piv, r]]
        inv = pow(int(A[r, c]), p - 2, p)
        A[r] = (A[r] * inv) % p
        for i in range(rows):
            if i != r and A[i, c] != 0:
                A[i] = (A[i] - A[i, c] * A[r]) % p
        r += 1
    return r


def in_image_gf(M: np.ndarray, s: tuple[int, ...], p: int) -> bool:
    """Exact test of whether s lies in the column space im(M) over GF(p)."""
    rM = gf_rank(M, p)
    aug = np.hstack([M % p, np.array(s, dtype=int).reshape(-1, 1) % p])
    return gf_rank(aug, p) == rM


def is_strongly_connected(A: np.ndarray) -> bool:
    n = A.shape[0]
    adj = [[i for i in range(n) if A[i, j] != 0] for j in range(n)]
    radj = [[j for j in range(n) if A[i, j] != 0] for i in range(n)]
    for g in (adj, radj):
        seen = {0}
        stack = [0]
        while stack:
            v = stack.pop()
            for w in g[v]:
                if w not in seen:
                    seen.add(w)
                    stack.append(w)
        if len(seen) != n:
            return False
    return True


def build_binary_xor_substrate(M: np.ndarray, eps: float) -> pyphi.Substrate:
    """Exact noiseless-jitter-free noisy-XOR FactoredTPM from GF(2) matrix M."""
    n = M.shape[0]
    factors, parents = [], []
    for i in range(n):
        pars = [j for j in range(n) if M[i, j] % 2 != 0]
        shape = (2,) * len(pars)
        p_on = np.empty(shape, dtype=np.float64)
        for idx in np.ndindex(*shape):
            p_on[idx] = (1.0 - eps) if (sum(idx) % 2 == 1) else eps
        factors.append(np.stack([1.0 - p_on, p_on], axis=-1))
        parents.append(pars)
    return pyphi.Substrate.from_factors(factors, parents)


def build_ternary_mod3_substrate(M: np.ndarray, eps: float) -> pyphi.Substrate:
    n = M.shape[0]
    factors, parents = [], []
    for i in range(n):
        pars = [j for j in range(n) if M[i, j] % 3 != 0]
        weights = [int(M[i, j] % 3) for j in pars]
        shape = (3,) * len(pars) + (3,)
        tpm = np.full(shape, eps / 2.0, dtype=np.float64)
        for idx in np.ndindex(*((3,) * len(pars))):
            target = sum(w * x for w, x in zip(weights, idx)) % 3
            tpm[idx + (target,)] = 1.0 - eps
        factors.append(tpm)
        parents.append(pars)
    return pyphi.Substrate.from_factors(factors, parents)


def build_nonlinear_perturbed_substrate(
    M: np.ndarray,
    eps: float,
    alpha: float,
    nl_type: str,
    units: tuple[int, ...],
) -> pyphi.Substrate:
    """Blend noisy-XOR with nonlinear AND or OR on specified units: p_on = (1-alpha)*p_xor + alpha*p_nl."""
    n = M.shape[0]
    factors, parents = [], []
    for i in range(n):
        pars = [j for j in range(n) if M[i, j] % 2 != 0]
        shape = (2,) * len(pars)
        p_on = np.empty(shape, dtype=np.float64)
        for idx in np.ndindex(*shape):
            p_xor = (1.0 - eps) if (sum(idx) % 2 == 1) else eps
            if i in units:
                if nl_type == "AND":
                    nl_bit = 1 if all(b == 1 for b in idx) else 0
                elif nl_type == "OR":
                    nl_bit = 1 if any(b == 1 for b in idx) else 0
                else:
                    raise ValueError(nl_type)
                p_nl = (1.0 - eps) if nl_bit == 1 else eps
                p_on[idx] = (1.0 - alpha) * p_xor + alpha * p_nl
            else:
                p_on[idx] = p_xor
        factors.append(np.stack([1.0 - p_on, p_on], axis=-1))
        parents.append(pars)
    return pyphi.Substrate.from_factors(factors, parents)


def sample_singular_sc_graphs(n: int, p: int, target_count: int, seed: int) -> list[np.ndarray]:
    rng = np.random.default_rng(seed)
    found: list[np.ndarray] = []
    seen: set[bytes] = set()
    attempts = 0
    while len(found) < target_count and attempts < 50000:
        attempts += 1
        M = np.zeros((n, n), dtype=int)
        # Ensure at least a cycle + random extra entries for strong connectivity & sparsity
        for i in range(n):
            M[i, (i - 1) % n] = int(rng.integers(1, p))
            M[i, i] = int(rng.integers(1, p))
            extra = int(rng.integers(0, min(3, n - 1)))
            cand = [j for j in range(n) if M[i, j] == 0]
            for j in rng.choice(cand, size=extra, replace=False):
                M[i, int(j)] = int(rng.integers(1, p))
        rk = gf_rank(M, p)
        nu = n - rk
        if nu >= 1 and is_strongly_connected(M):
            key = M.tobytes()
            if key not in seen:
                seen.add(key)
                found.append(M)
    return found


def eval_sia_with_ce(sub: pyphi.Substrate, state: tuple[int, ...], formalism: Any) -> tuple[float, float, float]:
    with pyphi.config.override(formalism, mip_search="EXACT"):
        sia = pyphi.System(sub, state).sia()
    phi = float(sia.phi)
    # Extract cause & effect intrinsic information / phi
    c_val = float(sia.cause.phi) if sia.cause is not None and hasattr(sia.cause, "phi") else 0.0
    e_val = float(sia.effect.phi) if sia.effect is not None and hasattr(sia.effect, "phi") else 0.0
    if sia.cause is None and sia.system_state is not None:
        c_val = float(getattr(sia.system_state.cause, "intrinsic_information", 0.0))
    if sia.effect is None and sia.system_state is not None:
        e_val = float(getattr(sia.system_state.effect, "intrinsic_information", 0.0))
    return phi, c_val, e_val


def main() -> None:
    t0 = time.perf_counter()

    # =========================================================================
    # H1: Binary GF(2) exhaustive test across 24 strongly connected singular graphs
    # =========================================================================
    bin_graphs: list[tuple[int, np.ndarray]] = []
    for n, seed in ((4, 4004), (5, 4005), (6, 4006)):
        gs = sample_singular_sc_graphs(n, p=2, target_count=8, seed=seed)
        # Ensure we include at least one nullity=2 (e.g., 6-ring) at n=6
        if n == 6:
            ring6 = np.zeros((6, 6), dtype=int)
            for i in range(6):
                ring6[i, (i - 1) % 6] = 1
                ring6[i, i] = 1
                ring6[i, (i + 1) % 6] = 1
            gs[-1] = ring6
        for M in gs:
            bin_graphs.append((n, M))

    h1_results: dict[str, Any] = {}
    for fm_name, fm in (("IIT_4_0_2023", pyphi.iit4_2023), ("IIT_4_0_2026", pyphi.iit4_2026)):
        for eps in (0.05, 0.15):
            key = f"{fm_name}_eps{eps}"
            cm_im = {"TP": 0, "FP": 0, "TN": 0, "FN": 0}
            cm_nz = {"TP": 0, "FP": 0, "TN": 0, "FN": 0}
            in_im_c, in_im_e, out_im_c, out_im_e = [], [], [], []
            exceptions = []
            nullities = {}
            for gid, (n, M) in enumerate(bin_graphs):
                nu = n - gf_rank(M, 2)
                nullities[str(nu)] = nullities.get(str(nu), 0) + 1
                sub = build_binary_xor_substrate(M, eps)
                for s in itertools.product((0, 1), repeat=n):
                    phi, cv, ev = eval_sia_with_ce(sub, s, fm)
                    pos = phi > 1e-12
                    in_im = in_image_gf(M, s, 2)
                    ms_nz = bool(np.any((M @ np.array(s)) % 2 != 0))
                    if in_im:
                        in_im_c.append(cv)
                        in_im_e.append(ev)
                    else:
                        out_im_c.append(cv)
                        out_im_e.append(ev)
                    if in_im and pos:
                        cm_im["TP"] += 1
                    elif not in_im and pos:
                        cm_im["FP"] += 1
                        if len(exceptions) < 10:
                            exceptions.append({"gid": gid, "n": n, "nu": nu, "s": list(s), "phi": phi, "type": "FP"})
                    elif not in_im and not pos:
                        cm_im["TN"] += 1
                    else:
                        cm_im["FN"] += 1
                        if len(exceptions) < 10:
                            exceptions.append({"gid": gid, "n": n, "nu": nu, "s": list(s), "phi": phi, "type": "FN"})

                    if ms_nz and pos:
                        cm_nz["TP"] += 1
                    elif not ms_nz and pos:
                        cm_nz["FP"] += 1
                    elif not ms_nz and not pos:
                        cm_nz["TN"] += 1
                    else:
                        cm_nz["FN"] += 1

            tot = sum(cm_im.values())
            acc_im = (cm_im["TP"] + cm_im["TN"]) / tot
            acc_nz = (cm_nz["TP"] + cm_nz["TN"]) / tot
            h1_results[key] = {
                "total_states": tot,
                "nullity_dist": nullities,
                "confusion_im_M": cm_im,
                "accuracy_im_M": round(acc_im, 6),
                "confusion_Ms_nonzero": cm_nz,
                "accuracy_Ms_nonzero": round(acc_nz, 6),
                "in_im_mean_cause": round(float(np.mean(in_im_c)), 6),
                "in_im_mean_effect": round(float(np.mean(in_im_e)), 6),
                "out_im_mean_cause": round(float(np.mean(out_im_c)), 6),
                "out_im_mean_effect": round(float(np.mean(out_im_e)), 6),
                "sample_exceptions": exceptions,
            }
            print(
                f"[H1 {key:22s}] im(M)={cm_im} acc={acc_im:.4f} | Ms!=0 acc={acc_nz:.4f} | "
                f"in(c={np.mean(in_im_c):.3f},e={np.mean(in_im_e):.3f}) out(c={np.mean(out_im_c):.3f},e={np.mean(out_im_e):.3f})",
                flush=True,
            )

    # =========================================================================
    # H2: Ternary GF(3) exhaustive test across 12 strongly connected singular graphs (n=4, 81 states each)
    # =========================================================================
    ter_graphs = sample_singular_sc_graphs(4, p=3, target_count=12, seed=4033)
    cm_t = {"TP": 0, "FP": 0, "TN": 0, "FN": 0}
    t_in_c, t_in_e, t_out_c, t_out_e = [], [], [], []
    t_nullities: dict[str, int] = {}
    t_excs = []
    for gid, M in enumerate(ter_graphs):
        nu = 4 - gf_rank(M, 3)
        t_nullities[str(nu)] = t_nullities.get(str(nu), 0) + 1
        sub = build_ternary_mod3_substrate(M, eps=0.15)
        for s in itertools.product((0, 1, 2), repeat=4):
            phi, cv, ev = eval_sia_with_ce(sub, s, pyphi.iit4_2026)
            pos = phi > 1e-12
            in_im = in_image_gf(M, s, 3)
            if in_im:
                t_in_c.append(cv)
                t_in_e.append(ev)
            else:
                t_out_c.append(cv)
                t_out_e.append(ev)
            if in_im and pos:
                cm_t["TP"] += 1
            elif not in_im and pos:
                cm_t["FP"] += 1
                if len(t_excs) < 10:
                    t_excs.append({"gid": gid, "nu": nu, "s": list(s), "phi": phi, "type": "FP"})
            elif not in_im and not pos:
                cm_t["TN"] += 1
            else:
                cm_t["FN"] += 1
                if len(t_excs) < 10:
                    t_excs.append({"gid": gid, "nu": nu, "s": list(s), "phi": phi, "type": "FN"})

    tot_t = sum(cm_t.values())
    acc_t = (cm_t["TP"] + cm_t["TN"]) / tot_t
    h2_result = {
        "n_graphs": len(ter_graphs),
        "total_states": tot_t,
        "nullity_dist": t_nullities,
        "confusion_im_M": cm_t,
        "accuracy_im_M": round(acc_t, 6),
        "in_im_mean_cause": round(float(np.mean(t_in_c)), 6),
        "in_im_mean_effect": round(float(np.mean(t_in_e)), 6),
        "out_im_mean_cause": round(float(np.mean(t_out_c)), 6),
        "out_im_mean_effect": round(float(np.mean(t_out_e)), 6),
        "sample_exceptions": t_excs,
    }
    print(
        f"[H2 GF(3) n=4 x12] im(M)={cm_t} acc={acc_t:.4f} | "
        f"in(c={np.mean(t_in_c):.3f},e={np.mean(t_in_e):.3f}) out(c={np.mean(t_out_c):.3f},e={np.mean(t_out_e):.3f})",
        flush=True,
    )

    # =========================================================================
    # H3: Nonlinear AND / OR perturbation on singular n=6 ring (nullity = 2)
    # =========================================================================
    ring6 = np.zeros((6, 6), dtype=int)
    for i in range(6):
        ring6[i, (i - 1) % 6] = 1
        ring6[i, i] = 1
        ring6[i, (i + 1) % 6] = 1
    all_s6 = list(itertools.product((0, 1), repeat=6))
    im_flags = [in_image_gf(ring6, s, 2) for s in all_s6]

    h3_rows = []
    for nl_type in ("AND", "OR"):
        for units in ((0,), (0, 1)):
            for alpha in (0.0, 0.1, 0.25, 0.5, 1.0):
                sub = build_nonlinear_perturbed_substrate(ring6, eps=0.15, alpha=alpha, nl_type=nl_type, units=units)
                in_pos, out_pos = 0, 0
                in_phis, out_phis = [], []
                for s, in_im in zip(all_s6, im_flags):
                    phi, _, _ = eval_sia_with_ce(sub, s, pyphi.iit4_2026)
                    if in_im:
                        in_phis.append(phi)
                        if phi > 1e-12:
                            in_pos += 1
                    else:
                        out_phis.append(phi)
                        if phi > 1e-12:
                            out_pos += 1
                row = {
                    "nl_type": nl_type,
                    "units": list(units),
                    "alpha": alpha,
                    "in_im_pos": in_pos,
                    "in_im_total": len(in_phis),
                    "out_im_pos": out_pos,
                    "out_im_total": len(out_phis),
                    "total_pos": in_pos + out_pos,
                    "in_im_mean_phi": round(float(np.mean(in_phis)), 6),
                    "out_im_mean_phi": round(float(np.mean(out_phis)), 6),
                }
                h3_rows.append(row)
                print(
                    f"[H3 {nl_type:3s} u={str(list(units)):6s} a={alpha:4.2f}] "
                    f"in_im={in_pos:2d}/{len(in_phis)} out_im={out_pos:2d}/{len(out_phis)} "
                    f"tot={in_pos+out_pos:2d}/64 (in_phi={row['in_im_mean_phi']:.4f}, out_phi={row['out_im_mean_phi']:.4f})",
                    flush=True,
                )

    out = {
        "pyphi_version": pyphi.__version__,
        "elapsed_s": round(time.perf_counter() - t0, 3),
        "H1_binary_gf2": h1_results,
        "H2_ternary_gf3": h2_result,
        "H3_nonlinear_perturbation": h3_rows,
    }
    out_path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).parent / "results" / "summary.json"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(out, indent=2) + "\n", encoding="utf-8")
    print(f"DONE elapsed_s={out['elapsed_s']}")


if __name__ == "__main__":
    main()
