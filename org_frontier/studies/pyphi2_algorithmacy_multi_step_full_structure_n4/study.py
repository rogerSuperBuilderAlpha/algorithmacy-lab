import json, sys, time, tracemalloc
import numpy as np
import pyphi

out_path = sys.argv[1]

def build_ring4_sbs(eps):
    sbn = np.zeros((16, 4), dtype=float)
    for idx in range(16):
        st = [(idx >> b) & 1 for b in range(4)]
        targets = [st[1] ^ st[3], st[0] ^ st[2], st[1] ^ st[3], st[2] ^ st[0]]
        for u in range(4):
            sbn[idx, u] = (1.0 - eps) if targets[u] == 1 else eps
    # Convert to state-by-state
    sbs = np.ones((16, 16), dtype=float)
    for i in range(16):
        for j in range(16):
            p = 1.0
            for u in range(4):
                p *= sbn[i, u] if ((j >> u) & 1) else (1.0 - sbn[i, u])
            sbs[i, j] = p
    return sbs

def sbs_to_sbn_marginal(sbs_t):
    sbn = np.zeros((16, 4), dtype=float)
    for i in range(16):
        for j in range(16):
            for u in range(4):
                if (j >> u) & 1:
                    sbn[i, u] += sbs_t[i, j]
    return sbn

def get_n_rel(res):
    v = getattr(res.relations, "num_relations", 0)
    return int(v() if callable(v) else v)

tracemalloc.start()
t0 = time.perf_counter()
rows = []
for eps in (0.02, 0.06, 0.12, 0.20):
    P = build_ring4_sbs(eps)
    for step in (1, 2, 3):
        Pt = np.linalg.matrix_power(P, step)
        sub = pyphi.Substrate(sbs_to_sbn_marginal(Pt))
        for form_name, preset in [("IIT_4_0_2026", pyphi.iit4_2026), ("IIT_4_0_2023", pyphi.iit4_2023)]:
            with pyphi.config.override(**preset, progress_bars=False):
                for st in [(0,0,0,0), (1,0,1,0)]:
                    res = pyphi.analyze(sub, st)
                    rows.append({"eps": eps, "t": step, "form": form_name, "state": list(st), "phi_s": float(res.sia.phi), "big_phi": float(res.big_phi), "n_dist": len(res.distinctions), "n_rel": get_n_rel(res)})
elapsed = time.perf_counter() - t0
_, peak = tracemalloc.get_traced_memory()
tracemalloc.stop()
out = {"version": pyphi.__version__, "elapsed_sec": round(elapsed, 3), "peak_mem_mb": round(peak/(1024*1024), 3), "rows": rows}
with open(out_path, "w") as f:
    json.dump(out, f, indent=2)
print(f"Study 104 done ({pyphi.__version__}): {len(rows)} multi-step n=4 analyze() in {elapsed:.2f}s, peak {out['peak_mem_mb']} MB")
