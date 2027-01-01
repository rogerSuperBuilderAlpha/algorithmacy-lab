"""PyPhi 2.0 study: Mobius-form cooptation boundary crossing (n = 6)."""

from __future__ import annotations

import json
import sys
import time
import tracemalloc
from pathlib import Path

import numpy as np
import pyphi

TWISTS = [0.0, 0.25, 0.5, 0.75, 1.0]
MODES = ["threat", "blackmail", "inspiration", "reason"]
FORMALISMS = ["IIT_4_0_2023", "IIT_4_0_2026"]
EPS = 0.08
STATES = [
    (0, 0, 0, 0, 0, 0),
    (1, 0, 0, 1, 0, 1),
    (0, 1, 1, 0, 1, 0),
    (1, 1, 0, 0, 1, 1),
    (0, 0, 1, 1, 0, 1),
    (1, 0, 1, 0, 1, 0),
    (0, 1, 0, 1, 1, 1),
    (1, 1, 1, 1, 1, 1),
]


def _gate(mode: str, a: int, b: int, c: int) -> int:
    if mode == "threat":
        return a & b & c
    if mode == "blackmail":
        return a & (b | c)
    if mode == "inspiration":
        return 1 if (a + b + c) >= 2 else 0
    if mode == "reason":
        return (a + b + c) % 2
    raise ValueError(mode)


def build_mobius_tpm(mode: str, twist: float, eps: float = EPS) -> np.ndarray:
    """Build 6-unit Mobius-boundary TPM.

    Half 1: {0, 1, 2} (P0, P1, B0). Half 2: {3, 4, 5} (B1, A0, A1).
    At twist=0, each half is self-contained. As twist -> 1, B0 couples to A1 (5)
    and B1 couples to P0 (0), creating a twisted global loop.
    """
    n = 6
    tpm = np.zeros((1 << n, n), dtype=float)
    for s in range(1 << n):
        b = [(s >> u) & 1 for u in range(n)]
        # Local 3-unit rules within each half
        loc = [
            _gate(mode, b[0], b[1], b[2]),
            _gate(mode, b[1], b[2], b[0]),
            _gate(mode, b[2], b[0], b[1]),
            _gate(mode, b[3], b[4], b[5]),
            _gate(mode, b[4], b[5], b[3]),
            _gate(mode, b[5], b[3], b[4]),
        ]
        # Mobius-twisted rules for boundary units B0 (2) and B1 (3)
        tw_b0 = _gate(mode, b[0], b[2], b[5])  # P0, B0, A1
        tw_b1 = _gate(mode, b[3], b[4], b[0])  # B1, A0, P0
        tw_p0 = _gate(mode, b[0], b[1], b[3])  # P0, P1, B1
        tw_a1 = _gate(mode, b[4], b[5], b[2])  # A0, A1, B0

        for u in range(n):
            p_loc = (1.0 - eps) if loc[u] == 1 else eps
            if u == 0:
                p_tw = (1.0 - eps) if tw_p0 == 1 else eps
                tpm[s, u] = (1.0 - twist) * p_loc + twist * p_tw
            elif u == 2:
                p_tw = (1.0 - eps) if tw_b0 == 1 else eps
                tpm[s, u] = (1.0 - twist) * p_loc + twist * p_tw
            elif u == 3:
                p_tw = (1.0 - eps) if tw_b1 == 1 else eps
                tpm[s, u] = (1.0 - twist) * p_loc + twist * p_tw
            elif u == 5:
                p_tw = (1.0 - eps) if tw_a1 == 1 else eps
                tpm[s, u] = (1.0 - twist) * p_loc + twist * p_tw
            else:
                tpm[s, u] = p_loc
    return tpm


def permute_tpm(tpm: np.ndarray, perm: tuple[int, ...]) -> np.ndarray:
    n = len(perm)
    out = np.zeros_like(tpm)
    for s_new in range(1 << n):
        bits_new = [(s_new >> i) & 1 for i in range(n)]
        bits_old = [0] * n
        for i, p in enumerate(perm):
            bits_old[p] = bits_new[i]
        s_old = sum(bits_old[i] << i for i in range(n))
        for i, p in enumerate(perm):
            out[s_new, i] = tpm[s_old, p]
    return out


