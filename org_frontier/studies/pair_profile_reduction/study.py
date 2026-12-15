"""pair_profile_reduction: do a triad's pairs fix its Φ?

python org_frontier/studies/pair_profile_reduction/study.py            # full run, writes results/cells.csv
python org_frontier/studies/pair_profile_reduction/study.py --nets 138,230   # print two networks only (CI)
Hypotheses fixed in hypotheses.md (commit 62cb1ba2) before this file existed.
Nodes A=0, M=1, B=2. A'=fA(M), B'=fB(M), M'=fM(A,B).
One-input codes: 0 always 0, 1 always 1, 2 copy, 3 negate. fM bit index = a | (b << 1).
Network id n = fA + 4*fB + 16*fM.
"""
from __future__ import annotations
import argparse, csv, os
os.environ.setdefault("PYPHI_WELCOME_OFF", "true")
import numpy as np
import pyphi
from pyphi import new_big_phi
pyphi.config.PROGRESS_BARS = False
pyphi.config.PARALLEL = False

HERE = os.path.dirname(os.path.abspath(__file__))


def f1(code, x):
    return (0, 1, x, 1 - x)[code]


def tpm(fa, fb, fm):
    t = np.zeros((8, 3))
    for s in range(8):
        a, m, b = s & 1, (s >> 1) & 1, (s >> 2) & 1
        t[s] = [f1(fa, m), (fm >> (a | (b << 1))) & 1, f1(fb, m)]
    return t


def phi(net, st, nodes):
    return float(new_big_phi.sia(pyphi.Subsystem(net, st, nodes)).phi)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--cap", type=int, default=256)
    ap.add_argument("--nets", default="", help="comma list of network ids to print (CI)")
    a = ap.parse_args()
    nets = [int(x) for x in a.nets.split(",")] if a.nets else list(range(a.cap))
    if a.nets:
        a.cap = 0
    rows = []
    print("n fA fB fM state triad AM MB AB")
    for n in nets:
        fa, fb, fm = n & 3, (n >> 2) & 3, n >> 4
        net = pyphi.Network(tpm(fa, fb, fm))
        for s in range(8):
            st = (s & 1, (s >> 1) & 1, (s >> 2) & 1)
            sts = "".join(map(str, st))
            try:
                v = [phi(net, st, (0, 1, 2)), phi(net, st, (0, 1)), phi(net, st, (1, 2)), phi(net, st, (0, 2))]
            except pyphi.exceptions.StateUnreachableError:
                rows.append([n, fa, fb, fm, sts, "unreachable", "", "", ""])
                if a.cap < 256:
                    print(n, fa, fb, fm, sts, "unreachable")
                continue
            rows.append([n, fa, fb, fm, sts] + [f"{x:.6f}" for x in v])
            if a.cap < 256:
                print(n, fa, fb, fm, sts, " ".join(f"{x:.6f}" for x in v))
    if a.cap == 256:
        os.makedirs(os.path.join(HERE, "results"), exist_ok=True)
        with open(os.path.join(HERE, "results", "cells.csv"), "w", newline="") as fh:
            w = csv.writer(fh)
            w.writerow(["n", "fA", "fB", "fM", "state", "triad", "AM", "MB", "AB"])
            w.writerows(rows)
        print("wrote", len(rows), "rows")


if __name__ == "__main__":
    main()
