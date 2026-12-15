"""slope_law_edge: exact-PyPhi test of the slope law at q = 0.499 and 0.4999 (and p = 0.4999), and which cut gives Phi = 0 at the edges.

Model and onset formula as in noise_boundary (#1498): noisy_tpm(w, quota, eta, q), then S's column flipped with p;
onset = first eta where ii(1) > ii(0); P1 = p1 (1-p) + (1-p1) p, F = f (1-p) + (1-f) p, c(q, n) = log2(2 / (1 + (q/(1-q))^n)),
ii(1) = (1-q)^n P1 [log2(P1/F) + c], ii(0) = (1-q)^n (1-P1) [log2((1-P1)/(1-F)) + c]; just above it Phi = (1-q)^n P1 log2(P1/F).
Part A: g = 1/2 - eta*, R = g / (1/2 - q), slope law R -> K = n (2f - 1) / p1'(1/2). Part B: cut census at the edges with the strong-connectivity short circuit bypassed.
Precision (hypotheses.md): 60-digit decimal reference roots, sign threshold TOL = 1e-12, bracket width min(1e-5, 1e-3 g), windows scaled with g.
--quick: formula and precision checks, four PyPhi brackets, Part B on 1of2. --compute --jobs 2: all 54 cells and 12 edge systems, scores HA1-HA9, HB1-HB4, writes results/results.json.
"""
import argparse
import json
import math
import os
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
from pyphi import connectivity, new_big_phi  # noqa: E402
from pyphi.conf import config  # noqa: E402

from org_frontier.studies.dummy_party_noise.run import noisy_tpm  # noqa: E402

getcontext().prec = 60
LN2 = D(2).ln()
TOL = 1e-12
HERE = Path(__file__).parent
CACHE = HERE / "results" / "cache"  # not committed
RULES = {"1of2": ((1, 1), 1), "1of3": ((1, 1, 1), 1), "1of4": ((1,) * 4, 1), "2of4": ((1,) * 4, 2),
         "w211q2": ((2, 1, 1), 2), "w2111q2": ((2, 1, 1, 1), 2)}
RNAMES = tuple(RULES)
KS = {"1of2": 1.0, "1of3": 3.0, "1of4": 7.0, "2of4": 1.0, "w211q2": 0.6, "w2111q2": 1.6}
CELLS = ((0.0, 0.0), (0.10, 0.40), (0.10, 0.49), (0.10, 0.499), (0.10, 0.4999), (0.4999, 0.40), (0.4999, 0.49), (0.4999, 0.499), (0.4999, 0.4999))
SLOPE = (3, 4, 7, 8)
MID = (1, 2, 5, 6)
BMAX = 0.0069 + 0.00113 * 10
EDGE_ETAS = (0.1, 0.3, 0.45)
CENSUS_ETA = 0.3
EXPECT_CUTS = {"1of2": (22, 4), "1of3": (150, 14), "1of4": (1061, 51), "2of4": (1061, 51), "w211q2": (150, 14), "w2111q2": (1061, 51)}
# pre-registered cells (hypotheses.md): per rule, (p, q, predicted eta* to 12 decimals), cell order k = 0 ... 8
PRE = {
    "1of2": [
        (0, 0, "0.409062234927"),
        (0.1, 0.4, "0.442827542660"),
        (0.1, 0.49, "0.490687000030"),
        (0.1, 0.499, "0.499007326210"),
        (0.1, 0.4999, "0.499900073754"),
        (0.4999, 0.4, "0.441984870208"),
        (0.4999, 0.49, "0.490655749083"),
        (0.4999, 0.499, "0.499006952995"),
        (0.4999, 0.4999, "0.499900069953"),
    ],
    "1of3": [
        (0, 0, "0.357989281023"),
        (0.1, 0.4, "0.384353145516"),
        (0.1, 0.49, "0.474224841466"),
        (0.1, 0.499, "0.497049137242"),
        (0.1, 0.4999, "0.499700499682"),
        (0.4999, 0.4, "0.379913882519"),
        (0.4999, 0.49, "0.473884426837"),
        (0.4999, 0.499, "0.497044288673"),
        (0.4999, 0.4999, "0.499700449277"),
    ],
    "1of4": [
        (0, 0, "0.320830269773"),
        (0.1, 0.4, "0.331071563299"),
        (0.1, 0.49, "0.448022523170"),
        (0.1, 0.499, "0.493246826135"),
        (0.1, 0.4999, "0.499302567437"),
        (0.4999, 0.4, "0.322394918546"),
        (0.4999, 0.49, "0.446720203979"),
        (0.4999, 0.499, "0.493222170931"),
        (0.4999, 0.4999, "0.499302300807"),
    ],
    "2of4": [
        (0, 0, "0.451808471053"),
        (0.1, 0.4, "0.459566516670"),
        (0.1, 0.49, "0.491188202575"),
        (0.1, 0.499, "0.499013226199"),
        (0.1, 0.4999, "0.499900133785"),
        (0.4999, 0.4, "0.459192664502"),
        (0.4999, 0.49, "0.491160473777"),
        (0.4999, 0.499, "0.499012845239"),
        (0.4999, 0.4999, "0.499900129844"),
    ],
    "w211q2": [
        (0, 0, "0.459929629202"),
        (0.1, 0.4, "0.470204470220"),
        (0.1, 0.49, "0.494517046344"),
        (0.1, 0.499, "0.499405570581"),
        (0.1, 0.4999, "0.499940056141"),
        (0.4999, 0.4, "0.470089168583"),
        (0.4999, 0.49, "0.494511244675"),
        (0.4999, 0.499, "0.499405497562"),
        (0.4999, 0.4999, "0.499940055393"),
    ],
    "w2111q2": [
        (0, 0, "0.426717457545"),
        (0.1, 0.4, "0.437819481204"),
        (0.1, 0.49, "0.486050579657"),
        (0.1, 0.499, "0.498423150708"),
        (0.1, 0.4999, "0.499840234565"),
        (0.4999, 0.4, "0.436767853364"),
        (0.4999, 0.49, "0.485967260174"),
        (0.4999, 0.499, "0.498421980300"),
        (0.4999, 0.4999, "0.499840222425"),
    ],
}
QUICK = (("1of2", 4), ("1of4", 7), ("1of2", 8), ("w211q2", 3))


