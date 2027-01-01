import json, sys, time, tracemalloc
import numpy as np
import pyphi
from pyphi import Substrate, System
from pyphi.substrate_generator import ising

def make_weights(regime: str) -> np.ndarray:
    # 6 units: two 3-unit layers (0,1,2) and (3,4,5) with a Mobius twist
    W = np.zeros((6, 6), dtype=np.float64)
    if regime == "threat":
        # Unidirectional top-down coercion from hub 0 -> (1,2,3,4,5), weak self-loops
        for j in range(1, 6):
            W[0, j] = 1.2
        for i in range(6):
            W[i, i] = 0.3
    elif regime == "blackmail":
        # Asymmetric conditional coercion: strong forward hub + selective weak back-channels
        for j in range(1, 6):
            W[0, j] = 1.0
        W[1, 0] = 0.35
        W[4, 0] = 0.35
        for i in range(6):
            W[i, (i + 1) % 6] += 0.4
    elif regime == "inspiration":
        # Broadcast-plus-peer resonance: hub broadcasts + symmetric peer ring
        for j in range(1, 6):
            W[0, j] = 0.7
            W[j, 0] = 0.45
        for i in range(1, 6):
            nxt = 1 + (i % 5)
            W[i, nxt] = 0.6
            W[nxt, i] = 0.6
    elif regime == "reason":
        # Symmetric Mobius-twisted bidirectional coupling with antiferromagnetic cross-rungs
        for i in range(6):
            W[i, (i + 1) % 6] = 0.85
            W[(i + 1) % 6, i] = 0.85
        # Mobius cross-twists
        for a, b in [(0, 3), (1, 4), (2, 5)]:
            W[a, b] = -0.65
            W[b, a] = -0.65
    else:
        raise ValueError(regime)
    return W

def build_ising_substrate(W: np.ndarray, T: float) -> Substrate:
    n = W.shape[0]
    tpm = np.zeros((2**n, n), dtype=np.float64)
    for idx in range(2**n):
        state = np.array([(idx >> u) & 1 for u in range(n)], dtype=np.int64)
        for u in range(n):
            tpm[idx, u] = ising.probability(u, W, state, temperature=T)
    return Substrate(tpm)

def main():
    out_path = sys.argv[1]
    regimes = ["threat", "blackmail", "inspiration", "reason"]
    temps = [0.4, 0.7, 1.0, 1.4]
    states = [
        (0, 0, 0, 0, 0, 0),
        (1, 0, 1, 0, 1, 0),
        (1, 1, 0, 0, 1, 0),
        (0, 1, 0, 1, 0, 1),
        (1, 1, 1, 0, 0, 0),
        (0, 1, 1, 0, 1, 1),
    ]

    tracemalloc.start()
    t0 = time.perf_counter()
    rows = []
    for regime in regimes:
        W = make_weights(regime)
        for T in temps:
            sub = build_ising_substrate(W, T)
            for st in states:
                sia = System(sub, st).sia()
                rows.append({
                    "regime": regime,
                    "T": T,
                    "state": list(st),
                    "phi_s": float(sia.phi),
                    "normalized_phi": float(sia.normalized_phi),
                })

    # 4 permutation invariance checks (one per regime at T=1.0, state=(1,0,1,0,1,0))
    perm = (2, 4, 0, 5, 1, 3)
    inv_checks = []
    st0 = (1, 0, 1, 0, 1, 0)
    st_p = tuple(st0[p] for p in perm)
    for regime in regimes:
        W = make_weights(regime)
        Wp = W[np.ix_(perm, perm)]
        phi_orig = float(System(build_ising_substrate(W, 1.0), st0).sia().phi)
        phi_perm = float(System(build_ising_substrate(Wp, 1.0), st_p).sia().phi)
        inv_checks.append({
            "regime": regime,
            "phi_orig": phi_orig,
            "phi_perm": phi_perm,
            "abs_diff": abs(phi_orig - phi_perm),
        })

    elapsed = time.perf_counter() - t0
    _, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()

    out = {
        "pyphi_version": pyphi.__version__,
        "elapsed_s": elapsed,
        "peak_mem_mb": peak / (1024 * 1024),
        "n_evals": len(rows),
        "rows": rows,
        "inv_checks": inv_checks,
    }
    with open(out_path, "w") as f:
        json.dump(out, f, indent=2)
    print(f"DONE {out_path}: n={len(rows)} elapsed={elapsed:.2f}s peak={peak/(1024*1024):.2f}MB")

if __name__ == "__main__":
    main()
