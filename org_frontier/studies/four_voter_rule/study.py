"""four_voter_rules: a structural rule for which four-voter tables can give Phi = 0 (the 62 classes of #1552), tested on all 65,536 tables and with PyPhi.

Model as in #1517-#1550: hub S (node 0) reads n = 4 voters through table t with input noise eta; voters copy S, flipped with probability q; S's output is flipped with probability p; state 0...0.
Per cut class (K, empty) PyPhi gives a cause value phi_c and an effect value phi_e; the cut's value is min(phi_c, phi_e).
Effect side: phi_e < 0 iff G_K > 0 and phi_e = 0 iff G_K = 0, with G_K = s (T_K(0) - T(0)) (#1547, #1550).
Cause side: the cause state is the hub at 0 and the voters at xs = the lowest-numbered state minimising T(x); phi_c = 0 iff averaging x_K at xs leaves T unchanged (a "flat" set; a flat set exists iff a flat single voter exists).
Phi = 0 is possible iff no gain is positive and (some gain is exactly 0 or some set is flat).
--quick checks the prediction table, the exact scan and three PyPhi points; --compute --jobs 2 evaluates every point and scores H1-H7; --table prints the prediction table; --formulas prints the scan.
"""
import argparse
import json
import math
import os
import sys
from decimal import Decimal as D
from decimal import getcontext
from fractions import Fraction
from importlib.metadata import version
from itertools import combinations, permutations, product
from multiprocessing import Pool
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))
os.environ.setdefault("PYPHI_WELCOME_OFF", "true")

import numpy as np  # noqa: E402
import pyphi  # noqa: E402
from pyphi import new_big_phi  # noqa: E402
from pyphi.direction import Direction  # noqa: E402
from pyphi.partition import system_partitions  # noqa: E402

from org_frontier.probes.weighted_quorum.input_noise.probe_input_noise import input_tpm  # noqa: E402

getcontext().prec = 50
LN2 = D(2).ln()
HERE = Path(__file__).parent
CACHE = HERE / "results" / "cache"  # not committed
TIE = D("1e-9")
POS = 1e-9
ZERO = D("1e-40")
_E = {}


def pc(x):
    return bin(x).count("1")


def kname(n, b):
    return "R%d_%s" % (n, b)


