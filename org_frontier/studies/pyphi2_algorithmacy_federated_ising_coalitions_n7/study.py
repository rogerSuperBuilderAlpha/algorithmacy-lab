"""Study 41: Federated Ising Coalitions and Cooptive Capture (n=7, SIA)."""
import json, sys, time, tracemalloc
import numpy as np
import pyphi
from pyphi import substrate_generator as sg

def make_spec(arch):
    W = np.zeros((7, 7), dtype=float)
    field = 0.0
    if arch == "frustrated_ring_federation":
        for i in range(7):
            sgn = 1.0 if (i % 2 == 0) else -1.0
            W[i, (i + 1) % 7] = sgn
            W[(i + 1) % 7, i] = -sgn
    elif arch == "brokered_coalitions":
        for cyc in ((0, 1, 2), (3, 4, 5)):
            for idx in range(3):
                u, v = cyc[idx], cyc[(idx + 1) % 3]
                W[u, v] = 0.9 if idx % 2 == 0 else -0.9
                W[v, u] = -0.9 if idx % 2 == 0 else 0.9
        for u in range(6):
            W[6, u] = 0.8 if u % 2 == 0 else -0.8
            W[u, 6] = -0.8 if u % 2 == 0 else 0.8
    elif arch == "captured_platform_star":
        for u in range(6):
            W[6, u] = 1.8
            W[u, 6] = 0.15
        W[6, 6] = 0.7
        field = 0.7
    else:
        raise ValueError(arch)
    return W, field

out_path = sys.argv[1]
archs = ["frustrated_ring_federation", "brokered_coalitions", "captured_platform_star"]
temps = [0.75, 1.15]
states = [
    (0, 0, 0, 0, 0, 0, 0),
    (1, 0, 0, 0, 0, 0, 0),
    (1, 0, 1, 0, 1, 0, 1),
    (0, 1, 0, 1, 0, 1, 0),
    (1, 1, 1, 0, 0, 0, 1),
    (0, 0, 0, 1, 1, 1, 0),
    (1, 1, 1, 1, 1, 1, 1),
]

tracemalloc.start()
t0 = time.monotonic()
rows = []
inv_checks = []
with pyphi.config.override(**pyphi.iit4_2026):
    for arch in archs:
        W, field = make_spec(arch)
        for T in temps:
            sub = sg.build_substrate("ising", W, temperature=T, field=field)
            for st in states:
                sia = pyphi.System(sub, st).sia()
                rows.append({"arch": arch, "T": T, "state": list(st), "phi_s": float(sia.phi)})
    # 3 permutation invariance checks (1 per arch at T=0.75)
    perm = [6, 3, 4, 5, 0, 1, 2]
    st0 = (1, 0, 1, 0, 1, 0, 1)
    for arch in archs:
        W, field = make_spec(arch)
        ref = pyphi.System(sg.build_substrate("ising", W, temperature=0.75, field=field), st0).sia()
        Wp = W[np.ix_(perm, perm)]
        stp = tuple(st0[old_u] for old_u in perm)
        got = pyphi.System(sg.build_substrate("ising", Wp, temperature=0.75, field=field), stp).sia()
        inv_checks.append({"arch": arch, "phi_s_diff": abs(float(ref.phi) - float(got.phi))})

elapsed = time.monotonic() - t0
_, peak_bytes = tracemalloc.get_traced_memory()
tracemalloc.stop()

with open(out_path, "w") as f:
    json.dump({
        "pyphi_version": pyphi.__version__,
        "elapsed_s": round(elapsed, 3),
        "peak_mem_mb": round(peak_bytes / (1024 * 1024), 3),
        "rows": rows,
        "inv_checks": inv_checks,
    }, f, indent=2)
print(f"Study 41 done: {len(rows)} rows, {len(inv_checks)} inv, {elapsed:.2f}s, peak {peak_bytes/1e6:.2f}MB")