def table_of(w, quota):
    n = len(w)
    return tuple(int(sum(wi * ((x >> i) & 1) for i, wi in enumerate(w)) >= quota) for x in range(2 ** n))


def lg2d(x):
    return x.ln() / LN2


# ---- 60-digit decimal reference -------------------------------------------------------------------------------------
def p1d(t, n, e):
    return sum(D(t[x]) * e ** bin(x).count("1") * (1 - e) ** (n - bin(x).count("1")) for x in range(2 ** n))


def pf_d(t, n, e, p):
    a, f = p1d(t, n, e), D(sum(t)) / D(2 ** n)
    return a * (1 - p) + (1 - a) * p, f * (1 - p) + (1 - f) * p


def gap_d(t, n, e, p, q):
    big_p, big_f = pf_d(t, n, e, p)
    c = lg2d(D(2) / (1 + (q / (1 - q)) ** n))
    return big_p * (lg2d(big_p / big_f) + c) - (1 - big_p) * (lg2d((1 - big_p) / (1 - big_f)) + c)


def phi_d(t, n, e, p, q):
    big_p, big_f = pf_d(t, n, e, p)
    return (1 - q) ** n * big_p * lg2d(big_p / big_f)


SCAN_PTS = sorted({i / 1000 for i in range(1, 500)} | {0.5 - 10.0 ** (-j) / 2 for j in range(4, 12)})
SCAN_D = sorted({D(i) / D(1000) for i in range(1, 500)} | {D("0.5") - D(10) ** (-j) / 2 for j in range(4, 12)})


def root_d(t, n, p, q):
    p, q = D(str(p)), D(str(q))
    pv = D("1e-6")
    if gap_d(t, n, pv, p, q) > 0:
        return D(0)
    for x in SCAN_D:
        if gap_d(t, n, x, p, q) > 0:
            a, b = pv, x
            for _ in range(190):
                m = (a + b) / 2
                a, b = (a, m) if gap_d(t, n, m, p, q) > 0 else (m, b)
            return b
        pv = x
    return None


