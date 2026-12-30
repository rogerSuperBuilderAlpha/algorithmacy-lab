import json, sys, time, tracemalloc
import numpy as np
import pyphi

out_path = sys.argv[1]

def build_simplex_n6(lam, omega, eps=0.10):
    # 6 units: 0,1=Platform, 2,3=Mediator, 4,5=User
    # Coercive pole (lam=0): one-way P->M->U forcing
    # Persuasive pole (lam=1): reciprocal triadic parity P<->M<->U<->P
    # Opacity omega in [0,1]: attenuates U->P and U->M reverse channel toward constant 0.5 baseline
    sbn = np.zeros((64, 6), dtype=float)
    hi, lo = 1.0 - eps, eps
    for s in range(64):
        p0, p1, m0, m1, u0, u1 = [(s >> u) & 1 for u in range(6)]
        c_probs = [
            hi if (p0 | p1) else lo,
            hi if (p0 & p1) else lo,
            hi if (p0 | p1) else lo,
            hi if (p0 | m0) else lo,
            hi if (m0 | m1) else lo,
            hi if (m0 & m1) else lo,
        ]
        p_probs = [
            hi if (p1 ^ m0 ^ u1) else lo,
            hi if (p0 ^ m1 ^ u0) else lo,
            hi if (m1 ^ p0 ^ u0) else lo,
            hi if (m0 ^ p1 ^ u1) else lo,
            hi if (u1 ^ m0 ^ p0) else lo,
            hi if (u0 ^ m1 ^ p1) else lo,
        ]
        # Opacity degrades platform & mediator sensitivity to users (units 0..3) toward non-user-dependent forcing
        op_probs = [
            hi if (p0 ^ p1) else lo,
            hi if (p0 | p1) else lo,
            hi if (p0 ^ m1) else lo,
            hi if (p1 ^ m0) else lo,
            p_probs[4],
            p_probs[5],
        ]
        for u in range(6):
            base = (1.0 - lam) * c_probs[u] + lam * p_probs[u]
            sbn[s, u] = (1.0 - omega) * base + omega * op_probs[u]
    return sbn

tracemalloc.start()
t0 = time.perf_counter()
lams = [0.0, 0.2, 0.4, 0.6, 0.8, 1.0]
omegas = [0.0, 0.5, 1.0]
states = [(0,0,0,0,0,0), (1,0,1,0,1,0), (0,1,0,1,0,1), (1,1,0,0,1,0)]
rows = []

for form, preset in [("IIT_4_0_2026", pyphi.iit4_2026), ("IIT_4_0_2023", pyphi.iit4_2023)]:
    with pyphi.config.override(**preset, progress_bars=False):
        for omega in omegas:
            for lam in lams:
                sub = pyphi.Substrate(build_simplex_n6(lam, omega))
                for st in states:
                    sia = pyphi.System(sub, st).sia()
                    rows.append({
                        "formalism": form, "omega": omega, "lambda": lam, "state": list(st),
                        "phi_s": float(sia.phi),
                    })

perm = [4, 5, 2, 3, 0, 1]
inv = []
with pyphi.config.override(**pyphi.iit4_2026, progress_bars=False):
    for omega in omegas:
        for lam in [0.4, 1.0]:
            sbn = build_simplex_n6(lam, omega)
            st = (1, 0, 1, 0, 0, 1)
            phi0 = float(pyphi.System(pyphi.Substrate(sbn), st).sia().phi)
            sbn6 = sbn.reshape((2,)*6 + (6,), order="F")
            sbnp = np.transpose(sbn6, perm + [6])[..., perm].reshape((64, 6), order="F")
            stp = tuple(st[p] for p in perm)
            phip = float(pyphi.System(pyphi.Substrate(sbnp), stp).sia().phi)
            inv.append({"omega": omega, "lambda": lam, "diff": abs(phi0 - phip)})

elapsed = time.perf_counter() - t0
_, peak = tracemalloc.get_traced_memory()
tracemalloc.stop()
out = {"version": pyphi.__version__, "elapsed_sec": round(elapsed, 3), "peak_mem_mb": round(peak / (1024*1024), 3), "rows": rows, "invariance": inv}
with open(out_path, "w") as f:
    json.dump(out, f, indent=2)
print(f"Study 48 done ({pyphi.__version__}): {len(rows)} evals in {elapsed:.2f}s, peak {out['peak_mem_mb']} MB")
