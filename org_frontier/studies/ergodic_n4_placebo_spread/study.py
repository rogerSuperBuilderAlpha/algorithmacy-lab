"""ergodic_n4_placebo_spread: spread of the mechanical drop over 200 matched-placebo draws per length feature; re-score of the #1529 calls; top-bin pooling check. No new PyPhi scoring.

python org_frontier/studies/ergodic_n4_placebo_spread/study.py --quick    # gate + controls + all analyses
Tests, predicted values and call rules fixed in hypotheses.md before this file existed. CSVs copied unchanged from #1529. Environment: exact IIT 4.0 PyPhi pinned at b78d0e342 with the stub graphillion (gate only).
"""

from __future__ import annotations

import argparse
import collections
import csv
import math
import os
import random
import sys
import time

_REPO = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
if _REPO not in sys.path:
    sys.path.insert(0, _REPO)
os.environ.setdefault("PYPHI_WELCOME_OFF", "true")

import numpy as np  # noqa: E402
from scipy.stats import rankdata  # noqa: E402

from org_frontier.classifier.classifier import classify_rules  # noqa: E402
from org_frontier.ergodicity._boolean_ergo import (  # noqa: E402
    find_attractors, next_map, rules_memoryless, rules_sticky,
)

HERE = os.path.dirname(os.path.abspath(__file__))
RES = os.path.join(HERE, "results")
OLD = [os.path.join(RES, f) for f in ("seed23_forms.csv", "seed37_forms.csv", "seed53_forms.csv",
                                     "seed71_stream.csv", "seed89_stream.csv", "seed107_stream.csv")]
S71, S89, S107 = OLD[3], OLD[4], OLD[5]
S131 = os.path.join(RES, "seed131_stream.csv")
FIELDS = ["idx", "spec", "phi", "n_attractors", "basin_entropy"]
LABELS = ("W", "S", "C", "D")
BOOT_SEED, N_BOOT, EPS = 11, 2000, 1e-6
ZA, ZB = 1.959964, 0.841621


def rules_of(spec):
    """Node j reads the other three nodes in index order; 3-input table spec[j]."""
    out = []
    for j in range(4):
        o = [i for i in range(4) if i != j]
        out.append(lambda x, o=o, t=spec[j]: (t >> (x[o[0]] | (x[o[1]] << 1) | (x[o[2]] << 2))) & 1)
    return out


def measure(spec):
    rules = rules_of(spec)
    v = classify_rules(rules, labels=LABELS)
    atts = find_attractors(next_map(rules, 4))
    ent = -sum((len(b) / 16) * math.log2(len(b) / 16) for _, b in atts if b)
    return {"spec": "-".join(map(str, spec)), "phi": f"{v.max_phi:.6f}", "n_attractors": len(atts),
            "basin_entropy": f"{ent:.6f}"}


def load(path):
    with open(path) as fh:
        return list(csv.DictReader(fh))


def dynamics(spec):
    atts = find_attractors(next_map(rules_of(spec), 4))
    ent = -sum((len(b) / 16) * math.log2(len(b) / 16) for _, b in atts if b)
    cyc = sum(1 for c, _ in atts if len(c) >= 2)
    return len(atts), ent, len(atts) - cyc, cyc


def f4_f9(spec):
    """F4 net sensitivity (as the integer 8*F4) and F9 n_negative_mutual_pairs, definitions as in #1461-#1470."""
    sens8, edge = 0, {}
    for j, t in enumerate(spec):
        f = [(t >> x) & 1 for x in range(8)]
        sens8 += sum(f[x] != f[x ^ (1 << i)] for x in range(8) for i in range(3))
        o = [i for i in range(4) if i != j]
        for k in range(3):
            d = {f[x | (1 << k)] - f[x] for x in range(8) if not (x >> k) & 1}
            edge[(j, o[k])] = None if d == {0} else 1 if d <= {0, 1} else -1 if d <= {0, -1} else 0
    f9 = 0
    for i in range(4):
        for j in range(i + 1, 4):
            a, b = edge[(i, j)], edge[(j, i)]
            f9 += a is not None and b is not None and a != 0 and b != 0 and a * b == -1
    return sens8, int(f9)


def gate():
    m = classify_rules(rules_memoryless())
    s = classify_rules(rules_sticky())
    ok = (m.structure == "triadic" and abs(m.max_phi - 2) < 1e-6
          and s.structure == "dyadic" and abs(s.max_phi) < 1e-9)
    print(f"gate: memoryless {m.structure} Φ={m.max_phi:.6f}; sticky {s.structure} Φ={s.max_phi:.6f}  "
          f"{'PASS' if ok else 'FAIL'}")
    if not ok:
        raise SystemExit("GATE FAILED")


def pct(xs):
    lo, hi = np.nanpercentile(xs, [2.5, 97.5])
    return float(lo), float(hi)


def pearson(a, b):
    a, b = a - a.mean(), b - b.mean()
    d = math.sqrt(float((a * a).sum() * (b * b).sum()))
    return float((a * b).sum() / d) if d > 0 else 0.0


def rho(a, b):
    return pearson(rankdata(a), rankdata(b))


