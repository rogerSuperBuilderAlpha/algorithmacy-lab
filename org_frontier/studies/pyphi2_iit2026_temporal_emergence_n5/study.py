"""Study 29: Temporal Emergence via Timescale Differentiation under IIT 4.0 (2026) (n = 5)."""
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
REGIMES = ("shift_deliberation", "inspiration_reason", "pure_threat")
EPS_GRID = (0.01, 0.03, 0.08, 0.16)
TIMESCALES = (1, 2, 3)
STATES = ((0, 0, 0, 0, 0), (1, 1, 1, 1, 1), (1, 0, 1, 0, 1), (1, 1, 0, 0, 1))
FORMALISMS = ("IIT_4_0_2026", "IIT_4_0_2023")

def build_base(regime: str, eps: float) -> np.ndarray:
    tpm = np.zeros((32, 5), dtype=float)
    for x in range(32):
        b = [(x >> u) & 1 for u in range(5)]
        if regime == "shift_deliberation":
            nxt = [b[4], b[0], b[1], b[2], b[3] ^ (b[0] & b[2])]
        elif regime == "inspiration_reason":
            nxt = [
                int(b[3] + b[1] + b[4] >= 2),
                int(b[0] + b[2] + b[4] >= 2),
                b[1] ^ b[4],
                b[2] ^ b[4],
                b[0] ^ b[2] ^ b[3],
            ]
        elif regime == "pure_threat":
            nxt = [b[(u - 1) % 4] & b[4] for u in range(4)] + [b[0] & b[1] & b[2] & b[3]]
        else:
            raise ValueError(regime)
        for u in range(5):
            tpm[x, u] = (1.0 - eps) if nxt[u] == 1 else eps
    return tpm

def sbn_at_t(base: np.ndarray, t: int) -> np.ndarray:
    if t == 1:
        return base
    sbs1 = np.asarray(pyphi.convert.state_by_unit2state_by_state(base), dtype=float)
    sbst = np.asarray(pyphi.timescale.dense_time(sbs1, t), dtype=float)
    sbn_t = np.asarray(pyphi.convert.state_by_state2state_by_unit(sbst), dtype=float).reshape(32, 5, order="F")
    return np.clip(np.round(sbn_t, 12), 0.0, 1.0)

def permute_sbn(tpm: np.ndarray, perm: tuple[int, ...]) -> np.ndarray:
    n = len(perm)
    out = np.zeros_like(tpm)
    for x in range(1 << n):
        b = [(x >> u) & 1 for u in range(n)]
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
        base = build_base(regime, eps)
        for ts in TIMESCALES:
            tpm = sbn_at_t(base, ts)
            sub = pyphi.Substrate(tpm)
            for form in FORMALISMS:
                for st in STATES:
                    try:
                        sia = pyphi.System(sub, st).sia(formalism=form)
                        phi_s = float(sia.phi)
                        norm_phi = float(sia.normalized_phi)
                        status = "ok"
                    except Exception as e:
                        phi_s, norm_phi, status = None, None, type(e).__name__
                    grid.append({
                        "regime": regime,
                        "eps": eps,
                        "t": ts,
                        "formalism": form,
                        "state": list(st),
                        "status": status,
                        "phi_s": phi_s,
                        "normalized_phi": norm_phi,
                    })

perm = (3, 0, 4, 1, 2)
inv_checks = []
for regime in REGIMES:
    base = build_base(regime, 0.03)
    for ts in TIMESCALES:
        tpm = sbn_at_t(base, ts)
        st = (1, 0, 1, 0, 1)
        phi1 = float(pyphi.System(pyphi.Substrate(tpm), st).sia(formalism="IIT_4_0_2026").phi)
        tpm_p = permute_sbn(tpm, perm)
        st_p = tuple(st[p] for p in perm)
        phi2 = float(pyphi.System(pyphi.Substrate(tpm_p), st_p).sia(formalism="IIT_4_0_2026").phi)
        diff = abs(phi1 - phi2)
        inv_checks.append({"regime": regime, "t": ts, "diff": diff, "pass": diff < 1e-12})

elapsed = time.perf_counter() - t0
_, peak = tracemalloc.get_traced_memory()
tracemalloc.stop()

out = {
    "study": "pyphi2_iit2026_temporal_emergence_n5",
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
print(f"DONE S29 ({out['pyphi_version']}) in {elapsed:.2f}s, peak={out['peak_memory_mb']:.2f}MB, evals={len(grid)}, inv_fails={out['inv_failures']}")
