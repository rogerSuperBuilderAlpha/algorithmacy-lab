"""5-Node Möbius Cooptation Architecture under PyPhi 2.0 (IIT 4.0 2023 vs 2026, n = 5)."""
from __future__ import annotations

import json
import sys
import time
from pathlib import Path

import numpy as np
import pyphi

REGIMES = ("threat_and", "blackmail_asym", "inspiration_maj", "reason_xor")
NOISES = (0.0, 0.05, 0.10, 0.20, 0.35)
FORMALISMS = ("IIT_4_0_2023", "IIT_4_0_2026")
INPUTS = (
    (2, 3),     # 0: P <- (M, W)
    (0, 2),     # 1: A <- (P, M)
    (0, 1, 4),  # 2: M <- (P, A, R)
    (1, 2, 4),  # 3: W <- (A, M, R)
    (0, 3),     # 4: R <- (P, W)
)


def gate_bit(regime: str, vals: tuple[int, ...]) -> int:
    if regime == "threat_and":
        return int(all(vals))
    if regime == "blackmail_asym":
        if len(vals) == 2:
            return int(vals[0] == 1 and vals[1] == 0)
        return int((vals[0] == 1 and vals[1] == 1) or (vals[0] == 1 and vals[2] == 0))
    if regime == "inspiration_maj":
        return int(sum(vals) * 2 >= len(vals))
    if regime == "reason_xor":
        return int(sum(vals) % 2 == 1)
    raise ValueError(regime)


def build_tpm(regime: str, eps: float) -> np.ndarray:
    tpm = np.zeros((32, 5), dtype=float)
    for idx in range(32):
        s = pyphi.convert.le_index2state(idx, 5)
        for u in range(5):
            vals = tuple(s[i] for i in INPUTS[u])
            b = gate_bit(regime, vals)
            tpm[idx, u] = (1.0 - eps) * b + eps * (1 - b)
    return tpm


def permute_tpm(tpm: np.ndarray, perm: tuple[int, ...]) -> np.ndarray:
    n = len(perm)
    inv = [0] * n
    for ni, oi in enumerate(perm):
        inv[oi] = ni
    out = np.zeros_like(tpm)
    for idx in range(2**n):
        st = pyphi.convert.le_index2state(idx, n)
        old_st = tuple(st[inv[k]] for k in range(n))
        old_idx = pyphi.convert.state2le_index(old_st)
        for nj in range(n):
            out[idx, nj] = tpm[old_idx, perm[nj]]
    return out


def flip_tpm(tpm: np.ndarray, unit: int) -> np.ndarray:
    n = tpm.shape[1]
    out = np.zeros_like(tpm)
    for idx in range(2**n):
        s = list(pyphi.convert.le_index2state(idx, n))
        s[unit] = 1 - s[unit]
        old_idx = pyphi.convert.state2le_index(tuple(s))
        row = tpm[old_idx].copy()
        row[unit] = 1.0 - row[unit]
        out[idx] = row
    return out


def safe_phi_s(sub: pyphi.Substrate, state: tuple[int, ...], formalism: str) -> tuple[float, bool, str]:
    try:
        sia = pyphi.analyze(sub, state, formalism=formalism, compute="sia", parallel=False, progress=False)
        reasons = getattr(sia, "reasons", None)
        return float(sia.phi), True, repr(reasons)
    except Exception as exc:
        if "Unreachable" in type(exc).__name__:
            return 0.0, False, "UNREACHABLE"
        raise


def run(out_path: Path | None = None) -> dict:
    t0 = time.time()
    grid = []
    h1_max_eps0_2026 = 0.0
    h3_violations = 0
    perm_checks = 0
    perm_failures = []
    relabel_checks = 0
    relabel_failures = []

    for regime in REGIMES:
        for eps in NOISES:
            tpm = build_tpm(regime, eps)
            sub = pyphi.Substrate(tpm)
            row = {"regime": regime, "eps": eps}
            for form in FORMALISMS:
                phis = []
                n_reach = 0
                for idx in range(32):
                    st = pyphi.convert.le_index2state(idx, 5)
                    val, ok, _ = safe_phi_s(sub, st, form)
                    phis.append(val)
                    if ok:
                        n_reach += 1
                mean_p = float(np.mean(phis))
                max_p = float(np.max(phis))
                row[form] = {"mean_phi_s": round(mean_p, 6), "max_phi_s": round(max_p, 6), "n_reachable": n_reach}
                if eps == 0.0 and form == "IIT_4_0_2026":
                    h1_max_eps0_2026 = max(h1_max_eps0_2026, mean_p)
            if row["IIT_4_0_2026"]["mean_phi_s"] > row["IIT_4_0_2023"]["mean_phi_s"] + 1e-6:
                h3_violations += 1
            grid.append(row)

            # Invariance audit at eps = 0.05 on 8 spread states per regime (64 checks total)
            if eps == 0.05:
                perm = (2, 0, 4, 1, 3)
                sub_p = pyphi.Substrate(permute_tpm(tpm, perm))
                sub_f = pyphi.Substrate(flip_tpm(tpm, 0))
                sample_indices = (0, 3, 7, 11, 15, 21, 27, 31)
                for form in FORMALISMS:
                    for idx in sample_indices:
                        st = pyphi.convert.le_index2state(idx, 5)
                        p0, _, r0 = safe_phi_s(sub, st, form)
                        st_p = tuple(st[perm[i]] for i in range(5))
                        pp, _, rp = safe_phi_s(sub_p, st_p, form)
                        perm_checks += 1
                        if abs(p0 - pp) > 1e-6:
                            perm_failures.append({"regime": regime, "form": form, "state": st, "p0": p0, "pp": pp, "r0": r0, "rp": rp})
                        st_f = (1 - st[0],) + st[1:]
                        pf, _, rf = safe_phi_s(sub_f, st_f, form)
                        relabel_checks += 1
                        if abs(p0 - pf) > 1e-6:
                            relabel_failures.append({"regime": regime, "form": form, "state": st, "p0": p0, "pf": pf, "r0": r0, "rf": rf})

    summary = {
        "pyphi_version": pyphi.__version__,
        "elapsed_sec": round(time.time() - t0, 2),
        "n_networks": len(grid),
        "grid": grid,
        "h1_max_eps0_2026": round(h1_max_eps0_2026, 6),
        "h3_violations": h3_violations,
        "perm_checks": perm_checks,
        "perm_failures": perm_failures,
        "relabel_checks": relabel_checks,
        "relabel_failures": relabel_failures,
    }
    if out_path is None:
        out_path = Path(__file__).parent / "results" / "summary.json"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(summary, indent=2) + "\n")
    print(f"Done in {summary['elapsed_sec']}s ({summary['pyphi_version']}), {summary['n_networks']} networks")
    print("At eps=0.10 mean_phi_s:")
    for r in grid:
        if r["eps"] == 0.10:
            print(f"  {r['regime']:18s} 2023={r['IIT_4_0_2023']['mean_phi_s']:.6f}  2026={r['IIT_4_0_2026']['mean_phi_s']:.6f}")
    print(f"H1 max eps=0 (2026): {summary['h1_max_eps0_2026']:.6f}, H3 viol: {h3_violations}")
    print(f"Invariance: perm={len(perm_failures)}/{perm_checks}, relabel={len(relabel_failures)}/{relabel_checks}")
    for rf in relabel_failures[:6]:
        print("  RELABEL FAIL:", rf)
    return summary


if __name__ == "__main__":
    out = Path(sys.argv[1]) if len(sys.argv) > 1 else None
    run(out)