def pooled(x, y, lab):
    """pooled within-stratum rho on within-stratum centred ranks (#1466-#1470)."""
    order = np.argsort(lab, kind="stable")
    xs, ys, ls = x[order], y[order], lab[order]
    cx, cy = [], []
    for s in np.split(np.arange(len(ls)), np.flatnonzero(np.diff(ls)) + 1):
        rx, ry = rankdata(xs[s]), rankdata(ys[s])
        cx.append(rx - rx.mean())
        cy.append(ry - ry.mean())
    return pearson(np.concatenate(cx), np.concatenate(cy))


def prep(rows):
    specs = [tuple(map(int, r["spec"].split("-"))) for r in rows]
    dyn = [dynamics(s) for s in specs]
    ff = [f4_f9(s) for s in specs]
    return dict(rows=rows, phi=np.array([float(r["phi"]) for r in rows]), dyn=dyn,
                K=np.array([d[0] for d in dyn], float), F6=np.array([d[2] for d in dyn], float),
                C1=np.array([d[3] for d in dyn], float), f4=np.array([a for a, _ in ff]), f9=np.array([b for _, b in ff]))


def abcd(phi, K, F6, C1, f4):
    rpc, rpf, rpk = rho(phi, C1), rho(phi, F6), rho(phi, K)
    rkc = rho(K, C1)
    part = (rpk - rpc * rkc) / math.sqrt((1 - rpc ** 2) * (1 - rkc ** 2))
    rfc = rho(f4, C1)
    return {"a": rpc, "b": rpf, "rawK": rpk, "partK": part, "c": rpk - part, "absF4": abs(rfc), "d": abs(rfc) - rpc}


def efsets(d):
    joint = d["f4"] * 10 + d["f9"]
    cj = collections.Counter(joint.tolist())
    common = np.isin(joint, [k for k, v in cj.items() if v >= 30])
    out = {"n_common": int(common.sum()), "cells": sum(1 for v in cj.values() if v >= 30)}
    for nm, col in (("F4", d["f4"]), ("F9", d["f9"])):
        cc = collections.Counter(col[common].tolist())
        ok = common & np.isin(col, [k for k, v in cc.items() if v >= 30])
        out[nm] = (ok, col, sum(1 for v in cc.values() if v >= 30))
    return out


def ef_points(d, sets, nm, idx=None):
    ok, col, _ = sets[nm]
    i = np.flatnonzero(ok) if idx is None else idx
    x, y, lab = d["phi"][i], d["F6"][i], col[i]
    none, st = rho(x, y), pooled(x, y, lab)
    return none, st, st - none


def g_set(d):
    cnt = collections.Counter(d["f4"].tolist())
    keep = sorted(k for k, v in cnt.items() if v >= 100)
    return [np.flatnonzero(d["f4"] == k) for k in keep]


def g_points(d, groups):
    i = np.concatenate(groups)
    lab = np.concatenate([np.full(len(g), j) for j, g in enumerate(groups)])
    return pooled(d["phi"][i], d["C1"][i], lab), rho(d["phi"][i], d["C1"][i])


def fmt(v, c):
    return f"{v:+.4f} [{c[0]:+.4f}, {c[1]:+.4f}]"


def call_pos(v, c):
    return "REPLICATES" if c[0] > 0 else ("FAILS" if v <= 0 else "UNRESOLVED")


def cat(ds):
    return {k: np.concatenate([d[k] for d in ds]) for k in ("phi", "K", "F6", "C1", "f4", "f9")}


def cell_groups(seed, f4, levels, seeds):
    """(seed, F4 level) cells with >= 30 forms, F4 levels restricted to 'levels'."""
    out = {}
    for s in seeds:
        out[s] = [g for lv in levels for g in [np.flatnonzero((seed == s) & (f4 == lv))] if len(g) >= 30]
    return out


def levels_of(f4, k=100):
    cnt = collections.Counter(f4.tolist())
    return sorted(v for v, c in cnt.items() if c >= k)


def cr(phi, y, g):
    rx, ry = rankdata(phi[g]), rankdata(y[g])
    return rx - rx.mean(), ry - ry.mean()


def comb(parts):
    if not parts:
        return float("nan")
    return pearson(np.concatenate([p[0] for p in parts]), np.concatenate([p[1] for p in parts]))


def boot_groups(phi, y, groups, seeds, rng):
    """one stratified resample; returns the centred-rank parts per seed."""
    return {s: [cr(phi, y, g[rng.integers(0, len(g), len(g))]) for g in groups[s]] for s in seeds}


def a_stats(parts, seeds, old, fresh):
    allp = [p for s in seeds for p in parts[s]]
    return {"all": comb(allp), "old": comb([p for s in old for p in parts[s]]),
            "fresh": comb([p for s in fresh for p in parts[s]]), **{f"s{s}": comb(parts[s]) for s in seeds}}


def b_call(v, c):
    return ("REPLICATES" if abs(v) < 0.05 and c[0] > -0.10 and c[1] < 0.10 else
            "FAILS" if c[0] > 0.05 or c[1] < -0.05 else "UNRESOLVED")