SPEC = (
    ('struct-off', '1101100000000000', '0.137', 1),
    ('struct-off', '1101100000000000', '0.263', 1),
    ('relabel', '1000100011000000', '0.19', 1),
    ('struct-off', '1000000100000000', '0.137', 1),
    ('struct-off', '1000000100000000', '0.263', 1),
    ('relabel', '1000000000010000', '0.19', 1),
    ('struct-off', '1011110100000000', '0.137', 1),
    ('struct-off', '1011110100000000', '0.263', 1),
    ('relabel', '1101000010110000', '0.19', 1),
    ('struct-off', '1111010010000000', '0.137', 1),
    ('struct-off', '1111010010000000', '0.263', 1),
    ('relabel', '1101110010000000', '0.19', 1),
    ('struct-off', '1011010110000000', '0.137', 1),
    ('struct-off', '1011010110000000', '0.263', 1),
    ('relabel', '1001101110000000', '0.19', 1),
    ('struct-off', '0000000101000000', '0.137', -1),
    ('struct-off', '0000000101000000', '0.263', -1),
    ('relabel', '0000010000000010', '0.19', -1),
    ('struct-off', '1010000101000000', '0.137', 1),
    ('struct-off', '1010000101000000', '0.263', 1),
    ('relabel', '1001100000000100', '0.19', 1),
    ('struct-off', '1011100101000000', '0.137', 1),
    ('struct-off', '1011100101000000', '0.263', 1),
    ('relabel', '1100001010001100', '0.19', 1),
    ('struct-off', '1110001101000000', '0.137', 1),
    ('struct-off', '1110001101000000', '0.263', 1),
    ('relabel', '1000110010100010', '0.19', 1),
    ('struct-off', '1011000111000000', '0.137', 1),
    ('struct-off', '1011000111000000', '0.263', 1),
    ('relabel', '1110000001100010', '0.19', 1),
    ('struct-off', '1010001111000000', '0.137', 1),
    ('struct-off', '1010001111000000', '0.263', 1),
    ('relabel', '1011100000011000', '0.19', 1),
    ('struct-off', '1110000101100000', '0.137', 1),
    ('struct-off', '1110000101100000', '0.263', 1),
    ('relabel', '1100010010011000', '0.19', 1),
    ('struct-off', '0000100101100000', '0.137', -1),
    ('struct-off', '0000100101100000', '0.263', -1),
    ('relabel', '0001100001000010', '0.19', -1),
    ('struct-off', '1100100101100000', '0.137', 1),
    ('struct-off', '1100100101100000', '0.263', 1),
    ('relabel', '1100101000100100', '0.19', 1),
    ('struct-off', '1000011110010000', '0.137', 1),
    ('struct-off', '1000011110010000', '0.263', 1),
    ('relabel', '1001100000110100', '0.19', 1),
    ('struct-off', '0000011111010000', '0.137', -1),
    ('struct-off', '0000011111010000', '0.263', -1),
    ('relabel', '0001110000110100', '0.19', -1),
    ('struct-off', '1000000100011000', '0.137', 1),
    ('struct-off', '1000000100011000', '0.263', 1),
    ('relabel', '1000000100100100', '0.19', 1),
    ('struct-off', '0000010100011000', '0.137', -1),
    ('struct-off', '0000010100011000', '0.263', -1),
    ('relabel', '0001000000100110', '0.19', -1),
    ('struct-off', '1010010100011000', '0.137', 1),
    ('struct-off', '1010010100011000', '0.263', 1),
    ('relabel', '1100001000110100', '0.19', 1),
    ('struct-off', '0001010110011000', '0.137', -1),
    ('struct-off', '0001010110011000', '0.263', -1),
    ('relabel', '0000011110100100', '0.19', -1),
    ('struct-off', '0000011110011000', '0.137', -1),
    ('struct-off', '0000011110011000', '0.263', -1),
    ('relabel', '0001010111000010', '0.19', -1),
    ('struct-off', '0100001101011000', '0.137', -1),
    ('struct-off', '0100001101011000', '0.263', -1),
    ('relabel', '0100001101100100', '0.19', -1),
    ('struct-off', '0000101101011000', '0.137', -1),
    ('struct-off', '0000101101011000', '0.263', -1),
    ('relabel', '0010001101100100', '0.19', -1),
    ('struct-off', '1111100000000001', '0.137', 1),
    ('struct-off', '1111100000000001', '0.263', 1),
    ('relabel', '1100110010000001', '0.19', 1),
    ('struct-off', '1001100110000001', '0.137', 1),
    ('struct-off', '1001100110000001', '0.263', 1),
    ('relabel', '1010100001010001', '0.19', 1),
    ('struct-off', '1010100101000001', '0.137', 1),
    ('struct-off', '1010100101000001', '0.263', 1),
    ('relabel', '1100100000100101', '0.19', 1),
    ('struct-off', '1010000111000001', '0.137', 1),
    ('struct-off', '1010000111000001', '0.263', 1),
    ('relabel', '1010000110001001', '0.19', 1),
    ('struct-off', '0000010100010001', '0.137', -1),
    ('struct-off', '0000010100010001', '0.263', -1),
    ('relabel', '0000010100000011', '0.19', -1),
    ('struct-off', '0001010110010001', '0.137', -1),
    ('struct-off', '0001010110010001', '0.263', -1),
    ('relabel', '0010010101000101', '0.19', -1),
    ('struct-off', '0000101101010001', '0.137', -1),
    ('struct-off', '0000101101010001', '0.263', -1),
    ('relabel', '0001000110001011', '0.19', -1),
    ('struct-off', '0101000100011001', '0.137', -1),
    ('struct-off', '0101000100011001', '0.263', -1),
    ('relabel', '0000010010110011', '0.19', -1),
    ('struct-off', '0010010100011001', '0.137', -1),
    ('struct-off', '0010010100011001', '0.263', -1),
    ('relabel', '0010000101001011', '0.19', -1),
    ('struct-off', '0001001100010101', '0.137', -1),
    ('struct-off', '0001001100010101', '0.263', -1),
    ('relabel', '0001000001010111', '0.19', -1),
    ('limited-in', '0001010110000000', '0.13', -1),
    ('limited-out', '0001010110000000', '0.26', -1),
    ('limited-in', '0101011110000000', '0.11', -1),
    ('limited-out', '0101011110000000', '0.22', -1),
    ('limited-in', '0001101111000000', '0.15', -1),
    ('limited-out', '0001101111000000', '0.30', -1),
    ('limited-in', '0001100111100000', '0.15', -1),
    ('limited-out', '0001100111100000', '0.30', -1),
    ('limited-in', '1000010100010000', '0.16', 1),
    ('limited-out', '1000010100010000', '0.31', 1),
    ('limited-in', '1001001100010100', '0.12', 1),
    ('limited-out', '1001001100010100', '0.23', 1),
    ('limited-in', '1000001101010100', '0.14', 1),
    ('limited-out', '1000001101010100', '0.28', 1),
    ('limited-in', '1000010110010001', '0.20', 1),
    ('limited-in', '1001000100010101', '0.12', 1),
    ('limited-out', '1001000100010101', '0.24', 1),
    ('accidental-tie', '0110100010000000', '0.25', 1),
    ('accidental-off', '0110100010000000', '0.26', 1),
    ('accidental-tie', '1110100110000000', '0.25', 1),
    ('accidental-off', '1110100110000000', '0.26', 1),
    ('accidental-tie', '1001010001000000', '0.25', 1),
    ('accidental-off', '1001010001000000', '0.26', 1),
    ('accidental-tie', '0001011001000000', '0.25', -1),
    ('accidental-off', '0001011001000000', '0.26', -1),
    ('accidental-tie', '1001011011000000', '0.25', 1),
    ('accidental-off', '1001011011000000', '0.26', 1),
    ('accidental-tie', '0001111001100000', '0.25', -1),
    ('accidental-off', '0001111001100000', '0.26', -1),
    ('accidental-tie', '1001111001100000', '0.40', 1),
    ('accidental-off', '1001111001100000', '0.41', 1),
    ('accidental-tie', '1001010101100000', '0.25', 1),
    ('accidental-off', '1001010101100000', '0.26', 1),
    ('accidental-tie', '1001000100010000', '0.25', 1),
    ('accidental-off', '1001000100010000', '0.26', 1),
    ('accidental-tie', '1110100110010000', '0.40', 1),
    ('accidental-off', '1110100110010000', '0.41', 1),
    ('accidental-tie', '1110000100010100', '0.25', 1),
    ('accidental-off', '1110000100010100', '0.26', 1),
    ('accidental-tie', '1110100100010100', '0.40', 1),
    ('accidental-off', '1110100100010100', '0.41', 1),
    ('accidental-tie', '1001001101000001', '0.25', 1),
    ('accidental-off', '1001001101000001', '0.26', 1),
    ('accidental-tie', '0001011101000001', '0.25', -1),
    ('accidental-off', '0001011101000001', '0.26', -1),
    ('accidental-tie', '0100011001100001', '0.25', -1),
    ('accidental-off', '0100011001100001', '0.26', -1),
    ('accidental-tie', '1001000101100001', '0.25', 1),
    ('accidental-off', '1001000101100001', '0.26', 1),
    ('accidental-tie', '0001011101100001', '0.40', -1),
    ('accidental-off', '0001011101100001', '0.41', -1),
    ('accidental-tie', '1000000101101001', '0.25', 1),
    ('accidental-off', '1000000101101001', '0.26', 1),
    ('accidental-tie', '0100000100010111', '0.25', -1),
    ('accidental-off', '0100000100010111', '0.26', -1),
    ('accidental-tie', '0110000100010111', '0.40', -1),
    ('accidental-off', '0110000100010111', '0.41', -1),
    ('outside', '1010110100100010', '0.19', 1),
    ('outside', '0100001111000000', '0.31', -1),
    ('outside', '0100100000000000', '0.37', 1),
    ('outside', '0110000101011001', '0.07', -1),
    ('outside', '0011011010100001', '0.19', -1),
    ('outside', '0001010001111100', '0.37', -1),
    ('outside', '0101001100010001', '0.31', -1),
    ('outside', '1000101000001010', '0.31', 1),
    ('outside', '1011000101001100', '0.07', 1),
    ('outside', '0011110011001000', '0.13', -1),
    ('outside', '0010001010100000', '0.07', -1),
    ('outside', '0100000001011000', '0.19', -1),
    ('outside', '1000010110100100', '0.37', 1),
    ('outside', '0011001000000000', '0.31', -1),
    ('outside', '0011010100110100', '0.31', -1),
    ('outside', '0011001001001100', '0.07', -1),
    ('outside', '0111011000100001', '0.07', -1),
    ('outside', '0011001001101100', '0.07', -1),
    ('outside', '0011100101000100', '0.07', -1),
    ('outside', '0110000001001100', '0.13', -1),
    ('outside', '0011000000010100', '0.07', -1),
    ('outside', '0000000001000101', '0.07', -1),
    ('outside', '0000010111000011', '0.31', -1),
    ('outside', '1010011100010010', '0.07', 1),
    ('outside', '0111100010000010', '0.31', 1),
    ('outside', '0010000100101011', '0.37', -1),
    ('outside', '0010001000011111', '0.19', -1),
    ('outside', '0010001001001010', '0.19', -1),
    ('outside', '1011110100100000', '0.19', 1),
    ('outside', '0101100101001001', '0.37', -1),
    ('outside', '0110011000000101', '0.07', -1),
    ('outside', '0010010101000111', '0.07', -1),
    ('outside', '0100100010001111', '0.31', -1),
    ('outside', '1100000010111000', '0.31', 1),
    ('outside', '0010001110100001', '0.19', -1),
    ('outside', '1010010010001101', '0.07', 1),
    ('outside', '0011001010100100', '0.13', -1),
    ('outside', '0110001110001010', '0.37', -1),
    ('outside', '0010100101000001', '0.13', -1),
    ('outside', '0100001101101010', '0.07', -1),
    ('outside', '1001010010001100', '0.31', 1),
    ('outside', '0010111000011010', '0.37', -1),
    ('outside', '0100000111110001', '0.37', -1),
    ('outside', '1100010010001001', '0.19', 1),
    ('outside', '1100100010100010', '0.13', 1),
    ('outside', '1000001001000001', '0.31', 1),
    ('outside', '1011010000100101', '0.13', 1),
    ('outside', '0011100110001100', '0.37', -1),
    ('outside', '0001001100001101', '0.13', -1),
    ('outside', '1000011001100110', '0.13', 1),
    ('outside', '0000100110011110', '0.07', -1),
    ('outside', '0000011001010010', '0.07', -1),
    ('outside', '1000001101110000', '0.37', -1),
    ('outside', '0001010110101100', '0.07', -1),
    ('outside', '1100000110001000', '0.37', 1),
    ('outside', '1100101001101000', '0.31', 1),
    ('outside', '0010100001100100', '0.13', -1),
    ('outside', '1100100100010000', '0.07', 1),
    ('outside', '1101000000010011', '0.19', 1),
    ('outside', '0000101100011000', '0.13', -1),
)
RULES = {}
LABEL = {}
for _g, _b, _e, _s in SPEC:
    RULES[kname(4, _b)] = (4, tuple(int(c) for c in _b))
    LABEL[kname(4, _b)] = _b

