"""noise_boundary: where does the onset disappear as hub output noise p and voter-copy noise q approach 1/2, and does p* cancel q at q = 0.20?

Model and prediction as in three_noise_onset (#1492): noisy_tpm(w, quota, eta, q), then S's column flipped with p;
onset = first eta where ii(1) > ii(0), P1 = p1 (1-p) + (1-p1) p, F = f (1-p) + (1-f) p, c(q, n) = log2(2 / (1 + (q/(1-q))^n)),
ii(1) = (1-q)^n P1 [log2(P1/F) + c],  ii(0) = (1-q)^n (1-P1) [log2((1-P1)/(1-F)) + c];  just above it Phi = (1-q)^n P1 log2(P1/F).
Added here (hypotheses.md): the onset exists for all p, q < 1/2; edges p = 1/2 and q = 1/2 have Phi = 0; (1/2 - eta*)/(1/2 - q) -> K = n (2f - 1) / p1'(1/2).
--quick: formula checks, tpm identities, window alignment, four PyPhi brackets, two edge values.
--compute --jobs 2: all 90 cells and 36 edge values, scores H1-H12, writes results/results.json.
"""
import argparse
import json
import math
import os
import sys
from importlib.metadata import version
from multiprocessing import Pool
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))
os.environ.setdefault("PYPHI_WELCOME_OFF", "true")

import numpy as np  # noqa: E402
import pyphi  # noqa: E402
from pyphi import new_big_phi  # noqa: E402

from org_frontier.probes.weighted_quorum.input_noise.probe_input_noise import input_tpm  # noqa: E402
from org_frontier.studies.dummy_party_noise.run import noisy_tpm  # noqa: E402

TOL = 1e-9
WIDTH = 1e-5
CLIP = 0.4999
HERE = Path(__file__).parent
CACHE = HERE / "results" / "cache"  # not committed
RULES = {"1of2": ((1, 1), 1), "1of3": ((1, 1, 1), 1), "1of4": ((1,) * 4, 1), "2of4": ((1,) * 4, 2),
         "w211q2": ((2, 1, 1), 2), "w2111q2": ((2, 1, 1, 1), 2)}
