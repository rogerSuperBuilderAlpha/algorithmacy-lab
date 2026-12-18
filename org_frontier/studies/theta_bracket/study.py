"""theta_bracket: explicit bounds on the threshold theta of predict_sigma (#1526) and the sign of Phi as an inequality on P1.

Model as in #1517, #1520, #1524, #1526: hub S (node 0) reads n voters through table t with input noise eta; voters copy S, flipped with probability q; S's output
is flipped with probability p; state 0...0. sigma = 1 iff P1 > theta; level-1 and level-2 closed-form brackets of theta are in hypotheses.md; --quick checks the
prediction table and three PyPhi points; --compute --jobs 2 evaluates every point (sia and every SET_UNI/BI partition) and scores H1-H9.
"""
import argparse
import json
import math
import os
from itertools import combinations, permutations
import sys
from decimal import Decimal as D
from decimal import getcontext
from importlib.metadata import version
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


def lg(x):
    return x.ln() / LN2


def bits(f, n):
    return tuple(1 if f(*[(x >> i) & 1 for i in range(n)]) else 0 for x in range(2**n))


def wset(n, w):
    return tuple(1 if bin(x).count("1") in w else 0 for x in range(2**n))


def fromstr(b):
    return tuple(int(c) for c in b)





def kname(n, t):
    return "R%d_%s" % (n, "".join(map(str, t)))