# ---- float64 formula ---------------------------------------------------------------------------------------------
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
    pv = 1e-6
    if gap(t, n, pv, p, q) > 0:
        return 0.0
    for x in SCAN_PTS:
        if gap(t, n, x, p, q) > 0:
            a, b = pv, x
            for _ in range(100):
                m = (a + b) / 2
                a, b = (a, m) if gap(t, n, m, p, q) > 0 else (m, b)
            return b
        pv = x
    return None


def window(name, k, pred):
    """Pre-registered window scaled with g = 1/2 - pred (hypotheses.md, Precision)."""
    u = (7 * RNAMES.index(name) + 5 * k) % 11
    lam = min(1.0, 0.9 * (0.5 - pred) / BMAX)
    return pred - lam * (0.0103 + 0.00137 * u), pred + lam * (0.0069 + 0.00113 * u), lam


def grid_fraction(lo, hi, pred, depth):
    step = (hi - lo) / 2 ** depth
    x = (pred - lo) / step
    return abs(x - round(x))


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


def subsystem_of(name, p, q, e):
    n = len(RULES[name][0])
    tpm = tpm_of(name, e, p, q)
    cm = cm_numeric(tpm)
    return pyphi.Subsystem(pyphi.Network(tpm, cm=cm), (0,) * (n + 1), nodes=tuple(range(n + 1))), cm


def phi_at(name, p, q, e):
    f = CACHE / f"{name}_{p!r}_{q!r}_{e!r}.json"
    if f.exists():
        return json.loads(f.read_text())
    sub, _ = subsystem_of(name, p, q, e)
    r = new_big_phi.sia(sub)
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
    pred_d = root_d(t, n, p, q)
    pred = float(pred_d)
    g = 0.5 - pred
    lo, hi, lam = window(name, k, pred)
    width = min(1e-5, 1e-3 * g)
    widen = 0
    while True:
        dl, dh = phi_at(name, p, q, lo), phi_at(name, p, q, hi)
        if (not neg(dl)) and neg(dh):
            break
        widen += 1
        if widen > 5:
            return dict(rule=name, k=k, p=p, q=q, pred=pred, ok=False, widen=widen)
        lo, hi = max(lo - 0.01 * lam, 1e-4), min(hi + 0.01 * lam, 0.5 - 1e-9)
    while hi - lo > width:
        m = (lo + hi) / 2
        if neg(phi_at(name, p, q, m)):
            hi = m
        else:
            lo = m
    dh, dl = phi_at(name, p, q, hi), phi_at(name, p, q, lo)
    mid = (lo + hi) / 2
    rm = (0.5 - mid) / (0.5 - q) if q > 0 else None
    rp = float(pred_d_g(pred_d, q)) if q > 0 else None
    return dict(rule=name, k=k, p=p, q=q, pred=pred, ok=True, widen=widen, lo=lo, hi=hi, mid=mid, width=hi - lo, inside=bool(lo < pred <= hi),
                R_meas=rm, R_pred=rp, hi_phi=dh["phi"], hi_effect_phi=dh["effect_phi"], hi_cause_phi=dh["cause_phi"], hi_state=dh["eff_state"],
                hi_partition=dh["partition"], lo_state=dl["eff_state"], lo_phi=dl["phi"], hi_formula=float(phi_d(t, n, D(hi), D(str(p)), D(str(q)))))


def pred_d_g(pred_d, q):
    return (D("0.5") - pred_d) / (D("0.5") - D(str(q)))


# ---- Part B ---------------------------------------------------------------------------------------------------------
class NoCircuit:
    """Bypass PyPhi's strong-connectivity short circuit, as in dummy_voter_reducible (#1493)."""

    def __enter__(self):
        self.orig = connectivity.is_strong
        connectivity.is_strong = lambda *a, **k: True

    def __exit__(self, *a):
        connectivity.is_strong = self.orig


def in_z(partition, cm, nn):
    return not (np.asarray(partition.cut_matrix(nn)) * cm).any()


