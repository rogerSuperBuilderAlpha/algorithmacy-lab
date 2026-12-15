"""f_half_rules: rules with f < 1/2 and f = 1/2 at state 0...0: is there an onset, where, and what replaces the slope law.

Model as in noise_boundary (#1498): table t for the hub, input noise eta, voter-copy noise q, hub output noise p.
p1(eta) = sum_x t(x) eta^|x| (1-eta)^(n-|x|), f = mean of t, P1 = p1 (1-p) + (1-p1) p, F = f (1-p) + (1-f) p,
c(q, n) = log2(2 / (1 + (q/(1-q))^n)); ii(1) = (1-q)^n P1 [log2(P1/F) + c], ii(0) = (1-q)^n (1-P1) [log2((1-P1)/(1-F)) + c].
Specified effect state 10...0 when ii(1) > ii(0), else 0...0. Predicted Phi = (1-q)^n P1 log2(P1/F) or (1-q)^n (1-P1) log2((1-P1)/(1-F)).
Every evaluated system reports sia Phi and the minimum over all system partitions (evaluate_partition), because sia stops at the first cut with phi <= 0.
--quick: formula checks and a few PyPhi points. --compute --jobs 2: 162 grid points, 25 brackets, sign probes, 54 edge values; scores H1-H10; writes results/results.json.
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
from pyphi import new_big_phi  # noqa: E402
from pyphi.partition import system_partitions  # noqa: E402

from org_frontier.probes.weighted_quorum.input_noise.probe_input_noise import input_tpm  # noqa: E402

getcontext().prec = 50
LN2 = D(2).ln()
TOL = 1e-9
WIDTH = 1e-5
CLIP = 0.4999
HERE = Path(__file__).parent
CACHE = HERE / "results" / "cache"  # not committed
RULES = {
    "3of4": (0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 1, 0, 1, 1, 1),
    "4of4": (0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1),
    "2of2": (0, 0, 0, 1),
    "2of3": (0, 0, 0, 1, 0, 1, 1, 1),
    "parity3": (0, 1, 1, 0, 1, 0, 0, 1),
    "NOR2": (1, 0, 0, 0),
    "NOR3": (1, 0, 0, 0, 0, 0, 0, 0),
    "exactly1of3": (0, 1, 1, 0, 1, 0, 0, 0),
    "exactly1of3_or_111": (0, 1, 1, 0, 1, 0, 1, 0),
}
RNAMES = tuple(RULES)
CLASS_A = ("3of4", "4of4", "2of2", "2of3", "parity3")
KS = {"NOR2": 1.0, "NOR3": 3.0}
CELLS5 = ((0.0, 0.0), (0.1, 0.2), (0.45, 0.45), (0.1, 0.49), (0.1, 0.499))
GRID_ETAS = (0.05, 0.15, 0.25, 0.35, 0.45, 0.49)
GRID_CELLS = ((0.0, 0.0), (0.1, 0.2), (0.45, 0.45))
EDGE_ETAS = (0.1, 0.3, 0.45)
PHI_ZERO_E1 = 0.190983005625  # (3 - sqrt5)/4, first Phi sign change of exactly1of3
FIXED_D = 0.292893218813  # 1 - 1/sqrt2, state crossing of exactly1of3_or_111
# pre-registered state crossings (hypotheses.md): (rule, p, q) -> list of (root, direction)
CROSS = {
    ("NOR2", 0.0, 0.0): [("0.409062234927", "down")], ("NOR2", 0.1, 0.2): [("0.412555465834", "down")],
    ("NOR2", 0.45, 0.45): [("0.463110874770", "down")], ("NOR2", 0.1, 0.49): [("0.490687000030", "down")],
    ("NOR2", 0.1, 0.499): [("0.499007326210", "down")],
    ("NOR3", 0.0, 0.0): [("0.357989281023", "down")], ("NOR3", 0.1, 0.2): [("0.354304558408", "down")],
    ("NOR3", 0.45, 0.45): [("0.413748994385", "down")], ("NOR3", 0.1, 0.49): [("0.474224841466", "down")],
    ("NOR3", 0.1, 0.499): [("0.497049137242", "down")],
    ("exactly1of3", 0.0, 0.0): [("0.257386359303", "up"), ("0.415565055928", "down")],
    ("exactly1of3", 0.1, 0.2): [("0.256308920011", "up"), ("0.416831009290", "down")],
    ("exactly1of3", 0.45, 0.45): [("0.218703755443", "up"), ("0.463061574362", "down")],
    ("exactly1of3", 0.1, 0.49): [("0.197800938736", "up"), ("0.490664358878", "down")],
    ("exactly1of3", 0.1, 0.499): [("0.191702199874", "up"), ("0.499007073295", "down")],
    ("exactly1of3_or_111", 0.0, 0.0): [("0.292893218813", "up")], ("exactly1of3_or_111", 0.1, 0.2): [("0.292893218813", "up")],
    ("exactly1of3_or_111", 0.45, 0.45): [("0.292893218813", "up")], ("exactly1of3_or_111", 0.1, 0.49): [("0.292893218813", "up")],
    ("exactly1of3_or_111", 0.1, 0.499): [("0.292893218813", "up")],
}


def lg(x):
    return x.ln() / LN2


def n_of(name):
    return int(math.log2(len(RULES[name])))


def p1d(t, n, e):
    return sum(D(t[x]) * e ** bin(x).count("1") * (1 - e) ** (n - bin(x).count("1")) for x in range(2 ** n))


def parts(name, e, p, q):
    t, n = RULES[name], n_of(name)
    e, p, q = D(str(e)) if not isinstance(e, D) else e, D(str(p)), D(str(q))
    a, f = p1d(t, n, e), D(sum(t)) / D(2 ** n)
    big_p, big_f = a * (1 - p) + (1 - a) * p, f * (1 - p) + (1 - f) * p
    c = lg(D(2) / (1 + (q / (1 - q)) ** n)) if q > 0 else D(1)
    ii = lambda x, u: x * (lg(x / u) + c) if x > 0 else D(0)  # noqa: E731
    return ii(big_p, big_f), ii(1 - big_p, 1 - big_f), big_p, big_f, (1 - q) ** n


def gap(name, e, p, q):
    i1, i0 = parts(name, e, p, q)[:2]
    return i1 - i0


def phi_pred(name, e, p, q):
    i1, i0, big_p, big_f, s = parts(name, e, p, q)
    if i1 > i0:
        return float(s * big_p * lg(big_p / big_f)), "1"
    return float(s * (1 - big_p) * lg((1 - big_p) / (1 - big_f))), "0"


def crossings(name, p, q):
    """Roots of gap in (0, 1/2) with direction, by scan (step 1/20000) and bisection."""
    pts = [D(i) / D(20000) for i in range(1, 10000)]
    out, pe = [], D("1e-7")
    pv = gap(name, pe, p, q) > 0
    for x in pts:
        s = gap(name, x, p, q) > 0
        if s != pv:
            a, b = pe, x
            for _ in range(160):
                m = (a + b) / 2
                if (gap(name, m, p, q) > 0) == pv:
                    a = m
                else:
                    b = m
            out.append((b, "up" if s else "down"))
        pv, pe = s, x
    return out


def window(r, k, pred):
    u = (7 * r + 5 * k) % 11
    return max(pred - (0.0103 + 0.00137 * u), 1e-4), min(pred + (0.0069 + 0.00113 * u), CLIP), u


def grid_distance(lo, hi, pred, depth=12):
    step = (hi - lo) / 2 ** depth
    x = (pred - lo) / step
    return abs(x - round(x)) * step


def tpm_of(name, e, p, q):
    tpm = input_tpm(tuple(RULES[name]), n_of(name), e)
    tpm[:, 1:] = tpm[:, 1:] * (1 - q) + (1 - tpm[:, 1:]) * q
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


def evaluate(name, p, q, e, cuts=True):
    f = CACHE / f"{name}_{p!r}_{q!r}_{e!r}_{int(cuts)}.json"
    if f.exists():
        return json.loads(f.read_text())
    n = n_of(name)
    tpm = tpm_of(name, e, p, q)
    sub = pyphi.Subsystem(pyphi.Network(tpm, cm=cm_numeric(tpm)), (0,) * (n + 1), nodes=tuple(range(n + 1)))
    r = new_big_phi.sia(sub)
    if r.cause is None or r.effect is None:
        d = dict(sia_phi=float(r.phi), eff_state="", sia_cut="null SIA", null=True)
    else:
        d = dict(sia_phi=float(r.phi), eff_state=spec_state(r.effect), sia_cut=str(r.partition).replace("\n", " "), null=False)
    if cuts:
        ss = new_big_phi.system_intrinsic_information(sub)
        best, best_cut, cnt, n_nonpos = None, "", 0, 0
        for pt in system_partitions(sub.node_indices, node_labels=sub.node_labels, partition_scheme="SET_UNI/BI"):
            s = new_big_phi.evaluate_partition(pt, sub, ss)
            k = (float(s.normalized_phi), -float(s.phi))
            if float(s.phi) <= TOL:
                n_nonpos += 1
            if best is None or k < best[0]:
                best, best_cut = (k, float(s.phi)), str(pt).replace("\n", " ")
            cnt += 1
        d.update(min_phi=best[1], min_cut=best_cut, n_cuts=cnt, n_nonpositive=n_nonpos)
    CACHE.mkdir(parents=True, exist_ok=True)
    f.write_text(json.dumps(d))
    return d


def side_of_state(name, st):
    n = n_of(name)
    if st == "0" * (n + 1):
        return "0"
    if st == "1" + "0" * n:
        return "1"
    return "?"


def grid_task(task):
    name, p, q, e = task
    d = evaluate(name, p, q, e, True)
    pp, side = phi_pred(name, p=p, q=q, e=e)
    return dict(rule=name, p=p, q=q, eta=e, pred=pp, pred_side=side, **d, side=side_of_state(name, d["eff_state"]))


def bracket_task(task):
    name, ci, j = task
    p, q = CELLS5[ci]
    pred_s, direction = CROSS[(name, p, q)][j]
    pred = float(pred_s)
    r = RNAMES.index(name)
    k = 2 * ci + j
    lo, hi, u = window(r, k, pred)
    want_lo = "1" if direction == "down" else "0"  # state before the crossing
    widen = 0
    while True:
        dl, dh = evaluate(name, p, q, lo, False), evaluate(name, p, q, hi, False)
        if side_of_state(name, dl["eff_state"]) == want_lo and side_of_state(name, dh["eff_state"]) != want_lo:
            break
        widen += 1
        if widen > 5:
            return dict(rule=name, ci=ci, j=j, p=p, q=q, pred=pred, direction=direction, ok=False, widen=widen)
        lo, hi = max(lo - 0.01, 1e-4), min(hi + 0.01, CLIP)
    while hi - lo > WIDTH:
        m = (lo + hi) / 2
        if side_of_state(name, evaluate(name, p, q, m, False)["eff_state"]) == want_lo:
            lo = m
        else:
            hi = m
    dl, dh = evaluate(name, p, q, lo, True), evaluate(name, p, q, hi, True)
    mid = (lo + hi) / 2
    return dict(rule=name, ci=ci, j=j, p=p, q=q, pred=pred, direction=direction, ok=True, widen=widen, lo=lo, hi=hi, mid=mid,
                inside=bool(lo < pred <= hi), lo_side=side_of_state(name, dl["eff_state"]), hi_side=side_of_state(name, dh["eff_state"]),
                lo_sia=dl["sia_phi"], hi_sia=dh["sia_phi"], lo_min=dl["min_phi"], hi_min=dh["min_phi"],
                R_meas=(0.5 - mid) / (0.5 - q) if q > 0 else None, R_pred=(0.5 - pred) / (0.5 - q) if q > 0 else None,
                lo_pred=phi_pred(name, lo, p, q)[0], hi_pred=phi_pred(name, hi, p, q)[0])


def probe_task(task):
    p, q, e, tag = task
    name = "exactly1of3"
    d = evaluate(name, p, q, e, True)
    pp, side = phi_pred(name, e, p, q)
    return dict(rule=name, p=p, q=q, eta=e, tag=tag, pred=pp, pred_side=side, side=side_of_state(name, d["eff_state"]), **d)


def edge_task(task):
    name, p, q, e = task
    d = evaluate(name, p, q, e, False)
    return dict(rule=name, p=p, q=q, eta=e, sia_phi=d["sia_phi"], null=d["null"])


def formula_part():
    hyp = (HERE / "hypotheses.md").read_text()
    ok_roots, n_roots = True, 0
    for name in RNAMES:
        for (p, q) in CELLS5:
            rs = crossings(name, p, q)
            exp = CROSS.get((name, p, q), [])
            n_roots += len(rs)
            ok_roots &= len(rs) == len(exp) and all(f"{r:.12f}" == e and d == dd for (r, d), (e, dd) in zip(rs, exp))
    ok_grid, n_grid, mn = True, 0, 1.0
    for name in RNAMES:
        for (p, q) in GRID_CELLS:
            for e in GRID_ETAS:
                pp, side = phi_pred(name, e, p, q)
                row = f"| {name} | {p:g} | {q:g} | {e:g} | {pp:+.6e} | {'10…0' if side == '1' else '0…0'} |"
                ok_grid &= row in hyp
                mn = min(mn, abs(pp))
                n_grid += 1
    align, n_br = 1.0, 0
    for (name, p, q), lst in CROSS.items():
        ci = CELLS5.index((p, q))
        for j, (pred_s, _) in enumerate(lst):
            pred = float(pred_s)
            lo, hi, u = window(RNAMES.index(name), 2 * ci + j, pred)
            align = min(align, grid_distance(lo, hi, pred))
            n_br += 1
    aligned = align >= 1e-7
    print(f"decimal state crossings equal hypotheses.md ({n_roots} crossings, class-a rules have none): {'PASS' if ok_roots else 'FAIL'}; "
          f"grid predictions equal hypotheses.md for all {n_grid} points (smallest |predicted Phi| {mn:.2e}): {'PASS' if ok_grid else 'FAIL'}; "
          f"{n_br} brackets, prediction at least 1e-7 from every depth-12 grid point (smallest {align:.2e}): {'PASS' if aligned else 'FAIL'}", flush=True)
    return dict(roots=ok_roots, grid=ok_grid, aligned=aligned, n_roots=n_roots, n_grid=n_grid, n_br=n_br)


def close(a, b):
    return abs(a - b) <= 1e-6 * abs(b) + 1e-9


def show_grid(g):
    return (f"{g['rule']:20s} p={g['p']:<5g} q={g['q']:<5g} eta={g['eta']:<5g} predicted {g['pred']:+.6e} ({'10..0' if g['pred_side'] == '1' else '0..0'})  "
            f"sia {g['sia_phi']:+.6e}  all-cuts min {g['min_phi']:+.6e}  state {g['eff_state']}  cuts {g['n_cuts']}")


def show_br(b):
    if not b["ok"]:
        return f"{b['rule']} ci={b['ci']} j={b['j']}: NO BRACKET"
    rr = "" if b["R_meas"] is None else f"  R {b['R_meas']:.5f} (pred {b['R_pred']:.5f})"
    return (f"{b['rule']:20s} p={b['p']:<5g} q={b['q']:<6g} crossing {b['j']} ({b['direction']}) predicted {b['pred']:.12f}  bracket ({b['lo']:.9f}, {b['hi']:.9f}]  "
            f"{'INSIDE' if b['inside'] else 'OUTSIDE'}  state {b['lo_side']}->{b['hi_side']}  sia {b['lo_sia']:+.4e}/{b['hi_sia']:+.4e}  "
            f"all-cuts min {b['lo_min']:+.4e}/{b['hi_min']:+.4e}{rr}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--compute", action="store_true")
    ap.add_argument("--jobs", type=int, default=2)
    a = ap.parse_args()
    print(f"pyphi {version('pyphi')}", flush=True)
    fm = formula_part()
    fok = fm["roots"] and fm["grid"] and fm["aligned"] and fm["n_grid"] == 162 and fm["n_br"] == 25
    if a.quick:
        gs = [grid_task(t) for t in (("3of4", 0.1, 0.2, 0.25), ("NOR2", 0.1, 0.2, 0.15), ("exactly1of3", 0.1, 0.2, 0.25), ("parity3", 0.45, 0.45, 0.49))]
        for g in gs:
            print("  quick " + show_grid(g), flush=True)
        bs = [bracket_task(("NOR2", 1, 0)), bracket_task(("exactly1of3_or_111", 1, 0))]
        for b in bs:
            print("  quick " + show_br(b), flush=True)
        # Smoke test only: formula checks, brackets and state sides. Agreement of Phi with the prediction is scored by H3 in --compute, not gated here.
        ok = fok and all(g["side"] == g["pred_side"] for g in gs) and all(b["ok"] and b["inside"] for b in bs)
        if not ok:
            raise SystemExit("QUICK CHECK FAILED")
        print("QUICK OK")
        return
    if not a.compute:
        return
    gtasks = [(nm, p, q, e) for nm in RNAMES for (p, q) in GRID_CELLS for e in GRID_ETAS]
    btasks = [(nm, CELLS5.index((p, q)), j) for (nm, p, q), lst in CROSS.items() for j in range(len(lst))]
    ptasks = [(p, q, PHI_ZERO_E1 + d, tag) for (p, q) in CELLS5 for d, tag in ((-0.01, "below"), (0.01, "above"))]
    etasks = [(nm, p, q, e) for nm in RNAMES for (p, q) in ((0.5, 0.2), (0.1, 0.5)) for e in EDGE_ETAS]
    with Pool(min(a.jobs, 2)) as pool:
        grid = pool.map(grid_task, gtasks, chunksize=1)
        brs = pool.map(bracket_task, btasks, chunksize=1)
        probes = pool.map(probe_task, ptasks, chunksize=1)
        edges = pool.map(edge_task, etasks, chunksize=1)
    for g in grid:
        print("  " + show_grid(g), flush=True)
    for b in brs:
        print("  " + show_br(b), flush=True)
    for s in probes:
        print(f"  probe exactly1of3 p={s['p']:g} q={s['q']:g} eta={s['eta']:.12f} ({s['tag']} 0.190983005625) predicted {s['pred']:+.4e} ({s['pred_side']})  "
              f"sia {s['sia_phi']:+.4e}  all-cuts min {s['min_phi']:+.4e}  state {s['eff_state']}", flush=True)
    for e in edges:
        print(f"  edge {e['rule']:20s} p={e['p']:<4g} q={e['q']:<4g} eta={e['eta']:<5g} sia Phi {e['sia_phi']:+.3e} null {e['null']}", flush=True)

    allb = all(b["ok"] for b in brs)
    h1 = fok
    ga = [g for g in grid if g["rule"] in CLASS_A]
    h2 = len(ga) == 90 and all(g["sia_phi"] > TOL and g["min_phi"] > TOL and g["side"] == "0" for g in ga)
    h3 = len(grid) == 162 and all(close(g["sia_phi"], g["pred"]) and close(g["min_phi"], g["pred"]) and g["side"] == g["pred_side"] for g in grid)
    bb = [b for b in brs if b["rule"] in ("NOR2", "NOR3")]
    h4 = allb and len(bb) == 10 and all(b["inside"] and b["lo_side"] == "1" and b["hi_side"] == "0" and b["lo_sia"] > TOL and b["lo_min"] > TOL
                                        and b["hi_sia"] < -TOL and b["hi_min"] < -TOL for b in bb)
    slope = []
    for b in brs:
        if b["q"] in (0.49, 0.499) and (b["rule"] in ("NOR2", "NOR3") or (b["rule"] == "exactly1of3" and b["j"] == 1)):
            slope.append(b)
    h5a = allb and len(slope) == 6 and all(abs(b["R_meas"] / b["R_pred"] - 1) <= 1.5e-3 for b in slope)
    h5b = allb and all(abs(b["R_meas"] / KS[b["rule"]] - 1) <= (0.07 if b["q"] == 0.49 else 0.008) for b in slope if b["rule"] in KS)
    h5 = h5a and h5b
    ex = [b for b in brs if b["rule"] == "exactly1of3"]
    firsts = sorted([b for b in ex if b["j"] == 0], key=lambda b: b["ci"])
    h6 = allb and len(ex) == 10 and all(b["inside"] for b in ex) and all(b["lo_side"] == "0" and b["hi_side"] == "1" for b in ex if b["j"] == 0) \
        and all(b["lo_side"] == "1" and b["hi_side"] == "0" for b in ex if b["j"] == 1) \
        and all(firsts[i + 1]["mid"] < firsts[i]["mid"] for i in range(len(firsts) - 1)) and all(b["lo"] > PHI_ZERO_E1 for b in firsts)
    pr_ok = []
    for s in probes:
        if s["tag"] == "below":
            pr_ok.append(s["side"] == "0" and s["sia_phi"] > TOL and s["min_phi"] > TOL)
        else:
            pr_ok.append(s["side"] == "0" and s["sia_phi"] < -TOL and s["min_phi"] < -TOL)
    h7 = len(probes) == 10 and all(pr_ok)
    dd = [b for b in brs if b["rule"] == "exactly1of3_or_111"]
    h8 = allb and len(dd) == 5 and all(b["inside"] and b["lo_side"] == "0" and b["hi_side"] == "1" and b["lo_sia"] > TOL and b["hi_sia"] > TOL
                                       and b["lo_min"] > TOL and b["hi_min"] > TOL for b in dd)
    h9 = len(edges) == 54 and all(abs(e["sia_phi"]) < TOL for e in edges)
    pairs = [(g["sia_phi"], g["min_phi"]) for g in grid] + [(b[x], b[y]) for b in brs if b["ok"] for x, y in (("lo_sia", "lo_min"), ("hi_sia", "hi_min"))] \
        + [(s["sia_phi"], s["min_phi"]) for s in probes]
    h10 = all(abs(x - y) < TOL for x, y in pairs)
    diff = [(x, y) for x, y in pairs if abs(x - y) >= TOL]
    print("slope comparisons: rule, crossing, q, R measured, R predicted:", flush=True)
    for b in slope:
        print(f"  {b['rule']:20s} crossing {b['j']} q={b['q']:<6g} R measured {b['R_meas']:.5f} predicted {b['R_pred']:.5f} (relative {b['R_meas'] / b['R_pred'] - 1:+.1e})"
              + (f"  R/K-1 {b['R_meas'] / KS[b['rule']] - 1:+.5f}" if b["rule"] in KS else ""), flush=True)
    print(f"points where all-cuts minimum differs from sia Phi by 1e-9 or more: {len(diff)} of {len(pairs)}", flush=True)
    for x, y in diff[:40]:
        print(f"  DIFF sia {x:+.6e} all-cuts min {y:+.6e}", flush=True)
    mism = [g for g in grid if not (close(g["sia_phi"], g["pred"]) and close(g["min_phi"], g["pred"]) and g["side"] == g["pred_side"])]
    print(f"grid points failing H3: {len(mism)}", flush=True)
    for g in mism:
        print("  MISS " + show_grid(g), flush=True)
    neg = [g for g in grid if g["min_phi"] < -TOL]
    print(f"grid points with negative all-cuts minimum: {len(neg)}; of these, specified state 0..0: {sum(g['side'] == '0' for g in neg)}", flush=True)
    hyp = dict(H1=h1, H2=h2, H3=h3, H4=h4, H5=h5, H6=h6, H7=h7, H8=h8, H9=h9, H10=h10)
    print("SCORES " + ", ".join(f"{k} {'SUPPORTED' if v else 'REFUTED'}" for k, v in hyp.items()), flush=True)
    out = dict(pyphi=version("pyphi"), hypotheses={k: ("SUPPORTED" if v else "REFUTED") for k, v in hyp.items()}, formula=fm,
               grid=grid, brackets=brs, probes=probes, edges=edges)
    (HERE / "results").mkdir(exist_ok=True)
    (HERE / "results" / "results.json").write_text(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