def run_b(d):
    n = len(d["phi"])
    obs = rho(d["phi"], d["F6"])
    rng = np.random.default_rng(BOOT_SEED)
    bs = []
    for _ in range(N_BOOT):
        i = rng.integers(0, n, n)
        bs.append(rho(d["phi"][i], d["F6"][i]))
    sets = efsets(d)
    ok, col, nst = sets["F4"]
    idx = np.flatnonzero(ok)
    o = ef_points(d, sets, "F4")
    rng = np.random.default_rng(BOOT_SEED)
    dr = [ef_points(d, sets, "F4", idx[rng.integers(0, len(idx), len(idx))]) for _ in range(N_BOOT)]
    return obs, pct(bs), o, [pct([x[j] for x in dr]) for j in range(3)], sets, nst, len(idx)


from scipy.stats import norm, chi2  # noqa: E402

SEEDS = (71, 89, 107, 131)
FILES = {71: S71, 89: S89, 107: S107, 131: S131}


def lengths(spec):
    atts = find_attractors(next_map(rules_of(spec), 4))
    p2 = sum(1 for c, _ in atts if len(c) == 2)
    l3 = sum(1 for c, _ in atts if len(c) >= 3)
    return p2, l3


import itertools

SEEDS_ = SEEDS


def struct(spec):
    """edge signs, loops (as #1464) and the features built from them; edge[(j, i)] = sign of 'node j reads node i'."""
    edge = {}
    for j, t in enumerate(spec):
        f = [(t >> x) & 1 for x in range(8)]
        o = [i for i in range(4) if i != j]
        for k in range(3):
            dd = {f[x | (1 << k)] - f[x] for x in range(8) if not (x >> k) & 1}
            edge[(j, o[k])] = None if dd == {0} else 1 if dd <= {0, 1} else -1 if dd <= {0, -1} else 0
    esign = lambda a, b: edge[(b, a)]  # noqa: E731
    loops = [(i, j) for i in range(4) for j in range(i + 1, 4)]
    for a, b, c in itertools.combinations(range(4), 3):
        loops += [(a, b, c), (a, c, b)]
    loops += [(0,) + p for p in itertools.permutations((1, 2, 3))]
    neg = {2: 0, 3: 0, 4: 0}
    pos = {2: 0, 3: 0, 4: 0}
    pmp = mmp = 0
    for lp in loops:
        s = [esign(lp[k], lp[(k + 1) % len(lp)]) for k in range(len(lp))]
        if any(x is None or x == 0 for x in s):
            continue
        if int(np.prod(s)) == -1:
            neg[len(lp)] += 1
        else:
            pos[len(lp)] += 1
            if len(lp) == 2:
                pmp += s[0] == 1
                mmp += s[0] == -1
    f2 = f3 = f7 = 0
    for t in spec:
        f = [(t >> x) & 1 for x in range(8)]
        f2 += (t not in (0, 255)) and any(len({f[x] for x in range(8) if ((x >> i) & 1) == v}) == 1 for i in range(3) for v in (0, 1))
        f3 += abs(sum(f) - 4)
        sg = []
        for k in range(3):
            dd = {f[x | (1 << k)] - f[x] for x in range(8) if not (x >> k) & 1}
            sg.append(None if dd == {0} else 1 if dd <= {0, 1} else -1 if dd <= {0, -1} else 0)
        f7 += all(s != 0 for s in sg)
    return {"PMP": int(pmp), "MMP": int(mmp), "SSP": int(pmp + mmp), "F9": neg[2], "F11": neg[3], "F12": neg[4],
            "F13": neg[2] + neg[3] + neg[4], "F14": pos[2] + pos[3] + pos[4], "P3L": pos[3], "P4L": pos[4], "P2L": pos[2],
            "F2": int(f2), "F3": int(f3), "F7": int(f7)}


def node_feats(spec):
    """node-level features: node sensitivities, in-/out-degrees, node bias, nodes in mutual pairs."""
    ess = {}
    s = []
    bias = []
    for j, t in enumerate(spec):
        f = [(t >> x) & 1 for x in range(8)]
        s.append(sum(f[x] != f[x ^ (1 << i)] for x in range(8) for i in range(3)))
        bias.append(abs(sum(f) - 4))
        o = [i for i in range(4) if i != j]
        for k in range(3):
            ess[(j, o[k])] = any(f[x] != f[x | (1 << k)] for x in range(8) if not (x >> k) & 1)
    din = [sum(ess[(j, i)] for i in range(4) if i != j) for j in range(4)]
    dout = [sum(ess[(j, i)] for j in range(4) if j != i) for i in range(4)]
    inmp = set()
    for i in range(4):
        for j in range(i + 1, 4):
            if ess[(i, j)] and ess[(j, i)]:
                inmp.update((i, j))
    ss, di, do, bb = sorted(s, reverse=True), sorted(din, reverse=True), sorted(dout, reverse=True), sorted(bias, reverse=True)
    out = {"s1": ss[0], "s2": ss[1], "s3": ss[2], "SMAX": ss[0], "i1": di[0], "i2": di[1], "i3": di[2], "i4": di[3],
           "o1": do[0], "o2": do[1], "o3": do[2], "o4": do[3], "b1": bb[0], "b2": bb[1], "b3": bb[2],
           "NIN3": sum(x == 3 for x in din), "NOUT0": sum(x == 0 for x in dout), "NMP": len(inmp),
           "ssum": sum(s), "dsum": sum(din), "osum": sum(dout)}
    return {k: int(v) for k, v in out.items()}


