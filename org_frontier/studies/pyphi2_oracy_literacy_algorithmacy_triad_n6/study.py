"""Study 31: Oracy, Literacy, and Algorithmacy Triadic Coordination Architectures (n = 6)."""
from __future__ import annotations

import json
import sys
import time
import tracemalloc
from pathlib import Path

import numpy as np
import pyphi

ARCHS = ("oracy_dyadic", "literacy_moderated", "algorithmacy_cooptive", "algorithmacy_reason")
NOISES = (0.04, 0.10, 0.18)
STATES = (0, 21, 42, 63)
FORMALISMS = ("IIT_4_0_2023", "IIT_4_0_2026")


def _prob(bit: int, eps: float) -> float:
    return (1.0 - eps) if bit == 1 else eps


def build_tpm(arch: str, eps: float) -> np.ndarray:
    n = 6
    tpm = np.zeros((1 << n, n), dtype=float)
    for s in range(1 << n):
        b = [(s >> u) & 1 for u in range(n)]
        if arch == "oracy_dyadic":
            # 3 parochial dyads (0,1), (2,3), (4,5) with 0.85 intra-dyad + 0.15 weak neighbor ring
            partners = (1, 0, 3, 2, 5, 4)
            cross = (5, 2, 1, 4, 3, 0)
            for u in range(n):
                p_in = _prob(b[partners[u]] ^ b[u], eps)
                p_cr = _prob(b[cross[u]], eps)
                tpm[s, u] = 0.85 * p_in + 0.15 * p_cr
        elif arch == "literacy_moderated":
            # Participants 0..3 read mediators 4,5 + one peer via majority; mediators 4,5 take majority of participants
            for u in range(4):
                peer = (u + 1) % 4
                m = 4 if u < 2 else 5
                g = int((b[peer] + b[m] + b[4 + (1 - (m - 4))]) >= 2)
                tpm[s, u] = _prob(g, eps)
            tpm[s, 4] = _prob(int((b[0] + b[1] + b[2]) >= 2), eps)
            tpm[s, 5] = _prob(int((b[1] + b[2] + b[3]) >= 2), eps)
        elif arch == "algorithmacy_cooptive":
            # Opaque triadic mediation: 0.25 threat + 0.25 blackmail + 0.25 inspiration + 0.25 reason
            # Participants 0..3 coupled to mediators 4,5
            for u in range(4):
                peer = (u + 1) % 4
                p_threat = eps  # coercive clamp toward 0
                p_blackmail = _prob(b[4] & b[5], eps)  # conjunctive lock
                p_inspire = _prob(b[4] | b[peer], eps)  # broadcast pull
                p_reason = _prob(b[4] ^ b[5] ^ b[peer], eps)  # triadic parity
                tpm[s, u] = 0.25 * (p_threat + p_blackmail + p_inspire + p_reason)
            # Mediators 4,5 integrate all 4 participants + each other
            tpm[s, 4] = 0.5 * _prob(b[0] ^ b[1] ^ b[5], eps) + 0.5 * _prob(int((b[0] + b[2] + b[3]) >= 2), eps)
            tpm[s, 5] = 0.5 * _prob(b[2] ^ b[3] ^ b[4], eps) + 0.5 * _prob(int((b[0] + b[1] + b[3]) >= 2), eps)
        elif arch == "algorithmacy_reason":
            # Irreducible triadic parity deliberation across participants 0..3 and mediators 4,5
            for u in range(4):
                peer = (u + 1) % 4
                tpm[s, u] = _prob(b[peer] ^ b[4] ^ b[5], eps)
            tpm[s, 4] = _prob(b[0] ^ b[1] ^ b[2] ^ b[5], eps)
            tpm[s, 5] = _prob(b[1] ^ b[2] ^ b[3] ^ b[4], eps)
        else:
            raise ValueError(arch)
    return tpm


def bitflip_tpm(tpm: np.ndarray, unit: int) -> np.ndarray:
    n = tpm.shape[1]
    out = np.zeros_like(tpm)
    for s in range(1 << n):
        s_flip = s ^ (1 << unit)
        out[s_flip] = tpm[s]
    out[:, unit] = 1.0 - out[:, unit]
    return out


def run(out_path: Path) -> dict:
    tracemalloc.start()
    t0 = time.perf_counter()
    rows = []
    summary = {}
    for arch in ARCHS:
        summary[arch] = {}
        for eps in NOISES:
            tpm = build_tpm(arch, eps)
            sub = pyphi.Substrate(tpm)
            summary[arch][str(eps)] = {}
            for form in FORMALISMS:
                preset = pyphi.iit4_2023 if form == "IIT_4_0_2023" else pyphi.iit4_2026
                phis = []
                with pyphi.config.override(**preset):
                    for s_idx in STATES:
                        st = tuple((s_idx >> u) & 1 for u in range(6))
                        phi_s = float(pyphi.System(sub, st).sia().phi)
                        phis.append(phi_s)
                        rows.append({
                            "arch": arch, "eps": eps, "formalism": form,
                            "state_idx": s_idx, "phi_s": phi_s,
                        })
                summary[arch][str(eps)][form] = {
                    "mean_phi_s": float(np.mean(phis)),
                    "min_phi_s": float(np.min(phis)),
                    "max_phi_s": float(np.max(phis)),
                }

    # 8 bit-flip invariance checks (4 archs x 2 formalisms at eps=0.10, state=21, flip unit 4)
    inv_checks = []
    for arch in ARCHS:
        tpm = build_tpm(arch, 0.10)
        tpm_f = bitflip_tpm(tpm, 4)
        st = tuple((21 >> u) & 1 for u in range(6))
        st_f = tuple((b ^ 1 if u == 4 else b) for u, b in enumerate(st))
        for form in FORMALISMS:
            preset = pyphi.iit4_2023 if form == "IIT_4_0_2023" else pyphi.iit4_2026
            with pyphi.config.override(**preset):
                p0 = float(pyphi.System(pyphi.Substrate(tpm), st).sia().phi)
                p1 = float(pyphi.System(pyphi.Substrate(tpm_f), st_f).sia().phi)
            inv_checks.append({
                "arch": arch, "formalism": form,
                "phi0": p0, "phi1": p1, "diff": abs(p0 - p1),
            })

    elapsed = round(time.perf_counter() - t0, 3)
    _, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()
    res = {
        "study": "pyphi2_oracy_literacy_algorithmacy_triad_n6",
        "pyphi_version": getattr(pyphi, "__version__", "unknown"),
        "elapsed_s": elapsed,
        "peak_memory_mb": round(peak / (1024 * 1024), 3),
        "n_evaluations": len(rows),
        "n_inv_checks": len(inv_checks),
        "max_inv_diff": max(c["diff"] for c in inv_checks),
        "summary": summary,
        "grid": rows,
        "invariance": inv_checks,
    }
    out_path.write_text(json.dumps(res, indent=2))
    print(f"Study 31 ({out_path.name}): elapsed={elapsed}s peak={res['peak_memory_mb']}MB max_inv={res['max_inv_diff']:.2e}")
    return res


if __name__ == "__main__":
    run(Path(sys.argv[1]))
