"""Study 40: Ising Temperature Sweep Across Cooptation Topologies (n=6, SIA)."""
import json, sys, time, tracemalloc
import numpy as np
import pyphi
from pyphi import substrate_generator as sg

def make_ising_spec(topo):
    W = np.zeros((6, 6), dtype=float)
    field = 0.0
    if topo == "reason_antiferro_ring":
        for i in range(6):
            W[i, (i + 1) % 6] = 1.0 if (i % 2 == 0) else -1.0
            W[(i + 1) % 6, i] = -1.0 if (i % 2 == 0) else 1.0
    elif topo == "cooptive_hub_field":
        for j in range(1, 6):
            W[0, j] = 1.6
            W[j, 0] = 0.2
        W[0, 0] = 0.8
        field = 0.8
    elif topo == "coalition_biclique":
        for c in ((0, 1, 2), (3, 4, 5)):
            for i in c:
                for j in c:
                    if i != j:
                        W[i, j] = 0.8
        # Cross-coalition oversight links
        W[0, 3] = 0.7; W[3, 0] = -0.7
        W[1, 4] = -0.7; W[4, 1] = 0.7
        W[2, 5] = 0.7; W[5, 2] = -0.7
    else:
        raise ValueError(topo)
    return W, field

out_path = sys.argv[1]
topos = ["reason_antiferro_ring", "cooptive_hub_field", "coalition_biclique"]
temps = [0.35, 0.60, 0.90, 1.30, 1.80, 2.50]
states = [
    (0, 0, 0, 0, 0, 0), (1, 0, 0, 0, 0, 0), (1, 0, 1, 0, 1, 0), (0, 1, 0, 1, 0, 1),
    (1, 1, 1, 0, 0, 0), (0, 0, 0, 1, 1, 1), (1, 1, 0, 1, 0, 0), (1, 1, 1, 1, 1, 1),
]

tracemalloc.start()
t0 = time.monotonic()
rows = []
inv_checks = []
with pyphi.config.override(**pyphi.iit4_2026):
    for topo in topos:
        W, field = make_ising_spec(topo)
        for T in temps:
            sub = sg.build_substrate("ising", W, temperature=T, field=field)
            for st in states:
                sia = pyphi.System(sub, st).sia()
                rows.append({
                    "topo": topo, "T": T, "state": list(st),
                    "phi_s": float(sia.phi),
                    "partition": str(sia.partition),
                })
    # 6 permutation invariance checks (2 per topo at T=0.90)
    perms = [(3, 4, 5, 0, 1, 2), (5, 2, 0, 4, 1, 3)]
    for topo in topos:
        W, field = make_ising_spec(topo)
        st = (1, 0, 1, 0, 0, 1)
        ref = pyphi.System(sg.build_substrate("ising", W, temperature=0.90, field=field), st).sia()
        for perm in perms:
            p = list(perm)
            Wp = W[np.ix_(p, p)]
            stp = tuple(st[old_u] for old_u in perm)
            got = pyphi.System(sg.build_substrate("ising", Wp, temperature=0.90, field=field), stp).sia()
            inv_checks.append({
                "topo": topo, "perm": p,
                "phi_s_diff": abs(float(ref.phi) - float(got.phi)),
            })

elapsed = time.monotonic() - t0
_, peak_bytes = tracemalloc.get_traced_memory()
tracemalloc.stop()

out = {
    "pyphi_version": pyphi.__version__,
    "elapsed_s": round(elapsed, 3),
    "peak_mem_mb": round(peak_bytes / (1024 * 1024), 3),
    "rows": rows,
    "inv_checks": inv_checks,
}
with open(out_path, "w") as f:
    json.dump(out, f, indent=2)
print(f"Study 40 done: {len(rows)} rows, {len(inv_checks)} inv, {elapsed:.2f}s, peak {peak_bytes/1e6:.2f}MB")