def lg(x):
    return x.ln() / LN2


def hf(x, f_big, c):
    """h(x) = ii(1) - ii(0) divided by s, for hub output probability x of a 1, grand-mean output probability F, and c."""
    return x * (lg(x / f_big) + c) - (1 - x) * (lg((1 - x) / (1 - f_big)) + c)


def agg(name, p, q, e):
    t, n = table(name), nvot(name)
    T = tfun(t, n, e, p)
    f = D(sum(t)) / D(2**n)
    big_f = f * (1 - p) + (1 - f) * p
    c = lg(D(2) / (1 + (q / (1 - q)) ** n))
    return T[0], big_f, c


def theta(big_f, c):
    """The one root of h in (0, 1/2): the hub's output probability above which the effect state is 1."""
    lo, hi = D("1e-30"), D("0.5")
    for _ in range(200):
        mid = (lo + hi) / 2
        if hf(mid, big_f, c) < 0:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


def sigma_pred(pt):
    p1, big_f, c = agg(*pt)
    return 1 if p1 > theta(big_f, c) else 0


def table(name):
    return RULES[name][1]


def nvot(name):
    return RULES[name][0]


def is_sym(name):
    n, t = RULES[name]
    return all(t[x] == t[y] for x in range(2**n) for y in range(2**n) if bin(x).count("1") == bin(y).count("1"))


def pkey(pt):
    return "%s_%s_%s_%s" % (pt[0], pt[1], pt[2], pt[3])


def edges(n):
    """(E_hi, E_lo): the largest and smallest numbers of cut edges among PyPhi's SET_UNI/BI partitions of each class (K, M)."""
    if n not in _E:
        hi, lo = {}, {}
        for pt in system_partitions(tuple(range(n + 1)), node_labels=None, partition_scheme="SET_UNI/BI"):
            m = np.array(pt._cut_matrix)
            k = tuple(i - 1 for i in range(1, n + 1) if m[i, 0])
            mm = tuple(i - 1 for i in range(1, n + 1) if m[0, i])
            tot = int(m.sum())
            hi[(k, mm)] = max(hi.get((k, mm), 0), tot)
            lo[(k, mm)] = min(lo.get((k, mm), 10**9), tot)
        _E[n] = (hi, lo)
    return _E[n]


def tfun(t, n, e, p):
    out = {}
    for x in range(2**n):
        s = D(0)
        for y in range(2**n):
            if t[y]:
                pr = D(1)
                for i in range(n):
                    pr *= e if ((x >> i) & 1) != ((y >> i) & 1) else 1 - e
                s += pr
        out[x] = s * (1 - p) + (1 - s) * p
    return out


def model(name, p, q, e):
    t, n = table(name), nvot(name)
    T = tfun(t, n, e, p)
    p1 = T[0]
    f = D(sum(t)) / D(2**n)
    big_f = f * (1 - p) + (1 - f) * p
    g0, g1 = 1 - q, q
    s = g0**n
    c = lg(D(2) / (1 + (q / (1 - q)) ** n))
    ii1 = s * p1 * (lg(p1 / big_f) + c) if p1 > 0 else D(0)
    ii0 = s * (1 - p1) * (lg((1 - p1) / (1 - big_f)) + c)
    sig = 1 if ii1 > ii0 else 0
    tmin = min(T.values())
    xs = min(x for x in T if T[x] == tmin)
    pic = (1 - T[xs]) * s / ((g0**n + g1**n) * D(2**n) * (1 - big_f))
    rho = 1 / (D(2**n) * (1 - big_f) * (g0**n + g1**n))

    def avg(k, base):
        vals = []
        for sub in range(2 ** len(k)):
            x = base
            for idx, v in enumerate(k):
                x = (x & ~(1 << v)) | (((sub >> idx) & 1) << v)
            vals.append(T[x])
        return sum(vals) / len(vals)

    hi, lo = edges(n)
    cuts = {}
    for (k, mm) in hi:
        m = len(mm)
        pk, tk = avg(k, 0), avg(k, xs)
        if sig == 1:
            fe = s * p1 * lg(p1 / pk * (2 * g0) ** m)
        else:
            fe = s * (1 - p1) * lg((1 - p1) / (1 - pk) * (2 * g0) ** m)
        fc = pic * lg((1 - T[xs]) / (1 - tk) * (2 * g0) ** m)
        cuts[(k, mm)] = (min(fc, fe), fc, fe, hi[(k, mm)], lo[(k, mm)])
    return dict(n=n, sig=sig, xs=xs, rho=rho, cuts=cuts, T=T)