CLASSES = ("CONST", "COPY", "ANDL", "ORL", "XORL", "MAJL", "OTHER")


def node_class(t):
    """function class of one 3-input truth table (exact definitions in hypotheses.md)."""
    f = [(t >> x) & 1 for x in range(8)]
    ess = [k for k in range(3) if any(f[x] != f[x | (1 << k)] for x in range(8) if not (x >> k) & 1)]
    k = len(ess)
    if k == 0:
        return "CONST"
    if k == 1:
        return "COPY"
    rows = [x for x in range(8) if all(not (x >> b) & 1 for b in range(3) if b not in ess)]
    vals = {x: f[x] for x in rows}
    w = sum(vals.values())
    if w == 1:
        return "ANDL"
    if w == (1 << k) - 1:
        return "ORL"
    par = [sum((x >> b) & 1 for b in ess) % 2 for x in rows]
    if all(vals[x] == p for x, p in zip(rows, par)) or all(vals[x] == 1 - p for x, p in zip(rows, par)):
        return "XORL"
    if k == 3:
        for pol in range(8):
            g = {}
            for x in range(8):
                y = x ^ pol
                g[y] = f[x]
            maj = [1 if sum((y >> b) & 1 for b in range(3)) >= 2 else 0 for y in range(8)]
            if all(g[y] == maj[y] for y in range(8)) or all(g[y] == 1 - maj[y] for y in range(8)):
                return "MAJL"
    return "OTHER"


def class_counts(spec):
    cs = [node_class(t) for t in spec]
    return {f"N_{c}": cs.count(c) for c in CLASSES}


# model name -> (x variable, y variable, controls)
NPN_ORDER = [(1, 1), (2, 1), (2, 6), (3, 1), (3, 6), (3, 7), (3, 22), (3, 23), (3, 24), (3, 25), (3, 27), (3, 30), (3, 105)]
OTHER_NPN = [(3, 6), (3, 7), (3, 22), (3, 24), (3, 25), (3, 27), (3, 30)]


def qn(c):
    return f"Q_{c[0]}_{c[1]}"


def npn_class(t):
    """NPN class of one 3-input truth table over its essential inputs: (k, smallest representative) (hypotheses.md)."""
    f = [(t >> x) & 1 for x in range(8)]
    ess = [k for k in range(3) if any(f[x] != f[x | (1 << k)] for x in range(8) if not (x >> k) & 1)]
    k = len(ess)
    best = None
    for perm in itertools.permutations(range(k)):
        for neg in range(1 << k):
            for oneg in (0, 1):
                v = 0
                for y in range(1 << k):
                    x = 0
                    for j in range(k):
                        b = ((y >> j) & 1) ^ ((neg >> j) & 1)
                        x |= b << ess[perm[j]]
                    v |= (f[x] ^ oneg) << y
                if best is None or v < best:
                    best = v
    return (k, best if best is not None else 0)


def npn_counts(spec):
    cs = [npn_class(t) for t in spec]
    return {qn(c): cs.count(c) for c in NPN_ORDER}, cs


# model name -> (x variable, y variable, controls)
def length_feats(spec):
    """dynamics features from the attractor lengths of the deterministic map (hypotheses.md)."""
    atts = find_attractors(next_map(rules_of(spec), 4))
    lens = [len(c) for c, _ in atts]
    cyc = [l for l in lens if l >= 2]
    return {"NDL": len(set(lens)), "NDLC": len(set(cyc)), "MAXLEN": max(lens),
            "MLEN": (sum(cyc) / len(cyc)) if cyc else 0.0,
            "NLONG4": sum(1 for l in lens if l >= 4), "n2": sum(1 for l in lens if l == 2), "n3": sum(1 for l in lens if l == 3),
            "n4": sum(1 for l in lens if l == 4), "n5p": sum(1 for l in lens if l >= 5), "natt": len(lens),
            "L3chk": sum(1 for l in lens if l >= 3)}


