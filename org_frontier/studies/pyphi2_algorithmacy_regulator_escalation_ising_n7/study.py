import json, sys, time, tracemalloc
import numpy as np
import pyphi

out_path = sys.argv[1]

def build_w(reg, independent):
    # 0=Platform, 1,2=Mediators, 3,4,5=Users, 6=Regulator
    w = np.zeros((7, 7), dtype=float)
    w[0, 1] = 0.65; w[0, 2] = 0.65
    w[1, 3] = 0.6; w[1, 4] = 0.6; w[2, 4] = 0.6; w[2, 5] = 0.6
    w[3, 4] = 0.35; w[4, 5] = 0.35; w[5, 3] = 0.35
    if reg > 0:
        w[3, 6] = reg; w[5, 6] = reg  # users escalate to regulator
        w[6, 0] = reg if independent else 0.0  # independent regulator constrains platform
        w[0, 6] = reg  # platform reports to / lobbies regulator
        if independent:
            w[6, 1] = 0.5 * reg; w[6, 2] = 0.5 * reg
    return w

tracemalloc.start()
t0 = time.perf_counter()
regs = [0.0, 0.3, 0.6, 0.9]
states = [(0,)*7, (1,0,1,0,1,0,1), (0,1,0,1,0,1,0), (1,1,0,0,1,1,0)]
rows = []
with pyphi.config.override(**pyphi.iit4_2026, progress_bars=False):
    for mode, indep in [("independent_regulator", True), ("coopted_regulator", False)]:
        for r in regs:
            sub = pyphi.Substrate(pyphi.substrate_generator.build_tpm(pyphi.substrate_generator.ising.probability, build_w(r, indep), temperature=1.2))
            for st in states:
                rows.append({"mode": mode, "reg": r, "state": list(st), "phi_s": float(pyphi.System(sub, st).sia().phi)})
    perm = [0, 2, 1, 5, 4, 3, 6]
    inv = []
    for indep in [True, False]:
        for r in [0.3, 0.9]:
            w = build_w(r, indep)
            st = (1,0,1,0,0,1,0)
            phi0 = float(pyphi.System(pyphi.Substrate(pyphi.substrate_generator.build_tpm(pyphi.substrate_generator.ising.probability, w, temperature=1.2)), st).sia().phi)
            wp = w[np.ix_(perm, perm)]
            phip = float(pyphi.System(pyphi.Substrate(pyphi.substrate_generator.build_tpm(pyphi.substrate_generator.ising.probability, wp, temperature=1.2)), tuple(st[p] for p in perm)).sia().phi)
            inv.append({"indep": indep, "reg": r, "diff": abs(phi0 - phip)})
elapsed = time.perf_counter() - t0
_, peak = tracemalloc.get_traced_memory()
tracemalloc.stop()
out = {"version": pyphi.__version__, "elapsed_sec": round(elapsed, 3), "peak_mem_mb": round(peak/(1024*1024), 3), "rows": rows, "invariance": inv}
with open(out_path, "w") as f:
    json.dump(out, f, indent=2)
print(f"Study 62 done ({pyphi.__version__}): {len(rows)} n=7 evals in {elapsed:.2f}s, peak {out['peak_mem_mb']} MB")
