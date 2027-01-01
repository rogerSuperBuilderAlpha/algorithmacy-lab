import json, sys, time, tracemalloc
import numpy as np
import pyphi

out_path = sys.argv[1]

def build_w(r, m2p):
    # 0=Platform, 1,2=Mediators, 3,4,5=Users
    w = np.zeros((6, 6), dtype=float)
    w[0, 1] = 0.7; w[0, 2] = 0.7
    w[1, 0] = m2p; w[2, 0] = m2p
    w[1, 3] = 0.7; w[1, 4] = 0.7; w[2, 4] = 0.7; w[2, 5] = 0.7
    w[3, 1] = r; w[4, 1] = r; w[4, 2] = r; w[5, 2] = r
    w[3, 4] = 0.35; w[4, 5] = 0.35; w[5, 3] = 0.35
    return w

tracemalloc.start()
t0 = time.perf_counter()
rs = [0.0, 0.2, 0.4, 0.6, 0.8]
m2ps = [0.0, 0.3]
states = [(0,)*6, (1,0,1,0,1,0), (0,1,0,1,0,1), (1,1,0,0,1,1)]
rows = []
with pyphi.config.override(**pyphi.iit4_2026, progress_bars=False):
    for m2p in m2ps:
        for r in rs:
            sub = pyphi.Substrate(pyphi.substrate_generator.build_tpm(pyphi.substrate_generator.ising.probability, build_w(r, m2p), temperature=1.2))
            for st in states:
                rows.append({"m2p": m2p, "r": r, "state": list(st), "phi_s": float(pyphi.System(sub, st).sia().phi)})
    perm = [0, 2, 1, 5, 4, 3]
    inv = []
    for m2p in m2ps:
        for r in [0.2, 0.6]:
            w = build_w(r, m2p)
            st = (1,0,1,0,0,1)
            phi0 = float(pyphi.System(pyphi.Substrate(pyphi.substrate_generator.build_tpm(pyphi.substrate_generator.ising.probability, w, temperature=1.2)), st).sia().phi)
            wp = w[np.ix_(perm, perm)]
            phip = float(pyphi.System(pyphi.Substrate(pyphi.substrate_generator.build_tpm(pyphi.substrate_generator.ising.probability, wp, temperature=1.2)), tuple(st[p] for p in perm)).sia().phi)
            inv.append({"m2p": m2p, "r": r, "diff": abs(phi0 - phip)})
elapsed = time.perf_counter() - t0
_, peak = tracemalloc.get_traced_memory()
tracemalloc.stop()
out = {"version": pyphi.__version__, "elapsed_sec": round(elapsed, 3), "peak_mem_mb": round(peak/(1024*1024), 3), "rows": rows, "invariance": inv}
with open(out_path, "w") as f:
    json.dump(out, f, indent=2)
print(f"Study 59 done ({pyphi.__version__}): {len(rows)} evals in {elapsed:.2f}s, peak {out['peak_mem_mb']} MB")
