"""opacity_hidden_state: hidden state inside the intermediary — visible-triad Φ (background condition) vs full Φ.

python org_frontier/studies/opacity_hidden_state/study.py --family M --cap 256
Hypotheses fixed in hypotheses.md (commit 0a567444) before this file existed.
Nodes W=0, S=1, C=2, H=3. W'=S, C'=S, S'=t(W,C,H). M: H'=S. R: H'=W AND C.
"""
from __future__ import annotations
import argparse, os, sys, time
os.environ.setdefault("PYPHI_WELCOME_OFF", "true")
import numpy as np
import pyphi
from itertools import combinations
from pyphi import new_big_phi
pyphi.config.PROGRESS_BARS = False
pyphi.config.PARALLEL = False

EPS = 1e-6


def bit(s, i):
    return (s >> i) & 1


def tpm4(t, fam):
    tpm = np.zeros((16, 4))
    for s in range(16):
        w, S, c, h = bit(s, 0), bit(s, 1), bit(s, 2), bit(s, 3)
        tpm[s] = [S, (t >> (w | (c << 1) | (h << 2))) & 1, S, S if fam == "M" else (w & c)]
    return tpm


def tpm3(t2):
    tpm = np.zeros((8, 3))
    for s in range(8):
        w, S, c = bit(s, 0), bit(s, 1), bit(s, 2)
        tpm[s] = [S, (t2 >> (w | (c << 1))) & 1, S]
    return tpm


def sphi(net, st, nodes):
    try:
        return float(new_big_phi.sia(pyphi.Subsystem(net, st, nodes)).phi)
    except pyphi.exceptions.StateUnreachableError:
        return None


def major_complex(net, st):
    """Max-Φ subset over all candidate node sets (ties go to the larger set)."""
    best, nodes = 0.0, ()
    for k in (4, 3, 2, 1):
        for sub in combinations(range(4), k):
            p = sphi(net, st, sub)
            if p is not None and p > best + EPS:
                best, nodes = p, sub
    return best, nodes


def depends_on_h(t):
    return any(((t >> i) & 1) != ((t >> (i | 4)) & 1) for i in range(4))


def state_of(s, n):
    return tuple(bit(s, i) for i in range(n))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--family", choices=["M", "R"], required=True)
    ap.add_argument("--cap", type=int, default=256)
    a = ap.parse_args()
    t0 = time.time()
    print(f"family {a.family} cap {a.cap}")
    print("t opaque vis_max full_max complex_at_full_max gate_ok")
    for t in range(a.cap):
        net = pyphi.Network(tpm4(t, a.family))
        opaque = depends_on_h(t)
        vis_max, full_max, cx_best, gate_ok = 0.0, 0.0, "-", True
        net3 = None if opaque else pyphi.Network(tpm3(t & 15))
        for s in range(16):
            st = state_of(s, 4)
            vis = sphi(net, st, (0, 1, 2))
            if vis is None:
                continue
            vis_max = max(vis_max, vis)
            if net3 is not None:
                p3 = sphi(net3, st[:3], (0, 1, 2))
                if p3 is None or abs(p3 - vis) > EPS:
                    gate_ok = False
            mphi, mnodes = major_complex(net, st)
            if mphi > full_max + EPS:
                full_max = mphi
                cx_best = "".join("WSCH"[i] for i in mnodes)
        print(f"{t} {int(opaque)} {vis_max:.6f} {full_max:.6f} {cx_best} {int(gate_ok)}", flush=True)
    print(f"elapsed {time.time() - t0:.1f}s")


if __name__ == "__main__":
    main()
