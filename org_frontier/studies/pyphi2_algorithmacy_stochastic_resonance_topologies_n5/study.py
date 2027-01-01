import json, sys, time, tracemalloc
import numpy as np
import pyphi

out_path = sys.argv[1]

def build_topo(name, eps):
    hi, lo = 1.0 - eps, eps
    sbn = np.zeros((32, 5), dtype=float)
    for s in range(32):
        u = [(s >> i) & 1 for i in range(5)]
        if name == "majority_mesh":
            vals = [int((u[(i-1)%5] + u[i] + u[(i+1)%5]) >= 2) for i in range(5)]
        elif name == "bidir_ring_and":
            vals = [u[(i-1)%5] & u[(i+1)%5] for i in range(5)]
        elif name == "parity_ring":
            vals = [u[(i-1)%5] ^ u[(i+1)%5] for i in range(5)]
        elif name == "mobius_reason":
            p, m0, m1, u0, u1 = u
            vals = [m0 ^ m1 ^ u0 ^ u1, p ^ m1 ^ u0, p ^ m0 ^ u1, p ^ m0 ^ u1, p ^ m1 ^ u0]
        elif name == "mobius_inspiration":
            p, m0, m1, u0, u1 = u
            vals = [p ^ m0, p ^ m1 ^ u0, p ^ m0 ^ u1, m0 ^ u1, m1 ^ u0]
        sbn[s] = [hi if v else lo for v in vals]
    return sbn

tracemalloc.start()
t0 = time.perf_counter()
topos = ["majority_mesh", "bidir_ring_and", "parity_ring", "mobius_reason", "mobius_inspiration"]
eps_list = [0.01, 0.02, 0.04, 0.06, 0.08, 0.12, 0.18, 0.25, 0.35]
states = [(0,0,0,0,0), (1,0,1,0,1), (0,1,0,1,0), (1,1,0,0,1)]
rows = []
for form_name, preset in [("IIT_4_0_2026", pyphi.iit4_2026), ("IIT_4_0_2023", pyphi.iit4_2023)]:
    with pyphi.config.override(**preset, progress_bars=False):
        for topo in topos:
            for eps in eps_list:
                sub = pyphi.Substrate(build_topo(topo, eps))
                for st in states:
                    sia = pyphi.System(sub, st).sia()
                    rows.append({"form": form_name, "topo": topo, "eps": eps, "state": list(st), "phi_s": float(sia.phi), "norm_phi": float(sia.normalized_phi)})

perm = [1, 2, 3, 4, 0]
inv = []
with pyphi.config.override(**pyphi.iit4_2026, progress_bars=False):
    for topo in topos:
        sbn = build_topo(topo, 0.08); st = (1,0,1,0,0)
        phi0 = float(pyphi.System(pyphi.Substrate(sbn), st).sia().phi)
        sbn5 = sbn.reshape((2,)*5 + (5,), order="F")
        sbnp = np.transpose(sbn5, perm + [5])[..., perm].reshape((32, 5), order="F")
        phip = float(pyphi.System(pyphi.Substrate(sbnp), tuple(st[p] for p in perm)).sia().phi)
        inv.append({"topo": topo, "diff": abs(phi0 - phip)})

elapsed = time.perf_counter() - t0
_, peak = tracemalloc.get_traced_memory()
tracemalloc.stop()
out = {"version": pyphi.__version__, "elapsed_sec": round(elapsed, 3), "peak_mem_mb": round(peak/(1024*1024), 3), "rows": rows, "invariance": inv}
with open(out_path, "w") as f:
    json.dump(out, f, indent=2)
print(f"Study 66 done ({pyphi.__version__}): {len(rows)} evals in {elapsed:.2f}s, peak {out['peak_mem_mb']} MB")