RNAMES = tuple(RULES)
PS = (0.45, 0.47, 0.49, 0.499)
QS = (0.40, 0.45, 0.49)
KS = {"1of2": 1.0, "1of3": 3.0, "1of4": 7.0, "2of4": 1.0, "w211q2": 0.6, "w2111q2": 1.6}
SCAN_CHANGES = {"1of2": 0, "1of3": 1, "1of4": 1, "2of4": 1, "w211q2": 0, "w2111q2": 1}
EDGE_ETAS = (0.1, 0.3, 0.45)
# pre-registered cells (hypotheses.md): per rule, (p, q, predicted eta*) in cell order k = 0, 1, 2, ...
# k = 0 control; 1 q only (0, 0.2); 2-13 grid (p slowest, then q); 14 cancelling (p*, 0.2) or no-cancel test (0.45, 0.2)
PRE = {
    "1of2": [
        (0, 0, 0.409062235),
        (0, 0.2, 0.413558424),
        (0.45, 0.4, 0.441996583),
        (0.45, 0.45, 0.463110875),
        (0.45, 0.49, 0.490656165),
        (0.47, 0.4, 0.441989082),
        (0.47, 0.45, 0.463107360),
        (0.47, 0.49, 0.490655899),
        (0.49, 0.4, 0.441985338),
        (0.49, 0.45, 0.463105606),
        (0.49, 0.49, 0.490655766),
        (0.499, 0.4, 0.441984875),
        (0.499, 0.45, 0.463105389),
        (0.499, 0.49, 0.490655749),
        (0.45, 0.2, 0.411070719),
    ],
    "1of3": [
        (0, 0, 0.357989281),
        (0, 0.2, 0.359495038),
        (0.45, 0.4, 0.379966544),
        (0.45, 0.45, 0.413748994),
        (0.45, 0.49, 0.473888010),
        (0.47, 0.4, 0.379932795),
        (0.47, 0.45, 0.413728660),
        (0.47, 0.49, 0.473885713),
        (0.49, 0.4, 0.379915981),
        (0.49, 0.45, 0.413718534),
        (0.49, 0.49, 0.473884569),
        (0.499, 0.4, 0.379913903),
        (0.499, 0.45, 0.413717283),
        (0.499, 0.49, 0.473884428),
        (0.022889, 0.2, 0.357989281),
    ],
    "1of4": [
        (0, 0, 0.320830270),
        (0, 0.2, 0.321234248),
        (0.45, 0.4, 0.322486050),
        (0.45, 0.45, 0.358631364),
        (0.45, 0.49, 0.446731687),
        (0.47, 0.4, 0.322427622),
        (0.47, 0.45, 0.358589047),
        (0.47, 0.49, 0.446724320),
        (0.49, 0.4, 0.322398546),
        (0.49, 0.45, 0.358567999),
        (0.49, 0.49, 0.446720660),
        (0.499, 0.4, 0.322394954),
        (0.499, 0.45, 0.358565399),
        (0.499, 0.49, 0.446720208),
        (0.001959, 0.2, 0.320830246),
    ],
    "2of4": [
        (0, 0, 0.451808471),
        (0, 0.2, 0.451962535),
        (0.45, 0.4, 0.459198181),
        (0.45, 0.45, 0.470338111),
        (0.45, 0.49, 0.491160873),
        (0.47, 0.4, 0.459194649),
        (0.47, 0.45, 0.470335903),
        (0.47, 0.49, 0.491160617),
        (0.49, 0.4, 0.459192885),
        (0.49, 0.45, 0.470334801),
        (0.49, 0.49, 0.491160490),
        (0.499, 0.4, 0.459192667),
        (0.499, 0.45, 0.470334664),
        (0.499, 0.49, 0.491160474),
        (0.050326, 0.2, 0.451808471),
    ],
    "w211q2": [
        (0, 0, 0.459929629),
        (0, 0.2, 0.460456452),
        (0.45, 0.4, 0.470090924),
        (0.45, 0.45, 0.479752585),
        (0.45, 0.49, 0.494511332),
        (0.47, 0.4, 0.470089800),
        (0.47, 0.45, 0.479751976),
        (0.47, 0.49, 0.494511276),
        (0.49, 0.4, 0.470089239),
        (0.49, 0.45, 0.479751672),
        (0.49, 0.49, 0.494511248),
        (0.499, 0.4, 0.470089169),
        (0.499, 0.45, 0.479751634),
        (0.499, 0.49, 0.494511245),
        (0.45, 0.2, 0.460193433),
    ],
    "w2111q2": [
        (0, 0, 0.426717458),
        (0, 0.2, 0.426944507),
        (0.45, 0.4, 0.436782646),
        (0.45, 0.45, 0.453683367),
        (0.45, 0.49, 0.485968379),
        (0.47, 0.4, 0.436773173),
        (0.47, 0.45, 0.453677365),
        (0.47, 0.49, 0.485967662),
        (0.49, 0.4, 0.436768444),
        (0.49, 0.45, 0.453674369),
        (0.49, 0.49, 0.485967305),
        (0.499, 0.4, 0.436767859),
        (0.499, 0.45, 0.453673998),
        (0.499, 0.49, 0.485967261),
        (0.023217, 0.2, 0.426717462),
    ],
}
QUICK = (("1of2", 2), ("1of4", 14), ("w211q2", 13), ("1of2", 0))


def table_of(w, quota):
    n = len(w)
    return tuple(int(sum(wi * ((x >> i) & 1) for i, wi in enumerate(w)) >= quota) for x in range(2 ** n))


def p1_of(t, n, e):
    return sum(t[x] * e ** bin(x).count("1") * (1 - e) ** (n - bin(x).count("1")) for x in range(2 ** n))


def cq(q, n):
    return math.log2(2 / (1 + (q / (1 - q)) ** n))


