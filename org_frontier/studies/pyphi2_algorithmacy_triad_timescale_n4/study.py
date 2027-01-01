import json, sys, time, tracemalloc
import numpy as np
import pyphi

out_path = sys.argv[1]

def build_regime_det(name):
    sbn = np.zeros((16, 4), dtype=float)
    for s in range(16):
        u0, u1, m, p = [(s >> u) & 1 for u in range(4)]
        if name == "oracy":
            vals = [u1, u0 ^ m, m ^ p, u0 ^ p]
        elif name == "literacy":
            vals = [m, u0 ^ m, u1 ^ p, u0 ^ u1 ^ m]
        elif name == "algorithmacy_opaque":
            vals = [p, p, p, p]
        elif name == "algorithmacy_audited":
            vals = [p ^ m, u0 ^ p, u1 ^ m, u0 ^ u1 ^ p]
        sbn[s] = [1.0 if v else 0.0 for v in vals]
    return sbn

tracemalloc.start()
t0 = time.perf_counter()
regimes = ["oracy", "literacy", "algorithmacy_opaque", "algorithmacy_audited"]
taus = [1, 2, 3, 4]
states = [(0,0,0,0), (1,0,1,0), (0,1,0,1), (1,1,0,1)]
rows = []
with pyphi.config.override(**pyphi.iit4_2026, progress_bars=False):
    for reg in regimes:
        base_sub = pyphi.Substrate(build_regime_det(reg))
        for tau in taus:
            tpm_tau = pyphi.timescale.run_tpm(base_sub.tpm, tau) if tau > 1 else base_sub.tpm
            sub_tau = pyphi.Substrate(tpm_tau)
            for st in states:
                try:
                    phi_v = float(pyphi.System(sub_tau, st).sia().phi)
                    rows.append({"regime": reg, "tau": tau, "state": list(st), "reachable": True, "phi_s": phi_v})
                except pyphi.exceptions.StateUnreachableError:
                    rows.append({"regime": reg, "tau": tau, "state": list(st), "reachable": False, "phi_s": 0.0})
    perm = [1, 0, 3, 2]
    inv = []
    for reg in ["oracy", "literacy", "algorithmacy_audited"]:
        sbn = build_regime_det(reg); st = (0,0,0,0)
        sub0 = pyphi.Substrate(pyphi.timescale.run_tpm(pyphi.Substrate(sbn).tpm, 2))
        phi0 = float(pyphi.System(sub0, st).sia().phi)
        sbn4 = sbn.reshape((2,2,2,2,4), order="F")
        sbnp = np.transpose(sbn4, perm + [4])[..., perm].reshape((16,4), order="F")
        subp = pyphi.Substrate(pyphi.timescale.run_tpm(pyphi.Substrate(sbnp).tpm, 2))
        phip = float(pyphi.System(subp, tuple(st[p] for p in perm)).sia().phi)
        inv.append({"regime": reg, "diff": abs(phi0 - phip)})
elapsed = time.perf_counter() - t0
_, peak = tracemalloc.get_traced_memory()
tracemalloc.stop()
out = {"version": pyphi.__version__, "elapsed_sec": round(elapsed, 3), "peak_mem_mb": round(peak/(1024*1024), 3), "rows": rows, "invariance": inv}
with open(out_path, "w") as f:
    json.dump(out, f, indent=2)
print(f"Study 65 done ({pyphi.__version__}): {len(rows)} evals in {elapsed:.2f}s, peak {out['peak_mem_mb']} MB")
