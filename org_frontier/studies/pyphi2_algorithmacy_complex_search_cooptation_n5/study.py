import itertools, json, sys, time, tracemalloc
import numpy as np
import pyphi

out_path = sys.argv[1]

def build_mode_n5(mode, eps):
    hi, lo = 1.0 - eps, eps
    sbn = np.zeros((32, 5), dtype=float)
    for s in range(32):
        p, m0, m1, u0, u1 = [(s >> u) & 1 for u in range(5)]
        if mode == "threat":
            # Platform (0) + Mediator 0 (1) form a tight 2-unit core; rest forced unilaterally
            vals = [p ^ m0, p | m0, p, m0, m1]
        elif mode == "blackmail":
            vals = [p ^ m0, p ^ m1, p | (m0 & u0), m0, m1]
        elif mode == "inspiration":
            vals = [p ^ m0, p ^ m1 ^ u0, p ^ m0 ^ u1, m0 ^ u1, m1 ^ u0]
        elif mode == "reason":
            vals = [m0 ^ m1 ^ u0 ^ u1, p ^ m1 ^ u0, p ^ m0 ^ u1, p ^ m0 ^ u1, p ^ m1 ^ u0]
        else:
            raise ValueError(mode)
        sbn[s] = [hi if v else lo for v in vals]
    return sbn

tracemalloc.start()
t0 = time.perf_counter()
modes = ["threat", "blackmail", "inspiration", "reason"]
eps_list = [0.08, 0.14]
states = [(0,0,0,0,0), (1,0,1,0,1), (0,1,0,1,0)]
rows = []

with pyphi.config.override(**pyphi.iit4_2026, progress_bars=False):
    for mode in modes:
        for eps in eps_list:
            sub = pyphi.Substrate(build_mode_n5(mode, eps))
            for st in states:
                best_phi = -1.0
                best_subset = ()
                for r in range(1, 6):
                    for subset in itertools.combinations(range(5), r):
                        phi_val = float(pyphi.System(sub, st, subset=subset).sia().phi)
                        if phi_val > best_phi + 1e-12 or (abs(phi_val - best_phi) <= 1e-12 and len(subset) > len(best_subset)):
                            best_phi = phi_val
                            best_subset = subset
                rows.append({
                    "mode": mode, "eps": eps, "state": list(st),
                    "max_phi_s": best_phi, "complex_size": len(best_subset), "complex": list(best_subset),
                })

elapsed = time.perf_counter() - t0
_, peak = tracemalloc.get_traced_memory()
tracemalloc.stop()
out = {"version": pyphi.__version__, "elapsed_sec": round(elapsed, 3), "peak_mem_mb": round(peak / (1024*1024), 3), "rows": rows}
with open(out_path, "w") as f:
    json.dump(out, f, indent=2)
print(f"Study 52 done ({pyphi.__version__}): {len(rows)}x31 subset searches in {elapsed:.2f}s, peak {out['peak_mem_mb']} MB")
