"""three_noise_onset: hub output noise p, voter-copy noise q and input noise eta together.

Model: dummy_party_noise.run.noisy_tpm(w, quota, eta, q) (input noise eta, voter columns flipped with q), then S's column flipped with p.
Prediction (hypotheses.md): onset = first eta where ii(1) > ii(0), with
  p1 = sum_x t(x) eta^|x| (1-eta)^(n-|x|), f = sum t / 2^n, P1 = p1 (1-p) + (1-p1) p, F = f (1-p) + (1-f) p,
  c(q, n) = log2(2 / (1 + (q/(1-q))^n)),
  ii(1) = (1-q)^n P1 [log2(P1/F) + c],  ii(0) = (1-q)^n (1-P1) [log2((1-P1)/(1-F)) + c];  just above it Phi = (1-q)^n P1 log2(P1/F).
--quick: formula vs the pre-registered table, tpm identities, window alignment check, counts, exact PyPhi brackets for four cells.
--compute --jobs 2: all 63 cells (6 rules x 9-11 cells), scores H1-H11, writes results/results.json.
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
RESOLV = 2e-5
HERE = Path(__file__).parent
CACHE = HERE / "results" / "cache"  # not committed
RULES = {"1of2": ((1, 1), 1), "1of3": ((1, 1, 1), 1), "1of4": ((1,) * 4, 1), "2of4": ((1,) * 4, 2),
         "w211q2": ((2, 1, 1), 2), "w2111q2": ((2, 1, 1, 1), 2)}
RNAMES = tuple(RULES)
# pre-registered cells (hypotheses.md): per rule, (p, q, predicted eta*) in cell order k = 0, 1, 2, ...
# k = 0 control; 1-4 grid; 5-6 p only; 7-8 q only; 9+ cancelling p*(q) or the (0.45, q) no-cancel test
PRE = {
    "1of2": [
        (0, 0, 0.409062235),
        (0.05, 0.1, 0.409374596),
        (0.05, 0.3, 0.422053866),
        (0.1, 0.1, 0.408896968),
        (0.1, 0.3, 0.421651368),
        (0.05, 0, 0.408487207),
        (0.1, 0, 0.408004795),
        (0, 0.1, 0.409944031),
        (0, 0.3, 0.422535285),
        (0.081679, 0.1, 0.409062231),
        (0.45, 0.3, 0.420351034),
    ],
    "1of3": [
        (0, 0, 0.357989281),
        (0.05, 0.1, 0.355091831),
        (0.05, 0.3, 0.362770895),
        (0.1, 0.1, 0.352892008),
        (0.1, 0.3, 0.360669736),
        (0.05, 0, 0.354957954),
        (0.1, 0, 0.352756530),
        (0, 0.1, 0.358121110),
        (0, 0.3, 0.365673603),
        (0.001845, 0.1, 0.357989294),
        (0.195511, 0.3, 0.357989283),
    ],
    "1of4": [
        (0, 0, 0.320830270),
        (0.05, 0.1, 0.313186050),
        (0.05, 0.3, 0.316753749),
        (0.1, 0.1, 0.308643635),
        (0.1, 0.3, 0.312261805),
        (0.05, 0, 0.313170004),
        (0.1, 0, 0.308627374),
        (0, 0.1, 0.320846019),
        (0, 0.3, 0.324343810),
        (0.019387, 0.3, 0.320830275),
    ],
    "2of4": [
        (0, 0, 0.451808471),
        (0.05, 0.1, 0.451660836),
        (0.05, 0.3, 0.452994564),
        (0.1, 0.1, 0.451527804),
        (0.1, 0.3, 0.452865583),
        (0.05, 0, 0.451654807),
        (0.1, 0, 0.451521757),
        (0, 0.1, 0.451814480),
        (0, 0.3, 0.453143571),
        (0.45, 0.3, 0.452419925),
    ],
    "w211q2": [
        (0, 0, 0.459929629),
        (0.05, 0.1, 0.459923086),
        (0.05, 0.3, 0.462552727),
        (0.1, 0.1, 0.459876549),
        (0.1, 0.3, 0.462509742),
        (0.05, 0, 0.459876832),
        (0.1, 0, 0.459830235),
        (0, 0.1, 0.459975815),
        (0, 0.3, 0.462601447),
        (0.043456, 0.1, 0.459929629),
        (0.45, 0.3, 0.462355226),
    ],
    "w2111q2": [
        (0, 0, 0.426717458),
        (0.05, 0.1, 0.426257818),
        (0.05, 0.3, 0.428230265),
        (0.1, 0.1, 0.425864714),
        (0.1, 0.3, 0.427848237),
        (0.05, 0, 0.426248906),
        (0.1, 0, 0.425855753),
        (0, 0.1, 0.426726313),
        (0, 0.3, 0.428685806),
        (0.366054, 0.3, 0.426717458),
    ],
}
QUICK = (("1of2", 2), ("1of3", 10), ("1of2", 10), ("1of2", 0))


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
    while prev < 0.5 - 1e-4:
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
    """Pre-registered asymmetric window whose offsets vary by cell (hypotheses.md, Protocol)."""
    u = (7 * RNAMES.index(name) + 5 * k) % 11
    return pred - (0.0103 + 0.00137 * u), pred + (0.0069 + 0.00113 * u)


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
    d = dict(rule=name, p=p, q=q, eta=e, phi=float(r.phi), cause_phi=float(r.cause.phi), effect_phi=float(r.effect.phi),
             eff_state=spec_state(r.effect), partition=str(r.partition).replace("\n", " "))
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
        lo, hi = max(lo - 0.01, 1e-4), min(hi + 0.01, 0.4999)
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


def kind_of(name, k):
    if k == 0:
        return "control"
    if k <= 4:
        return "grid"
    if k <= 6:
        return "p only"
    if k <= 8:
        return "q only"
    return "cancel" if abs(PRE[name][k][2] - PRE[name][0][2]) < 1e-7 else "nocancel"


def additive(name, p, q):
    cells = {(a, b): v for a, b, v in PRE[name]}
    base = cells[(0.0, 0.0)]
    return base + (cells[(p, 0.0)] - base) + (cells[(0.0, q)] - base)


def formula_part():
    ok, align_min, ncell = True, 1.0, 0
    for name, (w, quota) in RULES.items():
        t, n = table_of(w, quota), len(w)
        for k, (p, q, pre) in enumerate(PRE[name]):
            g = root(t, n, p, q)
            ok &= g is not None and abs(round(g, 9) - pre) < 1e-12
            align_min = min(align_min, grid_distance(*window(name, k, g), g))
            ncell += 1
        print(f"  {name:8s} base {PRE[name][0][2]:.9f}; " + ", ".join(f"(p={p:g},q={q:g}) {kind_of(name, k)} {v:.9f}"
              for k, (p, q, v) in enumerate(PRE[name]) if k >= 9), flush=True)
    ident = all(np.array_equal(tpm_of(nm, 0.2, 0.0, 0.0), input_tpm(table_of(*RULES[nm]), len(RULES[nm][0]), 0.2)) for nm in RULES)
    indep = True
    for nm in RULES:
        for p, q in ((0.1, 0.0), (0.0, 0.3), (0.1, 0.3)):
            a, b = tpm_of(nm, 0.2, p, q), tpm_of(nm, 0.2, p, 0.0)
            c = tpm_of(nm, 0.2, 0.0, q)
            indep &= np.array_equal(a[:, 0], b[:, 0]) and np.array_equal(a[:, 1:], c[:, 1:])
    aligned = align_min >= 1e-7
    grid = [(nm, k) for nm in RULES for k in range(1, 5)]
    nshift = sum(abs(PRE[nm][k][2] - PRE[nm][0][2]) >= RESOLV for nm, k in grid)
    nadd = sum(abs(PRE[nm][k][2] - additive(nm, PRE[nm][k][0], PRE[nm][k][1])) >= RESOLV for nm, k in grid)
    ncan = sum(kind_of(nm, k) == "cancel" for nm in RULES for k in range(9, len(PRE[nm])))
    nno = sum(kind_of(nm, k) == "nocancel" for nm in RULES for k in range(9, len(PRE[nm])))
    counts = (ncell, nshift, nadd, ncan, nno) == (63, 23, 7, 6, 3)
    print(f"formula table equals hypotheses.md for all {ncell} cells: {'PASS' if ok else 'FAIL'}; p = q = 0 tpm equals input_tpm: "
          f"{'PASS' if ident else 'FAIL'}; hub column independent of q and voter columns independent of p: {'PASS' if indep else 'FAIL'}; "
          f"prediction at least 1e-7 from every depth-12 bisection grid point of its window: {'PASS' if aligned else 'FAIL'}; "
          f"resolvable grid shifts {nshift} (pre-registered 23), additive-resolvable cells {nadd} (7), cancel cells {ncan} (6), no-cancel cells {nno} (3): "
          f"{'PASS' if counts else 'FAIL'}", flush=True)
    return ok and ident and indep and aligned and counts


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
    fok = formula_part()
    if a.quick:
        res = [bracket(c) for c in QUICK]
        for b in res:
            print("  quick " + show(b), flush=True)
        if not (fok and all(b["ok"] and b["inside"] for b in res)):
            raise SystemExit("QUICK CHECK FAILED")
        print("QUICK OK")
        return
    if not a.compute:
        return
    tasks = [(nm, k) for nm in RULES for k in range(len(PRE[nm]))]
    with Pool(min(a.jobs, 2)) as pool:
        res = pool.map(bracket, tasks, chunksize=1)
    by = {(b["rule"], b["k"]): b for b in res}
    for b in res:
        print(f"  [{kind_of(b['rule'], b['k'])}] " + show(b), flush=True)
    allok = all(b["ok"] for b in res)
    kinds = {key: kind_of(*key) for key in by}
    sel = lambda kind: [by[key] for key in by if kinds[key] == kind]  # noqa: E731
    base = lambda b: by[(b["rule"], 0)]  # noqa: E731
    h1 = allok and all(b["inside"] for b in sel("grid"))
    h2 = allok and all(b["inside"] for b in sel("control")) and fok
    add_cells = [b for b in sel("grid") if abs(b["pred"] - additive(b["rule"], b["p"], b["q"])) >= RESOLV]
    h3 = allok and len(add_cells) == 7 and all(not (b["lo"] < additive(b["rule"], b["p"], b["q"]) <= b["hi"]) for b in add_cells)
    sh_cells = [b for b in sel("grid") if abs(b["pred"] - PRE[b["rule"]][0][2]) >= RESOLV]
    h4 = allok and len(sh_cells) == 23 and all((b["lo"] >= base(b)["hi"]) if b["pred"] > PRE[b["rule"]][0][2] else (b["hi"] <= base(b)["lo"]) for b in sh_cells)
    h5 = allok and all(b["inside"] for b in sel("p only") + sel("q only"))
    can = sel("cancel")
    h6 = allok and len(can) == 6 and all(base(b)["pred"] - 1e-7 <= b["pred"] <= base(b)["pred"] + 1e-7 and b["lo"] < base(b)["pred"] <= b["hi"] for b in can)
    nc = sel("nocancel")
    h7 = allok and len(nc) == 3 and all(b["inside"] and b["lo"] >= base(b)["hi"] for b in nc)
    n_of = lambda b: len(RULES[b["rule"]][0])  # noqa: E731
    h8 = allok and all(b["hi_state"] == "1" + "0" * n_of(b) and b["lo_state"] == "0" * (n_of(b) + 1) for b in res)
    h9 = allok and all(b["hi_phi"] < -TOL and abs(b["hi_phi"] - b["hi_effect_phi"]) < TOL and abs(b["hi_phi"] - b["hi_formula"]) < 1e-6 for b in res)
    h10 = allok and all(b["hi_partition"] == base(b)["hi_partition"] for b in res)
    h11 = allok and all(b["hi_cause_phi"] > TOL for b in res)
    print(f"grid cells with |joint shift| >= 2e-5: {len(sh_cells)}; additive-resolvable: {len(add_cells)}; cancel cells {len(can)}; no-cancel cells {len(nc)}", flush=True)
    print("grid: measured bracket midpoint minus (0, 0) midpoint, predicted joint shift, additive shift:", flush=True)
    for nm in RULES:
        for k in range(1, 5):
            b = by[(nm, k)]
            print(f"  {nm:8s} p={b['p']:<5g} q={b['q']:<4g} measured {b['mid'] - base(b)['mid']:+.3e}  joint {b['pred'] - PRE[nm][0][2]:+.3e}  "
                  f"additive {additive(nm, b['p'], b['q']) - PRE[nm][0][2]:+.3e}", flush=True)
    print("cancel cells: bracket and the (0, 0) prediction:", flush=True)
    for b in can:
        print(f"  {b['rule']:8s} q={b['q']:<4g} p*={b['p']:<9g} bracket ({b['lo']:.9f}, {b['hi']:.9f}] contains eta*(0,0) = {base(b)['pred']:.9f}: "
              f"{'yes' if b['lo'] < base(b)['pred'] <= b['hi'] else 'NO'}", flush=True)
    for nm in RULES:
        print(f"  {nm:8s} cut at (0, 0): {by[(nm, 0)]['hi_partition']}", flush=True)
    bad = [(b["rule"], b["k"]) for b in res if b["hi_partition"] != base(b)["hi_partition"]]
    print(f"cells whose cut differs from (0, 0): {len(bad)} {bad}", flush=True)
    hyp = dict(H1=h1, H2=h2, H3=h3, H4=h4, H5=h5, H6=h6, H7=h7, H8=h8, H9=h9, H10=h10, H11=h11)
    print("SCORES " + ", ".join(f"{k} {'SUPPORTED' if v else 'REFUTED'}" for k, v in hyp.items()), flush=True)
    out = dict(pyphi=version("pyphi"), hypotheses={k: ("SUPPORTED" if v else "REFUTED") for k, v in hyp.items()},
               formula_ok=fok, cells=res)
    (HERE / "results").mkdir(exist_ok=True)
    (HERE / "results" / "results.json").write_text(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