def relabel_tpm(tpm: np.ndarray, mask: tuple[int, ...]) -> np.ndarray:
    n = len(mask)
    out = np.zeros_like(tpm)
    flip = sum(mask[i] << i for i in range(n))
    for s_new in range(1 << n):
        s_old = s_new ^ flip
        for i in range(n):
            p = tpm[s_old, i]
            out[s_new, i] = (1.0 - p) if mask[i] else p
    return out


def run_study(out_path: Path) -> dict:
    tracemalloc.start()
    t0 = time.perf_counter()

    grid = []
    summary = {}
    for mode in MODES:
        summary[mode] = {}
        for tw in TWISTS:
            tpm = build_mobius_tpm(mode, tw)
            sub = pyphi.Substrate(tpm)
            summary[mode][str(tw)] = {}
            for form in FORMALISMS:
                preset = pyphi.iit4_2023 if form == "IIT_4_0_2023" else pyphi.iit4_2026
                phis = []
                with pyphi.config.override(**preset, progress_bars=False):
                    n_unres = 0
                    for st in STATES:
                        try:
                            phi_s = float(pyphi.System(sub, st).sia().phi)
                            phis.append(phi_s)
                            status = "ok"
                        except pyphi.exceptions.UnresolvedCompositionError:
                            phi_s = None
                            n_unres += 1
                            status = "unresolved_composition"
                        grid.append(
                            {
                                "mode": mode,
                                "twist": tw,
                                "formalism": form,
                                "state": list(st),
                                "phi_s": phi_s,
                                "status": status,
                            }
                        )
                summary[mode][str(tw)][form] = {
                    "mean_phi_s": float(np.mean(phis)) if phis else None,
                    "max_phi_s": float(np.max(phis)) if phis else None,
                    "n_resolved": len(phis),
                    "n_unresolved": n_unres,
                    "n_positive": int(sum(1 for x in phis if x > 1e-12)),
                }

    # 16 invariance checks
    inv_errors = []
    perm = (3, 4, 5, 0, 1, 2)
    mask = (1, 0, 1, 0, 1, 0)
    for mode in MODES:
        tpm = build_mobius_tpm(mode, 1.0)
        st = (1, 0, 1, 0, 1, 0)
        sub = pyphi.Substrate(tpm)
        sub_p = pyphi.Substrate(permute_tpm(tpm, perm))
        st_p = tuple(st[p] for p in perm)
        sub_r = pyphi.Substrate(relabel_tpm(tpm, mask))
        st_r = tuple(st[i] ^ mask[i] for i in range(6))
        for form in FORMALISMS:
            preset = pyphi.iit4_2023 if form == "IIT_4_0_2023" else pyphi.iit4_2026
            try:
                with pyphi.config.override(**preset, progress_bars=False):
                    p0 = float(pyphi.System(sub, st).sia().phi)
                    pp = float(pyphi.System(sub_p, st_p).sia().phi)
                    pr = float(pyphi.System(sub_r, st_r).sia().phi)
                inv_errors.append(abs(p0 - pp))
                inv_errors.append(abs(p0 - pr))
            except pyphi.exceptions.UnresolvedCompositionError:
                pass

    elapsed = round(time.perf_counter() - t0, 3)
    _, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()

    result = {
        "study": "pyphi2_mobius_cooptation_n6",
        "pyphi_version": getattr(pyphi, "__version__", "unknown"),
        "elapsed_s": elapsed,
        "peak_memory_mb": round(peak / (1024 * 1024), 3),
        "n_evaluations": len(grid),
        "n_invariance": len(inv_errors),
        "max_invariance_err": float(max(inv_errors)) if inv_errors else 0.0,
        "n_invariance_failures": int(sum(1 for e in inv_errors if e > 1e-12)),
        "summary": summary,
        "grid": grid,
    }
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(result, indent=2) + "\n")
    return result


if __name__ == "__main__":
    out = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("results/summary.json")
    res = run_study(out)
    print(
        f"Study 18 ({res['pyphi_version']}): {res['n_evaluations']} evals + "
        f"{res['n_invariance']} inv in {res['elapsed_s']}s, "
        f"peak {res['peak_memory_mb']} MB, inv_fail={res['n_invariance_failures']} "
        f"(max_err={res['max_invariance_err']:.3e})"
    )
