"""PyPhi 2.0 study: Background regulatory conditioning of a 4-unit cooptation core (n = 6)."""

from __future__ import annotations

import json
import sys
import time
import tracemalloc
from pathlib import Path

import numpy as np
import pyphi

REGIMES = ["reason_xor", "inspiration_maj", "blackmail_asym", "threat_and"]
NOISES = [0.05, 0.15]
BG_STATES = [(0, 0), (0, 1), (1, 0), (1, 1)]
CORE_STATES = [
    (0, 0, 0, 0),
    (1, 0, 0, 0),
    (0, 1, 0, 1),
    (1, 0, 1, 0),
    (1, 1, 0, 0),
    (0, 1, 1, 1),
    (1, 0, 1, 1),
    (1, 1, 1, 1),
]
FORMALISMS = ["IIT_4_0_2023", "IIT_4_0_2026"]
CORE_SUBSET = (0, 1, 2, 3)


def build_bg_conditioned_tpm(regime: str, eps: float) -> np.ndarray:
    """Build 6-unit TPM: 4-unit cooptation core gated by 2 slowly-evolving regulatory background units."""
    n = 6
    tpm = np.zeros((1 << n, n), dtype=float)
    # Background gating weights by (w4, w5): (0,0)->0.25, (0,1)->0.60, (1,0)->0.60, (1,1)->1.0
    gate_map = {(0, 0): 0.25, (0, 1): 0.60, (1, 0): 0.60, (1, 1): 1.0}
    for s in range(1 << n):
        b = [(s >> u) & 1 for u in range(n)]
        w = (b[4], b[5])
        gate = gate_map[w]
        for u in range(4):
            a = b[(u - 1) % 4]
            c = b[(u + 1) % 4]
            self_b = b[u]
            if regime == "reason_xor":
                tgt = a ^ c
            elif regime == "inspiration_maj":
                tgt = 1 if (a + self_b + c) >= 2 else 0
            elif regime == "blackmail_asym":
                tgt = 1 if (a and (self_b or c)) else 0
            elif regime == "threat_and":
                tgt = a & c
            else:
                raise ValueError(regime)
            p_active = (1.0 - eps) if tgt == 1 else eps
            tpm[s, u] = gate * p_active + (1.0 - gate) * 0.5
        # Background units evolve with weak core feedback + inertia so all states are reachable
        core_parity = (b[0] + b[1] + b[2] + b[3]) % 2
        tpm[s, 4] = 0.8 if (b[4] ^ (core_parity & 0)) == 1 else 0.2
        tpm[s, 5] = 0.75 if b[5] == 1 else 0.25
    return tpm


def run_study(out_path: Path) -> dict:
    tracemalloc.start()
    t0 = time.perf_counter()

    grid = []
    summary = {}
    for regime in REGIMES:
        summary[regime] = {}
        for eps in NOISES:
            tpm = build_bg_conditioned_tpm(regime, eps)
            sub = pyphi.Substrate(tpm)
            summary[regime][str(eps)] = {}
            for bg in BG_STATES:
                bg_key = f"{bg[0]}{bg[1]}"
                summary[regime][str(eps)][bg_key] = {}
                for form in FORMALISMS:
                    preset = pyphi.iit4_2023 if form == "IIT_4_0_2023" else pyphi.iit4_2026
                    phis = []
                    with pyphi.config.override(**preset):
                        for cs in CORE_STATES:
                            full_state = cs + bg
                            phi_s = float(pyphi.System(sub, full_state, subset=CORE_SUBSET).sia().phi)
                            phis.append(phi_s)
                            grid.append({
                                "regime": regime,
                                "eps": eps,
                                "bg": list(bg),
                                "core_state": list(cs),
                                "formalism": form,
                                "phi_s": phi_s,
                            })
                    summary[regime][str(eps)][bg_key][form] = {
                        "mean_phi_s": float(np.mean(phis)),
                        "max_phi_s": float(np.max(phis)),
                        "n_positive": int(sum(1 for v in phis if v > 0.0)),
                    }

    # Invariance: permute core units {0,1,2,3} and flip binary labels on core units
    rng = np.random.default_rng(2026122815)
    inv_checked = 0
    inv_fails = 0
    inv_max_err = 0.0
    for regime in REGIMES:
        tpm = build_bg_conditioned_tpm(regime, 0.05)
        sub = pyphi.Substrate(tpm)
        with pyphi.config.override(**pyphi.iit4_2026):
            for idx in range(2):
                cs = CORE_STATES[idx + 2]
                bg = (1, 1)
                st = cs + bg
                base_phi = float(pyphi.System(sub, st, subset=CORE_SUBSET).sia().phi)

                # Core unit permutation
                cperm = tuple(int(x) for x in rng.permutation(4))
                perm = cperm + (4, 5)
                tpm_p = np.zeros_like(tpm)
                for s_new in range(64):
                    bits_new = [(s_new >> i) & 1 for i in range(6)]
                    bits_old = [0] * 6
                    for i, p in enumerate(perm):
                        bits_old[p] = bits_new[i]
                    s_old = sum(bits_old[i] << i for i in range(6))
                    for i, p in enumerate(perm):
                        tpm_p[s_new, i] = tpm[s_old, p]
                st_p = tuple(st[p] for p in perm)
                phi_p = float(pyphi.System(pyphi.Substrate(tpm_p), st_p, subset=CORE_SUBSET).sia().phi)
                err_p = abs(base_phi - phi_p)
                inv_checked += 1
                inv_max_err = max(inv_max_err, err_p)
                if err_p > 1e-12:
                    inv_fails += 1

                # Core binary relabeling
                mask = tuple(int(x) for x in rng.integers(0, 2, size=4)) + (0, 0)
                tpm_r = np.zeros_like(tpm)
                for s_new in range(64):
                    s_old = s_new ^ sum(mask[i] << i for i in range(6))
                    for i in range(6):
                        p = tpm[s_old, i]
                        tpm_r[s_new, i] = (1.0 - p) if mask[i] else p
                st_r = tuple(st[i] ^ mask[i] for i in range(6))
                phi_r = float(pyphi.System(pyphi.Substrate(tpm_r), st_r, subset=CORE_SUBSET).sia().phi)
                err_r = abs(base_phi - phi_r)
                inv_checked += 1
                inv_max_err = max(inv_max_err, err_r)
                if err_r > 1e-12:
                    inv_fails += 1

    elapsed = round(time.perf_counter() - t0, 3)
    _, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()

    result = {
        "study": "pyphi2_background_conditioning_n6",
        "pyphi_version": getattr(pyphi, "__version__", "unknown"),
        "elapsed_s": elapsed,
        "peak_memory_mb": round(peak / (1024 * 1024), 3),
        "n_evaluations": len(grid),
        "invariance": {"checked": inv_checked, "fails": inv_fails, "max_err": inv_max_err},
        "summary": summary,
        "grid": grid,
    }
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(result, indent=2))
    return result


if __name__ == "__main__":
    target = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).parent / "results" / "summary.json"
    res = run_study(target)
    print(f"pyphi2_background_conditioning_n6: {res['pyphi_version']} elapsed={res['elapsed_s']}s peak={res['peak_memory_mb']}MB inv_fails={res['invariance']['fails']}")
