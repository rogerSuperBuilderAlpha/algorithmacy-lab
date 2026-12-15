"""Ternary coupling condition with planted failures (O04). Hypotheses: hypotheses.md (commit 5df1e08d).

Run:  python org_frontier/studies/ternary_planted_coupling/run.py P 400 21
      python org_frontier/studies/ternary_planted_coupling/run.py Q 400 22
Writes results/panel_<P|Q>.csv, one row per node observation, appended as each form finishes.
Instrument copied from org_frontier/studies/ternary_two_condition/run.py (PR #1433) so this study stands alone.
"""
from __future__ import annotations

import csv
import itertools
import os
import sys
import time

_REPO = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
for p in (os.path.join(_REPO, "third_party"), _REPO):
    if p not in sys.path:
        sys.path.insert(0, p)
os.environ.setdefault("PYPHI_WELCOME_OFF", "true")

import numpy as np
import pyphi
from pyphi import new_big_phi

from pyphi_iit4_mv import MultivaluedNetwork, maximal_complex
from pyphi_iit4_mv.conditional_independence import decode_state, encode_state

pyphi.config.PROGRESS_BARS = False
pyphi.config.PARALLEL = False

K = 3
KS = (K, K, K)
HERE = os.path.dirname(os.path.abspath(__file__))


def influence(f, nargs, pos):
    others = list(itertools.product(range(K), repeat=nargs - 1))
    hit = sum(len({f[tuple(list(o[:pos]) + [v] + list(o[pos:]))] for v in range(K)}) > 1 for o in others)
    return hit / len(others)


def major_complex(next_fn, cm):
    sbs = np.zeros((K**3, K**3))
    for i in range(K**3):
        sbs[i, encode_state(next_fn(decode_state(i, KS)), KS)] = 1.0
    reachable = sorted(set(int(np.argmax(sbs[i])) for i in range(K**3)))
    net = MultivaluedNetwork(sbs, list(KS), cm=cm, node_labels=("A", "B", "C"))
    best = ((), -1.0, None)
    for idx in reachable:
        st = tuple(decode_state(idx, KS))
        mc = maximal_complex(net, st)
        if isinstance(mc, new_big_phi.NullPhiStructure):
            continue
        if float(mc.phi) > best[1]:
            best = (tuple(mc.node_indices), float(mc.phi), st)
    return best


def rand_fn(rng, nargs):
    keys = list(itertools.product(range(K), repeat=nargs))
    return {k: int(v) for k, v in zip(keys, rng.integers(0, K, len(keys)))}


def rand_fn_ignoring(rng, nargs, pos):
    """Random function of nargs arguments that ignores argument `pos`."""
    sub = rand_fn(rng, nargs - 1)
    return {k: sub[k[:pos] + k[pos + 1:]] for k in itertools.product(range(K), repeat=nargs)}


def panel_P(N, seed, sink):
    rng = np.random.default_rng(seed)
    cm = np.ones((3, 3)) - np.eye(3)
    # node j's inputs, in argument order: node0 reads (1,2); node1 reads (0,2); node2 reads (0,1)
    inputs = {0: (1, 2), 1: (0, 2), 2: (0, 1)}
    for form in range(N):
        X = int(rng.integers(0, 3))
        kind = "deaf" if form % 2 == 0 else "unread"
        fs = [rand_fn(rng, 2) for _ in range(3)]
        if kind == "deaf":
            c = int(rng.integers(0, K))
            fs[X] = {k: c for k in fs[X]}
        else:
            for j in range(3):
                if j != X:
                    fs[j] = rand_fn_ignoring(rng, 2, inputs[j].index(X))
        nxt = lambda s, fs=fs: (fs[0][(s[1], s[2])], fs[1][(s[0], s[2])], fs[2][(s[0], s[1])])
        core, phi, st = major_complex(nxt, cm)
        for Y in range(3):
            out = float(np.mean([influence(fs[j], 2, inputs[j].index(Y)) for j in range(3) if j != Y]))
            reads = len(set(fs[Y].values())) > 1
            sink({"form": form, "node": "ABC"[Y], "planted": kind if Y == X else "",
                  "bidirectional": bool(reads and out > 0), "reads": reads, "influence": round(out, 4),
                  "in_core": Y in core, "core_size": len(core), "phi": round(max(phi, 0.0), 6),
                  "state": "".join(map(str, st)) if st else ""})


def panel_Q(N, seed, sink):
    rng = np.random.default_rng(seed)
    cm = np.array([[0, 1, 0], [1, 1, 1], [0, 1, 0]], dtype=float)
    for form in range(N):
        ignored = 0 if form % 2 == 0 else 2  # g ignores W (even) or C (odd)
        g = rand_fn_ignoring(rng, 3, ignored)
        nxt = lambda s, g=g: (s[1], g[(s[0], s[1], s[2])], s[1])
        core, phi, st = major_complex(nxt, cm)
        for Y, p in ((0, 0), (2, 2)):
            infl = influence(g, 3, p)
            sink({"form": form, "node": "W" if Y == 0 else "C", "planted": "ignored" if Y == ignored else "",
                  "bidirectional": infl > 0, "reads": True, "influence": round(infl, 4),
                  "in_core": Y in core, "core_size": len(core), "phi": round(max(phi, 0.0), 6),
                  "state": "".join(map(str, st)) if st else ""})


def main():
    which, N, seed = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
    t0 = time.time()
    os.makedirs(os.path.join(HERE, "results"), exist_ok=True)
    out = os.path.join(HERE, "results", f"panel_{which}.csv")
    st = {"w": None, "n": 0}
    fh = open(out, "w", newline="")

    def sink(row):
        if st["w"] is None:
            st["w"] = csv.DictWriter(fh, fieldnames=list(row.keys()))
            st["w"].writeheader()
        st["w"].writerow(row)
        fh.flush()
        st["n"] += 1

    (panel_P if which == "P" else panel_Q)(N, seed, sink)
    fh.close()
    print(f"panel {which}: N={N} seed={seed} rows={st['n']} -> {out} ({time.time() - t0:.1f}s)")


if __name__ == "__main__":
    main()