def choose(cuts, keys, mode):
    best = None
    for k in keys:
        phi, _, _, e_hi, e_lo = cuts[k]
        e = e_hi if (mode == "max" or phi > 0) else e_lo
        nv = phi / e
        if best is None or nv < best[0] - abs(best[0]) * TIE - D("1e-40") or (abs(nv - best[0]) <= abs(best[0]) * TIE + D("1e-40") and phi > best[1]):
            best = (nv, phi, k)
    return best


def tpm_of(t, n, e, p, q):
    tpm = input_tpm(tuple(t), n, e)
    tpm[:, 1:] = tpm[:, 1:] * (1 - q) + (1 - tpm[:, 1:]) * q
    tpm[:, 0] = (1 - p) * tpm[:, 0] + p * (1 - tpm[:, 0])
    return tpm


def cm_numeric(tpm):
    nn = tpm.shape[1]
    cm = np.zeros((nn, nn), dtype=int)
    for j in range(nn):
        for i in range(nn):
            if any(abs(tpm[s, j] - tpm[s ^ (1 << i), j]) > 1e-12 for s in range(2**nn)):
                cm[i, j] = 1
    return cm


def evaluate(pt):
    name, p, q, e = pt
    f = CACHE / (pkey(pt) + ".json")
    if f.exists():
        return json.loads(f.read_text())
    n = nvot(name)
    tpm = tpm_of(table(name), n, float(e), float(p), float(q))
    sub = pyphi.Subsystem(pyphi.Network(tpm, cm=cm_numeric(tpm)), (0,) * (n + 1), nodes=tuple(range(n + 1)))
    r = new_big_phi.sia(sub)
    ss = new_big_phi.system_intrinsic_information(sub)
    d = dict(eff_state=[int(v) for v in ss[Direction.EFFECT].state], cause_state=[int(v) for v in ss[Direction.CAUSE].state])
    if r.cause is None or r.effect is None:
        d.update(null=True, sia_phi=float(r.phi), parts=[])
    else:
        mt = np.array(r.partition._cut_matrix)
        d.update(null=False, sia_phi=float(r.phi), sia_k=[i - 1 for i in range(1, n + 1) if mt[i, 0]], sia_m=[i - 1 for i in range(1, n + 1) if mt[0, i]], sia_edges=int(mt.sum()))
        parts = []
        for pt_ in system_partitions(sub.node_indices, node_labels=sub.node_labels, partition_scheme="SET_UNI/BI"):
            mm = np.array(pt_._cut_matrix)
            s = new_big_phi.evaluate_partition(pt_, sub, ss)
            parts.append([[i - 1 for i in range(1, n + 1) if mm[i, 0]], [i - 1 for i in range(1, n + 1) if mm[0, i]], int(mm.sum()),
                          float(s.cause.phi), float(s.effect.phi), float(s.phi), float(s.normalized_phi)])
        d["parts"] = parts
    CACHE.mkdir(parents=True, exist_ok=True)
    f.write_text(json.dumps(d))
    return d


def tie_min(parts):
    """m_tie: among partitions with phi/E within relative 1e-9 of the smallest, the largest phi. Also the exact plain-float key minimum."""
    nvs = [x[5] / x[2] for x in parts]
    mn = min(nvs)
    near = [i for i, v in enumerate(nvs) if v <= mn + abs(mn) * 1e-9 + 1e-30]
    best = max(near, key=lambda i: parts[i][5])
    exact = min(range(len(parts)), key=lambda i: (parts[i][6], -parts[i][5]))
    return best, near, exact


def avg_k(T, k, base):
    vals = []
    for sub in range(2 ** len(k)):
        x = base
        for idx, v in enumerate(k):
            x = (x & ~(1 << v)) | (((sub >> idx) & 1) << v)
        vals.append(T[x])
    return sum(vals) / len(vals)


def all_k(n):
    return [k for s in range(1, n + 1) for k in combinations(range(n), s)]


def push(t, n, e, j):
    """Delta_j(eta): change in the hub's reading when voter j reads 1 instead of 0, the other voters read as 0 through noise eta. Table and eta only."""
    tot = D(0)
    for y in range(2**n):
        if (y >> j) & 1:
            continue
        w = D(1)
        for i in range(n):
            if i != j:
                w *= e if (y >> i) & 1 else 1 - e
        tot += (t[y | (1 << j)] - t[y]) * w
    return tot


def predict2(pt):
    """All predictions for one point: sign by all cuts, sign by single-voter pushes, the negative-point winner, the family-F winner, the cause-only winner, the full sign-aware winner."""
    name, p, q, e = pt
    m = model(*pt)
    n, T, xs, cuts = m["n"], m["T"], m["xs"], m["cuts"]
    sig = sigma_pred(pt)
    sgn = 1 if sig == 1 else -1
    gains = {k: sgn * (avg_k(T, k, 0) - T[0]) for k in all_k(n)}
    neg_all = any(g > 0 for g in gains.values())
    pushes = [sgn * push(table(name), n, e, j) for j in range(n)]
    neg_push = any(x > 0 for x in pushes)
    full = choose(cuts, list(cuts), "sa")
    fam = [(k, ()) for k in all_k(n)] + [((), tuple(range(n)))]
    famw = choose(cuts, fam, "sa")
    ps = T[0] if sig == 1 else 1 - T[0]
    negw = min(all_k(n), key=lambda k: lg(ps / (avg_k(T, k, 0) if sig == 1 else 1 - avg_k(T, k, 0))) / (len(k) * (n + 1 - len(k))))
    s = (1 - q) ** n
    negphi = s * ps * lg(ps / (avg_k(T, negw, 0) if sig == 1 else 1 - avg_k(T, negw, 0)))
    cand = [(lg((1 - T[xs]) / (1 - avg_k(T, k, xs))) / len(k), (k, ())) for k in all_k(n)] + [(lg(2 * (1 - q)), ((), tuple(range(n))))]
    causew = min(cand, key=lambda x: x[0])[1]
    return dict(sig=sig, m=m, neg_all=neg_all, neg_push=neg_push, pushes=pushes, full=full, famw=famw, negw=(negw, ()), negphi=negphi, causew=causew)


def subsets(n):
    return [K for s in range(1, n + 1) for K in combinations(range(n), s)]


def delta_s(name, e, S):
    """Delta_S = mixed difference of the table over S, the voters outside S read from 0 through noise eta (exact decimals)."""
    t, n = table(name), nvot(name)
    tot = D(0)
    for y in range(2**n):
        if not t[y]:
            continue
        w = D(1)
        for i in range(n):
            if i not in S:
                w *= e if (y >> i) & 1 else 1 - e
        sg = 1
        for i in S:
            sg *= 1 if (y >> i) & 1 else -1
        tot += sg * w
    return tot