def PF(t, n, e, p):
    a, f = p1_of(t, n, e), sum(t) / 2 ** n
    return a * (1 - p) + (1 - a) * p, f * (1 - p) + (1 - f) * p


def ii(a, u, c):
    return a * (math.log2(a / u) + c) if a > 0 else 0.0


def gap(t, n, e, p, q):
    big_p, big_f = PF(t, n, e, p)
    c = cq(q, n)
    return ii(big_p, big_f, c) - ii(1 - big_p, 1 - big_f, c)


def root(t, n, p, q):
    """First eta in (0, 0.5) with gap > 0: scan at 1e-4, then bisect to 1e-13."""
    prev = 1e-6
    if gap(t, n, prev, p, q) > 0:
        return 0.0
    k = 1
    while prev < 0.5 - 1e-9:
        cur = min(1e-6 + k * 1e-4, 0.5 - 1e-9)
        if gap(t, n, cur, p, q) > 0:
            lo, hi = prev, cur
            while hi - lo > 1e-13:
                m = (lo + hi) / 2
                lo, hi = (lo, m) if gap(t, n, m, p, q) > 0 else (m, hi)
            return hi
        prev, k = cur, k + 1
    return None


def phi_formula(t, n, e, p, q):
    big_p, big_f = PF(t, n, e, p)
    return (1 - q) ** n * big_p * math.log2(big_p / big_f)


def window(name, k, pred):
    """Pre-registered asymmetric window whose offsets vary by cell, upper end clipped at 0.4999 (hypotheses.md, Protocol)."""
    u = (7 * RNAMES.index(name) + 5 * k) % 11
    return pred - (0.0103 + 0.00137 * u), min(pred + (0.0069 + 0.00113 * u), CLIP)


def grid_distance(lo, hi, pred, depth=12):
    step = (hi - lo) / 2 ** depth
    x = (pred - lo) / step
    return abs(x - round(x)) * step


def tpm_of(name, e, p, q):
    w, quota = RULES[name]
    tpm = noisy_tpm(w, quota, e, q)
    tpm[:, 0] = (1 - p) * tpm[:, 0] + p * (1 - tpm[:, 0])
    return tpm


def cm_numeric(tpm):
    nn = tpm.shape[1]
    cm = np.zeros((nn, nn), dtype=int)
    for j in range(nn):
        for i in range(nn):
            if any(abs(tpm[s, j] - tpm[s ^ (1 << i), j]) > 1e-12 for s in range(2 ** nn)):
                cm[i, j] = 1
    return cm


def spec_state(ria):
    st = ria.specified_state
    st = tuple(getattr(st, "state", st))
    if len(st) and isinstance(st[0], (tuple, list, np.ndarray)):
        st = tuple(st[0])
    return "".join(str(int(v)) for v in st)


def phi_at(name, p, q, e):
    f = CACHE / f"{name}_{p!r}_{q!r}_{e!r}.json"
    if f.exists():
        return json.loads(f.read_text())
    n = len(RULES[name][0])
    tpm = tpm_of(name, e, p, q)
    r = new_big_phi.sia(pyphi.Subsystem(pyphi.Network(tpm, cm=cm_numeric(tpm)), (0,) * (n + 1), nodes=tuple(range(n + 1))))
    if r.cause is None or r.effect is None:  # PyPhi returns a null (reducible) SIA with phi = 0
        d = dict(rule=name, p=p, q=q, eta=e, phi=float(r.phi), cause_phi=0.0, effect_phi=0.0, eff_state="", partition="null SIA", reducible=True)
    else:
        d = dict(rule=name, p=p, q=q, eta=e, phi=float(r.phi), cause_phi=float(r.cause.phi), effect_phi=float(r.effect.phi),
                 eff_state=spec_state(r.effect), partition=str(r.partition).replace("\n", " "), reducible=False)
    CACHE.mkdir(parents=True, exist_ok=True)
    f.write_text(json.dumps(d))
    return d


def neg(d):
    return d["phi"] < -TOL


