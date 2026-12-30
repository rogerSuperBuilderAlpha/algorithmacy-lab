"""PyPhi 2.0 Study 20: Triadic mediation vs direct dyadic coordination across four cooptation modes (n = 6)."""
from __future__ import annotations

import json
import sys
import time
import tracemalloc
import numpy as np
import pyphi

MODES = ["threat", "blackmail", "inspiration", "reason"]
MEDIATIONS = [0.0, 0.25, 0.5, 0.75, 1.0]
FORMALISMS = ["IIT_4_0_2023", "IIT_4_0_2026"]

def stratified_states(n: int = 6) -> list[tuple[int, ...]]:
    step = (1 << n) // 8
    return [tuple((s >> u) & 1 for u in range(n)) for s in range(0, 1 << n, step)][:8]

def gate(mode: str, a: int, b: int, self_bit: int) -> int:
    if mode == "threat":
        return a & b
    if mode == "blackmail":
        return a & (self_bit | b)
    if mode == "inspiration":
        return a | b
    if mode == "reason":
        return a ^ b ^ self_bit
    raise ValueError(mode)

def build_triadic_tpm(mode: str, m: float) -> np.ndarray:
    """6-unit substrate: principals u0,u1,u2 and mediators u3,u4,u5.
    m=0: direct dyadic principal ring + weak mediator shadow.
    m=1: fully mediated triadic ring u0->u3->u1->u4->u2->u5->u0.
    """
    n = 6
    tpm = np.zeros((1 << n, n), dtype=float)
    base_eps = [0.07, 0.075, 0.08, 0.085, 0.09, 0.095]
    for s in range(1 << n):
        b = [(s >> u) & 1 for u in range(n)]
        for u in range(n):
            eps = base_eps[u]
            if u < 3:
                # Principal u: dyadic neighbor vs mediator neighbor
                dyadic_tgt = gate(mode, b[(u - 1) % 3], b[(u + 1) % 3], b[u])
                triadic_tgt = gate(mode, b[3 + ((u - 1) % 3)], b[3 + u], b[u])
                p_dy = (1.0 - eps) if dyadic_tgt else eps
                p_tr = (1.0 - eps) if triadic_tgt else eps
                tpm[s, u] = (1.0 - m) * p_dy + m * p_tr
            else:
                # Mediator u=3+j bridges principal j and principal (j+1)%3
                j = u - 3
                p_prev = b[j]
                p_next = b[(j + 1) % 3]
                med_prev = b[3 + ((j - 1) % 3)]
                dyadic_tgt = p_prev  # passive observer when m=0
                triadic_tgt = gate(mode, p_prev, p_next, med_prev)
                p_dy = (0.75 if dyadic_tgt else 0.25)
                p_tr = (1.0 - eps) if triadic_tgt else eps
                tpm[s, u] = (1.0 - m) * p_dy + m * p_tr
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

def main() -> None:
    out_path = sys.argv[1]
    tracemalloc.start()
    t0 = time.perf_counter()
    states = stratified_states(6)
    records = []
    inv_checks = {"checked": 0, "max_diff": 0.0, "failures": []}
    perm = (2, 5, 0, 4, 1, 3)
    mask = (1, 0, 1, 0, 1, 0)

    for mode in MODES:
        for m in MEDIATIONS:
            tpm = build_triadic_tpm(mode, m)
            sub = pyphi.Substrate(tpm)
            for form in FORMALISMS:
                preset = pyphi.iit4_2023 if form == "IIT_4_0_2023" else pyphi.iit4_2026
                with pyphi.config.override(**preset, progress_bars=False):
                    for si, st in enumerate(states):
                        sia = pyphi.System(sub, st).sia()
                        phi_s = float(sia.phi)
                        records.append({
                            "mode": mode,
                            "mediation": m,
                            "formalism": form,
                            "state": list(st),
                            "phi_s": phi_s,
                            "normalized_phi": float(sia.normalized_phi),
                        })
                        # 16 invariance checks (m=1.0, state index 2, both formalisms, perm + relabel)
                        if m == 1.0 and si == 2:
                            tpm_p = permute_tpm(tpm, perm)
                            st_p = tuple(st[p] for p in perm)
                            phi_p = float(pyphi.System(pyphi.Substrate(tpm_p), st_p).sia().phi)
                            dp = abs(phi_s - phi_p)
                            inv_checks["checked"] += 1
                            inv_checks["max_diff"] = max(inv_checks["max_diff"], dp)
                            if dp > 1e-10:
                                inv_checks["failures"].append({"mode": mode, "form": form, "kind": "perm", "diff": dp})

                            tpm_r = relabel_tpm(tpm, mask)
                            st_r = tuple(st[i] ^ mask[i] for i in range(6))
                            phi_r = float(pyphi.System(pyphi.Substrate(tpm_r), st_r).sia().phi)
                            dr = abs(phi_s - phi_r)
                            inv_checks["checked"] += 1
                            inv_checks["max_diff"] = max(inv_checks["max_diff"], dr)
                            if dr > 1e-10:
                                inv_checks["failures"].append({"mode": mode, "form": form, "kind": "relabel", "diff": dr})

    elapsed = time.perf_counter() - t0
    _, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()

    # Summary means by (formalism, mode, mediation)
    summary = {}
    for form in FORMALISMS:
        summary[form] = {}
        for mode in MODES:
            summary[form][mode] = {}
            for m in MEDIATIONS:
                vals = [r["phi_s"] for r in records if r["formalism"] == form and r["mode"] == mode and r["mediation"] == m]
                summary[form][mode][str(m)] = round(float(np.mean(vals)), 6)

    payload = {
        "study": "pyphi2_triadic_mediation_cooptation_n6",
        "pyphi_version": getattr(pyphi, "__version__", "unknown"),
        "elapsed_s": round(elapsed, 3),
        "peak_mb": round(peak / (1024 * 1024), 3),
        "n_records": len(records),
        "inv_checks": inv_checks,
        "summary_mean_phi_s": summary,
        "records": records,
    }
    with open(out_path, "w") as f:
        json.dump(payload, f, indent=2)
    print(f"study20 ({payload['pyphi_version']}): {len(records)} SIA, inv={inv_checks['checked']} (fails={len(inv_checks['failures'])}, max={inv_checks['max_diff']:.2e}) in {payload['elapsed_s']}s, peak={payload['peak_mb']}MB")

if __name__ == "__main__":
    main()