def gains(pt):
    """G_K = s (T_K(0) - T(0)) directly and through s (1 - 2p) sum over S in K of u^|S| Delta_S; for triples also through the three numbers A, B, c."""
    name, p, q, e = pt
    m = model(*pt)
    n, T = m["n"], m["T"]
    sig = sigma_pred(pt)
    s = 1 if sig == 1 else -1
    u = D("0.5") - e
    ds = {S: delta_s(name, e, S) for S in subsets(n)}
    direct, expand, tri = {}, {}, {}
    for K in subsets(n):
        direct[K] = s * (avg_k(T, K, 0) - T[0])
        expand[K] = s * (1 - 2 * p) * sum(u ** len(S) * ds[S] for r in range(1, len(K) + 1) for S in combinations(K, r))
        if len(K) == 3:
            a = -s * sum(ds[(j,)] for j in K)
            b = s * sum(ds[S] for S in combinations(K, 2))
            c = s * ds[K]
            tri[K] = (a, b, c, (1 - 2 * p) * u * (u * u * c + u * b - a))
    return dict(sig=sig, s=s, u=u, ds=ds, direct=direct, expand=expand, tri=tri, n=n)


def setstr(K):
    return "".join(map(str, K))


def flips(g):
    return [K for K in g["direct"] if g["direct"][K] > D("1e-9")]


def shape(pt):
    """Formula facts for one point."""
    g = gains(pt)
    n = g["n"]
    fl = flips(g)
    singles = [K for K in fl if len(K) == 1]
    inter = any(g["s"] * g["ds"][S] > D("1e-12") for S in g["ds"] if len(S) > 1)
    away = all(g["s"] * g["ds"][(j,)] < D("-1e-6") for j in range(n)) and not inter
    p1, big_f, c = agg(*pt)
    gap = big_f < p1 < theta(big_f, c)
    trf = [K for K in g["tri"] if g["tri"][K][3] > D("1e-9")]
    return dict(g=g, n=n, fl=fl, singles=singles, set_only=(not singles) and bool(fl), inter=inter, away=away, gap=gap, trf=trf)


def close(a, b, rel=1e-6, ab=1e-9):
    return abs(a - b) <= ab + rel * abs(b)


def fmt(x):
    return "%+.6e" % x


CELLS = tuple(tuple(c) for c in (("0.05", "0.3"), ("0.2", "0.12"), ("0.33", "0.36"), ("0.02", "0.46"), ("0.1", "0.05"), ("0.4", "0.2"), ("0.01", "0.49"), ("0.45", "0.01"), ("0.25", "0.25"), ("0.15", "0.4"), ("0.3", "0.05"), ("0.12", "0.3")))
GROUP_OF = {}


def cell_pick(name, e, s):
    for c in CELLS:
        if sigma_pred((name, D(c[0]), D(c[1]), e)) == (1 if s == 1 else 0):
            return c
    return CELLS[0]


def points():
    pts = []
    seen = set()
    for grp, b, eta, s in SPEC:
        name = kname(4, b)
        e = D(eta)
        c = cell_pick(name, e, s)
        pt = (name, D(c[0]), D(c[1]), e)
        if pt not in seen:
            seen.add(pt)
            GROUP_OF[pt] = grp
            pts.append(pt)
    return pts


GROUPS_ZERO = ("struct-off", "relabel", "limited-in", "accidental-tie")
GROUPS_NOT = ("outside", "limited-out", "accidental-off")


def balanced(t, j):
    for w in range(4):
        a = b = 0
        for y in range(16):
            if (y >> j) & 1 or bin(y).count("1") != w:
                continue
            a += int(t[y | (1 << j)])
            b += int(t[y])
        if a != b:
            return False
    return True


def prof_flat(t):
    prof = [tuple(sum(int(t[y]) for y in range(16) if bin(x ^ y).count("1") == d) for d in range(5)) for x in range(16)]
    mn = min(prof)
    xs = prof.index(mn)
    return any(prof[xs ^ (1 << j)] == mn for j in range(4))


def structural(name):
    t = table(name)
    return any(balanced(t, j) for j in range(4)) or prof_flat(t)


def rule_pred(pt):
    """The registered rule: negative if some gain is positive; else zero if the table is structural (a balanced voter, or a profile-flat minimum); else positive. None at eta = 0.25 and 0.4, where isolated ties occur."""
    if pt[3] in (D("0.25"), D("0.4")):
        return None
    g = shape(pt)["g"]
    if any(v > D("1e-9") for v in g["direct"].values()):
        return "neg"
    return "zero" if structural(pt[0]) else "pos"


# ---------------------------------------------------------------- the two sides
def cause_info(name, p, e):
    t, n = table(name), nvot(name)
    T = tfun(t, n, e, p)
    mn = min(T.values())
    xs = min(x for x in T if T[x] - mn < ZERO)
    flat = [K for K in all_k(n) if abs(avg_k(T, K, xs) - T[xs]) < ZERO]
    return xs, flat


def effect_zero(g):
    return [K for K in g["direct"] if abs(g["direct"][K]) < ZERO]


def predicted(pt):
    g = shape(pt)["g"]
    if any(v > D("1e-9") for v in g["direct"].values()):
        return "neg"
    if effect_zero(g) or cause_info(pt[0], pt[1], pt[3])[1]:
        return "zero"
    return "pos"


def setnames(ks):
    return " ".join(setstr(K) for K in ks) or "-"


HEADER = ["rule", "p", "q", "eta", "sigma", "sets with zero effect gain", "sets with zero cause gain", "predicted", "group", "structural rule"]


def row(pt):
    g = shape(pt)["g"]
    return [pt[0], str(pt[1]), str(pt[2]), str(pt[3]), str(g["sig"]), setnames(effect_zero(g)), setnames(cause_info(pt[0], pt[1], pt[3])[1]), predicted(pt), GROUP_OF.get(pt, ""), str(rule_pred(pt) or "-")]


def parse_table():
    rows = {}
    for line in (HERE / "hypotheses.md").read_text(encoding="utf-8").split("\n"):
        c = [x.strip() for x in line.strip().strip("|").split("|")]
        if line.startswith("| ") and len(c) == len(HEADER) and c[0] in RULES:
            rows[(c[0], D(c[1]), D(c[2]), D(c[3]))] = c
    return rows


def check_h1():
    tab = parse_table()
    pts = points()
    bad = [pkey(pt) for pt in pts if tab.get(pt) != row(pt)]
    return len(pts), bad


def quick_points():
    pts = points()
    out, seen = [], set()
    for pt in pts:
        gname = GROUP_OF[pt]
        if gname not in seen and gname in ("struct-off", "limited-in", "accidental-tie", "outside"):
            seen.add(gname)
            out.append(pt)
    return out


# ---------------------------------------------------------------- the exact scan (integers, no PyPhi)