def bracket(task):
    name, k = task
    p, q, pre = PRE[name][k]
    w, quota = RULES[name]
    t, n = table_of(w, quota), len(w)
    pred = root(t, n, p, q)
    lo, hi = window(name, k, pred)
    widen = 0
    while True:
        dl, dh = phi_at(name, p, q, lo), phi_at(name, p, q, hi)
        if (not neg(dl)) and neg(dh):
            break
        widen += 1
        if widen > 5:
            return dict(rule=name, k=k, p=p, q=q, pred=pred, ok=False, widen=widen)
        lo, hi = max(lo - 0.01, 1e-4), min(hi + 0.01, CLIP)
    while hi - lo > WIDTH:
        m = (lo + hi) / 2
        if neg(phi_at(name, p, q, m)):
            hi = m
        else:
            lo = m
    dh, dl = phi_at(name, p, q, hi), phi_at(name, p, q, lo)
    return dict(rule=name, k=k, p=p, q=q, pred=pred, ok=True, widen=widen, lo=lo, hi=hi, mid=(lo + hi) / 2, inside=bool(lo < pred <= hi),
                hi_phi=dh["phi"], hi_effect_phi=dh["effect_phi"], hi_cause_phi=dh["cause_phi"], hi_state=dh["eff_state"],
                hi_partition=dh["partition"], lo_state=dl["eff_state"], lo_phi=dl["phi"], hi_formula=phi_formula(t, n, hi, p, q))


def edge(task):
    name, p, q, e = task
    d = phi_at(name, p, q, e)
    return dict(rule=name, p=p, q=q, eta=e, phi=d["phi"], state=d["eff_state"], reducible=d["reducible"])


def kind_of(name, k):
    if k == 0:
        return "control"
    if k == 1:
        return "q only"
    if k < 14:
        return "grid"
    return "cancel" if abs(PRE[name][k][2] - PRE[name][0][2]) < 1e-7 else "nocancel"


def formula_part():
    ok, align_min, ncell, gap_neg, scans, kok = True, 1.0, 0, True, True, True
    for name, (w, quota) in RULES.items():
        t, n = table_of(w, quota), len(w)
        for k, (p, q, pre) in enumerate(PRE[name]):
            g = root(t, n, p, q)
            ok &= g is not None and abs(round(g, 9) - pre) < 1e-12
            gap_neg &= gap(t, n, 1e-6, p, q) < 0
            align_min = min(align_min, grid_distance(*window(name, k, g), g))
            ncell += 1
        base = PRE[name][0][2]
        scan = [root(t, n, x / 100, 0.2) - base for x in range(50)]
        sc = sum((a > 0) != (b > 0) for a, b in zip(scan, scan[1:]))
        scans &= sc == SCAN_CHANGES[name]
        f = sum(t) / 2 ** n
        p1d = 2.0 ** (2 - n) * sum(t[x] * (bin(x).count("1") - n / 2) for x in range(2 ** n))
        k_formula = n * (2 * f - 1) / p1d
        e = root(t, n, 0.45, 0.4999)
        ratio = (0.5 - e) / (0.5 - 0.4999)
        kok &= abs(k_formula - KS[name]) < 1e-9 and abs(ratio / KS[name] - 1) < 0.01
        print(f"  {name:8s} base {base:.9f}; K = {k_formula:.4f}, (1/2 - eta*(0.45, 0.4999))/(1/2 - 0.4999) = {ratio:.4f}; "
              f"scan sign changes at q = 0.2: {sc}; cell 14 {kind_of(name, 14)} p = {PRE[name][14][0]:g}", flush=True)
    ident = all(np.array_equal(tpm_of(nm, 0.2, 0.0, 0.0), input_tpm(table_of(*RULES[nm]), len(RULES[nm][0]), 0.2)) for nm in RULES)
    edges = all(np.allclose(tpm_of(nm, 0.2, 0.5, 0.2)[:, 0], 0.5, atol=1e-15) and np.allclose(tpm_of(nm, 0.2, 0.1, 0.5)[:, 1:], 0.5, atol=1e-15)
                for nm in RULES)
    aligned = align_min >= 1e-7
    print(f"formula table equals hypotheses.md for all {ncell} cells: {'PASS' if ok else 'FAIL'}; gap < 0 at eta = 1e-6 in all cells: "
          f"{'PASS' if gap_neg else 'FAIL'}; p = q = 0 tpm equals input_tpm: {'PASS' if ident else 'FAIL'}; constant 1/2 columns at p = 0.5 and q = 0.5: "
          f"{'PASS' if edges else 'FAIL'}; prediction at least 1e-7 from every depth-12 grid point of its clipped window: {'PASS' if aligned else 'FAIL'}; "
          f"cancellation scans as pre-registered: {'PASS' if scans else 'FAIL'}; slope law K within 1% at q = 0.4999: {'PASS' if kok else 'FAIL'}", flush=True)
    return dict(table=ok, gap_neg=gap_neg, ident=ident, edges=edges, aligned=aligned, scans=scans, k=kok, ncell=ncell)