_PICK = (
    (3, "10100100"),
    (4, "1001000100010000"),
    (4, "1011100010001100"),
    (4, "1000000000010101"),
    (4, "1110001110001000"),
    (4, "0110110010010000"),
    (4, "1111001011000000"),
    (4, "1001001100000011"),
    (4, "1001001000010001"),
    (4, "1100101010101000"),
)
RULES = {kname(n, b): (n, tuple(int(c) for c in b)) for n, b in _PICK}
CELLS = ((D("0.06"), D("0.22")), (D("0.18"), D("0.38")), (D("0.3"), D("0.14")))
ETAS = (D("0.05"), D("0.15"), D("0.3"), D("0.45"))
# boundary points: (table, p, q) -> [(eta, delta)]: eta chosen so that P1 = theta + delta (delta in +0.002, +0.0002, +0.00001, -0.00001, -0.0002, -0.002), from the formulas only
BOUNDARY = {
    ("R3_10100100", "0.06", "0.22"): [("0.433711076", "0.002"), ("0.436182176", "0.0002"), ("0.436443613", "1e-05"), ("0.436471139", "-1e-05"), ("0.436732702", "-0.0002"), ("0.439216351", "-0.002")],
    ("R3_10100100", "0.18", "0.38"): [("0.443809604", "0.002"), ("0.447267472", "0.0002"), ("0.447633607", "1e-05"), ("0.44767216", "-1e-05"), ("0.448038536", "-0.0002"), ("0.451520258", "-0.002")],
    ("R3_10100100", "0.3", "0.14"): [("0.429235797", "0.002"), ("0.434644688", "0.0002"), ("0.435218519", "1e-05"), ("0.435278955", "-1e-05"), ("0.435853397", "-0.0002"), ("0.441322969", "-0.002")],
    ("R4_1001000100010000", "0.06", "0.22"): [("0.269839087", "0.002"), ("0.271717446", "0.0002"), ("0.271917145", "1e-05"), ("0.271938182", "-1e-05"), ("0.272138186", "-0.0002"), ("0.27404686", "-0.002")],
    ("R4_1001000100010000", "0.18", "0.38"): [("0.27902457", "0.002"), ("0.28178774", "0.0002"), ("0.282082622", "1e-05"), ("0.282113699", "-1e-05"), ("0.282409274", "-0.0002"), ("0.285241213", "-0.002")],
    ("R4_1001000100010000", "0.3", "0.14"): [("0.265255418", "0.002"), ("0.269289789", "0.0002"), ("0.26972219", "1e-05"), ("0.26976778", "-1e-05"), ("0.270201604", "-0.0002"), ("0.274377304", "-0.002")],
    ("R4_1011100010001100", "0.06", "0.22"): [("0.472683716", "0.002"), ("0.474676857", "0.0002"), ("0.474887469", "1e-05"), ("0.474909641", "-1e-05"), ("0.4751203", "-0.0002"), ("0.477118153", "-0.002")],
    ("R4_1011100010001100", "0.18", "0.38"): [("0.47474295", "0.002"), ("0.477489991", "0.0002"), ("0.477780384", "1e-05"), ("0.477810957", "-1e-05"), ("0.478101441", "-0.0002"), ("0.480857481", "-0.002")],
    ("R4_1011100010001100", "0.3", "0.14"): [("0.469888045", "0.002"), ("0.474266178", "0.0002"), ("0.474729396", "1e-05"), ("0.474778168", "-1e-05"), ("0.475241615", "-0.0002"), ("0.479642543", "-0.002")],
    ("R4_1000000000010101", "0.06", "0.22"): [("0.244292857", "0.002"), ("0.245733285", "0.0002"), ("0.245886106", "1e-05"), ("0.245902202", "-1e-05"), ("0.246055189", "-0.0002"), ("0.247512054", "-0.002")],
    ("R4_1000000000010101", "0.18", "0.38"): [("0.251284535", "0.002"), ("0.253361518", "0.0002"), ("0.253582436", "1e-05"), ("0.253605709", "-1e-05"), ("0.253826988", "-0.0002"), ("0.255939751", "-0.002")],
    ("R4_1000000000010101", "0.3", "0.14"): [("0.240755434", "0.002"), ("0.243870608", "0.0002"), ("0.244203036", "1e-05"), ("0.244238069", "-1e-05"), ("0.244571275", "-0.0002"), ("0.247763702", "-0.002")],
    ("R4_1110001110001000", "0.06", "0.22"): [("0.472683716", "0.002"), ("0.474676857", "0.0002"), ("0.474887469", "1e-05"), ("0.474909641", "-1e-05"), ("0.4751203", "-0.0002"), ("0.477118153", "-0.002")],
    ("R4_1110001110001000", "0.18", "0.38"): [("0.47474295", "0.002"), ("0.477489991", "0.0002"), ("0.477780384", "1e-05"), ("0.477810957", "-1e-05"), ("0.478101441", "-0.0002"), ("0.480857481", "-0.002")],
    ("R4_1110001110001000", "0.3", "0.14"): [("0.469888045", "0.002"), ("0.474266178", "0.0002"), ("0.474729396", "1e-05"), ("0.474778168", "-1e-05"), ("0.475241615", "-0.0002"), ("0.479642543", "-0.002")],
    ("R4_0110110010010000", "0.06", "0.22"): [("0.184394428", "0.002"), ("0.182301", "0.0002"), ("0.182083001", "1e-05"), ("0.182060086", "-1e-05"), ("0.181842698", "-0.0002"), ("0.179809979", "-0.002")],
    ("R4_0110110010010000", "0.18", "0.38"): [("0.179395835", "0.002"), ("0.176688525", "0.0002"), ("0.176407522", "1e-05"), ("0.176377994", "-1e-05"), ("0.176097964", "-0.0002"), ("0.173487419", "-0.002")],
    ("R4_0110110010010000", "0.3", "0.14"): [("0.187760172", "0.002"), ("0.183041147", "0.0002"), ("0.182558126", "1e-05"), ("0.18250744", "-1e-05"), ("0.182027419", "-0.0002"), ("0.177607253", "-0.002")],
    ("R4_1111001011000000", "0.06", "0.22"): [("0.477840434", "0.002"), ("0.479478538", "0.0002"), ("0.479651434", "1e-05"), ("0.479669633", "-1e-05"), ("0.479842526", "-0.0002"), ("0.481480323", "-0.002")],
    ("R4_1111001011000000", "0.18", "0.38"): [("0.479532799", "0.002"), ("0.481784771", "0.0002"), ("0.482022453", "1e-05"), ("0.482047472", "-1e-05"), ("0.482285149", "-0.0002"), ("0.484536606", "-0.002")],
    ("R4_1111001011000000", "0.3", "0.14"): [("0.475536976", "0.002"), ("0.479141293", "0.0002"), ("0.479521672", "1e-05"), ("0.479561711", "-1e-05"), ("0.479942075", "-0.0002"), ("0.483544896", "-0.002")],
    ("R4_1001001100000011", "0.06", "0.22"): [("0.236896165", "0.002"), ("0.238746727", "0.0002"), ("0.238943666", "1e-05"), ("0.238964415", "-1e-05"), ("0.239161699", "-0.0002"), ("0.241046385", "-0.002")],
    ("R4_1001001100000011", "0.18", "0.38"): [("0.241439413", "0.002"), ("0.244087344", "0.0002"), ("0.244370229", "1e-05"), ("0.244400044", "-1e-05"), ("0.244683659", "-0.0002"), ("0.247404146", "-0.002")],
    ("R4_1001001100000011", "0.3", "0.14"): [("0.234068802", "0.002"), ("0.238084097", "0.0002"), ("0.238515481", "1e-05"), ("0.238560976", "-1e-05"), ("0.238994009", "-0.0002"), ("0.243173186", "-0.002")],
    ("R4_1001001000010001", "0.06", "0.22"): [("0.261231507", "0.002"), ("0.26321344", "0.0002"), ("0.263424314", "1e-05"), ("0.26344653", "-1e-05"), ("0.263657761", "-0.0002"), ("0.26567521", "-0.002")],
    ("R4_1001001000010001", "0.18", "0.38"): [("0.268722861", "0.002"), ("0.271611942", "0.0002"), ("0.271920585", "1e-05"), ("0.271953115", "-1e-05"), ("0.272262554", "-0.0002"), ("0.275230646", "-0.002")],
    ("R4_1001001000010001", "0.3", "0.14"): [("0.2575858", "0.002"), ("0.261868426", "0.0002"), ("0.262328264", "1e-05"), ("0.262376757", "-1e-05"), ("0.262838292", "-0.0002"), ("0.267289525", "-0.002")],
    ("R4_1100101010101000", "0.06", "0.22"): [("0.477840434", "0.002"), ("0.479478538", "0.0002"), ("0.479651434", "1e-05"), ("0.479669633", "-1e-05"), ("0.479842526", "-0.0002"), ("0.481480323", "-0.002")],
    ("R4_1100101010101000", "0.18", "0.38"): [("0.479532799", "0.002"), ("0.481784771", "0.0002"), ("0.482022453", "1e-05"), ("0.482047472", "-1e-05"), ("0.482285149", "-0.0002"), ("0.484536606", "-0.002")],
    ("R4_1100101010101000", "0.3", "0.14"): [("0.475536976", "0.002"), ("0.479141293", "0.0002"), ("0.479521672", "1e-05"), ("0.479561711", "-1e-05"), ("0.479942075", "-0.0002"), ("0.483544896", "-0.002")],
}
BDELTA = {}
for (_r, _p, _q), _lst in BOUNDARY.items():
    for _e, _d in _lst:
        BDELTA[(_r, D(_p), D(_q), D(_e))] = D(_d)
