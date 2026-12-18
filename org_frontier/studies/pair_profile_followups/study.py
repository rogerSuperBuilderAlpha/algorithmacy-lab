"""pair_profile_followups: two follow-ups to pair_profile_reduction (#1430).

python org_frontier/studies/pair_profile_followups/study.py --part R             # writes results/part_R.csv
python org_frontier/studies/pair_profile_followups/study.py --part N --e 0.10    # writes results/part_N_e0.10.csv
python org_frontier/studies/pair_profile_followups/study.py --part N --e 0.05 --sweep
python org_frontier/studies/pair_profile_followups/study.py --part N --e 0.20 --sweep
Add --nets 138,106 to print chosen networks only (CI).
Hypotheses fixed in hypotheses.md (commit d9466da7) before this file existed.
Nodes A=0, M=1, B=2. A'=fA(M), B'=fB(M), M'=fM(A,B). One-input codes: 0 always 0, 1 always 1, 2 copy, 3 negate.
fM bit index = a | (b << 1). Network id n = fA + 4*fB + 16*fM.
Part R: each pair is a stand-alone 2-node network whose left-out node is a fair coin (rule averaged over it).
Part N: every node flips its next state with probability e; pairs hold the left-out node at its current state.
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
PAIRS = {"AM": (0, 1), "MB": (1, 2), "AB": (0, 2)}
SWEEP_TIE = [(3, 3, 1), (2, 3, 2), (3, 2, 4), (3, 3, 7), (2, 2, 8), (2, 3, 11), (3, 2, 13), (2, 2, 14)]


def nid(fa, fb, fm):
    return fa + 4 * fb + 16 * fm


SWEEP = sorted([nid(a, b, m) for m in (6, 9) for a in (2, 3) for b in (2, 3)] + [nid(*t) for t in SWEEP_TIE])


def f1(code, x):
    return (0, 1, x, 1 - x)[code]


def step(fa, fb, fm, x):
    a, m, b = x
    return (f1(fa, m), (fm >> (a | (b << 1))) & 1, f1(fb, m))


def tpm3(fa, fb, fm, e=0.0):
    t = np.zeros((8, 3))
    for s in range(8):
        x = (s & 1, (s >> 1) & 1, (s >> 2) & 1)
        t[s] = [e + (1 - 2 * e) * v for v in step(fa, fb, fm, x)]
    return t


def tpm_pair_random(fa, fb, fm, pair):
    """2-node TPM for the pair; the left-out node is a fair coin."""
    k = ({0, 1, 2} - set(pair)).pop()
    t = np.zeros((4, 2))
    for s in range(4):
        xi, xj = s & 1, (s >> 1) & 1
        acc = np.zeros(2)
        for xk in (0, 1):
            x = [0, 0, 0]
            x[pair[0]], x[pair[1]], x[k] = xi, xj, xk
            nxt = step(fa, fb, fm, tuple(x))
            acc += [nxt[pair[0]], nxt[pair[1]]]
        t[s] = acc / 2
    return t


def phi(net, st, nodes):
    return float(new_big_phi.sia(pyphi.Subsystem(net, st, nodes)).phi)


def states():
    for s in range(8):
        yield (s & 1, (s >> 1) & 1, (s >> 2) & 1)


def run_R(n):
    fa, fb, fm = n & 3, (n >> 2) & 3, n >> 4
    net = pyphi.Network(tpm3(fa, fb, fm))
    pnets = {k: pyphi.Network(tpm_pair_random(fa, fb, fm, p)) for k, p in PAIRS.items()}
    rows = []
    for st in states():
        sts = "".join(map(str, st))
        try:
            tri = phi(net, st, (0, 1, 2))
        except pyphi.exceptions.StateUnreachableError:
            continue
        held = []
        for p in PAIRS.values():
            try:
                held.append(f"{phi(net, st, p):.6f}")
            except pyphi.exceptions.StateUnreachableError:
                held.append("unreachable")
        rnd, unr = [], 0
        for k, p in PAIRS.items():
            try:
                rnd.append(phi(pnets[k], (st[p[0]], st[p[1]]), (0, 1)))
            except pyphi.exceptions.StateUnreachableError:
                rnd.append(0.0)
                unr += 1
        rows.append([n, fa, fb, fm, sts, f"{tri:.6f}"] + held + [f"{v:.6f}" for v in rnd] + [unr])
    return rows


def run_N(n, e):
    fa, fb, fm = n & 3, (n >> 2) & 3, n >> 4
    net = pyphi.Network(tpm3(fa, fb, fm, e))
    rows = []
    for st in states():
        v = []
        for p in [(0, 1, 2)] + list(PAIRS.values()):
            try:
                v.append(f"{phi(net, st, p):.6f}")
            except pyphi.exceptions.StateUnreachableError:
                v.append("unreachable")
        rows.append([n, fa, fb, fm, "".join(map(str, st))] + v)
    return rows


def _N(arg):
    return run_N(*arg)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--part", choices=["R", "N"], required=True)
    ap.add_argument("--e", type=float, default=0.10)
    ap.add_argument("--sweep", action="store_true")
    ap.add_argument("--nets", default="")
    ap.add_argument("--workers", type=int, default=2)
    a = ap.parse_args()
    nets = [int(x) for x in a.nets.split(",")] if a.nets else (SWEEP if a.sweep else list(range(256)))
    if a.nets or a.workers == 1:
        out = [run_R(n) if a.part == "R" else run_N(n, a.e) for n in nets]
    else:
        from multiprocessing import Pool
        with Pool(a.workers) as pool:
            if a.part == "R":
                out = pool.map(run_R, nets)
            else:
                out = pool.map(_N, [(n, a.e) for n in nets])
    rows = [r for rs in out for r in rs]
    if a.part == "R":
        head = ["n", "fA", "fB", "fM", "state", "triad", "AM", "MB", "AB", "rAM", "rMB", "rAB", "r_unreachable"]
        name = "part_R.csv"
    else:
        head = ["n", "fA", "fB", "fM", "state", "triad", "AM", "MB", "AB"]
        name = f"part_N_e{a.e:.2f}.csv"
    if a.nets:
        print(" ".join(head))
        for r in rows:
            print(" ".join(map(str, r)))
        return
    os.makedirs(os.path.join(HERE, "results"), exist_ok=True)
    with open(os.path.join(HERE, "results", name), "w", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(head)
        w.writerows(rows)
    print("wrote", name, len(rows), "rows")


if __name__ == "__main__":
    main()
