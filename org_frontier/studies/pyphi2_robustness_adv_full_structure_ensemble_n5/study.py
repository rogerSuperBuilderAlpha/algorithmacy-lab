import json, sys, time, tracemalloc
import numpy as np
import pyphi

out_path = sys.argv[1]
rng = np.random.default_rng(1330)
graphs = []
for i in range(10):
    w = np.zeros((5, 5), dtype=float)
    w[0,1] = rng.uniform(0.5, 0.8)
    for u in (2,3,4): w[1,u] = rng.uniform(0.4, 0.7)
    for a in (2,3,4):
        for b in (2,3,4):
            if a != b: w[a,b] = rng.uniform(0.4, 0.75)
    graphs.append(("oneway", i, w))
for i in range(10):
    w = np.zeros((5, 5), dtype=float)
    for u in range(5):
        w[u, (u+1)%5] = rng.uniform(0.45, 0.75)
        w[(u+1)%5, u] = rng.uniform(0.40, 0.70)
    graphs.append(("reciprocal", i, w))

def get_n_rel(res):
    v = getattr(res.relations, "num_relations", 0)
    return int(v() if callable(v) else v)

tracemalloc.start()
t0 = time.perf_counter()
st = (0,)*5
rows = []
for form, preset in [("IIT_4_0_2026", pyphi.iit4_2026), ("IIT_4_0_2023", pyphi.iit4_2023)]:
    with pyphi.config.override(**preset, progress_bars=False):
        for grp, gi, w in graphs:
            sub = pyphi.Substrate(pyphi.substrate_generator.build_tpm(pyphi.substrate_generator.ising.probability, w, temperature=0.95))
            rw = pyphi.analyze(sub, st)
            rec = {"form": form, "group": grp, "i": gi, "whole_phi_s": float(rw.sia.phi), "whole_big_phi": float(rw.big_phi), "whole_n_rel": get_n_rel(rw)}
            if grp == "oneway":
                ru = pyphi.analyze(sub, st, subset=(2,3,4))
                rec["users_phi_s"] = float(ru.sia.phi); rec["users_big_phi"] = float(ru.big_phi); rec["users_n_rel"] = get_n_rel(ru)
            rows.append(rec)
elapsed = time.perf_counter() - t0
_, peak = tracemalloc.get_traced_memory()
tracemalloc.stop()
out = {"version": pyphi.__version__, "elapsed_sec": round(elapsed, 3), "peak_mem_mb": round(peak/(1024*1024), 3), "rows": rows}
with open(out_path, "w") as f:
    json.dump(out, f, indent=2)
print(f"Study 133 done ({pyphi.__version__}): {len(rows)} ensemble full analyze() in {elapsed:.2f}s, peak {out['peak_mem_mb']} MB")