QUICK_POINTS = (("R3_10100100", D("0.18"), D("0.38"), D("0.15")), ("R4_1001000100010000", D("0.06"), D("0.22"), D("0.271938182")), ("R4_1001000100010000", D("0.06"), D("0.22"), D("0.271717446")))


def points():
    pts = [(r, p, q, e) for r in RULES for (p, q) in CELLS for e in ETAS]
    pts += [k for k in BDELTA]
    return pts


def bracket(big_f, c):
    """Explicit bounds on theta (the root of h in (0, 1/2)); h is convex on (0, 1/2), h(F) = -c(1-2F) < 0, h(1/2) = (1/2)log2((1-F)/F) > 0.
    Level 1: tangent at F (upper bound hi1) and chord from F to 1/2 (lower bound lo1). Level 2: one Newton step from hi1 (hi2) and the chord from lo1 to 1/2 (lo2)."""
    half = D("0.5")
    h12 = lg((1 - big_f) / big_f) / 2
    cn = c * LN2
    hi1 = big_f + (1 - 2 * big_f) * cn / (2 * (1 + cn))
    lo1 = big_f + (half - big_f) * c * (1 - 2 * big_f) / (h12 + c * (1 - 2 * big_f))
    hh = hf(hi1, big_f, c)
    hp = lg(hi1 * (1 - hi1) / (big_f * (1 - big_f))) + 2 / LN2 + 2 * c
    hi2 = hi1 - hh / hp
    hl = hf(lo1, big_f, c)
    lo2 = lo1 - hl * (half - lo1) / (h12 - hl)
    return lo1, hi1, lo2, hi2