def show(b):
    if not b["ok"]:
        return f"{b['rule']} k={b['k']} p={b['p']} q={b['q']}: NO BRACKET after widening"
    return (f"{b['rule']:8s} p={b['p']:<8g} q={b['q']:<4g} predicted {b['pred']:.9f}  bracket ({b['lo']:.9f}, {b['hi']:.9f}]  "
            f"{'INSIDE' if b['inside'] else 'OUTSIDE'}  widen {b['widen']}  Phi(lo) {b['lo_phi']:+.9f}  Phi(hi) {b['hi_phi']:+.9f}  "
            f"formula Phi(hi) {b['hi_formula']:+.9f}  effect {b['hi_effect_phi']:+.9f} cause {b['hi_cause_phi']:+.9f} state {b['lo_state']}->{b['hi_state']}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--compute", action="store_true")
    ap.add_argument("--jobs", type=int, default=2)
    a = ap.parse_args()
    print(f"pyphi {version('pyphi')}", flush=True)
    fm = formula_part()
    fok = all(v for k, v in fm.items() if k != "ncell") and fm["ncell"] == 90
    if a.quick:
        res = [bracket(c) for c in QUICK]
        for b in res:
            print("  quick " + show(b), flush=True)
        ed = [edge(("1of2", 0.5, 0.2, 0.3)), edge(("1of2", 0.1, 0.5, 0.3))]
        for e in ed:
            print(f"  quick edge {e['rule']} p={e['p']:g} q={e['q']:g} eta={e['eta']:g} Phi {e['phi']:+.3e} reducible {e['reducible']}", flush=True)
        if not (fok and all(b["ok"] and b["inside"] for b in res) and all(abs(e["phi"]) < TOL for e in ed)):
            raise SystemExit("QUICK CHECK FAILED")
        print("QUICK OK")
        return
    if not a.compute:
        return
    tasks = [(nm, k) for nm in RULES for k in range(len(PRE[nm]))]
    etasks = [(nm, p, q, e) for nm in RULES for p, q in ((0.5, 0.2), (0.1, 0.5)) for e in EDGE_ETAS]
    with Pool(min(a.jobs, 2)) as pool:
        res = pool.map(bracket, tasks, chunksize=1)
        eres = pool.map(edge, etasks, chunksize=1)
    by = {(b["rule"], b["k"]): b for b in res}
    for b in res:
        print(f"  [{kind_of(b['rule'], b['k'])}] " + show(b), flush=True)
    for e in eres:
        print(f"  edge {e['rule']:8s} p={e['p']:<4g} q={e['q']:<4g} eta={e['eta']:<5g} Phi {e['phi']:+.3e} reducible {e['reducible']}", flush=True)
    allok = all(b["ok"] for b in res)
    base = lambda b: by[(b["rule"], 0)]  # noqa: E731
    grid = [b for b in res if kind_of(b["rule"], b["k"]) == "grid"]
    h1 = allok and len(grid) == 72 and all(b["inside"] for b in grid)
    h2 = allok and all(by[(nm, k)]["inside"] for nm in RULES for k in (0, 1)) and fm["ident"] and fm["edges"]
    gk = lambda nm, i, j: by[(nm, 2 + 3 * i + j)]  # noqa: E731
    h3 = allok and all(gk(nm, i, j + 1)["lo"] >= gk(nm, i, j)["hi"] for nm in RULES for i in range(4) for j in range(2))
    spread_ok = True
    for nm in RULES:
        for j in range(3):
            pm = [gk(nm, i, j)["mid"] for i in range(4)]
            pp = [PRE[nm][2 + 3 * i + j][2] for i in range(4)]
            spread_ok &= abs((max(pm) - min(pm)) - (max(pp) - min(pp))) <= 1.5e-5
    h4 = allok and spread_ok
    n_of = lambda b: len(RULES[b["rule"]][0])  # noqa: E731
    h5 = allok and all(b["hi_state"] == "1" + "0" * n_of(b) and b["lo_state"] == "0" * (n_of(b) + 1) for b in res)
    h6 = allok and all(b["hi_phi"] < -TOL and abs(b["hi_phi"] - b["hi_effect_phi"]) < TOL and abs(b["hi_phi"] - b["hi_formula"]) < 1e-8 for b in res)
    h7 = allok and all(b["hi_partition"] == base(b)["hi_partition"] for b in res)
    h8 = allok and all(b["hi_cause_phi"] > TOL for b in res)
    h9 = fm["k"]
    h10 = len(eres) == 36 and all(abs(e["phi"]) < TOL for e in eres)
    can = [b for b in res if kind_of(b["rule"], b["k"]) == "cancel"]
    nc = [b for b in res if kind_of(b["rule"], b["k"]) == "nocancel"]
    h11 = allok and len(can) == 4 and all(b["lo"] < base(b)["pred"] <= b["hi"] and abs(b["pred"] - base(b)["pred"]) < 1e-7 for b in can)
    h12 = allok and len(nc) == 2 and all(b["inside"] and b["lo"] >= base(b)["hi"] for b in nc)
    print("grid: predicted eta*, measured bracket midpoint (0.5 - midpoint), p-spread of midpoints vs predicted:", flush=True)
    for nm in RULES:
        for j, q in enumerate(QS):
            pm = [gk(nm, i, j)["mid"] for i in range(4)]
            pp = [PRE[nm][2 + 3 * i + j][2] for i in range(4)]
            print(f"  {nm:8s} q={q:<4g} midpoints " + ", ".join(f"{m:.6f}" for m in pm) + f"  measured spread {max(pm) - min(pm):.2e} predicted {max(pp) - min(pp):.2e}", flush=True)
    print("cancel cells (q = 0.2): bracket and the (0, 0) prediction:", flush=True)
    for b in can:
        print(f"  {b['rule']:8s} p*={b['p']:<9g} bracket ({b['lo']:.9f}, {b['hi']:.9f}] contains eta*(0,0) = {base(b)['pred']:.9f}: "
              f"{'yes' if b['lo'] < base(b)['pred'] <= b['hi'] else 'NO'}", flush=True)
    for nm in RULES:
        print(f"  {nm:8s} cut at (0, 0): {by[(nm, 0)]['hi_partition']}", flush=True)
    bad = [(b["rule"], b["k"]) for b in res if b["hi_partition"] != base(b)["hi_partition"]]
    print(f"cells whose cut differs from (0, 0): {len(bad)} {bad}", flush=True)
    hyp = dict(H1=h1, H2=h2, H3=h3, H4=h4, H5=h5, H6=h6, H7=h7, H8=h8, H9=h9, H10=h10, H11=h11, H12=h12)
    print("SCORES " + ", ".join(f"{k} {'SUPPORTED' if v else 'REFUTED'}" for k, v in hyp.items()), flush=True)
    out = dict(pyphi=version("pyphi"), hypotheses={k: ("SUPPORTED" if v else "REFUTED") for k, v in hyp.items()},
               formula=fm, cells=res, edges=eres)
    (HERE / "results").mkdir(exist_ok=True)
    (HERE / "results" / "results.json").write_text(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
