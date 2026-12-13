"""Ternary two-condition account (O04). Hypotheses locked in hypotheses.md (commit 1485a1e3).

Run:  python org_frontier/studies/ternary_two_condition/run.py F 600 11
      python org_frontier/studies/ternary_two_condition/run.py M 600 12
Writes results/panel_<F|M>.csv, one row per node observation, appended as each form finishes.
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
    """(primary, secondary) influence of argument `pos` on f: {0..K-1}^nargs -> {0..K-1}."""
    others = list(itertools.product(range(K), repeat=nargs - 1))
    any_change = 0
    pair_change = 0
    for o in others:
        outs = [f[tuple(list(o[:pos]) + [v] + list(o[pos:]))] for v in range(K)]
        if len(set(outs)) > 1:
            any_change += 1
        pair_change += sum(outs[a] != outs[b] for a in range(K) for b in range(K) if a != b)
    return any_change / len(others), pair_change / (len(others) * K * (K - 1))


def major_complex(next_fn, cm):
    """(core node indices, Φ, state) of the highest-Φ maximal complex over reachable states."""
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
    vals = rng.integers(0, K, len(keys))
    return {k: int(v) for k, v in zip(keys, vals)}


def _row(form, node, bidir, prim, sec, core_has, phi, st):
    return {"form": form, "node": node, "bidirectional": bool(bidir), "influence": round(prim, 4),
            "influence_pairs": round(sec, 4), "in_core": bool(core_has),
            "phi": round(phi, 6) if phi >= 0 else 0.0, "state": "".join(map(str, st)) if st else ""}


def panel_F(N, seed, sink):
    rng = np.random.default_rng(seed)
    cm = np.ones((3, 3)) - np.eye(3)
    pos = {0: [(1, 0), (2, 0)], 1: [(0, 0), (2, 1)], 2: [(0, 1), (1, 1)]}  # (other node, arg position)
    for form in range(N):
        fs = [rand_fn(rng, 2) for _ in range(3)]
        nxt = lambda s, fs=fs: (fs[0][(s[1], s[2])], fs[1][(s[0], s[2])], fs[2][(s[0], s[1])])
        core, phi, st = major_complex(nxt, cm)
        for X in range(3):
            infl = [influence(fs[j], 2, p) for j, p in pos[X]]
            prim = float(np.mean([a for a, _ in infl]))
            sec = float(np.mean([b for _, b in infl]))
            reads = len(set(fs[X].values())) > 1
            sink(_row(form, "ABC"[X], reads and prim > 0, prim, sec, X in core, phi, st))


def panel_M(N, seed, sink):
    rng = np.random.default_rng(seed)
    cm = np.array([[0, 1, 0], [1, 1, 1], [0, 1, 0]], dtype=float)  # W->S; S->W,S,C; C->S
    for form in range(N):
        g = rand_fn(rng, 3)
        nxt = lambda s, g=g: (s[1], g[(s[0], s[1], s[2])], s[1])
        core, phi, st = major_complex(nxt, cm)
        for X, p in ((0, 0), (2, 2)):
            prim, sec = influence(g, 3, p)
            sink(_row(form, "W" if X == 0 else "C", prim > 0, prim, sec, X in core, phi, st))


def main():
    which, N, seed = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
    t0 = time.time()
    os.makedirs(os.path.join(HERE, "results"), exist_ok=True)
    out = os.path.join(HERE, "results", f"panel_{which}.csv")
    state = {"w": None, "n": 0}
    fh = open(out, "w", newline="")

    def sink(row):
        if state["w"] is None:
            state["w"] = csv.DictWriter(fh, fieldnames=list(row.keys()))
            state["w"].writeheader()
        state["w"].writerow(row)
        fh.flush()
        state["n"] += 1

    (panel_F if which == "F" else panel_M)(N, seed, sink)
    fh.close()
    print(f"panel {which}: N={N} seed={seed} rows={state['n']} -> {out} ({time.time() - t0:.1f}s)")


if __name__ == "__main__":
    main()