def status(p1, br):
    lo1, hi1, lo2, hi2 = br
    if p1 >= hi1:
        return "1 (L1)"
    if p1 <= lo1:
        return "0 (L1)"
    if p1 >= hi2:
        return "1 (L2)"
    if p1 <= lo2:
        return "0 (L2)"
    return "gap"


def sig_bracket(st):
    return 1 if st.startswith("1") else 0 if st.startswith("0") else None


def kind(pt):
    d = BDELTA.get(pt)
    return "grid" if d is None else "%+g" % float(d)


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


def h_sign_changes(big_f, c):
    f_, cc = float(big_f), float(c)
    prev, ch = None, 0
    for i in range(1, 4000):
        x = i / 4000.0
        v = x * (math.log2(x / f_) + cc) - (1 - x) * (math.log2((1 - x) / (1 - f_)) + cc)
        s = v > 0
        if prev is not None and s != prev:
            ch += 1
        prev = s
    return ch


def category(name):
    n, t = RULES[name]
    dirs = []
    for j in range(n):
        ds = {t[x | (1 << j)] - t[x] for x in range(2**n) if not (x >> j) & 1}
        dirs.append((1 in ds, -1 in ds))
    if any(u and d for u, d in dirs):
        return "non-unate"
    up = any(u for u, d in dirs)
    dn = any(d for u, d in dirs)
    return "mixed" if up and dn else ("monotone" if up else "antimonotone")


def table(name):
    return RULES[name][1]


def nvot(name):
    return RULES[name][0]


def is_sym(name):
    n, t = RULES[name]
    return all(t[x] == t[y] for x in range(2**n) for y in range(2**n) if bin(x).count("1") == bin(y).count("1"))


def pkey(pt):
    return "%s_%s_%s_%s" % (pt[0], pt[1], pt[2], pt[3])


_E = {}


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


def predict(pt):
    m = model(*pt)
    n, cuts = m["n"], m["cuts"]
    keys_a = [((j,), ()) for j in range(n)] + [(tuple(range(n)), ())]
    return m, choose(cuts, keys_a, "sa"), choose(cuts, list(cuts), "sa"), choose(cuts, list(cuts), "max")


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


def autos(name):
    n, t = RULES[name]
    return [pm for pm in permutations(range(n)) if all(t[x] == t[sum(((x >> i) & 1) << pm[i] for i in range(n))] for x in range(2**n))]


def canon(c, name):
    """A class up to the voter relabellings that leave the table unchanged."""
    return min((tuple(sorted(pm[i] for i in c[0])), tuple(sorted(pm[i] for i in c[1]))) for pm in autos(name))


def lab(k):
    return "K{%s}M{%s}" % (",".join(map(str, k[0])), ",".join(map(str, k[1])))


def xs_str(m):
    return "".join(str((m["xs"] >> i) & 1) for i in range(m["n"]))




def row(pt):
    d = predict2(pt)
    p1, big_f, c = agg(*pt)
    br = bracket(big_f, c)
    st = status(p1, br)
    neg = d["full"][1] < 0
    return [pt[0], str(pt[1]), str(pt[2]), str(pt[3]), kind(pt), "%.6f" % p1] + ["%.6f" % x for x in br] + [st, "%.6f" % theta(big_f, c), str(d["sig"]),
            "".join("+" if x > 0 else "-" for x in d["pushes"]), "neg" if d["neg_push"] else "pos", "neg" if d["neg_all"] else "pos", "%.6e" % d["full"][1], "-" if neg else "+"]


HEADER = ["rule", "p", "q", "eta", "kind", "P1", "lo1", "hi1", "lo2", "hi2", "status", "theta", "sigma (theta)", "pushes", "sign (single voters, sigma (theta))", "sign (all voter sets, sigma (theta))", "Phi_sa", "sign"]


def parse_table():
    rows = {}
    for line in (HERE / "hypotheses.md").read_text(encoding="utf-8").split("\n"):
        c = [x.strip() for x in line.strip().strip("|").split("|")]
        if line.startswith("| ") and len(c) == len(HEADER) and c[0] in RULES:
            rows[(c[0], D(c[1]), D(c[2]), D(c[3]))] = c
    return rows


