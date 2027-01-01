"""Study 27: IIT 4.0 (2026) Noise-Cooptation Ranking and Conjunctive Suppression (n = 5)."""
import json, os, sys, time, tracemalloc, warnings
import numpy as np

os.environ["PYPHI_WELCOME_OFF"] = "1"
warnings.filterwarnings("ignore")
import pyphi

if hasattr(pyphi.config, "progress_bars"):
    pyphi.config.progress_bars = False
    pyphi.config.parallel = False
else:
    pyphi.config.PROGRESS_BARS = False
    pyphi.config.PARALLEL = False

OUT = sys.argv[1]
REGIMES = ("pure_threat", "threat_blackmail", "inspiration_reason", "pure_reason")
EPS_GRID = (0.0, 0.005, 0.01, 0.03, 0.06, 0.10, 0.15, 0.20, 0.28, 0.35)
STATES = ((0, 0, 0, 0, 0), (1, 1, 1, 1, 1), (1, 0, 1, 0, 1), (1, 1, 0, 0, 1))
FORMALISMS = ("IIT_4_0_2026", "IIT_4_0_2023")

def build_tpm(regime: str, eps: float) -> np.ndarray:
    tpm = np.zeros((32, 5), dtype=float)
    for x in range(32):
        b = [(x >> u) & 1 for u in range(5)]
        # b[0..3] agents, b[4] mediator M
        if regime == "pure_threat":
            # Conjunctive compliance: each agent fires only if neighbor AND mediator agree; M fires only on unanimous agents
            nxt = [
                b[(u - 1) % 4] & b[4] for u in range(4)
            ] + [b[0] & b[1] & b[2] & b[3]]
        elif regime == "threat_blackmail":
            # Asymmetric: A0,A1 conjunctive with M; A2,A3 majority with neighbor+M; M fires on >=3 agents
            nxt = [
                b[3] & b[4],
                b[0] & b[4],
                int(b[1] + b[3] + b[4] >= 2),
                int(b[2] + b[0] + b[4] >= 2),
                int(sum(b[:4]) >= 3),
            ]
        elif regime == "inspiration_reason":
            # Mixed: A0,A1 majority with M; A2,A3 parity with neighbor+M; M parity of A0,A2
            nxt = [
                int(b[3] + b[1] + b[4] >= 2),
                int(b[0] + b[2] + b[4] >= 2),
                b[1] ^ b[4],
                b[2] ^ b[4],
                b[0] ^ b[2] ^ b[3],
            ]
        elif regime == "pure_reason":
            # Bidirectional parity deliberation ring including M
            nxt = [b[(u - 1) % 5] ^ b[(u + 1) % 5] for u in range(5)]
        else:
            raise ValueError(regime)
        for u in range(5):
            tpm[x, u] = (1.0 - eps) if nxt[u] == 1 else eps
    return tpm

def permute_sbn(tpm: np.ndarray, perm: tuple[int, ...]) -> np.ndarray:
    n = len(perm)
    out = np.zeros_like(tpm)
    for x in range(1 << n):
        b = [(x >> u) & 1 for u in range(n)]
        # old state bits corresponding to new state b: old[perm[i]] = b[i]
        old_b = [0] * n
        for i, p in enumerate(perm):
            old_b[p] = b[i]
        old_x = sum(old_b[u] << u for u in range(n))
        for i, p in enumerate(perm):
            out[x, i] = tpm[old_x, p]
    return out

tracemalloc.start()
t0 = time.perf_counter()

grid = []
for regime in REGIMES:
    for eps in EPS_GRID:
        tpm = build_tpm(regime, eps)
        sub = pyphi.Substrate(tpm)
        for form in FORMALISMS:
            for st in STATES:
                try:
                    sia = pyphi.System(sub, st).sia(formalism=form)
                    phi_s = float(sia.phi)
                    norm_phi = float(sia.normalized_phi)
                    c_phi = float(sia.cause.phi) if sia.cause is not None else 0.0
                    e_phi = float(sia.effect.phi) if sia.effect is not None else 0.0
                    idiff_c = None
                    idiff_e = None
                    if hasattr(sia, "intrinsic_differentiation") and sia.intrinsic_differentiation is not None:
                        dc = sia.intrinsic_differentiation.get(pyphi.Direction.CAUSE)
                        de = sia.intrinsic_differentiation.get(pyphi.Direction.EFFECT)
                        if dc is not None: idiff_c = float(dc)
                        if de is not None: idiff_e = float(de)
                    status = "ok"
                except Exception as e:
                    phi_s, norm_phi, c_phi, e_phi, idiff_c, idiff_e = None, None, None, None, None, None
                    status = type(e).__name__
                grid.append({
                    "regime": regime,
                    "eps": eps,
                    "formalism": form,
                    "state": list(st),
                    "status": status,
                    "phi_s": phi_s,
                    "normalized_phi": norm_phi,
                    "cause_phi": c_phi,
                    "effect_phi": e_phi,
                    "i_diff_c": idiff_c,
                    "i_diff_e": idiff_e,
                })

# 12 unit-permutation invariance checks across all 4 regimes at eps in (0.03, 0.10, 0.20)
perm = (2, 4, 0, 3, 1)
inv_checks = []
for regime in REGIMES:
    for eps in (0.03, 0.10, 0.20):
        tpm = build_tpm(regime, eps)
        st = (1, 1, 1, 1, 1) if regime == "pure_threat" else (1, 0, 1, 0, 1)
        phi1 = float(pyphi.System(pyphi.Substrate(tpm), st).sia(formalism="IIT_4_0_2026").phi)
        tpm_p = permute_sbn(tpm, perm)
        st_p = tuple(st[p] for p in perm)
        phi2 = float(pyphi.System(pyphi.Substrate(tpm_p), st_p).sia(formalism="IIT_4_0_2026").phi)
        diff = abs(phi1 - phi2)
        inv_checks.append({"regime": regime, "eps": eps, "phi1": phi1, "phi2": phi2, "diff": diff, "pass": diff < 1e-12})

elapsed = time.perf_counter() - t0
_, peak = tracemalloc.get_traced_memory()
tracemalloc.stop()

out = {
    "study": "pyphi2_iit2026_noise_cooptation_ranking_n5",
    "pyphi_version": getattr(pyphi, "__version__", "?"),
    "elapsed_s": elapsed,
    "peak_memory_mb": peak / (1024 * 1024),
    "n_evaluations": len(grid),
    "n_inv_checks": len(inv_checks),
    "inv_failures": sum(1 for c in inv_checks if not c["pass"]),
    "inv_checks": inv_checks,
    "grid": grid,
}
with open(OUT, "w") as f:
    json.dump(out, f, indent=2)
print(f"DONE S27 ({out['pyphi_version']}) in {elapsed:.2f}s, peak={out['peak_memory_mb']:.2f}MB, evals={len(grid)}, inv_fails={out['inv_failures']}")
