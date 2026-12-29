import json, sys, time, tracemalloc
import numpy as np
import pyphi
from pyphi import Substrate, analyze

def build_tpm(regime: str, c: float) -> np.ndarray:
    # 5 units: agents (0, 1, 2, 3) and mediator (4)
    n = 5
    tpm = np.zeros((2**n, n), dtype=np.float64)
    lo, hi = 0.5 - 0.45 * c, 0.5 + 0.45 * c
    for idx in range(2**n):
        s = [(idx >> u) & 1 for u in range(n)]
        if regime == "dyadic_oracy":
            # Direct bidirectional local ring among all 5 units (parity of neighbors)
            for u in range(n):
                nb = s[(u - 1) % n] ^ s[(u + 1) % n]
                tpm[idx, u] = hi if nb else lo
        elif regime == "moderated_literacy":
            # Symbolic mediator (unit 4) aggregates agents via parity; agents combine mediator + peer
            m_out = s[0] ^ s[1] ^ s[2] ^ s[3]
            tpm[idx, 4] = hi if m_out else lo
            for u in range(4):
                peer = s[(u + 1) % 4]
                tpm[idx, u] = hi if (s[4] ^ peer) else lo
        elif regime == "opaque_algorithmacy":
            # Unidirectional platform mediator (unit 4) broadcasts to agents; agents have no feedback to 4
            tpm[idx, 4] = hi if s[4] else lo
            for u in range(4):
                tpm[idx, u] = hi if s[4] else lo
        else:
            raise ValueError(regime)
    return tpm

def main():
    out_path = sys.argv[1]
    regimes = ["dyadic_oracy", "moderated_literacy", "opaque_algorithmacy"]
    couplings = [0.2, 0.5, 0.8, 0.95]
    states = [(0, 0, 0, 0, 0), (1, 0, 1, 0, 1), (1, 1, 0, 0, 1), (0, 1, 1, 0, 0)]

    tracemalloc.start()
    t0 = time.perf_counter()
    rows = []
    for regime in regimes:
        for c in couplings:
            sub = Substrate(build_tpm(regime, c))
            for st in states:
                res = analyze(sub, st)
                rows.append({
                    "regime": regime,
                    "c": c,
                    "state": list(st),
                    "phi_s": float(res.sia.phi),
                    "big_phi": float(res.phi),
                    "n_distinctions": len(res.ces),
                    "n_relations": int(getattr(res.ces, "num_relations", 0) or 0),
                })

    # 4 permutation invariance checks at c=0.8
    perm = (3, 0, 4, 1, 2)
    inv_checks = []
    st0 = (1, 0, 1, 0, 1)
    st_p = tuple(st0[p] for p in perm)
    for regime in ["dyadic_oracy", "moderated_literacy", "opaque_algorithmacy", "dyadic_oracy"]:
        c_val = 0.8 if len(inv_checks) < 3 else 0.95
        tpm = build_tpm(regime, c_val)
        sub = Substrate(tpm)
        # Permute substrate directly via FactoredTPM.permute_units if available, else rebuild TPM
        tpm_p = np.zeros_like(tpm)
        for idx_p in range(32):
            sp = [(idx_p >> u) & 1 for u in range(5)]
            # sp[k] is state of unit perm[k] -> original state s[perm[k]] = sp[k]
            s_orig = [0] * 5
            for k, orig_u in enumerate(perm):
                s_orig[orig_u] = sp[k]
            idx_orig = sum(s_orig[u] << u for u in range(5))
            for k, orig_u in enumerate(perm):
                tpm_p[idx_p, k] = tpm[idx_orig, orig_u]
        r1 = analyze(sub, st0)
        r2 = analyze(Substrate(tpm_p), st_p)
        inv_checks.append({
            "regime": regime,
            "c": c_val,
            "phi_s_diff": abs(float(r1.sia.phi) - float(r2.sia.phi)),
            "big_phi_diff": abs(float(r1.phi) - float(r2.phi)),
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
