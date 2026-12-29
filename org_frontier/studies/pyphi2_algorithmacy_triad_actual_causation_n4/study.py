import json, sys, time, tracemalloc
import numpy as np
import pyphi

out_path = sys.argv[1]

def build_triad_n4(reg, eps=0.10):
    hi, lo = 1.0 - eps, eps
    sbn = np.zeros((16, 4), dtype=float)
    for s in range(16):
        u = [(s >> i) & 1 for i in range(4)]
        if reg == "oracy":
            vals = [u[(i-1)%4] ^ u[(i+1)%4] for i in range(4)]
        elif reg == "literacy":
            m = u[0]
            vals = [u[1]^u[2]^u[3], m^u[2], m^u[3], m^u[1]]
        elif reg == "algorithmacy_opaque":
            vals = [u[0], u[0], u[1], u[1]]
        elif reg == "algorithmacy_audited":
            p, m, a, b = u
            vals = [m^a^b, p^a^b, p^m^b, p^m^a]
        sbn[s] = [hi if v else lo for v in vals]
    return sbn

tracemalloc.start()
t0 = time.perf_counter()
regimes = ["oracy", "literacy", "algorithmacy_opaque", "algorithmacy_audited"]
transitions = [
    ((0,0,0,0), (0,0,0,0)),
    ((1,0,1,0), (0,1,0,1)),
    ((0,1,0,1), (1,0,1,0)),
    ((1,1,0,0), (0,1,1,0)),
]
rows = []
with pyphi.config.override(progress_bars=False):
    for reg in regimes:
        sub = pyphi.Substrate(build_triad_n4(reg))
        for b, a in transitions:
            tr = pyphi.actual.Transition(sub, b, a, (0,1,2,3), (0,1,2,3))
            acc = pyphi.actual.account(tr)
            sia = pyphi.actual.sia(tr)
            rows.append({
                "regime": reg, "before": list(b), "after": list(a),
                "ac_alpha": float(sia.alpha),
                "sum_cause": float(sum(l.alpha for l in acc.irreducible_causes)),
                "sum_effect": float(sum(l.alpha for l in acc.irreducible_effects)),
            })
elapsed = time.perf_counter() - t0
_, peak = tracemalloc.get_traced_memory()
tracemalloc.stop()
out = {"version": pyphi.__version__, "elapsed_sec": round(elapsed, 3), "peak_mem_mb": round(peak/(1024*1024), 3), "rows": rows}
with open(out_path, "w") as f:
    json.dump(out, f, indent=2)
print(f"Study 79 done ({pyphi.__version__}): {len(rows)} AC n=4 evals in {elapsed:.2f}s, peak {out['peak_mem_mb']} MB")
