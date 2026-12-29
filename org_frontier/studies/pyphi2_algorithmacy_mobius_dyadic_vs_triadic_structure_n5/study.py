import json, sys, time, tracemalloc
import numpy as np
import pyphi

out_path = sys.argv[1]

def build_arch(arch, eps):
    hi, lo = 1.0 - eps, eps
    sbn = np.zeros((32, 5), dtype=float)
    for s in range(32):
        u = [(s >> i) & 1 for i in range(5)]
        if arch == "dyadic_oracy":
            vals = [u[(i-1)%5] ^ u[(i+1)%5] for i in range(5)]
        elif arch == "moderated_literacy":
            m = u[0]
            vals = [u[1]^u[2]^u[3]^u[4], m^u[2], m^u[3], m^u[4], m^u[1]]
        elif arch == "triadic_opaque":
            p, m0, m1, a, b = u
            vals = [p, p, p, m0, m1]
        elif arch == "triadic_reciprocal":
            p, m0, m1, a, b = u
            vals = [m0^m1^a^b, p^m1^a, p^m0^b, p^m0^b, p^m1^a]
        sbn[s] = [hi if v else lo for v in vals]
    return sbn

def get_n_rel(res):
    v = getattr(res.relations, "num_relations", 0)
    return int(v() if callable(v) else v)

tracemalloc.start()
t0 = time.perf_counter()
archs = ["dyadic_oracy", "moderated_literacy", "triadic_opaque", "triadic_reciprocal"]
states = [(0,)*5, (1,0,1,0,1), (0,1,0,1,0), (1,1,0,0,1)]
rows = []
with pyphi.config.override(**pyphi.iit4_2026, progress_bars=False):
    for arch in archs:
        for eps in (0.06, 0.14):
            sub = pyphi.Substrate(build_arch(arch, eps))
            for st in states:
                res = pyphi.analyze(sub, st)
                rows.append({"arch": arch, "eps": eps, "state": list(st), "phi_s": float(res.sia.phi), "big_phi": float(res.big_phi), "n_dist": len(res.distinctions), "n_rel": get_n_rel(res)})
elapsed = time.perf_counter() - t0
_, peak = tracemalloc.get_traced_memory()
tracemalloc.stop()
out = {"version": pyphi.__version__, "elapsed_sec": round(elapsed, 3), "peak_mem_mb": round(peak/(1024*1024), 3), "rows": rows}
with open(out_path, "w") as f:
    json.dump(out, f, indent=2)
print(f"Study 76 done ({pyphi.__version__}): {len(rows)} n=5 analyze() in {elapsed:.2f}s, peak {out['peak_mem_mb']} MB")
