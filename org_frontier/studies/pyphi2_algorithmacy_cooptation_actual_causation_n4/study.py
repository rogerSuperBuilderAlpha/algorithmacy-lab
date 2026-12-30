import json, sys, time, tracemalloc
import numpy as np
import pyphi

out_path = sys.argv[1]

def build_mode_n4(mode, eps=0.10):
    hi, lo = 1.0 - eps, eps
    sbn = np.zeros((16, 4), dtype=float)
    for s in range(16):
        p, m, u0, u1 = [(s >> u) & 1 for u in range(4)]
        if mode == "threat":
            vals = [p, p, m, m]
        elif mode == "blackmail":
            vals = [p, p | (m & u0), m, m | u1]
        elif mode == "inspiration":
            vals = [p ^ m, p ^ u0 ^ u1, m ^ u1, m ^ u0]
        elif mode == "reason":
            vals = [m ^ u0 ^ u1, p ^ u0 ^ u1, p ^ m ^ u1, p ^ m ^ u0]
        sbn[s] = [hi if v else lo for v in vals]
    return sbn

tracemalloc.start()
t0 = time.perf_counter()
modes = ["threat", "blackmail", "inspiration", "reason"]
transitions = [
    ((0,0,0,0), (0,0,0,0)),
    ((1,0,1,0), (1,1,0,1)),
    ((0,1,0,1), (1,0,1,0)),
    ((1,1,0,0), (0,1,1,1)),
    ((0,0,1,1), (1,1,0,0)),
    ((1,1,1,1), (0,0,0,0)),
]
rows = []
with pyphi.config.override(progress_bars=False):
    for mode in modes:
        sub = pyphi.Substrate(build_mode_n4(mode))
        for before, after in transitions:
            tr = pyphi.actual.Transition(sub, before, after, (0,1,2,3), (0,1,2,3))
            acc = pyphi.actual.account(tr)
            sia = pyphi.actual.sia(tr)
            rows.append({
                "mode": mode, "before": list(before), "after": list(after),
                "ac_alpha": float(sia.alpha),
                "sum_cause": float(sum(l.alpha for l in acc.irreducible_causes)),
                "sum_effect": float(sum(l.alpha for l in acc.irreducible_effects)),
            })
    perm = [0, 1, 3, 2]
    inv = []
    for mode in modes:
        sbn = build_mode_n4(mode)
        b0, a0 = (1,0,1,0), (0,1,0,1)
        ac0 = float(pyphi.actual.sia(pyphi.actual.Transition(pyphi.Substrate(sbn), b0, a0, (0,1,2,3), (0,1,2,3))).alpha)
        sbn4 = sbn.reshape((2,2,2,2,4), order="F")
        sbnp = np.transpose(sbn4, perm + [4])[..., perm].reshape((16,4), order="F")
        bp = tuple(b0[p] for p in perm); ap = tuple(a0[p] for p in perm)
        acp = float(pyphi.actual.sia(pyphi.actual.Transition(pyphi.Substrate(sbnp), bp, ap, (0,1,2,3), (0,1,2,3))).alpha)
        inv.append({"mode": mode, "diff": abs(ac0 - acp)})

elapsed = time.perf_counter() - t0
_, peak = tracemalloc.get_traced_memory()
tracemalloc.stop()
out = {"version": pyphi.__version__, "elapsed_sec": round(elapsed, 3), "peak_mem_mb": round(peak/(1024*1024), 3), "rows": rows, "invariance": inv}
with open(out_path, "w") as f:
    json.dump(out, f, indent=2)
print(f"Study 61 (n=4 AC) done ({pyphi.__version__}): {len(rows)} evals in {elapsed:.2f}s, peak {out['peak_mem_mb']} MB")
