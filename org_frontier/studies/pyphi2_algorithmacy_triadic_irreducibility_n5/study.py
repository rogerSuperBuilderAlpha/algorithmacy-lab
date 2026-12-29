import json, sys, time, tracemalloc
import numpy as np
import pyphi

out_path = sys.argv[1]

def build_env_n5(regime, eps):
    sbn = np.zeros((32, 5), dtype=float)
    hi, lo = 1.0 - eps, eps
    for s in range(32):
        b = [(s >> u) & 1 for u in range(5)]
        if regime == "ostensive_dyadic_oracy":
            # Local ring of direct dyadic pairwise exchanges (no central hub)
            vals = [b[(u - 1) % 5] ^ b[(u + 1) % 5] for u in range(5)]
        elif regime == "symbolic_moderated_literacy":
            # Unit 0 is shared symbolic medium; bidirectional parity with all 4 speakers + local peer verification
            v0 = b[1] ^ b[2] ^ b[3] ^ b[4]
            vals = [v0] + [b[0] ^ b[1 + (i % 4)] for i in range(1, 5)]
        elif regime == "opaque_cooptive_algorithmacy":
            # Unit 0 is opaque platform hub; drives users 1..4 unilaterally without user->platform audit
            v0 = b[0]
            vals = [v0, b[0], b[0], b[0] | b[1], b[0] | b[2]]
        else:
            raise ValueError(regime)
        sbn[s] = [hi if v else lo for v in vals]
    return sbn

tracemalloc.start()
t0 = time.perf_counter()
regimes = ["ostensive_dyadic_oracy", "symbolic_moderated_literacy", "opaque_cooptive_algorithmacy"]
eps_list = [0.08, 0.12, 0.16]
states = [(0,0,0,0,0), (1,0,1,0,1), (0,1,1,0,0), (1,1,0,1,0)]
rows = []

with pyphi.config.override(**pyphi.iit4_2026, progress_bars=False):
    for reg in regimes:
        for eps in eps_list:
            sub = pyphi.Substrate(build_env_n5(reg, eps))
            for st in states:
                res = pyphi.analyze(sub, st)
                rows.append({
                    "regime": reg, "eps": eps, "state": list(st),
                    "phi_s": float(res.sia.phi),
                    "big_phi": float(res.big_phi),
                    "n_dist": len(res.distinctions),
                    "n_rel": int(res.relations.num_relations()) if callable(getattr(res.relations, "num_relations", None)) else int(getattr(res.relations, "num_relations", 0)) if res.relations is not None else 0,
                })
    # 6 permutation invariance checks
    perm = [2, 4, 0, 1, 3]
    inv = []
    for reg in regimes:
        sbn = build_env_n5(reg, 0.12)
        for st in [(0,0,0,0,0), (1,0,1,0,1)]:
            r0 = pyphi.analyze(pyphi.Substrate(sbn), st)
            sbn5 = sbn.reshape((2,)*5 + (5,), order="F")
            sbnp = np.transpose(sbn5, perm + [5])[..., perm].reshape((32, 5), order="F")
            stp = tuple(st[p] for p in perm)
            rp = pyphi.analyze(pyphi.Substrate(sbnp), stp)
            inv.append({
                "regime": reg, "state": list(st),
                "diff_phi_s": abs(float(r0.sia.phi) - float(rp.sia.phi)),
                "diff_big_phi": abs(float(r0.big_phi) - float(rp.big_phi)),
                "diff_ndist": abs(len(r0.distinctions) - len(rp.distinctions)),
            })

elapsed = time.perf_counter() - t0
_, peak = tracemalloc.get_traced_memory()
tracemalloc.stop()
out = {"version": pyphi.__version__, "elapsed_sec": round(elapsed, 3), "peak_mem_mb": round(peak / (1024*1024), 3), "rows": rows, "invariance": inv}
with open(out_path, "w") as f:
    json.dump(out, f, indent=2)
print(f"Study 47 done ({pyphi.__version__}): {len(rows)} full analyze in {elapsed:.2f}s, peak {out['peak_mem_mb']} MB")