def edge_system(task):
    """Structure, short-circuit result, bypassed SIA at three etas, and a cut census at eta = 0.3 for one (rule, edge)."""
    name, edge = task
    p, q = (0.5, 0.2) if edge == "p" else (0.1, 0.5)
    n = len(RULES[name][0])
    nn = n + 1
    sub, cm = subsystem_of(name, p, q, CENSUS_ETA)
    parts = list(new_big_phi.system_partitions(tuple(range(nn)), partition_scheme=config.SYSTEM_PARTITION_TYPE))
    zs = [in_z(pt, cm, nn) for pt in parts]
    out = dict(rule=name, edge=edge, p=p, q=q, cuts=len(parts), z=int(sum(zs)), cm_edges=int(cm.sum()), sias=[])
    for e in EDGE_ETAS:
        sub_e, cm_e = subsystem_of(name, p, q, e)
        r0 = new_big_phi.sia(sub_e)
        short = dict(null=r0.cause is None or r0.effect is None, phi=float(r0.phi), reasons=str(getattr(r0, "reasons", "")))
        with NoCircuit():
            r1 = new_big_phi.sia(sub_e)
        if r1.cause is None or r1.effect is None:
            byp = dict(null=True, phi=float(r1.phi), partition="null SIA", partition_in_z=False, reasons=str(getattr(r1, "reasons", "")))
        else:
            byp = dict(null=False, phi=float(r1.phi), cause_phi=float(r1.cause.phi), effect_phi=float(r1.effect.phi),
                       partition=str(r1.partition).replace("\n", " "), partition_in_z=bool(in_z(r1.partition, cm_e, nn)))
        out["sias"].append(dict(eta=e, short=short, bypass=byp))
    ss = new_big_phi.system_intrinsic_information(sub)
    zphi, zc, zeff, nzphi = [], [], [], []
    for pt, z in zip(parts, zs):
        r = new_big_phi.evaluate_partition(pt, sub, ss)
        if z:
            zphi.append(abs(float(r.phi)))
            zc.append(abs(float(r.cause.phi)))
            zeff.append(abs(float(r.effect.phi)))
        else:
            nzphi.append(float(r.phi))
    out["census"] = dict(z_max_phi=max(zphi), z_max_cause=max(zc), z_max_effect=max(zeff), nonz=len(nzphi), nonz_min_phi=min(nzphi))
    return out


def formula_part():
    ok = align_ok = flt = floor_ok = True
    align_min, ncell, dmax, fmin = 1.0, 0, 0.0, 1.0
    for name, (w, quota) in RULES.items():
        t, n = table_of(w, quota), len(w)
        for k, (p, q, pre) in enumerate(PRE[name]):
            gd = root_d(t, n, p, q)
            ok &= gd is not None and f"{gd:.12f}" == pre
            pred = float(gd)
            gf = root(t, n, p, q)
            dmax = max(dmax, abs(gf - pred))
            flt &= abs(gf - pred) <= 1e-12
            lo, hi, lam = window(name, k, pred)
            align_ok &= hi < 0.5
            for depth in (12, 13, 14, 15):
                fr = grid_fraction(lo, hi, pred, depth)
                align_min = min(align_min, fr)
                align_ok &= fr >= 0.02
            g = D("0.5") - gd
            fphi = abs(float(phi_d(t, n, gd + g / 1000, D(str(p)), D(str(q)))))
            fmin = min(fmin, fphi)
            floor_ok &= fphi >= 1e-9
            ncell += 1
        pp = {x: PRE[name][x][2] for x in range(9)}
        print(f"  {name:8s} K = {KS[name]:g}; predicted eta* (p, q) at k = 3, 4, 7, 8: " + ", ".join(pp[x] for x in (3, 4, 7, 8)), flush=True)
    print(f"decimal roots equal hypotheses.md for all {ncell} cells: {'PASS' if ok else 'FAIL'}; float64 root within 1e-12 of decimal root in all cells "
          f"(largest difference {dmax:.1e}): {'PASS' if flt else 'FAIL'}; windows below 1/2 and prediction at least 2% of a grid step from every grid point "
          f"at depths 12-15 (smallest fraction {align_min:.3f}): {'PASS' if align_ok else 'FAIL'}; formula |Phi| at eta* + g/1000 at least 1e-9 in all cells "
          f"(smallest {fmin:.2e}): {'PASS' if floor_ok else 'FAIL'}", flush=True)
    return dict(table=ok, float_root=flt, float_root_maxdiff=dmax, aligned=align_ok, align_min=align_min, floor=floor_ok, floor_min=fmin, ncell=ncell)


