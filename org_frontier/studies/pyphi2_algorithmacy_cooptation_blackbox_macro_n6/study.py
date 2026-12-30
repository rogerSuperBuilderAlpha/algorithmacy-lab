import json, sys, time, tracemalloc
import numpy as np
import pyphi
from pyphi.macro import MacroUnit, MacroSystem, blackbox, coarse_grain

out_path = sys.argv[1]

def build_cooptation_n6(mode, eps):
    # 6 units: Platform=(0,1), Mediator=(2,3), User=(4,5)
    # Modes parameterized by coupling symmetry & feedback strength:
    # threat: one-way forcing P->M->U, weak/zero U->P feedback
    # blackmail: P->M->U strong, conditional U->M partial, weak U->P
    # inspiration: bidirectional P<->M<->U with asymmetric amplification
    # reason: balanced symmetric triadic deliberation P<->M<->U<->P (XOR/majority parity blend)
    tpm = np.zeros((64, 6), dtype=float)
    for idx in range(64):
        s = [(idx >> u) & 1 for u in range(6)]
        p0, p1, m0, m1, u0, u1 = s
        if mode == "threat":
            # Platform self-reinforcing, forces mediator, mediator forces user; no user feedback
            probs = [
                1 - eps if (p0 | p1) else eps,
                1 - eps if (p0 & p1) else eps,
                1 - eps if (p0 | p1) else eps,
                1 - eps if (p0 | m0) else eps,
                1 - eps if (m0 | m1) else eps,
                1 - eps if (m0 & m1) else eps,
            ]
        elif mode == "blackmail":
            # One-way dominance with slight conditional user->mediator leverage
            probs = [
                1 - eps if (p0 ^ p1) else eps,
                1 - eps if (p0 | p1) else eps,
                1 - eps if (p0 | (u0 & m1)) else eps,
                1 - eps if (p1 | (u1 & m0)) else eps,
                1 - eps if (m0 ^ m1) else eps,
                1 - eps if (m0 | m1) else eps,
            ]
        elif mode == "inspiration":
            # Bidirectional P<->M and M<->U with partial U->P signal
            probs = [
                1 - eps if (p1 ^ m0) else eps,
                1 - eps if (p0 ^ u0) else eps,
                1 - eps if (p0 ^ m1 ^ u0) else eps,
                1 - eps if (p1 ^ m0 ^ u1) else eps,
                1 - eps if (m0 ^ u1) else eps,
                1 - eps if (m1 ^ u0) else eps,
            ]
        elif mode == "reason":
            # Fully reciprocal triadic parity deliberation across all 3 blocks
            probs = [
                1 - eps if (p1 ^ m0 ^ u1) else eps,
                1 - eps if (p0 ^ m1 ^ u0) else eps,
                1 - eps if (m1 ^ p0 ^ u0) else eps,
                1 - eps if (m0 ^ p1 ^ u1) else eps,
                1 - eps if (u1 ^ m0 ^ p0) else eps,
                1 - eps if (u0 ^ m1 ^ p1) else eps,
            ]
        else:
            raise ValueError(mode)
        tpm[idx] = probs
    return tpm

modes = ["threat", "blackmail", "inspiration", "reason"]
eps_list = [0.08, 0.14, 0.20]
states = [(0, 0, 0, 0, 0, 0), (1, 0, 1, 0, 1, 0)]

bb_units = [
    MacroUnit((0, 1), 1, blackbox(2, 1, (0,))),
    MacroUnit((2, 3), 1, blackbox(2, 1, (0,))),
    MacroUnit((4, 5), 1, blackbox(2, 1, (0,))),
]
cg_units = [
    MacroUnit((0, 1), 1, coarse_grain(2, (1, 2))),
    MacroUnit((2, 3), 1, coarse_grain(2, (1, 2))),
    MacroUnit((4, 5), 1, coarse_grain(2, (1, 2))),
]

tracemalloc.start()
t_start = time.perf_counter()
rows = []
for mode in modes:
    for eps in eps_list:
        tpm = build_cooptation_n6(mode, eps)
        sub = pyphi.Substrate(tpm)
        for st in states:
            micro_phi = float(pyphi.System(sub, st).sia().phi)
            bb_phi = float(MacroSystem.from_micro(sub, bb_units, (st,)).sia().phi)
            cg_phi = float(MacroSystem.from_micro(sub, cg_units, (st,)).sia().phi)
            rows.append({
                "mode": mode, "eps": eps, "state": list(st),
                "micro_phi": micro_phi, "bb_phi": bb_phi, "cg_phi": cg_phi,
            })

# 4 permutation invariance checks (swap blocks (0,1) <-> (4,5))
perm = [4, 5, 2, 3, 0, 1]
inv_rows = []
for mode in modes:
    tpm = build_cooptation_n6(mode, 0.14)
    st = (1, 0, 1, 0, 0, 1)
    phi0 = float(pyphi.System(pyphi.Substrate(tpm), st).sia().phi)
    sbn = tpm.reshape((2,)*6 + (6,), order="F")
    sbn_p = np.transpose(sbn, perm + [6])[..., perm].reshape((64, 6), order="F")
    st_p = tuple(st[p] for p in perm)
    phip = float(pyphi.System(pyphi.Substrate(sbn_p), st_p).sia().phi)
    inv_rows.append({"mode": mode, "phi0": phi0, "phip": phip, "diff": abs(phi0 - phip)})

elapsed = time.perf_counter() - t_start
_, peak_mem = tracemalloc.get_traced_memory()
tracemalloc.stop()

out = {
    "version": pyphi.__version__,
    "elapsed_sec": round(elapsed, 3),
    "peak_mem_mb": round(peak_mem / (1024 * 1024), 3),
    "rows": rows,
    "invariance": inv_rows,
}
with open(out_path, "w") as f:
    json.dump(out, f, indent=2)
print(f"Study 44 done ({pyphi.__version__}): {len(rows)}x3 evals in {elapsed:.2f}s, peak {out['peak_mem_mb']} MB")