# ---------------------------------------------------------------- the exact scan of all 65,536 four-voter labellings (integers, no rounding)
PERMS4 = list(permutations(range(4)))


def scan4():
    """All 65,536 labelled four-voter tables; those with f < 1/2 and no dummy voter (25,988). For eta = k/100, k = 1..49, with exact integer arithmetic (probabilities scaled by 100^4):
    cause[k]: some voter j with T(xs xor e_j) = min T, xs the lowest-numbered minimiser (a flat set exists iff a flat single voter exists);
    noPos[s][k]: no voter set has a positive signed gain s (psi(1/2 on K) - psi(eta..eta));  effz[s][k]: the largest signed gain is exactly 0;
    cand[s][k] = noPos & (effz | cause): Phi = 0 is possible if sigma = (s = +1)."""
    n, M = 4, 16
    N = 2**M
    tt = ((np.arange(N, dtype=np.int64)[:, None] >> np.arange(M)[None, :]) & 1).astype(np.int64)
    up = np.zeros((N, n), bool)
    dn = np.zeros((N, n), bool)
    for j in range(n):
        for x in range(M):
            if not (x >> j) & 1:
                d = tt[:, x | (1 << j)] - tt[:, x]
                up[:, j] |= d > 0
                dn[:, j] |= d < 0
    sel = (up | dn).all(1) & (tt.sum(1) * 2 < M)
    T = tt[np.nonzero(sel)[0]]
    ns = len(T)
    subs = [K for r in range(1, n + 1) for K in combinations(range(n), r)]

    def wvec(th):
        w = np.ones(M, dtype=np.int64)
        for y in range(M):
            r = 1
            for i in range(n):
                r *= th[i][(y >> i) & 1]
            w[y] = r
        return w

    cause = np.zeros((ns, 49), bool)
    noPos = {1: np.zeros((ns, 49), bool), -1: np.zeros((ns, 49), bool)}
    effz = {1: np.zeros((ns, 49), bool), -1: np.zeros((ns, 49), bool)}
    for k in range(1, 50):
        Wx = np.stack([wvec([(k, 100 - k) if (x >> i) & 1 else (100 - k, k) for i in range(n)]) for x in range(M)], 1)
        tau = T @ Wx
        mn = tau.min(1)
        xs = (tau == mn[:, None]).argmax(1)
        fl = np.zeros(ns, bool)
        for j in range(n):
            fl |= tau[np.arange(ns), xs ^ (1 << j)] == mn
        cause[:, k - 1] = fl
        p0 = T @ wvec([(100 - k, k)] * n)
        G = np.stack([T @ wvec([(50, 50) if i in K else (100 - k, k) for i in range(n)]) - p0 for K in subs], 1)
        for s in (1, -1):
            mx = (s * G).max(1)
            noPos[s][:, k - 1] = mx <= 0
            effz[s][:, k - 1] = mx == 0
    cand = {s: noPos[s] & (effz[s] | cause) for s in (1, -1)}
    pw = (1 << np.arange(M)).astype(np.int64)
    pm = []
    for pr in PERMS4:
        mp = np.array([sum(1 << pr[i] for i in range(n) if (x >> i) & 1) for x in range(M)])
        pm.append(T[:, mp] @ pw)
    canon = np.min(np.stack(pm, 1), 1)
    anyc = cause.any(1) | effz[1].any(1) | effz[-1].any(1)
    anycand = cand[1].any(1) | cand[-1].any(1)
    return dict(T=T, ns=ns, cause=cause, noPos=noPos, effz=effz, cand=cand, canon=canon, anyc=anyc, anycand=anycand)


def bitstr(v):
    return "".join(str(int(b)) for b in v)


def class_rows(sc):
    """One row per class (under voter relabelling) with a possible zero (cand): canonical table, labellings, f, side, eta counts, label-independence."""
    T, canon = sc["T"], sc["canon"]
    rows = []
    for c in sorted(set(canon[sc["anycand"]].tolist())):
        ii = np.nonzero(canon == c)[0]
        rep = ii[T[ii].tolist().index(max(T[ii].tolist()))] if False else ii[0]
        etas = {}
        for s in (1, -1):
            sets = {tuple(np.nonzero(sc["cand"][s][i])[0] + 1) for i in ii}
            etas[s] = (sorted(sets)[0] if len(sets) == 1 else None)
        csets = {tuple(np.nonzero(sc["cause"][i])[0] + 1) for i in ii}
        esets = {tuple(np.nonzero(sc["effz"][1][i] | sc["effz"][-1][i])[0] + 1) for i in ii}
        rows.append(dict(canon=int(c), rep=bitstr(T[rep_index(T, ii, c)]), n=int(len(ii)), f=int(T[ii[0]].sum()), cause=bool(sc["cause"][ii].any()), eff=bool(sc["effz"][1][ii].any() or sc["effz"][-1][ii].any()),
                         ncand={s: int(sc["cand"][s][ii].any(0).sum()) for s in (1, -1)}, same=bool(len(csets) == 1 and len({tuple(np.nonzero(sc["cand"][1][i])[0]) for i in ii}) == 1 and len({tuple(np.nonzero(sc["cand"][-1][i])[0]) for i in ii}) == 1)))
    return rows


def rep_index(T, ii, c):
    pw = 1 << np.arange(16)
    vals = T[ii] @ pw
    return ii[int(np.argmin(np.where(vals == c, 0, 1)))]