def show(b):
    if not b["ok"]:
        return f"{b['rule']} k={b['k']} p={b['p']} q={b['q']}: NO BRACKET after widening"
    rr = "" if b["R_meas"] is None else f"  R measured {b['R_meas']:.6f} predicted {b['R_pred']:.6f}"
    return (f"{b['rule']:8s} p={b['p']:<7g} q={b['q']:<6g} predicted {b['pred']:.12f}  bracket ({b['lo']:.12f}, {b['hi']:.12f}]  "
            f"{'INSIDE' if b['inside'] else 'OUTSIDE'}  widen {b['widen']}{rr}  Phi(lo) {b['lo_phi']:+.3e}  Phi(hi) {b['hi_phi']:+.3e}  "
            f"formula Phi(hi) {b['hi_formula']:+.3e}  state {b['lo_state']}->{b['hi_state']}")


def show_edge(s):
    lines = [f"  edge {s['rule']:8s} {s['edge']}-edge (p={s['p']:g}, q={s['q']:g}): cuts {s['cuts']}, in Z {s['z']}, connections in cm {s['cm_edges']}; census at eta={CENSUS_ETA:g}: "
             f"max |phi| over Z {s['census']['z_max_phi']:.1e} (cause {s['census']['z_max_cause']:.1e}, effect {s['census']['z_max_effect']:.1e}), "
             f"{s['census']['nonz']} cuts outside Z with smallest phi {s['census']['nonz_min_phi']:.3e}"]
    for x in s["sias"]:
        b = x["bypass"]
        lines.append(f"    eta={x['eta']:<5g} short circuit on: null {x['short']['null']} {x['short']['reasons']}; bypassed: phi {b['phi']:+.3e}, cut {b['partition']}, in Z {b['partition_in_z']}")
    return "\n".join(lines)


