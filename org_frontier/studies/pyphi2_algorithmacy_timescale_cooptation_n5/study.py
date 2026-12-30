import json, sys, time, tracemalloc
from fractions import Fraction
import numpy as np
import pyphi

out_path = sys.argv[1]

def build_mode_sbn_exact(mode, num=1, den=10):
    # eps = Fraction(num, den) = 0.1 exact rational
    hi = Fraction(den - num, den)
    lo = Fraction(num, den)
    # 5 units: 0=Platform, 1,2=Mediators, 3,4=Users
    sbn = [[Fraction(0) for _ in range(5)] for _ in range(32)]
    for s in range(32):
        p, m0, m1, u0, u1 = [(s >> u) & 1 for u in range(5)]
        if mode == "threat":
            vals = [p, p, p, m0, m1]
        elif mode == "blackmail":
            vals = [p, p | (m0 & u0), p | (m1 & u1), m0, m1]
        elif mode == "inspiration":
            vals = [p ^ m0, p ^ m1 ^ u0, p ^ m0 ^ u1, m0 ^ u1, m1 ^ u0]
        elif mode == "reason":
            vals = [m0 ^ m1 ^ u0 ^ u1, p ^ m1 ^ u0, p ^ m0 ^ u1, p ^ m0 ^ u1, p ^ m1 ^ u0]
        else:
            raise ValueError(mode)
        sbn[s] = [hi if v else lo for v in vals]
    return sbn

def sbn_to_sbs_exact(sbn):
    # 32x32 exact rational state-by-state matrix
    sbs = [[Fraction(1) for _ in range(32)] for _ in range(32)]
    for i in range(32):
        row = sbn[i]
        for j in range(32):
            prod = Fraction(1)
            for u in range(5):
                bit = (j >> u) & 1
                prod *= row[u] if bit else (Fraction(1) - row[u])
            sbs[i][j] = prod
    return sbs

def matmul_exact(A, B):
    n = len(A)
    C = [[Fraction(0) for _ in range(n)] for _ in range(n)]
    for i in range(n):
        Ai = A[i]
        Ci = C[i]
        for k in range(n):
            aik = Ai[k]
            if aik:
                Bk = B[k]
                for j in range(n):
                    Ci[j] += aik * Bk[j]
    return C

def sbs_to_sbn_float(sbs):
    # Exact marginalization from exact rational sbs -> float64 sbn (0 ULP drift across symmetric rows!)
    out = np.zeros((32, 5), dtype=float)
    for i in range(32):
        for u in range(5):
            tot = Fraction(0)
            for j in range(32):
                if (j >> u) & 1:
                    tot += sbs[i][j]
            out[i, u] = float(tot)
    return out

tracemalloc.start()
t0 = time.perf_counter()
modes = ["threat", "blackmail", "inspiration", "reason"]
states = [(0,0,0,0,0), (1,0,1,0,1), (0,1,0,1,0), (1,1,1,0,0)]
rows = []
inv = []
perm = [0, 2, 1, 4, 3]

with pyphi.config.override(**pyphi.iit4_2026, progress_bars=False):
    for mode in modes:
        sbn1_q = build_mode_sbn_exact(mode, 1, 10)
        sbs1 = sbn_to_sbs_exact(sbn1_q)
        sbs2 = matmul_exact(sbs1, sbs1)
        sbs3 = matmul_exact(sbs2, sbs1)
        for t_step, sbs_t in [(1, sbs1), (2, sbs2), (3, sbs3)]:
            sbn_f = sbs_to_sbn_float(sbs_t)
            sub = pyphi.Substrate(sbn_f)
            for st in states:
                phi_s = float(pyphi.System(sub, st).sia().phi)
                rows.append({"mode": mode, "t": t_step, "state": list(st), "phi_s": phi_s})
            if t_step == 2:
                st = (1, 0, 1, 0, 0)
                phi0 = float(pyphi.System(sub, st).sia().phi)
                sbn5 = sbn_f.reshape((2,)*5 + (5,), order="F")
                sbnp = np.transpose(sbn5, perm + [5])[..., perm].reshape((32, 5), order="F")
                stp = tuple(st[p] for p in perm)
                phip = float(pyphi.System(pyphi.Substrate(sbnp), stp).sia().phi)
                inv.append({"mode": mode, "t": 2, "diff": abs(phi0 - phip)})

elapsed = time.perf_counter() - t0
_, peak = tracemalloc.get_traced_memory()
tracemalloc.stop()
out = {"version": pyphi.__version__, "elapsed_sec": round(elapsed, 3), "peak_mem_mb": round(peak / (1024*1024), 3), "rows": rows, "invariance": inv}
with open(out_path, "w") as f:
    json.dump(out, f, indent=2)
print(f"Study 51 done ({pyphi.__version__}): {len(rows)} evals in {elapsed:.2f}s, peak {out['peak_mem_mb']} MB")
