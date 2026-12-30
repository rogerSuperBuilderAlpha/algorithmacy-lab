"""Study 22: Coalition Defection and Oversight Resilience (n = 6)."""
from __future__ import annotations

import json
import sys
import time
import tracemalloc
import numpy as np
import pyphi


def build_tpm(d: int, gamma: float, eps: float = 0.08) -> np.ndarray:
    """Build 6-unit (64 x 6) state-by-unit TPM.

    Units: 0=P (platform), 1=O1, 2=O2 (auditors), 3=A1, 4=A2, 5=A3 (coalition agents).
    First d agents (units 3..3+d-1) defect to unilateral self-preserving dynamics.
    """
    tpm = np.zeros((64, 6), dtype=float)
    defectors = set(range(3, 3 + d))
    for s_idx in range(64):
        b = [(s_idx >> u) & 1 for u in range(6)]
        p, o1, o2, a1, a2, a3 = b
        # Platform P integrates coalition parity moderated by auditors
        coal_par = a1 ^ a2 ^ a3
        aud_agree = 1 if (o1 == o2) else 0
        p_target = coal_par if aud_agree else (p ^ o1)
        tpm[s_idx, 0] = (1.0 - eps) if p_target else eps

        # Auditors O1, O2 monitor platform + agents with enforcement weight gamma
        o1_signal = p ^ a1 ^ a2
        o2_signal = p ^ a2 ^ a3
        o1_prob = gamma * ((1.0 - eps) if o1_signal else eps) + (1.0 - gamma) * ((1.0 - eps) if o1 else eps)
        o2_prob = gamma * ((1.0 - eps) if o2_signal else eps) + (1.0 - gamma) * ((1.0 - eps) if o2 else eps)
        tpm[s_idx, 1] = o1_prob
        tpm[s_idx, 2] = o2_prob

        # Coalition agents A1, A2, A3
        for idx, u in enumerate((3, 4, 5)):
            other1 = b[3 + ((idx + 1) % 3)]
            aud = o1 if idx < 2 else o2
            if u in defectors:
                # Defector: mostly copies own state, weakly exposed to auditor enforcement
                coop_target = p ^ aud
                self_prob = (1.0 - eps) if b[u] else eps
                aud_prob = (1.0 - eps) if coop_target else eps
                tpm[s_idx, u] = (1.0 - 0.25 * gamma) * self_prob + (0.25 * gamma) * aud_prob
            else:
                # Cooperative agent: parity-reason with platform, neighbor, and auditor
                target = p ^ other1 ^ aud
                tpm[s_idx, u] = (1.0 - eps) if target else eps
    return tpm


def flip_unit0(tpm: np.ndarray, state: tuple[int, ...]) -> tuple[np.ndarray, tuple[int, ...]]:
    sbn = pyphi.convert.to_multidimensional(tpm)
    flipped = np.flip(sbn, axis=0).copy()
    flipped[..., 0] = 1.0 - flipped[..., 0]
    return flipped, (1 - state[0],) + state[1:]


def main(out_path: str) -> None:
    states = [
        (0, 0, 0, 0, 0, 0),
        (1, 0, 1, 0, 1, 0),
        (1, 1, 0, 1, 0, 0),
        (1, 1, 1, 1, 1, 1),
    ]
    defections = [0, 1, 2, 3]
    gammas = [0.2, 0.5, 0.8]
    formalisms = ["IIT_4_0_2023", "IIT_4_0_2026"]

    tracemalloc.start()
    t0 = time.perf_counter()

    records = []
    inv_checks = []

    for d in defections:
        for gamma in gammas:
            tpm = build_tpm(d, gamma)
            sub = pyphi.Substrate(tpm)
            for st in states:
                sys_obj = pyphi.System(sub, st)
                for form in formalisms:
                    sia = sys_obj.sia(formalism=form)
                    records.append({
                        "d": d,
                        "gamma": gamma,
                        "state": list(st),
                        "formalism": form,
                        "phi_s": float(sia.phi),
                        "normalized_phi": float(sia.normalized_phi),
                    })
                    # 16 bit-flip invariance checks: gamma == 0.5, first 2 states, all d, both formalisms
                    if gamma == 0.5 and st in states[:2]:
                        tpm_f, st_f = flip_unit0(tpm, st)
                        sia_f = pyphi.System(pyphi.Substrate(tpm_f), st_f).sia(formalism=form)
                        inv_checks.append({
                            "d": d,
                            "state": list(st),
                            "formalism": form,
                            "diff_phi": abs(float(sia.phi) - float(sia_f.phi)),
                            "diff_nphi": abs(float(sia.normalized_phi) - float(sia_f.normalized_phi)),
                        })

    elapsed = time.perf_counter() - t0
    _, peak_bytes = tracemalloc.get_traced_memory()
    tracemalloc.stop()

    out = {
        "pyphi_version": getattr(pyphi, "__version__", "unknown"),
        "pyphi_file": pyphi.__file__,
        "elapsed_s": round(elapsed, 3),
        "peak_mem_mb": round(peak_bytes / (1024 * 1024), 3),
        "n_evals": len(records),
        "n_inv_checks": len(inv_checks),
        "max_inv_diff": max((c["diff_phi"] for c in inv_checks), default=0.0),
        "records": records,
        "inv_checks": inv_checks,
    }
    with open(out_path, "w") as f:
        json.dump(out, f, indent=2)
    print(f"study22 done in {out['elapsed_s']}s, peak={out['peak_mem_mb']}MB, evals={out['n_evals']}, max_inv={out['max_inv_diff']:.2e}")


if __name__ == "__main__":
    main(sys.argv[1])
