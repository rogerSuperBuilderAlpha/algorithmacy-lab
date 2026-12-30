import json, sys, time, tracemalloc
from fractions import Fraction
import numpy as np
import pyphi

out_path = sys.argv[1]

def build_n4_exact(topo, num, den=100):
    hi, lo = Fraction(den - num, den), Fraction(num, den)
    sbn = [[Fraction(0) for _ in range(4)] for _ in range(16)]
    for s in range(16):
        u = [(s >> i) & 1 for i in range(4)]
        if topo == "parity_ring":
            vals = [u[(i-1)%4] ^ u[(i+1)%4] for i in range(4)]
        else:
            p, m, a, b = u
            vals = [m^a^b, p^a^b, p^m^b, p^m^a]
        sbn[s] = [hi if v else lo for v in vals]
    return sbn

def sbn_to_sbs(sbn):
    sbs = [[Fraction(1) for _ in range(16)] for _ in range(16)]
    for i in range(16):
        for j in range(16):
            p = Fraction(1)
            for u in range(4):
                p *= sbn[i][u] if ((j >> u) & 1) else (Fraction(1) - sbn[i][u])
            sbs[i][j] = p
    return sbs

def mm(A, B):
    C = [[Fraction(0) for _ in range(16)] for _ in range(16)]
    for i in range(16):
        for k in range(16):
            aik = A[i][k]
            if aik:
                for j in range(16):
                    C[i][j] += aik * B[k][j]
    return C

def sbs_to_sbn_f(sbs):
    out = np.zeros((16, 4), dtype=float)
    for i in range(16):
        for u in range(4):
            out[i, u] = float(sum(sbs[i][j] for j in range(16) if (j >> u) & 1))
    return out

tracemalloc.start()
t0 = time.perf_counter()
ks = [1, 2, 4, 6, 8, 12, 18]
states = [(0,0,0,0), (1,0,1,0)]
rows = []
for topo in ("parity_ring", "mobius_reason"):
    for k in ks:
        sbs1 = sbn_to_sbs(build_n4_exact(topo, k))
        sbs2 = mm(sbs1, sbs1)
        sbs3 = mm(sbs2, sbs1)
        for t, sbs in ((1, sbs1), (2, sbs2), (3, sbs3)):
            sub = pyphi.Substrate(sbs_to_sbn_f(sbs))
            for form_name, preset in [("IIT_4_0_2026", pyphi.iit4_2026), ("IIT_4_0_2023", pyphi.iit4_2023)]:
                with pyphi.config.override(**preset, progress_bars=False):
                    for st in states:
                        sia = pyphi.System(sub, st).sia()
                        rows.append({"topo": topo, "t": t, "eps": k/100.0, "form": form_name, "state": list(st), "phi_s": float(sia.phi), "norm_phi": float(sia.normalized_phi)})
elapsed = time.perf_counter() - t0
_, peak = tracemalloc.get_traced_memory()
tracemalloc.stop()
out = {"version": pyphi.__version__, "elapsed_sec": round(elapsed, 3), "peak_mem_mb": round(peak/(1024*1024), 3), "rows": rows}
with open(out_path, "w") as f:
    json.dump(out, f, indent=2)
print(f"Study 78 done ({pyphi.__version__}): {len(rows)} evals in {elapsed:.2f}s, peak {out['peak_mem_mb']} MB")
