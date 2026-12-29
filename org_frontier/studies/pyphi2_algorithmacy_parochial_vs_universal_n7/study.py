import json, sys, time, tracemalloc
import numpy as np
import pyphi

out_path = sys.argv[1]

def build_w(bridge, bidirectional):
    # Cluster A: 0,1,2; Cluster B: 3,4,5; Mediator/Bridge: 6
    w = np.zeros((7, 7), dtype=float)
    for c in [(0,1,2), (3,4,5)]:
        for i in range(3):
            a, b = c[i], c[(i+1)%3]
            w[a, b] = 0.55; w[b, a] = 0.55
    if bridge > 0:
        for u in (0, 3):
            w[6, u] = bridge
            if bidirectional:
                w[u, 6] = bridge
    return w

tracemalloc.start()
t0 = time.perf_counter()
bridges = [0.0, 0.25, 0.50, 0.75]
states = [(0,)*7, (1,0,1,0,1,0,1), (0,1,0,1,0,1,0), (1,1,1,0,0,0,1)]
rows = []
with pyphi.config.override(**pyphi.iit4_2026, progress_bars=False):
    for mode, bidir in [("symbolic_bidirectional", True), ("opaque_unilateral", False)]:
        for br in bridges:
            sub = pyphi.Substrate(pyphi.substrate_generator.build_tpm(pyphi.substrate_generator.ising.probability, build_w(br, bidir), temperature=1.2))
            for st in states:
                rows.append({"mode": mode, "bridge": br, "state": list(st), "phi_s": float(pyphi.System(sub, st).sia().phi)})
    perm = [3, 4, 5, 0, 1, 2, 6]
    inv = []
    for bidir in [True, False]:
        for br in [0.25, 0.75]:
            w = build_w(br, bidir)
            st = (1,0,1,0,0,1,0)
            phi0 = float(pyphi.System(pyphi.Substrate(pyphi.substrate_generator.build_tpm(pyphi.substrate_generator.ising.probability, w, temperature=1.2)), st).sia().phi)
            wp = w[np.ix_(perm, perm)]
            phip = float(pyphi.System(pyphi.Substrate(pyphi.substrate_generator.build_tpm(pyphi.substrate_generator.ising.probability, wp, temperature=1.2)), tuple(st[p] for p in perm)).sia().phi)
            inv.append({"bidir": bidir, "bridge": br, "diff": abs(phi0 - phip)})
elapsed = time.perf_counter() - t0
_, peak = tracemalloc.get_traced_memory()
tracemalloc.stop()
out = {"version": pyphi.__version__, "elapsed_sec": round(elapsed, 3), "peak_mem_mb": round(peak/(1024*1024), 3), "rows": rows, "invariance": inv}
with open(out_path, "w") as f:
    json.dump(out, f, indent=2)
print(f"Study 60 done ({pyphi.__version__}): {len(rows)} n=7 evals in {elapsed:.2f}s, peak {out['peak_mem_mb']} MB")