# model name -> (x variable, y variable, controls)
B5C = ["K", "H", "F9", "F11", "F12", "F14", "F2", "F3", "F7"]
NODEC = ["s1", "s2", "s3", "i1", "i2", "i3", "i4", "o1", "o2", "o3", "o4", "b1", "b2", "b3", "NMP"]
N6C = B5C + NODEC
PROF = ["N_CONST", "N_COPY", "N_ANDL", "N_ORL", "N_XORL", "N_MAJL"]
C1C = N6C + PROF
NPNP = [qn(c) for c in NPN_ORDER[:12]]
P1C = C1C + NPNP
LEN4 = ["NDL", "NDLC", "MAXLEN", "MLEN"]
NOISE4 = [f"w{k}" for k in range(4)]
CLP = ["n2", "n3", "n4", "n5p"]
MB = [f"mb{b}" for b in range(2, 8)]
PB = [f"pb{b}" for b in range(2, 8)]
WN = ["W0", "W1", "W2", "W3"]
FN = ["MAXLEN", "MLEN", "NDLC", "NDL"]
LX = [f"lx{b}" for b in range(2, 13)]
K4B = [f"kb{b}" for b in range(2, 8)] + ["kb8"]
MODELS = {
    "M0": ("phi", "L3", []), "M3": ("phi", "L3", ["K", "H"]), "M4": ("phi", "L3", ["K", "H", "F9"]), "B5": ("phi", "L3", B5C),
    "P1": ("phi", "L3", P1C),
    "X1": ("phi", "L3", P1C + ["MAXLEN"]), "X2": ("phi", "L3", P1C + ["MLEN"]), "X3": ("phi", "L3", P1C + ["NDLC"]), "X4": ("phi", "L3", P1C + ["NDL"]),
    "Y1": ("phi", "L3", P1C + ["W0"]), "Y2": ("phi", "L3", P1C + ["W1"]), "Y3": ("phi", "L3", P1C + ["W2"]), "Y4": ("phi", "L3", P1C + ["W3"]),
    "K2": ("phi", "L3", P1C + MB), "K3": ("phi", "L3", P1C + LX), "K4": ("phi", "L3", P1C + K4B),
}
NEED = sorted({v for x, y, c in MODELS.values() for v in [x, y] + c})
EXTRA = set(WN + PB)
N_DRAWS = 200


def partial_one(A, groups, cs):
    """seed partial rho(phi, L3 | cs), same cell residualization as cell_resid."""
    xs, ys = [], []
    for g in groups:
        rk = {v: rc(A[v][g]) for v in ["phi", "L3"] + cs}
        Y = np.column_stack([rk["phi"], rk["L3"]])
        X = np.column_stack([rk[c] for c in cs])
        Y = Y - X @ np.linalg.lstsq(X, Y, rcond=None)[0]
        xs.append(Y[:, 0])
        ys.append(Y[:, 1])
    return pearson(np.concatenate(xs), np.concatenate(ys))


def rc(x):
    r = rankdata(x)
    return r - r.mean()


def cell_resid(d, g):
    rk = {v: rc(d[v][g]) for v in NEED}
    out = {}
    for m, (x, y, cs) in MODELS.items():
        Y = np.column_stack([rk[x], rk[y]])
        if cs:
            X = np.column_stack([rk[c] for c in cs])
            Y = Y - X @ np.linalg.lstsq(X, Y, rcond=None)[0]
        out[m] = Y
    return out


def seed_rhos(d, groups):
    cells = [cell_resid(d, g) for g in groups]
    return {m: pearson(np.concatenate([c[m][:, 0] for c in cells]), np.concatenate([c[m][:, 1] for c in cells])) for m in MODELS}


def resample(groups, rng):
    return [g[rng.integers(0, len(g), len(g))] for g in groups]


def meta(est, se):
    keep = [s for s in est if se[s] > 0]
    if len(keep) < len(est):
        print(f"   (variable constant in seed(s) {sorted(set(est) - set(keep))}: left out of this meta)")
        est = {s: est[s] for s in keep}
    w = {s: 1 / se[s] ** 2 for s in est}
    m = sum(w[s] * est[s] for s in est) / sum(w.values())
    sm = math.sqrt(1 / sum(w.values()))
    q = sum(w[s] * (est[s] - m) ** 2 for s in est)
    return m, sm, q, float(chi2.sf(q, len(est) - 1))


def ci_of(m, sm):
    return (m - ZA * sm, m + ZA * sm)


