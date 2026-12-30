"""Study 30: Federated Platform Noise Asymmetry under IIT 4.0 (2026) (n = 7)."""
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

PROFILES = {
    "uniform_008": (0.08, 0.08, 0.08, 0.08, 0.08, 0.08, 0.08),
    "federal_rigid": (0.08, 0.08, 0.08, 0.08, 0.08, 0.08, 0.0),
    "triad_A_rigid": (0.0, 0.0, 0.0, 0.08, 0.08, 0.08, 0.08),
    "triads_rigid_federal_noisy": (0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.08),
    "local_high_noise": (0.16, 0.16, 0.16, 0.16, 0.16, 0.16, 0.04),
    "federal_high_noise": (0.04, 0.04, 0.04, 0.04, 0.04, 0.04, 0.16),
}
STATES = (
    (0, 0, 0, 0, 0, 0, 0),
    (1, 0, 1, 0, 1, 0, 1),
    (1, 1, 0, 1, 0, 0, 1),
    (0, 1, 1, 1, 1, 0, 0),
)
FORMALISMS = ("IIT_4_0_2026", "IIT_4_0_2023")

def build_tpm(eps_vec: tuple[float, ...]) -> np.ndarray:
    tpm = np.zeros((128, 7), dtype=float)
    for x in range(128):
        b = [(x >> u) & 1 for u in range(7)]
        nxt = [
            b[2] ^ b[6],
            b[0] ^ b[2],
            b[1] ^ b[6],
            b[5] ^ b[6],
            b[3] ^ b[5],
            b[4] ^ b[6],
            b[0] ^ b[1] ^ b[3] ^ b[4],
        ]
        for u in range(7):
            e = eps_vec[u]
            tpm[x, u] = (1.0 - e) if nxt[u] == 1 else e
    return tpm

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
for pname, eps_vec in PROFILES.items():
    tpm = build_tpm(eps_vec)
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
                "profile": pname,
                "formalism": form,
                "state": list(st),
                "status": status,
                "phi_s": phi_s,
                "normalized_phi": norm_phi,
            })

perm = (6, 3, 4, 5, 0, 1, 2)
inv_checks = []
for pname in ("uniform_008", "federal_rigid", "triad_A_rigid", "triads_rigid_federal_noisy"):
    tpm = build_tpm(PROFILES[pname])
    st = (1, 0, 1, 0, 1, 0, 1)
    phi1 = float(pyphi.System(pyphi.Substrate(tpm), st).sia(formalism="IIT_4_0_2026").phi)
    tpm_p = permute_sbn(tpm, perm)
    st_p = tuple(st[p] for p in perm)
    phi2 = float(pyphi.System(pyphi.Substrate(tpm_p), st_p).sia(formalism="IIT_4_0_2026").phi)
    diff = abs(phi1 - phi2)
    inv_checks.append({"profile": pname, "diff": diff, "pass": diff < 1e-12})

elapsed = time.perf_counter() - t0
_, peak = tracemalloc.get_traced_memory()
tracemalloc.stop()

out = {
    "study": "pyphi2_iit2026_federated_noise_asymmetry_n7",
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
print(f"DONE S30 ({out['pyphi_version']}) in {elapsed:.2f}s, peak={out['peak_memory_mb']:.2f}MB, evals={len(grid)}, inv_fails={out['inv_failures']}")
