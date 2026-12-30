import json, sys, time, tracemalloc
import numpy as np
import pyphi

out_path = sys.argv[1]

def build_w_n8(regime):
    w = np.zeros((8, 8), dtype=float)
    if regime == "dyadic_oracy":
        for i in range(8):
            w[i, (i + 1) % 8] = 0.55
            w[(i + 1) % 8, i] = 0.55
    elif regime == "moderated_literacy":
        # Unit 0 is shared symbolic medium; units 1..7 form local ring + bidirectional hub
        for i in range(1, 8):
            w[0, i] = 0.45
            w[i, 0] = 0.45
            nxt = 1 + (i % 7)
            w[i, nxt] = 0.45
            w[nxt, i] = 0.45
    elif regime == "opaque_algorithmacy":
        # Unit 0 unilaterally drives 1..7 with zero reverse coupling
        for i in range(1, 8):
            w[0, i] = 0.75
            nxt = 1 + (i % 7)
            w[i, nxt] = 0.35
    else:
        raise ValueError(regime)
    return w

tracemalloc.start()
t0 = time.perf_counter()
regimes = ["dyadic_oracy", "moderated_literacy", "opaque_algorithmacy"]
temps = [0.9, 1.2, 1.5]
states = [(0,)*8, (1,0,1,0,1,0,1,0), (0,1,1,0,0,1,1,0), (1,1,0,0,1,1,0,0)]
rows = []

with pyphi.config.override(**pyphi.iit4_2026, progress_bars=False):
    for reg in regimes:
        w = build_w_n8(reg)
        for temp in temps:
            sub = pyphi.Substrate(pyphi.substrate_generator.build_tpm(pyphi.substrate_generator.ising.probability, w, temperature=temp))
            for st in states:
                sia = pyphi.System(sub, st).sia()
                rows.append({"regime": reg, "temp": temp, "state": list(st), "phi_s": float(sia.phi)})

    perm = [0, 3, 4, 5, 6, 7, 1, 2]
    inv = []
    for reg in regimes:
        w = build_w_n8(reg)
        st = (1,0,1,0,0,1,0,1)
        sub0 = pyphi.Substrate(pyphi.substrate_generator.build_tpm(pyphi.substrate_generator.ising.probability, w, temperature=1.2))
        phi0 = float(pyphi.System(sub0, st).sia().phi)
        wp = w[np.ix_(perm, perm)]
        subp = pyphi.Substrate(pyphi.substrate_generator.build_tpm(pyphi.substrate_generator.ising.probability, wp, temperature=1.2))
        stp = tuple(st[p] for p in perm)
        phip = float(pyphi.System(subp, stp).sia().phi)
        inv.append({"regime": reg, "diff": abs(phi0 - phip)})

elapsed = time.perf_counter() - t0
_, peak = tracemalloc.get_traced_memory()
tracemalloc.stop()
out = {"version": pyphi.__version__, "elapsed_sec": round(elapsed, 3), "peak_mem_mb": round(peak / (1024*1024), 3), "rows": rows, "invariance": inv}
with open(out_path, "w") as f:
    json.dump(out, f, indent=2)
print(f"Study 50 done ({pyphi.__version__}): {len(rows)} n=8 evals in {elapsed:.2f}s, peak {out['peak_mem_mb']} MB")