def part_formulas():
    sc = scan4()
    T, ns, canon = sc["T"], sc["ns"], sc["canon"]
    M = 16
    bal = np.zeros((ns, 4), bool)
    for j in range(4):
        ok = np.ones(ns, bool)
        for w in range(4):
            a = np.zeros(ns, int)
            b = np.zeros(ns, int)
            for y in range(M):
                if (y >> j) & 1 or pc(y) != w:
                    continue
                a += T[:, y | (1 << j)]
                b += T[:, y]
            ok &= a == b
        bal[:, j] = ok
    anybal = bal.any(1)
    dist = np.array([[pc(x ^ y) for y in range(M)] for x in range(M)])
    pk = np.zeros((ns, M), np.int64)
    for d in range(5):
        pk = pk * 20 + T @ (dist == d).astype(int).T
    mn = pk.min(1)
    xs0 = (pk == mn[:, None]).argmax(1)
    fl0 = np.zeros(ns, bool)
    for j in range(4):
        fl0 |= pk[np.arange(ns), xs0 ^ (1 << j)] == mn
    st = anybal | fl0
    cand, noPos, effz = sc["cand"], sc["noPos"], sc["effz"]
    nopall = {s: noPos[s].all(1) for s in (1, -1)}
    ok_bal = all(bool(((anybal & nopall[s]) == effz[s].all(1)).all()) for s in (1, -1))
    ok_prof = bool((fl0 == sc["cause"].all(1)).all())
    struct = {s: nopall[s] & st for s in (1, -1)}
    ok_struct = all(bool((struct[s] == cand[s].all(1)).all()) for s in (1, -1))
    anyc = set(canon[sc["anycand"]].tolist())
    cls_struct = sorted(set(canon[struct[1] | struct[-1]].tolist()))
    cls_rest = [c for c in sorted(anyc) if c not in cls_struct]
    cls_lim = [c for c in cls_rest if st[np.nonzero(canon == c)[0][0]]]
    cls_acc = [c for c in cls_rest if c not in cls_lim]
    side = {"both": 0, "effect": 0, "cause": 0}
    sgn = {1: 0, -1: 0}
    same = True
    for c in cls_struct:
        ii = np.nonzero(canon == c)[0]
        same = same and len({(bool(anybal[i]), bool(fl0[i]), bool(struct[1][i]), bool(struct[-1][i])) for i in ii}) == 1
        e, k = bool(anybal[ii[0]]), bool(fl0[ii[0]])
        side["both" if e and k else "effect" if e else "cause"] += 1
        sgn[1 if struct[1][ii[0]] else -1] += 1
    pred = {s: noPos[s] & st[:, None] for s in (1, -1)}
    expl = sum(int((cand[s] & pred[s]).sum()) for s in (1, -1))
    miss = sum(int((pred[s] & ~cand[s]).sum()) for s in (1, -1))
    acc = (cand[1] & ~pred[1]) | (cand[-1] & ~pred[-1])
    acc_k = sorted(set((np.nonzero(acc)[1] + 1).tolist()))
    acc_tab = int(acc.any(1).sum())
    ok_lim = all(not bool((st & acc.any(1)).any()) for _ in (0,)) and miss == 0
    nums = dict(bal_tables=int(anybal.sum()), eff1=int(effz[1].all(1).sum()), effm1=int(effz[-1].all(1).sum()), cause_all=int(sc["cause"].all(1).sum()), struct1=int(struct[1].sum()), structm1=int(struct[-1].sum()),
                cls=len(anyc), cls_struct=len(cls_struct), cls_lim=len(cls_lim), cls_acc=len(cls_acc), side=side, sgn=sgn, expl=expl, miss=miss, acc_points=int(acc.sum()), acc_tables=acc_tab, acc_k=acc_k)
    ok = ok_bal and ok_prof and ok_struct and same and ok_lim and len(cls_struct) == 33 and len(cls_lim) == 9 and len(cls_acc) == 20 and acc_k == [25, 40] and side == {"both": 20, "effect": 7, "cause": 6}
    return dict(nums=nums, ok_bal=ok_bal, ok_prof=ok_prof, ok_struct=ok_struct, same=same, ok_lim=ok_lim, ok=bool(ok))


def formula_lines(a):
    m = a["nums"]
    return ["balanced-voter rule: %d tables have a voter whose table ones are equal for y_j = 1 and y_j = 0 at every count of ones among the others; the largest signed gain is exactly 0 at every eta for exactly (balanced voter and no positive gain at any eta): %d tables for sigma = 1 and %d for sigma = 0, equal as sets: %s" % (m["bal_tables"], m["eff1"], m["effm1"], a["ok_bal"]),
            "profile rule: a flat cause-side voter set at every eta for %d tables, equal as a set to {the lowest state with the smallest distance profile has a neighbour with the same profile}: %s" % (m["cause_all"], a["ok_prof"]),
            "structural zero candidates at every eta: %d tables for sigma = 1 and %d for sigma = 0, equal to (no positive gain at any eta and a balanced voter or a flat profile): %s" % (m["struct1"], m["structm1"], a["ok_struct"]),
            "of the %d classes with a possible zero: %d structural (every labelling agrees: %s; both ties %d, effect only %d, cause only %d; sigma = 1 in %d, sigma = 0 in %d), %d with a structural tie but a positive gain at some eta, %d accidental" % (
                m["cls"], m["cls_struct"], a["same"], m["side"]["both"], m["side"]["effect"], m["side"]["cause"], m["sgn"][1], m["sgn"][-1], m["cls_lim"], m["cls_acc"]),
            "zero candidates per (table, eta, sign): %d explained by (no positive gain and a structural tie), %d predicted but missing, %d accidental at %d tables, all at eta = %s: %s" % (
                m["expl"], m["miss"], m["acc_points"], m["acc_tables"], ", ".join("%.2f" % (k / 100) for k in m["acc_k"]), a["ok_lim"])]


# ---------------------------------------------------------------- PyPhi analysis
def bits(x, n):
    return [(x >> i) & 1 for i in range(n)]


def analyse(pt, d):
    name = pt[0]
    n = nvot(name)
    g = shape(pt)["g"]
    xs, flat = cause_info(name, pt[1], pt[3])
    pred = predicted(pt)
    out = dict(rule=name, label=LABEL[name], n=n, p=str(pt[1]), q=str(pt[2]), eta=str(pt[3]), null=d["null"], sia_phi=d["sia_phi"], sig=g["sig"], pred=pred, nflat=len(flat), nez=len(effect_zero(g)))
    out["group"] = GROUP_OF.get(pt, "")
    out["rule"] = rule_pred(pt)
    out["h3"] = d["cause_state"] == [0] + bits(xs, n)
    out["h7"] = d["eff_state"] == [g["sig"]] + [0] * n
    if d["null"]:
        return out
    parts = d["parts"]
    out["h7"] = out["h7"] and min(x[3] for x in parts) >= -1e-12
    best, near, exact = tie_min(parts)
    mtie = parts[best][5]
    out["m_tie"] = mtie
    out["meas"] = "neg" if mtie < -POS else "pos" if mtie > POS else "zero"
    out["h4"] = out["meas"] == pred
    cls = {}
    other_low = 0
    for x in parts:
        if not x[1]:
            cls[tuple(x[0])] = (x[3], x[4])
        elif x[5] <= 1e-12:
            other_low += 1
    flatset = set(flat)
    out["h2c"] = all((abs(cls[K][0]) < 1e-12) == (K in flatset) and cls[K][0] > -1e-12 for K in g["direct"])
    out["h2e"] = all((cls[K][1] < -1e-9) == (g["direct"][K] > D("1e-9")) and (abs(cls[K][1]) < 1e-12) == (abs(g["direct"][K]) < ZERO) for K in g["direct"])
    out["h2m"] = all(abs(x[5] - min(x[3], x[4])) < 1e-12 for x in parts)
    out["h2o"] = other_low == 0 or mtie < -POS
    out["h2"] = out["h2c"] and out["h2e"] and out["h2m"] and out["h2o"]
    out["sia_eq_min"] = close(d["sia_phi"], mtie)
    return out


def run_point(pt):
    return pkey(pt), evaluate(pt)


