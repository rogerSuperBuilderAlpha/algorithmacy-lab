"""Study 36: Exit, Voice, and Loyalty under triadic algorithmic mediation (n=6)."""
import json
import sys
import time
import tracemalloc
import numpy as np
import pyphi

STATES = [
    (0, 0, 0, 0, 0, 0),
    (1, 0, 0, 0, 0, 0),
    (0, 1, 0, 0, 0, 0),
    (1, 1, 0, 0, 0, 0),
    (0, 0, 1, 0, 1, 0),
    (1, 0, 1, 1, 0, 0),
    (0, 1, 1, 0, 1, 1),
    (1, 1, 1, 1, 1, 1),
]
EPS_GRID = [0.04, 0.08, 0.14]
REGIMES = ["voice_deliberative", "loyalty_compliant", "exit_fragmented", "exit_threat_voice"]

def build_tpm(regime: str, eps: float) -> np.ndarray:
    n = 6
    sbn = np.zeros((1 << n, n), dtype=float)
    hi, lo = 1.0 - eps, eps
    for s in range(1 << n):
        b = [(s >> u) & 1 for u in range(n)]
        p, r, a0, a1, a2, a3 = b
        if regime == "voice_deliberative":
            # P = XOR(a0, a2, r); R = XOR(a1, a3); each agent = XOR(P, next_agent)
            sbn[s, 0] = hi if (a0 ^ a2 ^ r) else lo
            sbn[s, 1] = hi if (a1 ^ a3) else lo
            sbn[s, 2] = hi if (p ^ a1) else lo
            sbn[s, 3] = hi if (p ^ a2) else lo
            sbn[s, 4] = hi if (p ^ a3) else lo
            sbn[s, 5] = hi if (p ^ a0) else lo
        elif regime == "loyalty_compliant":
            # Vertical lock-in: agents obey P (AND with P, tiny bias from peer); P = P AND R; R = P
            sbn[s, 0] = hi if (p & r) else lo
            sbn[s, 1] = hi if (p & a0) else lo
            sbn[s, 2] = hi if p else lo
            sbn[s, 3] = hi if (p & a0) else lo
            sbn[s, 4] = hi if (p & a1) else lo
            sbn[s, 5] = hi if (p & a2) else lo
        elif regime == "exit_fragmented":
            # Disconnected: {2, 3} isolated XOR dyad; {0, 1, 4, 5} coupled XOR ring
            sbn[s, 2] = hi if (a0 ^ a1) else lo
            sbn[s, 3] = hi if a0 else lo
            sbn[s, 0] = hi if (r ^ a2) else lo
            sbn[s, 1] = hi if (p ^ a3) else lo
            sbn[s, 4] = hi if (p ^ a3) else lo
            sbn[s, 5] = hi if (r ^ a2) else lo
        elif regime == "exit_threat_voice":
            # Credible exit veto: agents XOR(P, peer) when R==0, else XOR(peer, next_peer); P=XOR(a0,a1,a2,a3); R=XOR(P,a0)
            sbn[s, 0] = hi if (a0 ^ a1 ^ a2 ^ a3) else lo
            sbn[s, 1] = hi if (p ^ a0) else lo
            sbn[s, 2] = hi if ((p ^ a1) if r == 0 else (a1 ^ a2)) else lo
            sbn[s, 3] = hi if ((p ^ a2) if r == 0 else (a2 ^ a3)) else lo
            sbn[s, 4] = hi if ((p ^ a3) if r == 0 else (a3 ^ a0)) else lo
            sbn[s, 5] = hi if ((p ^ a0) if r == 0 else (a0 ^ a1)) else lo
        else:
            raise ValueError(regime)
    return sbn

def permute_sbn(sbn: np.ndarray, perm: list[int]) -> np.ndarray:
    n = len(perm)
    out = np.zeros_like(sbn)
    for s_new in range(1 << n):
        b_new = [(s_new >> u) & 1 for u in range(n)]
        # new unit k corresponds to old unit perm[k]
        s_old = 0
        for k, old_u in enumerate(perm):
            if b_new[k]:
                s_old |= (1 << old_u)
        for k, old_u in enumerate(perm):
            out[s_new, k] = sbn[s_old, old_u]
    return out

def main():
    out_path = sys.argv[1]
    tracemalloc.start()
    t0 = time.perf_counter()
    rows = []
    for formalism_name, preset in [("IIT_4_0_2026", pyphi.iit4_2026), ("IIT_4_0_2023", pyphi.iit4_2023)]:
        with pyphi.config.override(**preset, progress_bars=False):
            for regime in REGIMES:
                for eps in EPS_GRID:
                    sub = pyphi.Substrate(build_tpm(regime, eps))
                    for st in STATES:
                        sia = pyphi.System(sub, st).sia()
                        rows.append({
                            "formalism": formalism_name,
                            "regime": regime,
                            "eps": eps,
                            "state": list(st),
                            "phi_s": float(sia.phi),
                        })

    # Maximal complex check on exit_fragmented at eps=0.08
    mc_checks = []
    with pyphi.config.override(**pyphi.iit4_2026, progress_bars=False):
        sub_ef = pyphi.Substrate(build_tpm("exit_fragmented", 0.08))
        for st in [(0,0,0,0,0,0), (1,0,1,0,1,0)]:
            mc = sub_ef.maximal_complex(st)
            mc_checks.append({
                "state": list(st),
                "units": list(mc.unit_indices),
                "phi_s": float(mc.phi),
            })

    # Invariance checks (8 unit permutations across regimes at eps=0.08)
    rng = np.random.default_rng(3600)
    inv_checks = []
    with pyphi.config.override(**pyphi.iit4_2026, progress_bars=False):
        for regime in REGIMES:
            sbn = build_tpm(regime, 0.08)
            for idx in range(2):
                st = STATES[idx * 3]
                perm = rng.permutation(6).tolist()
                st_p = tuple(st[old_u] for old_u in perm)
                phi0 = float(pyphi.System(pyphi.Substrate(sbn), st).sia().phi)
                phi1 = float(pyphi.System(pyphi.Substrate(permute_sbn(sbn, perm)), st_p).sia().phi)
                inv_checks.append({
                    "regime": regime,
                    "state": list(st),
                    "perm": perm,
                    "phi0": phi0,
                    "phi1": phi1,
                    "abs_diff": abs(phi0 - phi1),
                })

    elapsed = time.perf_counter() - t0
    _, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()
    out = {
        "study": "pyphi2_algorithmacy_exit_voice_loyalty_n6",
        "pyphi_version": getattr(pyphi, "__version__", "unknown"),
        "elapsed_s": elapsed,
        "peak_mem_mb": peak / (1024 * 1024),
        "n_sia": len(rows),
        "rows": rows,
        "mc_checks": mc_checks,
        "inv_checks": inv_checks,
    }
    with open(out_path, "w") as f:
        json.dump(out, f, indent=2)
    print(f"Done Study 36: {len(rows)} SIA, {len(mc_checks)} mc, {len(inv_checks)} inv in {elapsed:.2f}s, peak {peak/1e6:.2f}MB")

if __name__ == "__main__":
    main()
