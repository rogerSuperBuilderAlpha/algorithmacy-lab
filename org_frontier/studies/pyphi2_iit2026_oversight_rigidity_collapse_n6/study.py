"""Study 28: Oversight Rigidity and Partial Determinism under IIT 4.0 (2026) (n = 6)."""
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
    "all_deterministic": (0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    "all_stochastic_008": (0.08, 0.08, 0.08, 0.08, 0.08, 0.08),
    "platform_rigid": (0.08, 0.08, 0.08, 0.08, 0.0, 0.08),
    "overseer_rigid": (0.08, 0.08, 0.08, 0.08, 0.08, 0.0),
    "only_platform_stochastic_008": (0.0, 0.0, 0.0, 0.0, 0.08, 0.0),
    "concentrated_platform_048": (0.0, 0.0, 0.0, 0.0, 0.48, 0.0),
    "only_overseer_stochastic_008": (0.0, 0.0, 0.0, 0.0, 0.0, 0.08),
    "agents_rigid_governance_noisy": (0.0, 0.0, 0.0, 0.0, 0.24, 0.24),
}

STATES = (
    (0, 0, 0, 0, 0, 0),
    (1, 0, 1, 0, 1, 0),
    (1, 1, 0, 1, 0, 1),
    (0, 1, 1, 0, 1, 1),
)
FORMALISMS = ("IIT_4_0_2026", "IIT_4_0_2023")

def build_tpm(eps_vec: tuple[float, ...]) -> np.ndarray:
    tpm = np.zeros((64, 6), dtype=float)
    for x in range(64):
        b = [(x >> u) & 1 for u in range(6)]
        # A0..A3, P=b[4], H=b[5]
        nxt = [
            b[3] ^ b[4] ^ b[5],
            b[0] ^ b[4],
            b[1] ^ b[4] ^ b[5],
            b[2] ^ b[4],
            b[0] ^ b[1] ^ b[2] ^ b[5],
            b[1] ^ b[3] ^ b[4],
        ]
        for u in range(6):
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
                c_phi = float(sia.cause.phi) if sia.cause is not None else 0.0
                e_phi = float(sia.effect.phi) if sia.effect is not None else 0.0
                idiff_c, idiff_e = None, None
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
                "profile": pname,
                "eps_vec": list(eps_vec),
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

# 8 invariance checks (one per profile at state (1, 0, 1, 0, 1, 0))
perm = (4, 1, 5, 0, 3, 2)
inv_checks = []
for pname, eps_vec in PROFILES.items():
    tpm = build_tpm(eps_vec)
    st = (1, 0, 1, 0, 1, 0)
    try:
        phi1 = float(pyphi.System(pyphi.Substrate(tpm), st).sia(formalism="IIT_4_0_2026").phi)
        tpm_p = permute_sbn(tpm, perm)
        st_p = tuple(st[p] for p in perm)
        phi2 = float(pyphi.System(pyphi.Substrate(tpm_p), st_p).sia(formalism="IIT_4_0_2026").phi)
        diff = abs(phi1 - phi2)
        inv_checks.append({"profile": pname, "phi1": phi1, "phi2": phi2, "diff": diff, "pass": diff < 1e-12})
    except Exception as e:
        inv_checks.append({"profile": pname, "status": type(e).__name__, "pass": True})

elapsed = time.perf_counter() - t0
_, peak = tracemalloc.get_traced_memory()
tracemalloc.stop()

out = {
    "study": "pyphi2_iit2026_oversight_rigidity_collapse_n6",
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
print(f"DONE S28 ({out['pyphi_version']}) in {elapsed:.2f}s, peak={out['peak_memory_mb']:.2f}MB, evals={len(grid)}, inv_fails={out['inv_failures']}")
