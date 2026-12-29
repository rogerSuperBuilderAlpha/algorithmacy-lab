import json, sys, time, tracemalloc
import numpy as np
import pyphi

out_path = sys.argv[1]
rng = np.random.default_rng(1350)
eps = 0.12
all_states = [tuple((idx >> b) & 1 for b in range(5)) for idx in range(32)]

def build_bool_tpm(parents, rule):
    # parents: list of 5 lists of parent indices
    tpm = np.zeros((32, 5), dtype=float)
    for idx, st in enumerate(all_states):
        for u in range(5):
            ps = [st[p] for p in parents[u]]
            if not ps:
                bit = 0
            elif rule == "xor":
                bit = sum(ps) % 2
            elif rule == "majority":
                bit = 1 if sum(ps) > len(ps) / 2.0 else 0
            else: # mixed: even units XOR, odd units majority
                bit = (sum(ps) % 2) if (u % 2 == 0) else (1 if sum(ps) > len(ps) / 2.0 else 0)
            tpm[idx, u] = (1.0 - eps) if bit == 1 else eps
    return tpm

graphs = []
for rule in ["xor", "majority", "mixed"]:
    for i in range(5):
        # oneway: 0->1, 1->{2,3,4}, users {2,3,4} mutually connected
        p_ow = [[], [0], [1, 3, 4], [1, 2, 4], [1, 2, 3]]
        # Drop 0 or 1 random internal edge to vary topology while keeping strong recurrence
        if i % 2 == 1: p_ow[2] = [1, 3]
        if i % 3 == 1: p_ow[4] = [1, 2]
        graphs.append((rule, "oneway", i, build_bool_tpm(p_ow, rule)))
    for i in range(5):
        # reciprocal: ring 0<->1<->2<->3<->4<->0 plus random chord
        p_rc = [[4, 1], [0, 2], [1, 3], [2, 4], [3, 0]]
        extra_u = int(rng.integers(0, 5))
        extra_p = int((extra_u + 2) % 5)
        p_rc[extra_u].append(extra_p)
        graphs.append((rule, "reciprocal", i, build_bool_tpm(p_rc, rule)))

tracemalloc.start()
t0 = time.perf_counter()
rows = []
for form, preset in [("IIT_4_0_2026", pyphi.iit4_2026), ("IIT_4_0_2023", pyphi.iit4_2023)]:
    with pyphi.config.override(**preset, progress_bars=False):
        for rule, grp, gi, tpm in graphs:
            sub = pyphi.Substrate(tpm)
            vals = [float(pyphi.System(sub, st).sia().phi) for st in all_states]
            pos = sum(1 for v in vals if v > 1e-12)
            u_phi = float(pyphi.System(sub, (0,0,0,0,0), subset=(2,3,4)).sia().phi) if grp == "oneway" else None
            rows.append({"form": form, "rule": rule, "group": grp, "i": gi, "pos": pos, "mean": float(np.mean(vals)), "max": float(np.max(vals)), "users_phi_0": u_phi})
elapsed = time.perf_counter() - t0
_, peak = tracemalloc.get_traced_memory()
tracemalloc.stop()
out = {"version": pyphi.__version__, "elapsed_sec": round(elapsed, 3), "peak_mem_mb": round(peak/(1024*1024), 3), "rows": rows}
with open(out_path, "w") as f:
    json.dump(out, f, indent=2)
print(f"Study 135 done ({pyphi.__version__}): 1920 non-Ising evals in {elapsed:.2f}s, peak {out['peak_mem_mb']} MB")
