import json, sys, time, tracemalloc
import numpy as np
import pyphi

out_path = sys.argv[1]
max_n = int(sys.argv[2]) if len(sys.argv) > 2 else 10

def build_w_hier(n, aud):
    # 0=Platform, 1=Mediator, 2=Auditor, 3..n-1=Users
    w = np.zeros((n, n), dtype=float)
    w[0, 1] = 0.65
    for u in range(3, n):
        w[1, u] = 0.55
        w[u, 3 + ((u - 2) % (n - 3))] = 0.35
    if aud > 0:
        w[0, 2] = aud; w[2, 0] = aud
        w[1, 2] = 0.5 * aud; w[2, 1] = 0.5 * aud
        w[3, 2] = aud; w[n - 1, 2] = aud
        w[2, 3] = 0.5 * aud; w[2, n - 1] = 0.5 * aud
    return w

rows = []
for n in range(6, max_n + 1):
    tracemalloc.start()
    t0 = time.perf_counter()
    states = [(0,)*n, tuple(i % 2 for i in range(n))]
    n_rows = []
    with pyphi.config.override(**pyphi.iit4_2026, progress_bars=False):
        for aud in (0.0, 0.8):
            sub = pyphi.Substrate(pyphi.substrate_generator.build_tpm(pyphi.substrate_generator.ising.probability, build_w_hier(n, aud), temperature=1.2))
            for st in states:
                sia = pyphi.System(sub, st).sia()
                n_rows.append({"n": n, "aud": aud, "state": list(st), "phi_s": float(sia.phi)})
    dt = time.perf_counter() - t0
    _, pk = tracemalloc.get_traced_memory()
    tracemalloc.stop()
    for r in n_rows:
        r["n_elapsed_s"] = round(dt, 4)
        r["n_peak_mb"] = round(pk / (1024 * 1024), 3)
    rows.extend(n_rows)
    print(f"  n={n} ({pyphi.__version__}): 4 evals in {dt:.3f}s, peak {pk/(1024*1024):.2f} MB", flush=True)

with open(out_path, "w") as f:
    json.dump({"version": pyphi.__version__, "rows": rows}, f, indent=2)
print(f"Study 85 done ({pyphi.__version__}): {len(rows)} evals up to n={max_n}")
