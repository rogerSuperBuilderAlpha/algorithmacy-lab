import json, sys, time, tracemalloc
import numpy as np
import pyphi

out_path = sys.argv[1]
eps = 0.10
def build_ternary(mode):
    # 3 units of arity 3: u0 (platform), u1 (mediator), u2 (user)
    m0 = np.full((3,3,3,3), eps/2.0)
    m1 = np.full((3,3,3,3), eps/2.0)
    m2 = np.full((3,3,3,3), eps/2.0)
    for a in range(3):
        for b in range(3):
            for c in range(3):
                # u1 follows u0; u2 follows u1
                m1[a,b,c,a] = 1.0 - eps
                m2[a,b,c,(b + 1) % 3] = 1.0 - eps
                if mode == "oneway":
                    m0[a,b,c,a] = 1.0 - eps
                elif mode == "recip_coop_add":
                    m0[a,b,c,(a + c) % 3] = 1.0 - eps
                elif mode == "recip_antag_sub":
                    m0[a,b,c,(b - c) % 3] = 1.0 - eps
    return pyphi.Substrate(marginals=[m0, m1, m2])

all_states = [(a,b,c) for a in range(3) for b in range(3) for c in range(3)]
tracemalloc.start()
t0 = time.perf_counter()
rows = []
for form, preset in [("IIT_4_0_2026", pyphi.iit4_2026), ("IIT_4_0_2023", pyphi.iit4_2023)]:
    with pyphi.config.override(**preset, progress_bars=False):
        for mode in ["oneway", "recip_coop_add", "recip_antag_sub"]:
            sub = build_ternary(mode)
            phis, bps, dists, rels = [], [], [], []
            for st in all_states:
                an = pyphi.analyze(sub, st)
                phis.append(float(an.sia.phi))
                bps.append(float(an.big_phi))
                dists.append(len(an.distinctions))
                rels.append(int(an.relations.num_relations()))
            rows.append({
                "form": form, "mode": mode,
                "pos_phi": sum(1 for v in phis if v > 1e-12),
                "mean_phi": float(np.mean(phis)),
                "mean_big_phi": float(np.mean(bps)),
                "max_big_phi": float(np.max(bps)),
                "mean_dist": float(np.mean(dists)),
                "mean_rel": float(np.mean(rels)),
            })
elapsed = time.perf_counter() - t0
_, peak = tracemalloc.get_traced_memory()
tracemalloc.stop()
out = {"version": pyphi.__version__, "elapsed_sec": round(elapsed, 3), "peak_mem_mb": round(peak/(1024*1024), 3), "rows": rows}
with open(out_path, "w") as f:
    json.dump(out, f, indent=2)
print(f"Study 141 done ({pyphi.__version__}): 162 ternary full analyze() in {elapsed:.2f}s, peak {out['peak_mem_mb']} MB")