def close(a, b, rel=1e-6, ab=1e-9):
    return abs(a - b) <= ab + rel * abs(b)


def check_h1():
    tab = parse_table()
    bad = []
    pts = points()
    for pt in pts:
        c = tab.get(pt)
        if c is None:
            bad.append(pkey(pt))
            continue
        r = row(pt)
        m = model(*pt)
        ok = c[:16] == r[:16] and close(float(c[16]), float(r[16]), 2e-6, 1e-12) and c[17] == r[17] and int(c[12]) == m["sig"] and (c[15] == "neg") == (c[17] == "-")
        if not ok:
            bad.append(pkey(pt))
    return len(pts), bad


def raw_pushes(pr):
    return [(x if pr["sig"] == 1 else -x) for x in pr["pushes"]]


def analyse(pt, d):
    pr = predict2(pt)
    n = pr["m"]["n"]
    p1, big_f, c = agg(*pt)
    br = bracket(big_f, c)
    lo1, hi1, lo2, hi2 = br
    th = theta(big_f, c)
    st = status(p1, br)
    sb = sig_bracket(st)
    out = dict(rule=pt[0], p=str(pt[1]), q=str(pt[2]), eta=str(pt[3]), kind=kind(pt), null=d["null"], sia_phi=d["sia_phi"], phi_sa=float(pr["full"][1]), sig_theta=pr["sig"],
               status=st, p1=float(p1), n=n, w1=float(hi1 - lo1), w2=float(hi2 - lo2), margin=float(abs(p1 - th)))
    out["h2"] = bool(big_f < lo1 <= th <= hi1 < D("0.5") and lo1 <= lo2 <= th <= hi2 <= hi1 and hf(lo1, big_f, c) <= 0 <= hf(hi1, big_f, c) and hf(lo2, big_f, c) <= 0 <= hf(hi2, big_f, c))
    if d["null"]:
        return out
    parts = d["parts"]
    best, near, exact = tie_min(parts)
    mtie = parts[best][5]
    out.update(m_tie=mtie, m_exact=parts[exact][5], neg=mtie < -POS, pos=mtie > POS)
    sm = d["eff_state"][0]
    out["sig_meas"] = sm
    if sb is not None:
        out["h3"] = sm == sb
        T = pr["m"]["T"]
        sgn = 1 if sb == 1 else -1
        neg_b = any(sgn * (avg_k(T, k, 0) - T[0]) > 0 for k in all_k(n))
        out["h5"] = neg_b == out["neg"] and (out["neg"] or out["pos"])
    else:
        out["h4"] = sm == pr["sig"]
    out["h5b"] = pr["neg_all"] == out["neg"] and (out["neg"] or out["pos"])
    out["single_ok"] = pr["neg_push"] == out["neg"] and (out["neg"] or out["pos"])
    if pr["neg_push"] != pr["neg_all"]:
        out["h9"] = out["h5b"] and not out["single_ok"]
    if pt in BDELTA:
        out["h6"] = sm == (1 if BDELTA[pt] > 0 else 0) and out["h5b"]
    out["h8"] = d["eff_state"] == [pr["sig"]] + [0] * n and min(x[3] for x in parts) >= -1e-12 and d["cause_state"][0] == 0 and sum(d["cause_state"][i + 1] << i for i in range(n)) == pr["m"]["xs"]
    out["sia_eq_min"] = close(d["sia_phi"], mtie)
    return out


def fmt(x):
    return "%+.6e" % x


def run_point(pt):
    return pkey(pt), evaluate(pt)


def score(res):
    nn = [r for r in res if not r["null"]]

    def cnt(k):
        s = [r for r in nn if k in r]
        return (sum(r[k] for r in s), len(s))
    sc = {"H2": (sum(r["h2"] for r in res), len(res)), "H3": cnt("h3"), "H4": cnt("h4"), "H5": cnt("h5"), "H6": cnt("h6"), "H8": (sum(r["h8"] for r in nn), len(nn)), "H9": cnt("h9")}
    sc["H7"] = (sum(1 for r in res if r["w1"] <= 0.004 and r["w2"] <= 3e-05), len(res))
    return sc