def analyze():
    gate()
    rows = {s: load(FILES[s]) for s in SEEDS}
    tri = {s: [x for x in rows[s] if float(x["phi"]) > EPS] for s in SEEDS}
    counts = tuple(len(tri[s]) for s in SEEDS)
    print("csv counts: triadic " + ", ".join(f"seed {s} {len(tri[s])}" for s in SEEDS) + f"; pooled {sum(counts)}: "
          + ("PASS" if counts == (877, 2110, 1800, 993) else "FAIL"))
    d = {}
    ok_dyn = ok_id = ok_len = True
    hist = collections.Counter()
    for s in SEEDS:
        dd = prep(tri[s])
        specs_s = [tuple(map(int, x["spec"].split("-"))) for x in tri[s]]
        ln = [lengths(sp) for sp in specs_s]
        dd["P2"] = np.array([a for a, _ in ln], float)
        dd["L3"] = np.array([b for _, b in ln], float)
        dd["H"] = np.array([float(x["basin_entropy"]) for x in tri[s]])
        st = [struct(sp) for sp in specs_s]
        for k in st[0]:
            dd[k] = np.array([z[k] for z in st], float)
        nf = [node_feats(sp) for sp in specs_s]
        for k in nf[0]:
            dd[k] = np.array([z[k] for z in nf], float)
        cc = [class_counts(sp) for sp in specs_s]
        for k in cc[0]:
            dd[k] = np.array([z[k] for z in cc], float)
        ncs = [npn_counts(sp)[0] for sp in specs_s]
        for k in ncs[0]:
            dd[k] = np.array([z[k] for z in ncs], float)
        lf = [length_feats(sp) for sp in specs_s]
        for k in lf[0]:
            dd[k] = np.array([z[k] for z in lf], float)
        for z in lf:
            hist[z["MAXLEN"]] += 1
        ok_len &= all(z["natt"] == int(x["n_attractors"]) for z, x in zip(lf, tri[s]))
        ok_len &= bool(np.all(dd["L3chk"] == dd["L3"])) and bool(np.all(dd["n3"] + dd["n4"] + dd["n5p"] == dd["L3"]))
        ok_dyn &= all(a[0] == int(x["n_attractors"]) and abs(a[1] - float(x["basin_entropy"])) < 5e-7 and a[0] - a[3] == a[2]
                      for a, x in zip(dd["dyn"], tri[s]))
        ok_dyn &= bool(np.all(dd["P2"] + dd["L3"] == dd["C1"]))
        ok_id &= bool(np.all(dd["ssum"] == dd["f4"])) and bool(np.all(dd["dsum"] == dd["osum"]))
        ok_id &= all(z["F13"] == z["F9"] + z["F11"] + z["F12"] and z["F9"] == f4_f9(sp)[1] for z, sp in zip(st, specs_s))
        for b_ in range(2, 8):
            dd[f"mb{b_}"] = (np.minimum(dd["MAXLEN"], 7) == b_).astype(float)
        for b_ in range(2, 13):
            dd[f"lx{b_}"] = (dd["MAXLEN"] == b_).astype(float)
        for b_ in range(2, 8):
            dd[f"kb{b_}"] = (dd["MAXLEN"] == b_).astype(float)
        dd["kb8"] = (dd["MAXLEN"] >= 8).astype(float)
        d[s] = dd
    print(f"recompute from spec: attractor count and basin entropy equal the CSV, count - cycles = fixed points, P2 + L3 = cycles "
          f"for all {sum(counts)} triadic forms: {'PASS' if ok_dyn else 'FAIL'}")
    print(f"sum of node sensitivities = 8*F4, sum of in-degrees = sum of out-degrees, F13 = F9 + F11 + F12 and F9 equals f4_f9 for all forms: "
          f"{'PASS' if ok_id else 'FAIL'}")
    print(f"attractor count from the length list equals K, L3 from the length list equals L3, and n_3 + n_4 + n_5plus = L3 for all forms: "
          f"{'PASS' if ok_len else 'FAIL'}; forms by longest attractor length: " + ", ".join(f"{k} {hist[k]}" for k in sorted(hist)))
    specs = [x["spec"] for s in SEEDS for x in rows[s]]
    print(f"specs across the four seeds: {len(specs)} rows, duplicates {len(specs) - len(set(specs))}: "
          f"{'PASS' if len(specs) == len(set(specs)) else 'FAIL'}")
    if counts != (877, 2110, 1800, 993) or not (ok_dyn and ok_id and ok_len) or len(specs) != len(set(specs)):
        raise SystemExit("CONTROL FAILED")
    A = {k: np.concatenate([d[s][k] for s in SEEDS]) for k in NEED + ["f4", "C1", "K"] if k not in EXTRA}
    sd = np.concatenate([np.full(len(d[s]["phi"]), s) for s in SEEDS])
    lv = levels_of(A["f4"])
    grp = cell_groups(sd, A["f4"], lv, list(SEEDS))
    # matched placebos (hypotheses.md): W_f = L3 + sigma_f * z_f, sigma_f found so that the pooled within-cell Spearman with L3 equals the real feature's
    lab = np.full(len(sd), -1)
    cid = 0
    for s in SEEDS:
        for g in grp[s]:
            lab[g] = cid
            cid += 1
    msk = lab >= 0
    zc = np.random.default_rng(2030).standard_normal((len(sd), 4))
    PLC = [("W0", "MAXLEN"), ("W1", "MLEN"), ("W2", "NDLC"), ("W3", "NDL")]
    print(f"matched placebos: {cid} (seed, F4) cells; W = L3 + sigma * z (numpy default_rng(2030)); bisection on log sigma in [0.01, 20], 60 steps")
    for k, (wn, fn) in enumerate(PLC):
        tgt = pooled(A[fn][msk], A["L3"][msk], lab[msk])
        a_, b_ = math.log(0.01), math.log(20.0)
        for _ in range(60):
            mid = (a_ + b_) / 2
            r_ = pooled((A["L3"] + math.exp(mid) * zc[:, k])[msk], A["L3"][msk], lab[msk])
            if r_ > tgt:
                a_ = mid
            else:
                b_ = mid
        sg = math.exp((a_ + b_) / 2)
        A[wn] = A["L3"] + sg * zc[:, k]
        got_ = pooled(A[wn][msk], A["L3"][msk], lab[msk])
        print(f"   placebo {wn} for {fn}: within-cell Spearman with L3 target {tgt:+.4f}, achieved {got_:+.4f}, sigma {sg:.4f}: "
              f"{'PASS' if abs(got_ - tgt) < 0.005 else 'FAIL'}")
        if abs(got_ - tgt) >= 0.005:
            raise SystemExit("CALIBRATION FAILED")
    bn = np.minimum(A["MAXLEN"], 7).astype(int)
    pb = np.zeros(len(sd), int)
    pos = 0
    for b_ in range(1, 8):
        nb = int((bn == b_).sum())
        pb[np.argsort(A["W0"], kind="stable")[pos:pos + nb]] = b_
        pos += nb
    for b_ in range(2, 8):
        A[f"pb{b_}"] = (pb == b_).astype(float)
        assert np.array_equal(A[f"mb{b_}"], (bn == b_).astype(float))
    print("MAXLEN bins 1..7+ (forms): " + ", ".join(f"{b_} {int((bn == b_).sum())}" for b_ in range(1, 8))
          + "; placebo bins equal in size: " + ("PASS" if all(int((pb == b_).sum()) == int((bn == b_).sum()) for b_ in range(1, 8)) else "FAIL"))
    pt = {s: seed_rhos(A, grp[s]) for s in SEEDS}
    got = {m: tuple(round(pt[s][m], 4) for s in SEEDS) for m in ("M0", "M3", "M4", "B5")}
    want = {"M0": (0.1070, 0.0559, 0.0833, 0.0617), "M3": (0.1099, 0.0592, 0.0842, 0.0558), "M4": (0.0869, 0.0253, 0.0566, 0.0388),
            "B5": (0.0942, 0.0448, 0.0490, 0.0490)}
    ok_c = got == want
    print("control #1491/#1496 per-seed (71, 89, 107, 131): " + "; ".join(f"{m} " + ", ".join(f"{v:+.4f}" for v in got[m]) for m in got)
          + f": {'PASS' if ok_c else 'FAIL'}")
    if not ok_c:
        raise SystemExit("CONTROL FAILED")
    print(f"design: {len(lv)} F4 levels with >= 100 forms in the pool of {sum(counts)}; (seed, F4) cells with >= 30: "
          + ", ".join(f"seed {s} {len(grp[s])} cells / {sum(len(g) for g in grp[s])} forms" for s in SEEDS))
    rng = np.random.default_rng(BOOT_SEED)
    bs = [{s: seed_rhos(A, resample(grp[s], rng)) for s in SEEDS} for _ in range(N_BOOT)]
    est, se, ci = {}, {}, {}
    for m in MODELS:
        est[m] = {s: pt[s][m] for s in SEEDS}
        se[m] = {s: float(np.std([b[s][m] for b in bs], ddof=1)) for s in SEEDS}
        ci[m] = {s: pct([b[s][m] for b in bs]) for s in SEEDS}
    mt = {m: meta(est[m], se[m]) for m in MODELS}

    def chk(lbl, got, exp, tol=1e-4):
        ok = all(abs(a - b) <= tol for a, b in zip(got, exp))
        print(f"{lbl}: " + ", ".join(f"{v:+.4f}" for v in got) + " (expected " + ", ".join(f"{v:+.4f}" for v in exp) + f"): {'PASS' if ok else 'FAIL'}")
        return ok

    okc = chk("control meta P1 (#1529)", (mt["P1"][0],) + ci_of(mt["P1"][0], mt["P1"][1]), (0.0458, 0.0087, 0.0828))
    okc &= chk("control X1..X4 partials (#1529)", tuple(mt[m][0] for m in ("X1", "X2", "X3", "X4")), (0.0104, 0.0154, 0.0143, 0.0270))
    okc &= chk("control K2 partial (#1529)", (mt["K2"][0],), (0.0421,))
    okc &= chk("control #1529 single-draw placebo partials Y1..Y4", tuple(mt[m][0] for m in ("Y1", "Y2", "Y3", "Y4")), (0.0209, 0.0517, 0.0341, 0.0441))
    if not okc:
        raise SystemExit("CONTROL FAILED")

    # fixed meta weights: inverse squared bootstrap SE of P1 (hypotheses.md)
    wf = {s: 1 / se["P1"][s] ** 2 for s in SEEDS}
    sw = sum(wf.values())

    def fmeta(vals):
        return sum(wf[s] * vals[s] for s in SEEDS) / sw

    print("fixed meta weights (share of total): " + ", ".join(f"seed {s} {wf[s] / sw:.4f}" for s in SEEDS))
    fp = {m: fmeta(pt_m) for m, pt_m in ((m, {s: pt[s][m] for s in SEEDS}) for m in MODELS)}
    print("point estimates with fixed weights: " + "; ".join(f"{m} {fp[m]:+.4f}" for m in ("P1", "X1", "X2", "X3", "X4", "K2", "K3", "K4", "Y1", "Y2", "Y3", "Y4")))
    real_drop = {"MAXLEN": fp["P1"] - fp["X1"], "MLEN": fp["P1"] - fp["X2"], "NDLC": fp["P1"] - fp["X3"], "NDL": fp["P1"] - fp["X4"]}
    print("real-feature drops vs P1 (fixed weights): " + "; ".join(f"{f} {real_drop[f]:+.4f}" for f in FN))
    print("#1529 single-draw placebo drops vs P1 (fixed weights): " + "; ".join(f"{f} {fp['P1'] - fp['Y' + str(k + 1)]:+.4f}" for k, f in enumerate(FN))
          + "; with #1529 bootstrap weights: " + "; ".join(f"{f} {mt['P1'][0] - mt['Y' + str(k + 1)][0]:+.4f}" for k, f in enumerate(FN)))

    # 200 draws per feature (numpy default_rng(2040)); point estimates only
    zd = np.random.default_rng(2040).standard_normal((len(sd), N_DRAWS))
    drops = {f: [] for f in FN}
    bad = {f: 0 for f in FN}
    tg = {fn: pooled(A[fn][msk], A["L3"][msk], lab[msk]) for fn in FN}
    for j in range(N_DRAWS):
        for fn in FN:
            a_, b_ = math.log(0.01), math.log(20.0)
            for _ in range(60):
                mid = (a_ + b_) / 2
                if pooled((A["L3"] + math.exp(mid) * zd[:, j])[msk], A["L3"][msk], lab[msk]) > tg[fn]:
                    a_ = mid
                else:
                    b_ = mid
            A["WD"] = A["L3"] + math.exp((a_ + b_) / 2) * zd[:, j]
            if abs(pooled(A["WD"][msk], A["L3"][msk], lab[msk]) - tg[fn]) >= 0.005:
                bad[fn] += 1
            drops[fn].append(fp["P1"] - fmeta({s: partial_one(A, grp[s], P1C + ["WD"]) for s in SEEDS}))
    print(f"-- {N_DRAWS} matched-placebo draws per feature (numpy default_rng(2040)); drop vs P1, fixed weights")
    res = {}
    for fn in FN:
        v = np.array(drops[fn])
        q = np.percentile(v, [2.5, 50, 97.5])
        pc = float(np.mean(v < real_drop[fn]))
        tail = int(np.sum(v >= real_drop[fn]))
        call = "BEYOND_SPREAD" if pc >= 0.975 else "BELOW_SPREAD" if pc <= 0.025 else "WITHIN_SPREAD"
        res[fn] = (v, q, pc, tail, call)
        print(f"{fn}: target within-cell Spearman {tg[fn]:+.4f}; draws failing calibration {bad[fn]}; mean {v.mean():+.4f}, SD {v.std(ddof=1):.4f}, median {q[1]:+.4f}, "
              f"2.5-97.5 pct [{q[0]:+.4f}, {q[2]:+.4f}], min {v.min():+.4f}, max {v.max():+.4f}")
        print(f"   real drop {real_drop[fn]:+.4f}; placebo percentile {pc:.4f}; draws with placebo drop >= real {tail} of {N_DRAWS}; Monte-Carlo p {(1 + tail) / (N_DRAWS + 1):.4f} -> {call}")
    old = {"MAXLEN": "MECHANICAL_ONLY", "MLEN": "MECHANICAL_ONLY", "NDLC": "MECHANICAL_ONLY", "NDL": "BEYOND_MECHANICAL"}
    conf = {fn: ((old[fn] == "BEYOND_MECHANICAL") == (res[fn][4] == "BEYOND_SPREAD")) and res[fn][4] != "BELOW_SPREAD" for fn in FN}
    for fn in FN:
        print(f"   {fn}: #1529 call {old[fn]}; spread call {res[fn][4]} -> {'CONFIRMED' if conf[fn] else 'CHANGED'}")
    print("-- top-bin check (point estimates with fixed weights; #1529-style bootstrap intervals in brackets)")
    for m, lbl in (("X1", "X1 P1 + continuous MAXLEN"), ("K2", "K2 P1 + bins 2..6, 7+"), ("K4", "K4 P1 + bins 2..7, 8+"), ("K3", "K3 P1 + exact lengths 2..12")):
        print(f"{lbl}: fixed-weight partial {fp[m]:+.4f}; bootstrap meta {fmt(mt[m][0], ci_of(mt[m][0], mt[m][1]))}; drop vs P1 {fp['P1'] - fp[m]:+.4f}")
    mid = (fp["X1"] + fp["K2"]) / 2
    pool = "POOLING" if fp["K3"] <= mid else "NOT_POOLING"
    print(f"midpoint between X1 and K2 {mid:+.4f}; K3 {fp['K3']:+.4f} -> {pool}")
    sdv = {fn: float(res[fn][0].std(ddof=1)) for fn in FN}
    mean_ = {fn: float(res[fn][0].mean()) for fn in FN}
    hs = [("H1", 0.008 <= sdv["MAXLEN"] <= 0.030), ("H2", 0.008 <= sdv["MLEN"] <= 0.030), ("H3", sdv["NDLC"] < sdv["MAXLEN"]), ("H4", sdv["NDL"] < sdv["NDLC"]),
          ("H5", 0.010 <= mean_["MAXLEN"] <= 0.030 and 0.010 <= mean_["MLEN"] <= 0.030), ("H6", res["MAXLEN"][4] == "WITHIN_SPREAD"),
          ("H7", res["MLEN"][4] == "WITHIN_SPREAD"), ("H8", res["NDLC"][4] == "WITHIN_SPREAD"), ("H9", res["NDL"][4] == "BEYOND_SPREAD"),
          ("H10", all(conf.values())), ("H11", pool == "POOLING")]
    for k, t in hs:
        print(f"{k}: {'TRUE' if t else 'FALSE'}")
    print("summary: spread calls " + ", ".join(f"{fn} {res[fn][4]}" for fn in FN) + f"; #1529 calls confirmed {sum(conf.values())} of 4; top bin {pool}; "
          f"{sum(t for _, t in hs)} of 11 hypotheses true")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--quick", action="store_true")
    ap.parse_args()
    analyze()


if __name__ == "__main__":
    main()