def hb(edges):
    hb1 = len(edges) == 12 and all((s["cuts"], s["z"]) == EXPECT_CUTS[s["rule"]] for s in edges)
    hb2 = len(edges) == 12 and all(x["short"]["null"] and "NO_STRONG_CONNECTIVITY" in x["short"]["reasons"] and abs(x["short"]["phi"]) < 1e-12 for s in edges for x in s["sias"])
    hb3 = len(edges) == 12 and all(s["census"]["z_max_phi"] < 1e-12 and s["census"]["z_max_cause"] < 1e-12 and s["census"]["z_max_effect"] < 1e-12
                                   and s["census"]["nonz"] == s["cuts"] - s["z"] and s["census"]["nonz_min_phi"] > 1e-9 for s in edges)
    hb4 = len(edges) == 12 and all(not x["bypass"]["null"] and abs(x["bypass"]["phi"]) < 1e-9 and x["bypass"]["partition_in_z"] for s in edges for x in s["sias"])
    return hb1, hb2, hb3, hb4


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--compute", action="store_true")
    ap.add_argument("--jobs", type=int, default=2)
    a = ap.parse_args()
    print(f"pyphi {version('pyphi')}", flush=True)
    fm = formula_part()
    fok = fm["table"] and fm["float_root"] and fm["aligned"] and fm["floor"] and fm["ncell"] == 54
    if a.quick:
        res = [bracket(c) for c in QUICK]
        for b in res:
            print("  quick " + show(b), flush=True)
        ed = [edge_system(("1of2", "p")), edge_system(("1of2", "q"))]
        for s in ed:
            print("  quick" + show_edge(s)[1:], flush=True)
        ok_b = all((s["cuts"], s["z"]) == EXPECT_CUTS["1of2"] and all(x["short"]["null"] and abs(x["bypass"]["phi"]) < 1e-9 and x["bypass"]["partition_in_z"] for x in s["sias"])
                   and s["census"]["z_max_phi"] < 1e-12 and s["census"]["nonz_min_phi"] > 1e-9 for s in ed)
        if not (fok and all(b["ok"] and b["inside"] for b in res) and ok_b):
            raise SystemExit("QUICK CHECK FAILED")
        print("QUICK OK")
        return
    if not a.compute:
        return
    tasks = [(nm, k) for nm in RULES for k in range(9)]
    etasks = [(nm, e) for nm in RULES for e in ("p", "q")]
    with Pool(min(a.jobs, 2)) as pool:
        res = pool.map(bracket, tasks, chunksize=1)
        eres = pool.map(edge_system, etasks, chunksize=1)
    by = {(b["rule"], b["k"]): b for b in res}
    for b in res:
        print(f"  [k={b['k']}] " + show(b), flush=True)
    for s in eres:
        print(show_edge(s), flush=True)
    allok = all(b["ok"] for b in res)
    sl = [by[(nm, k)] for nm in RULES for k in SLOPE]
    ha1 = allok and all(b["inside"] for b in res)
    ha2 = fok
    ha3 = allok and len(sl) == 24 and all(abs(b["R_meas"] / b["R_pred"] - 1) <= 1.5e-3 for b in sl)
    ha4 = allok and all(abs(b["R_meas"] / KS[b["rule"]] - 1) <= (0.04 if b["q"] == 0.499 else 0.006) for b in sl)
    pairs = [(by[(nm, kq)], by[(nm, kq + 1)]) for nm in RULES for kq in (3, 7)]
    ha5 = allok and len(pairs) == 12 and all(abs(b2["R_meas"] / KS[b2["rule"]] - 1) <= abs(b1["R_meas"] / KS[b1["rule"]] - 1) / 3 for b1, b2 in pairs)
    rat = []
    for nm in RULES:
        for kq, kp in ((3, 7), (4, 8)):
            rat.append((nm, by[(nm, kq)]["q"], by[(nm, kp)]["R_meas"] / by[(nm, kq)]["R_meas"], by[(nm, kp)]["R_pred"] / by[(nm, kq)]["R_pred"]))
    ha6 = allok and len(rat) == 12 and all(abs(m - pr) <= 3e-3 for _, _, m, pr in rat)
    n_of = lambda b: len(RULES[b["rule"]][0])  # noqa: E731
    ha7 = allok and all(b["hi_state"] == "1" + "0" * n_of(b) and b["lo_state"] == "0" * (n_of(b) + 1) for b in res)
    ha8 = allok and all(b["hi_phi"] < -TOL and abs(b["hi_phi"] - b["hi_effect_phi"]) <= 1e-6 * abs(b["hi_phi"]) + 1e-14
                        and abs(b["hi_phi"] - b["hi_formula"]) <= 1e-6 * abs(b["hi_formula"]) + 1e-14 for b in res)
    ha9 = allok and all(b["hi_partition"] == by[(b["rule"], 0)]["hi_partition"] and b["hi_cause_phi"] > TOL for b in res)
    h1, h2, h3, h4 = hb(eres)
    print("slope cells: R measured (bracket midpoint), R predicted, K, R/K - 1:", flush=True)
    for b in sl:
        print(f"  {b['rule']:8s} p={b['p']:<7g} q={b['q']:<6g} R measured {b['R_meas']:.6f} predicted {b['R_pred']:.6f} (relative {b['R_meas'] / b['R_pred'] - 1:+.2e})  K {KS[b['rule']]:g}  R/K-1 {b['R_meas'] / KS[b['rule']] - 1:+.5f}", flush=True)
    print("p-dependence: R(p = 0.4999) / R(p = 0.10) at the same q, measured and predicted:", flush=True)
    for nm, q, m, pr in rat:
        print(f"  {nm:8s} q={q:<6g} measured {m:.6f} predicted {pr:.6f} (difference {m - pr:+.1e})", flush=True)
    for nm in RULES:
        print(f"  {nm:8s} cut at (0, 0): {by[(nm, 0)]['hi_partition']}", flush=True)
    bad = [(b["rule"], b["k"]) for b in res if b["hi_partition"] != by[(b["rule"], 0)]["hi_partition"]]
    print(f"cells whose cut differs from (0, 0): {len(bad)} {bad}", flush=True)
    hyp = dict(HA1=ha1, HA2=ha2, HA3=ha3, HA4=ha4, HA5=ha5, HA6=ha6, HA7=ha7, HA8=ha8, HA9=ha9, HB1=h1, HB2=h2, HB3=h3, HB4=h4)
    print("SCORES " + ", ".join(f"{k} {'SUPPORTED' if v else 'REFUTED'}" for k, v in hyp.items()), flush=True)
    out = dict(pyphi=version("pyphi"), hypotheses={k: ("SUPPORTED" if v else "REFUTED") for k, v in hyp.items()}, formula=fm, cells=res, edges=eres)
    (HERE / "results").mkdir(exist_ok=True)
    (HERE / "results" / "results.json").write_text(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
