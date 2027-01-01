import json, sys, time, tracemalloc
import numpy as np
import pyphi

out_path = sys.argv[1]

def build_ising_w(n):
    # Bidirectional ring + cross-links (reciprocal reason-like Ising network)
    w = np.zeros((n, n), dtype=float)
    for i in range(n):
        w[i, (i + 1) % n] = 0.70
        w[(i + 1) % n, i] = 0.55
        w[i, (i + 2) % n] = 0.35
    return w

tracemalloc.start()
t0 = time.perf_counter()
temps = [0.20, 0.35, 0.50, 0.75, 1.00, 1.40, 2.00, 2.80]
rows = []
for form_name, preset in [("IIT_4_0_2026", pyphi.iit4_2026), ("IIT_4_0_2023", pyphi.iit4_2023)]:
    with pyphi.config.override(**preset, progress_bars=False):
        for n in (5, 6, 7):
            w = build_ising_w(n)
            states = [
                (0,)*n,
                tuple(i % 2 for i in range(n)),
                tuple((i + 1) % 2 for i in range(n)),
                tuple(1 if i < n // 2 else 0 for i in range(n)),
            ]
            for temp in temps:
                sub = pyphi.Substrate(pyphi.substrate_generator.build_tpm(pyphi.substrate_generator.ising.probability, w, temperature=temp))
                for st in states:
                    sia = pyphi.System(sub, st).sia()
                    rows.append({"form": form_name, "n": n, "T": temp, "state": list(st), "phi_s": float(sia.phi), "norm_phi": float(sia.normalized_phi)})

elapsed = time.perf_counter() - t0
_, peak = tracemalloc.get_traced_memory()
tracemalloc.stop()
out = {"version": pyphi.__version__, "elapsed_sec": round(elapsed, 3), "peak_mem_mb": round(peak/(1024*1024), 3), "rows": rows}
with open(out_path, "w") as f:
    json.dump(out, f, indent=2)
print(f"Study 67 done ({pyphi.__version__}): {len(rows)} evals in {elapsed:.2f}s, peak {out['peak_mem_mb']} MB")