def score(res):
    nn = [r for r in res if not r["null"]]

    def cnt(k):
        return (sum(r[k] for r in nn), len(nn))
    return {"H2": cnt("h2"), "H3": (sum(r["h3"] for r in res), len(res)), "H4": cnt("h4"), "H7": (sum(r["h7"] for r in res), len(res))}


def fmt(x):
    return "%+.6e" % x


def quick():
    print("pyphi " + version("pyphi"))
    n, bad = check_h1()
    print("predictions equal the hypotheses.md table (%d points): %s" % (n, "PASS" if not bad else "FAIL %s" % bad[:3]))
    ok = not bad
    a = part_formulas()
    for ln in formula_lines(a):
        print("  " + ln)
    print("  scan check H5 %s" % ("PASS" if a["ok"] else "FAIL"))
    ok = ok and a["ok"]
    for pt in quick_points():
        r = analyse(pt, evaluate(pt))
        print("  quick %s p=%s q=%s eta=%s sigma %d  predicted %s  sets with zero effect gain %d  flat cause sets %d  all-cuts min %s  sia %s" % (
            r["label"], pt[1], pt[2], pt[3], r["sig"], r["pred"], r["nez"], r["nflat"], fmt(r["m_tie"]), fmt(r["sia_phi"])))
        ok = ok and not r["null"] and r["h2"] and r["h3"] and r["h4"] and r["h7"]
    print("QUICK OK" if ok else "QUICK FAILED")
    return 0 if ok else 1


def compute(jobs):
    import collections
    print("pyphi " + version("pyphi"))
    pts = points()
    with Pool(jobs) as pool:
        for _ in pool.imap_unordered(run_point, pts):
            pass
    n1, bad = check_h1()
    res = [analyse(pt, evaluate(pt)) for pt in pts]
    sc = score(res)
    a = part_formulas()
    nn = [r for r in res if not r["null"]]
    g = collections.defaultdict(collections.Counter)
    for r in nn:
        g[r["group"]][r["meas"]] += 1
    rule_ok = [r for r in nn if r["rule"] is not None]
    h6 = all(r["meas"] == r["rule"] for r in rule_ok) and all((r["meas"] == "zero") == (r["group"] in GROUPS_ZERO) for r in nn)
    v = {"H1": not bad, "H2": sc["H2"][0] == sc["H2"][1], "H3": sc["H3"][0] == sc["H3"][1], "H4": sc["H4"][0] == sc["H4"][1], "H5": a["ok"], "H6": bool(h6), "H7": sc["H7"][0] == sc["H7"][1]}
    print("H1: predictions equal the table at %d/%d points" % (n1 - len(bad), n1))
    print("points %d, null %d, negative %d, positive %d, zero %d" % (len(res), len(res) - len(nn), sum(r["meas"] == "neg" for r in nn), sum(r["meas"] == "pos" for r in nn), sum(r["meas"] == "zero" for r in nn)))
    for ln in formula_lines(a):
        print(ln)
    for k in GROUPS_ZERO + GROUPS_NOT:
        print("group %s: %d points, zero %d, negative %d, positive %d" % (k, sum(g[k].values()), g[k]["zero"], g[k]["neg"], g[k]["pos"]))
    print("registered rule (negative if a gain is positive, else zero for a structural table, else positive; not applied at eta = 0.25, 0.4) matches PyPhi at %d of %d points" % (sum(r["meas"] == r["rule"] for r in rule_ok), len(rule_ok)))
    print("sia vs the true minimum (all-cuts min, ties to the larger Phi): equal at %d of %d points; differs at %d, all with negative Phi: %s; sia above the minimum at %d, below at %d" % (
        sum(r["sia_eq_min"] for r in nn), len(nn), sum(not r["sia_eq_min"] for r in nn), all(r["meas"] == "neg" for r in nn if not r["sia_eq_min"]),
        sum(1 for r in nn if not r["sia_eq_min"] and r["sia_phi"] > r["m_tie"]), sum(1 for r in nn if not r["sia_eq_min"] and r["sia_phi"] < r["m_tie"])))
    print("")
    print("| group | rule | p | q | eta | sigma | predicted | measured | Phi (all-cuts min) | sia |")
    print("|---|---|---:|---:|---:|---:|---|---|---:|---:|")
    for r in res:
        print("| %s | %s | %s | %s | %s | %d | %s | %s | %s | %s |" % (r["group"], r["label"], r["p"], r["q"], r["eta"], r["sig"], r["pred"], r["meas"], fmt(r["m_tie"]), fmt(r["sia_phi"])))
    print("")
    print("scores: " + json.dumps(sc))
    print("verdicts: " + ", ".join("%s %s" % (k, "SUPPORTED" if x else "REFUTED") for k, x in v.items()))
    print("tally: %d of %d supported" % (sum(v.values()), len(v)))
    fails = {k: [(r["label"], r["p"], r["q"], r["eta"]) for r in nn if r.get(k) is False] for k in ("h2", "h2c", "h2e", "h2m", "h2o", "h4")}
    fails["h3"] = [(r["label"], r["p"], r["q"], r["eta"]) for r in res if not r["h3"]]
    fails["h7"] = [(r["label"], r["p"], r["q"], r["eta"]) for r in res if not r["h7"]]
    fails["h6"] = [(r["group"], r["label"], r["p"], r["q"], r["eta"], r["meas"], r["rule"]) for r in nn if (r["rule"] is not None and r["meas"] != r["rule"]) or ((r["meas"] == "zero") != (r["group"] in GROUPS_ZERO))]
    print("failures: " + json.dumps({k: (len(x), x[:6]) for k, x in fails.items()}))
    (HERE / "results").mkdir(parents=True, exist_ok=True)
    slim = [{k: r[k] for k in ("group", "label", "p", "q", "eta", "sig", "pred", "meas", "m_tie", "sia_phi", "sia_eq_min", "h2", "h3", "h4") if k in r} for r in res]
    (HERE / "results" / "results.json").write_text(json.dumps(dict(scores=sc, verdicts=v, points=slim, failures=fails, h1_bad=bad), separators=(",", ":"), default=str))
    return 0


def table_md():
    print("| " + " | ".join(HEADER) + " |")
    print("|" + "---|" * len(HEADER))
    for pt in points():
        print("| " + " | ".join(row(pt)) + " |")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--compute", action="store_true")
    ap.add_argument("--table", action="store_true")
    ap.add_argument("--formulas", action="store_true")
    ap.add_argument("--jobs", type=int, default=2)
    a = ap.parse_args()
    if a.formulas:
        for ln in formula_lines(part_formulas()):
            print(ln)
        sys.exit(0)
    sys.exit(quick() if a.quick else compute(a.jobs) if a.compute else table_md() if a.table else 2)
