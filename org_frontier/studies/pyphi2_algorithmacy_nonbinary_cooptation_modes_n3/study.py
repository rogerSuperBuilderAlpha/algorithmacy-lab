import json, sys, time, tracemalloc
import numpy as np
import pyphi

out_path = sys.argv[1]

def build_ternary_mode(mode, eps):
    spaces = (3, 3, 3)
    m = [np.full(spaces + (3,), eps / 2.0) for _ in range(3)]
    for p, med, u in np.ndindex(spaces):
        if mode == "threat":
            tp, tm, tu = p, p, med
        elif mode == "blackmail":
            tp, tm, tu = p, (p + (1 if u == 2 else 0)) % 3, med
        elif mode == "inspiration":
            tp, tm, tu = (p + med) % 3, (p + u) % 3, (med + u) % 3
        elif mode == "reason":
            tp, tm, tu = (med + u) % 3, (p + u) % 3, (p + med) % 3
        else:
            raise ValueError(mode)
        m[0][p, med, u, tp] = 1.0 - eps
        m[1][p, med, u, tm] = 1.0 - eps
        m[2][p, med, u, tu] = 1.0 - eps
    return m

tracemalloc.start()
t0 = time.perf_counter()
modes = ["threat", "blackmail", "inspiration", "reason"]
eps_list = [0.08, 0.16]
states = [(0,0,0), (1,2,0), (2,1,2)]
rows = []

with pyphi.config.override(**pyphi.iit4_2026, progress_bars=False):
    for mode in modes:
        for eps in eps_list:
            sub = pyphi.Substrate(marginals=build_ternary_mode(mode, eps))
            for st in states:
                res = pyphi.analyze(sub, st)
                rows.append({
                    "mode": mode, "eps": eps, "state": list(st),
                    "phi_s": float(res.sia.phi), "big_phi": float(res.big_phi), "n_dist": len(res.distinctions),
                })

    inv = []
    for mode in modes:
        m0 = build_ternary_mode(mode, 0.12)
        st = (1, 0, 2)
        r0 = pyphi.analyze(pyphi.Substrate(marginals=m0), st)
        mr = [np.roll(arr, shift=1, axis=0) for arr in m0]
        mr[0] = np.roll(mr[0], shift=1, axis=-1)
        str_ = ((st[0] + 1) % 3, st[1], st[2])
        rr = pyphi.analyze(pyphi.Substrate(marginals=mr), str_)
        inv.append({"mode": mode, "diff_phi_s": abs(float(r0.sia.phi) - float(rr.sia.phi)), "diff_big_phi": abs(float(r0.big_phi) - float(rr.big_phi))})

elapsed = time.perf_counter() - t0
_, peak = tracemalloc.get_traced_memory()
tracemalloc.stop()
out = {"version": pyphi.__version__, "elapsed_sec": round(elapsed, 3), "peak_mem_mb": round(peak / (1024*1024), 3), "rows": rows, "invariance": inv}
with open(out_path, "w") as f:
    json.dump(out, f, indent=2)
print(f"Study 55 done ({pyphi.__version__}): {len(rows)} ternary analyze in {elapsed:.2f}s, peak {out['peak_mem_mb']} MB")
