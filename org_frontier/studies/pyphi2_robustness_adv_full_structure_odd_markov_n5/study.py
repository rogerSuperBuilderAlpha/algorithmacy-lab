import json, sys, time, tracemalloc
import numpy as np
import pyphi

out_path = sys.argv[1]
all_states = [tuple((idx >> b) & 1 for b in range(5)) for idx in range(32)]

def sbu_to_sbs(sbu):
    sbs = np.ones((32, 32), dtype=float)
    for col, st in enumerate(all_states):
        for u in range(5):
            sbs[:, col] *= sbu[:, u] if st[u] == 1 else (1.0 - sbu[:, u])
    return sbs

def sbs_to_sbu(sbs):
    sbu = np.zeros((32, 5), dtype=float)
    for u in range(5):
        mask = np.array([st[u] == 1 for st in all_states])
        sbu[:, u] = sbs[:, mask].sum(axis=1)
    return np.clip(sbu, 0.0, 1.0)

rng = np.random.default_rng(1380)
parents = [[4,1], [0,2], [1,3], [2,4], [3,0,2]]
sbu0 = np.zeros((32, 5), dtype=float)
for idx, st in enumerate(all_states):
    for u in range(5):
        eps = 0.02 + 0.002 * u + float(rng.uniform(0.0, 0.0015))
        bit = sum(st[p] for p in parents[u]) % 2
        sbu0[idx, u] = (1.0 - eps) if bit == 1 else eps
P = sbu_to_sbs(sbu0)

tracemalloc.start()
t0 = time.perf_counter()
rows = []
for form, preset in [("IIT_4_0_2026", pyphi.iit4_2026), ("IIT_4_0_2023", pyphi.iit4_2023)]:
    with pyphi.config.override(**preset, progress_bars=False):
        for t in [1, 2, 3]:
            sub = pyphi.Substrate(sbs_to_sbu(np.linalg.matrix_power(P, t)))
            an = pyphi.analyze(sub, (0,0,0,0,0))
            rows.append({"form": form, "t": t, "phi_s": float(an.sia.phi), "n_dist": len(an.distinctions), "n_rel": int(an.relations.num_relations()), "big_phi": float(an.big_phi)})
elapsed = time.perf_counter() - t0
_, peak = tracemalloc.get_traced_memory()
tracemalloc.stop()
out = {"version": pyphi.__version__, "elapsed_sec": round(elapsed, 3), "peak_mem_mb": round(peak/(1024*1024), 3), "rows": rows}
with open(out_path, "w") as f:
    json.dump(out, f, indent=2)
print(f"Study 138 done ({pyphi.__version__}): 6 full n=5 analyze() in {elapsed:.2f}s, peak {out['peak_mem_mb']} MB")
