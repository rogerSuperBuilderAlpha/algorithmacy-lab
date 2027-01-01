"""Study 33: Full Cause-Effect Structure of Stark's Möbius Cooptation Factors (n = 5)."""
from __future__ import annotations

import json
import sys
import time
import tracemalloc
from pathlib import Path

import numpy as np
import pyphi

PROFILES = ("pure_threat", "pure_blackmail", "pure_inspiration", "pure_reason", "mobius_composite")
NOISES = (0.08, 0.16)
STATES = (0, 10, 21, 31)
FORMALISMS = ("IIT_4_0_2023", "IIT_4_0_2026")


def _p(bit: int, eps: float) -> float:
    return (1.0 - eps) if bit == 1 else eps


def build_tpm(profile: str, eps: float) -> np.ndarray:
    n = 5
    tpm = np.zeros((1 << n, n), dtype=float)
    for s in range(1 << n):
        b = [(s >> u) & 1 for u in range(n)]
        for u in range(n):
            l = b[(u - 1) % n]
            r = b[(u + 1) % n]
            c = b[u]
            # 4 factors:
            p_threat = 0.85 * eps + 0.15 * _p(l & r, eps)          # coercive clamp toward 0
            p_blackmail = _p(l & (r ^ c), eps)                      # asymmetric conditional lock
            p_inspire = _p(l | r, eps)                              # broadcast alignment
            p_reason = _p(l ^ r ^ (b[(u + 2) % n] if u == 0 else 0), eps)  # asymmetric parity ring (breaks exact sym ties)
            if profile == "pure_threat":
                tpm[s, u] = p_threat
            elif profile == "pure_blackmail":
                tpm[s, u] = p_blackmail
            elif profile == "pure_inspiration":
                tpm[s, u] = p_inspire
            elif profile == "pure_reason":
                tpm[s, u] = p_reason
            elif profile == "mobius_composite":
                tpm[s, u] = 0.25 * (p_threat + p_blackmail + p_inspire + p_reason)
            else:
                raise ValueError(profile)
    return tpm


def bitflip_tpm(tpm: np.ndarray, unit: int) -> np.ndarray:
    n = tpm.shape[1]
    out = np.zeros_like(tpm)
    for s in range(1 << n):
        out[s ^ (1 << unit)] = tpm[s]
    out[:, unit] = 1.0 - out[:, unit]
    return out


def run(out_path: Path) -> dict:
    tracemalloc.start()
    t0 = time.perf_counter()
    rows = []
    summary = {}
    for prof in PROFILES:
        summary[prof] = {}
        for eps in NOISES:
            tpm = build_tpm(prof, eps)
            sub = pyphi.Substrate(tpm)
            summary[prof][str(eps)] = {}
            for form in FORMALISMS:
                preset = pyphi.iit4_2023 if form == "IIT_4_0_2023" else pyphi.iit4_2026
                ps, bps, nds, nrs = [], [], [], []
                with pyphi.config.override(**preset):
                    for s_idx in STATES:
                        st = tuple((s_idx >> u) & 1 for u in range(5))
                        ces = pyphi.analyze(sub, st)
                        phi_s = float(ces.sia.phi)
                        big_phi = float(ces.big_phi)
                        nd = len(ces.distinctions)
                        nr = int(ces.relations.num_relations())
                        ps.append(phi_s); bps.append(big_phi); nds.append(nd); nrs.append(nr)
                        rows.append({
                            "profile": prof, "eps": eps, "formalism": form, "state_idx": s_idx,
                            "phi_s": phi_s, "big_phi": big_phi, "n_dist": nd, "n_rel": nr,
                        })
                summary[prof][str(eps)][form] = {
                    "mean_phi_s": float(np.mean(ps)),
                    "mean_big_phi": float(np.mean(bps)),
                    "mean_n_dist": float(np.mean(nds)),
                    "mean_n_rel": float(np.mean(nrs)),
                }

    # 5 bit-flip invariance checks (one per profile at eps=0.08, state=10, IIT_4_0_2026, flip unit 2)
    inv = []
    st = tuple((10 >> u) & 1 for u in range(5))
    st_f = tuple((b ^ 1 if u == 2 else b) for u, b in enumerate(st))
    with pyphi.config.override(**pyphi.iit4_2026):
        for prof in PROFILES:
            tpm = build_tpm(prof, 0.08)
            tpm_f = bitflip_tpm(tpm, 2)
            c0 = pyphi.analyze(pyphi.Substrate(tpm), st)
            c1 = pyphi.analyze(pyphi.Substrate(tpm_f), st_f)
            inv.append({
                "profile": prof,
                "phi_s_diff": abs(float(c0.sia.phi) - float(c1.sia.phi)),
                "big_phi_diff": abs(float(c0.big_phi) - float(c1.big_phi)),
                "n_dist_match": len(c0.distinctions) == len(c1.distinctions),
            })

    elapsed = round(time.perf_counter() - t0, 3)
    _, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()
    res = {
        "study": "pyphi2_mobius_cooptation_full_structure_n5",
        "pyphi_version": getattr(pyphi, "__version__", "unknown"),
        "elapsed_s": elapsed,
        "peak_memory_mb": round(peak / (1024 * 1024), 3),
        "n_evaluations": len(rows),
        "n_inv_checks": len(inv),
        "max_inv_phi_s_diff": max(c["phi_s_diff"] for c in inv),
        "max_inv_big_phi_diff": max(c["big_phi_diff"] for c in inv),
        "all_inv_ndist_match": all(c["n_dist_match"] for c in inv),
        "summary": summary,
        "grid": rows,
        "invariance": inv,
    }
    out_path.write_text(json.dumps(res, indent=2))
    print(f"Study 33 ({out_path.name}): elapsed={elapsed}s peak={res['peak_memory_mb']}MB max_inv_bp={res['max_inv_big_phi_diff']:.2e}")
    return res


if __name__ == "__main__":
    run(Path(sys.argv[1]))
