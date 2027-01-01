import json, sys, time, tracemalloc
import numpy as np
import pyphi

out_path = sys.argv[1]

def build_coopt_n6(mode, eps):
    hi, lo = 1.0 - eps, eps
    sbn = np.zeros((64, 6), dtype=float)
    for s in range(64):
        p0, p1, m0, m1, u0, u1 = [(s >> u) & 1 for u in range(6)]
        if mode == "threat":
            vals = [p0 | p1, p0 & p1, p0 | p1, p0 | m0, m0 | m1, m0 & m1]
        elif mode == "blackmail":
            vals = [p0 ^ p1, p0 | p1, p0 | (u0 & m1), p1 | (u1 & m0), m0 ^ m1, m0 | m1]
        elif mode == "inspiration":
            vals = [p1 ^ m0, p0 ^ u0, p0 ^ m1 ^ u0, p1 ^ m0 ^ u1, m0 ^ u1, m1 ^ u0]
        elif mode == "reason":
            vals = [p1 ^ m0 ^ u1, p0 ^ m1 ^ u0, m1 ^ p0 ^ u0, m0 ^ p1 ^ u1, u1 ^ m0 ^ p0, u0 ^ m1 ^ p1]
        else:
            raise ValueError(mode)
        sbn[s] = [hi if v else lo for v in vals]
    return sbn

tracemalloc.start()
t0 = time.perf_counter()
modes = ["threat", "blackmail", "inspiration", "reason"]
eps_list = [0.02, 0.05, 0.10, 0.15, 0.20, 0.30, 0.40]
states = [(0,)*6, (1,0,1,0,1,0)]
rows = []

for form, preset in [("IIT_4_0_2026", pyphi.iit4_2026), ("IIT_4_0_2023", pyphi.iit4_2023)]:
    with pyphi.config.override(**preset, progress_bars=False):
        for mode in modes:
            for eps in eps_list:
                sub = pyphi.Substrate(build_coopt_n6(mode, eps))
                for st in states:
                    sia = pyphi.System(sub, st).sia()
                    rows.append({"formalism": form, "mode": mode, "eps": eps, "state": list(st), "phi_s": float(sia.phi)})

perm = [4, 5, 2, 3, 0, 1]
inv = []
with pyphi.config.override(**pyphi.iit4_2026, progress_bars=False):
    for mode in modes:
        sbn = build_coopt_n6(mode, 0.10)
        st = (1, 0, 1, 0, 0, 1)
        phi0 = float(pyphi.System(pyphi.Substrate(sbn), st).sia().phi)
        sbn6 = sbn.reshape((2,)*6 + (6,), order="F")
        sbnp = np.transpose(sbn6, perm + [6])[..., perm].reshape((64, 6), order="F")
        phip = float(pyphi.System(pyphi.Substrate(sbnp), tuple(st[p] for p in perm)).sia().phi)
        inv.append({"mode": mode, "diff": abs(phi0 - phip)})

elapsed = time.perf_counter() - t0
_, peak = tracemalloc.get_traced_memory()
tracemalloc.stop()
out = {"version": pyphi.__version__, "elapsed_sec": round(elapsed, 3), "peak_mem_mb": round(peak / (1024*1024), 3), "rows": rows, "invariance": inv}
with open(out_path, "w") as f:
    json.dump(out, f, indent=2)
print(f"Study 54 done ({pyphi.__version__}): {len(rows)} evals in {elapsed:.2f}s, peak {out['peak_mem_mb']} MB")