def quick():
    print("pyphi " + version("pyphi"))
    n, bad = check_h1()
    print("predictions equal the hypotheses.md table (%d points): %s" % (n, "PASS" if not bad else "FAIL %s" % bad[:3]))
    ok = not bad
    for pt in QUICK_POINTS:
        r = analyse(pt, evaluate(pt))
        print("  quick %s p=%s q=%s eta=%s %s status %s  sigma measured %d  all-voter-set sign %s  all-cuts min %s  sia %s" % (
            pt[0], pt[1], pt[2], pt[3], r["kind"], r["status"], r["sig_meas"], "neg" if predict2(pt)["neg_all"] else "pos", fmt(r["m_tie"]), fmt(r["sia_phi"])))
        ok = ok and not r["null"] and r["h8"] and r["h5b"]
    print("QUICK OK" if ok else "QUICK FAILED")
    return 0 if ok else 1


def compute(jobs):
    print("pyphi " + version("pyphi"))
    pts = points()
    with Pool(jobs) as pool:
        for _ in pool.imap_unordered(run_point, sorted(pts, key=lambda x: -nvot(x[0]))):
            pass
    n, bad = check_h1()
    res = [analyse(pt, evaluate(pt)) for pt in pts]
    sc = score(res)
    v = {"H1": not bad}
    v.update({k: sc[k][0] == sc[k][1] for k in sorted(sc, key=lambda s: int(s[1:]))})
    nn = [r for r in res if not r["null"]]
    print("H1: predictions equal the table at %d/%d points" % (n - len(bad), n))
    print("points %d, null %d, negative %d, positive %d; sigma = 1 at %d" % (len(res), len(res) - len(nn), sum(r["neg"] for r in nn), sum(r["pos"] for r in nn), sum(r["sig_meas"] for r in nn)))
    print("status: " + json.dumps({k: sum(1 for r in res if r["status"] == k) for k in ("1 (L1)", "0 (L1)", "1 (L2)", "0 (L2)", "gap")}))
    print("")
    print("| rule | p | q | eta | kind | status | sigma measured | Phi_sa | all-cuts min | sia |")
    print("|---|---:|---:|---:|---|---|---:|---:|---:|---:|")
    for r in res:
        print("| %s | %s | %s | %s | %s | %s | %d | %s | %s | %s |" % (r["rule"], r["p"], r["q"], r["eta"], r["kind"], r["status"], r["sig_meas"], fmt(r["phi_sa"]), fmt(r["m_tie"]), fmt(r["sia_phi"])))
    print("")
    print("scores: " + json.dumps(sc))
    print("verdicts: " + ", ".join("%s %s" % (k, "SUPPORTED" if x else "REFUTED") for k, x in v.items()))
    print("tally: %d of %d supported" % (sum(v.values()), len(v)))
    fails = {k: [(r["rule"], r["p"], r["q"], r["eta"]) for r in nn if r.get(k.lower()) is False] for k in ("H3", "H4", "H5", "H6", "H8", "H9")}
    fails["H2"] = [(r["rule"], r["p"], r["q"], r["eta"]) for r in res if not r["h2"]]
    fails["single_voter_rule_wrong"] = [(r["rule"], r["p"], r["q"], r["eta"]) for r in nn if not r["single_ok"]]
    fails["h5b_all_points"] = [(r["rule"], r["p"], r["q"], r["eta"]) for r in nn if not r["h5b"]]
    fails["sia_not_min"] = [(r["rule"], r["p"], r["q"], r["eta"], r["sia_phi"], r["m_tie"]) for r in nn if not r["sia_eq_min"]]
    print("failures: " + json.dumps({k: (len(x), x[:6]) for k, x in fails.items()}))
    (HERE / "results").mkdir(parents=True, exist_ok=True)
    (HERE / "results" / "results.json").write_text(json.dumps(dict(scores=sc, verdicts=v, points=res, failures=fails, h1_bad=bad), separators=(",", ":"), default=str))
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
    ap.add_argument("--jobs", type=int, default=2)
    a = ap.parse_args()
    sys.exit(quick() if a.quick else compute(a.jobs) if a.compute else table_md() if a.table else 2)
