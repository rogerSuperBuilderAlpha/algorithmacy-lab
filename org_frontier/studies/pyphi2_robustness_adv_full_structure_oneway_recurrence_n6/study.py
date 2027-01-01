import json, sys, time, tracemalloc
import numpy as np
import pyphi

out_path = sys.argv[1]

def build_adv_oneway(w_int):
    w = np.zeros((6, 6), dtype=float)
    w[0, 1] = 0.75
    for u in (2, 3, 4, 5):
        w[0, u] = 0.45; w[1, u] = 0.65
    for i in (2, 3, 4, 5):
        for j in (2, 3, 4, 5):
            if i != j: w[i, j] = w_int
    return pyphi.Substrate(pyphi.substrate_generator.build_tpm(pyphi.substrate_generator.ising.probability, w, temperature=0.90))

def get_n_rel(res):
    v = getattr(res.relations, "num_relations", 0)
    return int(v() if callable(v) else v)

tracemalloc.start()
t0 = time.perf_counter()
sub = build_adv_oneway(0.65)
states = [(0,)*6, (1,)*6, (1,0,0,0,0,0), (0,1,1,1,1,1)]
rows = []
for form, preset in [("IIT_4_0_2026", pyphi.iit4_2026), ("IIT_4_0_2023", pyphi.iit4_2023)]:
    with pyphi.config.override(**preset, progress_bars=False):
        for st in states:
            r_whole = pyphi.analyze(sub, st)
            r_users = pyphi.analyze(sub, st, subset=(2, 3, 4, 5))
            rows.append({
                "form": form, "state": list(st),
                "whole_phi_s": float(r_whole.sia.phi), "whole_big_phi": float(r_whole.big_phi), "whole_n_rel": get_n_rel(r_whole),
                "users_phi_s": float(r_users.sia.phi), "users_big_phi": float(r_users.big_phi), "users_n_dist": len(r_users.distinctions), "users_n_rel": get_n_rel(r_users),
            })
elapsed = time.perf_counter() - t0
_, peak = tracemalloc.get_traced_memory()
tracemalloc.stop()
out = {"version": pyphi.__version__, "elapsed_sec": round(elapsed, 3), "peak_mem_mb": round(peak/(1024*1024), 3), "rows": rows}
with open(out_path, "w") as f:
    json.dump(out, f, indent=2)
print(f"Study 127 done ({pyphi.__version__}): {len(rows)} paired whole-vs-subcomplex analyze() in {elapsed:.2f}s, peak {out['peak_mem_mb']} MB")
