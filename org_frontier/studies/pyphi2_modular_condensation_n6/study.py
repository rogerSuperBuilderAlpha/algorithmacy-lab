"""PyPhi 2.0 study: Modular platform-user condensation (n = 6)."""

from __future__ import annotations

import json
import sys
import time
import tracemalloc
from pathlib import Path

import numpy as np
import pyphi

COUPLINGS = [0.0, 0.2, 0.4, 0.6, 0.8, 1.0]
REGIMES = ["reason_xor", "threat_and"]
FORMALISMS = ["IIT_4_0_2023", "IIT_4_0_2026"]
EPS = 0.08
STATES = [
    (0, 0, 0, 0, 0, 0),
    (1, 0, 1, 0, 1, 0),
    (0, 1, 0, 1, 0, 1),
    (1, 1, 0, 1, 1, 0),
    (0, 1, 1, 0, 1, 1),
    (1, 0, 1, 1, 0, 1),
    (1, 1, 1, 0, 0, 0),
    (1, 1, 1, 1, 1, 1),
]


def build_modular_tpm(regime: str, coupling: float, eps: float = EPS) -> np.ndarray:
    """Build 6-unit TPM with two 3-unit modules and tunable cross-module coupling."""
    n = 6
    tpm = np.zeros((1 << n, n), dtype=float)
    for s in range(1 << n):
        b = [(s >> u) & 1 for u in range(n)]
        for u in range(n):
            mod_base = 0 if u < 3 else 3
            local_idx = u - mod_base
            nbr_a = b[mod_base + ((local_idx - 1) % 3)]
            nbr_b = b[mod_base + ((local_idx + 1) % 3)]
            other_u = b[(u + 3) % 6]

            if regime == "reason_xor":
                t_local = nbr_a ^ nbr_b
                t_bridge = nbr_a ^ other_u
            elif regime == "threat_and":
                t_local = nbr_a & nbr_b
                t_bridge = nbr_a & other_u
            else:
                raise ValueError(regime)

            p_local = (1.0 - eps) if t_local == 1 else eps
            p_bridge = (1.0 - eps) if t_bridge == 1 else eps
            # Units 0 and 3 are the bridge units linking the two modules
            if u in (0, 3):
                tpm[s, u] = (1.0 - coupling) * p_local + coupling * p_bridge
            else:
                tpm[s, u] = p_local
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


def relabel_tpm(tpm: np.ndarray, flip_mask: tuple[int, ...]) -> np.ndarray:
    n = len(flip_mask)
    out = np.zeros_like(tpm)
    for s_new in range(1 << n):
        s_old = s_new ^ sum(flip_mask[i] << i for i in range(n))
        for i in range(n):
            p = tpm[s_old, i]
            out[s_new, i] = (1.0 - p) if flip_mask[i] else p
    return out


def run_study(out_path: Path) -> dict:
    tracemalloc.start()
    t0 = time.perf_counter()

    grid = []
    summary = {}
    for regime in REGIMES:
        summary[regime] = {}
        for c in COUPLINGS:
            tpm = build_modular_tpm(regime, c)
            sub = pyphi.Substrate(tpm)
            summary[regime][str(c)] = {}
            for form in FORMALISMS:
                preset = pyphi.iit4_2023 if form == "IIT_4_0_2023" else pyphi.iit4_2026
                full_phis, mc_phis, mc_sizes, n_complexes = [], [], [], []
                disjoint_ok = True
                with pyphi.config.override(**preset):
                    for state in STATES:
                        phi_full = float(pyphi.System(sub, state).sia().phi)
                        mc = sub.maximal_complex(state)
                        mc_phi = float(mc.phi)
                        mc_u = tuple(mc.unit_indices if hasattr(mc, "unit_indices") else mc.node_indices)
                        cond = sub.complexes(state)
                        seen: set[int] = set()
                        cond_sizes = []
                        for sia in cond:
                            u = tuple(sia.unit_indices if hasattr(sia, "unit_indices") else sia.node_indices)
                            if seen & set(u):
                                disjoint_ok = False
                            seen |= set(u)
                            cond_sizes.append(len(u))
                        full_phis.append(phi_full)
                        mc_phis.append(mc_phi)
                        mc_sizes.append(len(mc_u))
                        n_complexes.append(len(cond_sizes))
                        grid.append({
                            "regime": regime,
                            "coupling": c,
                            "formalism": form,
                            "state": list(state),
                            "phi_full": phi_full,
                            "mc_phi": mc_phi,
                            "mc_size": len(mc_u),
                            "mc_units": list(mc_u),
                            "n_complexes": len(cond_sizes),
                            "cond_sizes": cond_sizes,
                        })
                summary[regime][str(c)][form] = {
                    "mean_phi_full": float(np.mean(full_phis)),
                    "max_phi_full": float(np.max(full_phis)),
                    "mean_mc_phi": float(np.mean(mc_phis)),
                    "mean_mc_size": float(np.mean(mc_sizes)),
                    "frac_mc_size6": float(np.mean([sz == 6 for sz in mc_sizes])),
                    "mean_n_complexes": float(np.mean(n_complexes)),
                    "disjoint_ok": disjoint_ok,
                }

    # Invariance checks (8 perms + 8 relabels at c=0.8 under IIT_4_0_2026)
    rng = np.random.default_rng(2026122814)
    inv_fails = 0
    inv_max_err = 0.0
    inv_checked = 0
    for regime in REGIMES:
        tpm = build_modular_tpm(regime, 0.8)
        sub = pyphi.Substrate(tpm)
        with pyphi.config.override(**pyphi.iit4_2026):
            for idx in range(4):
                st = STATES[idx]
                base_phi = float(pyphi.System(sub, st).sia().phi)
                perm = tuple(int(x) for x in rng.permutation(6))
                st_p = tuple(st[p] for p in perm)
                phi_p = float(pyphi.System(pyphi.Substrate(permute_tpm(tpm, perm)), st_p).sia().phi)
                err_p = abs(base_phi - phi_p)
                inv_checked += 1
                inv_max_err = max(inv_max_err, err_p)
                if err_p > 1e-12:
                    inv_fails += 1

                mask = tuple(int(x) for x in rng.integers(0, 2, size=6))
                st_r = tuple(st[i] ^ mask[i] for i in range(6))
                phi_r = float(pyphi.System(pyphi.Substrate(relabel_tpm(tpm, mask)), st_r).sia().phi)
                err_r = abs(base_phi - phi_r)
                inv_checked += 1
                inv_max_err = max(inv_max_err, err_r)
                if err_r > 1e-12:
                    inv_fails += 1

    elapsed = round(time.perf_counter() - t0, 3)
    _, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()

    result = {
        "study": "pyphi2_modular_condensation_n6",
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
    print(f"pyphi2_modular_condensation_n6: {res['pyphi_version']} elapsed={res['elapsed_s']}s peak={res['peak_memory_mb']}MB inv_fails={res['invariance']['fails']}")
