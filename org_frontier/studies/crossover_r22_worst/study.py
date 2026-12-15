"""crossover_r22_worst: where the log-[2/2] formula for the crossover is worst, over every crossover of S55 and 4-vs-5 pairs with eta from 0.495 down to 0.10.

python -m org_frontier.studies.crossover_r22_worst.study --jobs 2 --write   # full run
python -m org_frontier.studies.crossover_r22_worst.study --quick            # CI check
Hypotheses fixed in hypotheses.md (commit b9ffef24) before any code ran on these pairs. expand.py and pairs.py make no PyPhi call; PyPhi (lib.py, nhl.py copied from crossover_resum) is used for the TPM check,
Subsystem, intrinsic information, evaluate_partition (every partition) and sia, with no patch.
"""

import argparse
import collections
import json
import math
from multiprocessing import Pool
from pathlib import Path

import numpy as np

from org_frontier.studies.crossover_r22_worst import expand as X
from org_frontier.studies.crossover_r22_worst import lib, nhl
from org_frontier.studies.crossover_r22_worst import pairs as P
from org_frontier.studies.crossover_r22_worst import rules as R
from org_frontier.studies.crossover_r22_worst.cuts import Num, ordered_cuts
from org_frontier.studies.crossover_r22_worst.derive import TOL, cond, specs
from org_frontier.studies.crossover_r22_worst.lib import DL, OTHER, cutpt, eps_inf, fam_ev, fam_g, has_dummy, kappa_closed_G, lone_x, pyphi_order, roots_t

RULES = lib.RULES
HERE = Path(__file__).parent
TOL_E = 0.002
POLE = 0.03
HI = 0.62
CANCEL = 1e-4
ORDER = 11


def eta_of(de):
    return None if de is None else (1 - de) / 2


def form_root(plA, nA, plB, nB, form, hi=HI):
    f = lambda de: X.G_form(plB, nB, de, form) - X.G_form(plA, nA, de, form)
    pd, pv = 0.0005, f(0.0005)
    k = 2
    while 0.0005 * k <= hi:
        de = 0.0005 * k
        v = f(de)
        if pv * v < 0:
            lo, h = pd, de
            for _ in range(60):
                m = (lo + h) / 2
                if f(lo) * f(m) <= 0:
                    h = m
                else:
                    lo = m
            return (lo + h) / 2
        pd, pv = de, v
        k += 1
    return None


def zeros_poles(a, L, M):
    """Real roots in (0, 0.8] of the numerator and of the denominator of the Pade [L/M] of a."""
    p, b = X.pade(a, L, M)
    rr = lambda c: sorted(float(z.real) for z in np.roots(c[::-1]) if abs(z.imag) < 1e-9 and 0 < z.real <= 0.8)
    return rr(p), rr(b)


TAUS = ()
W2LO = 0.10
WIN = 0.06


def eta_of(de):
    return None if de is None else (1 - de) / 2


def pairsU():
    out = P.unnested_pairs(4, 5)
    return sorted(out)


def pairs55():
    out = []
    UA = sorted(P.universe(5))
    for ma in UA:
        na = P.register(5, ma)
        for mb in UA:
            if mb <= ma:
                continue
            nb = P.register(5, mb)
            for ia in R.swap_classes(5, ma):
                for ib in R.swap_classes(5, mb):
                    out.append((na, nb, ia, ib))
    return sorted(out)


def build_sets(quick, stride):
    f55, f45 = pairs55(), pairsU()
    L = [p for i, p in enumerate(f55) if i % (2 * stride) == 0] + [p for i, p in enumerate(f45) if i % stride == 0]
    return f55, f45, (L[::40] if quick else L)


def safe(f, de):
    try:
        v = f(de)
    except (ZeroDivisionError, ValueError, OverflowError):
        return None
    return v if v == v and abs(v) < 1e300 else None


def near_root(f, dc):
    """The root of f nearest to dc among sign changes of f on delta in dc +- WIN (step 0.0005); poles (|f| grows at the bracket) are not roots."""
    lo_, hi_ = max(0.0005, dc - WIN), min(0.8, dc + WIN)
    k = 0
    xs = []
    while lo_ + 0.0005 * k <= hi_:
        xs.append(lo_ + 0.0005 * k)
        k += 1
    vs = [safe(f, x) for x in xs]
    roots = []
    for i in range(len(xs) - 1):
        a, b = vs[i], vs[i + 1]
        if a == 0:  # the form difference is exactly zero at a grid point
            roots.append(xs[i])
            continue
        if a is None or b is None or a * b > 0:
            continue
        if b == 0:
            continue  # taken as the left end of the next interval
        lo, hi, vl = xs[i], xs[i + 1], a
        for _ in range(60):
            m = (lo + hi) / 2
            vm = safe(f, m)
            if vm is None:
                break
            if vl * vm <= 0:
                hi = m
            else:
                lo, vl = m, vm
        m = (lo + hi) / 2
        vm = safe(f, m)
        if vm is not None and abs(vm) <= 1e-3 * max(abs(a), abs(b)):
            roots.append(m)
    if vs and vs[-1] == 0:
        roots.append(xs[-1])
    return min(roots, key=lambda r: abs(r - dc)) if roots else None


def scan(task):
    """One (pair, hub): every crossover of the exact grid (eta 0.495 down to 0.10) with the R22 root nearest to it."""
    na, nb, ia, ib, s0 = task
    (wa, qa), (wb, qb) = RULES[na], RULES[nb]
    nA, nB = len(wa), len(wb)
    pr = (na, nb, 0, ia, ib)
    xa, xb = lone_x(nA, ia, 0), lone_x(nB, ib, 0)
    plA, plB = X.polys(wa, qa, s0, xa, ia, 1), X.polys(wb, qb, s0, xb, ib, 1)
    f22 = lambda de: X.G_form(plB, nB, de, "p22") - X.G_form(plA, nA, de, "p22")
    brackets, prev, vmax = [], None, 0.0
    for k in range(80):
        eta = 0.495 - 0.005 * k
        p = P.G_pair_at(pr, s0, eta)
        if p is None:
            prev = None
            continue
        v = p[1] - p[0]
        vmax = max(vmax, abs(v))
        if prev is not None and prev[1] * v < 0:
            brackets.append((eta, prev[0], v))
        prev = (eta, v)
    if vmax <= 1e-10 and prev is not None:
        return [], True
    recs = []
    for j, (lo, hi, vl) in enumerate(brackets):
        found = None
        for _ in range(50):
            m = (lo + hi) / 2
            pm = P.G_pair_at(pr, s0, m)
            if pm is None:
                break
            vm = pm[1] - pm[0]
            if vl * vm <= 0:
                hi = m
            else:
                lo, vl = m, vm
        else:
            found = (lo + hi) / 2
        if found is None:
            continue
        ec = found
        dc = 1 - 2 * ec
        ca = P.G_pair_at(pr, s0, ec)
        c3 = ca is not None and abs(X.G_form(plA, nA, dc, "exact") / ca[0] - 1) <= 1e-9 and abs(X.G_form(plB, nB, dc, "exact") / ca[1] - 1) <= 1e-9
        zs = []
        for pl in (plA, plB):
            pa, pf = X.peval(pl[0], dc), X.peval(pl[1], dc)
            zs.append((pf - pa) / (2 * pa) if pa != 0 else float("inf"))
        rt = near_root(f22, dc)
        rec = dict(na=na, nb=nb, ia=ia, ib=ib, s0=s0, j=j, ec=ec, c3=c3, maxz=max(abs(zs[0]), abs(zs[1])), r22=eta_of(rt), noroot=rt is None,
                   err=WIN if rt is None else abs(eta_of(rt) - ec), first_ok=None)
        if j == 0:
            try:
                fr = form_root(plA, nA, plB, nB, "p22", 0.8)
            except (ZeroDivisionError, ValueError, OverflowError):
                fr = None
            rec["first_ok"] = fr is not None and rt is not None and abs(fr - rt) <= 1e-9
        recs.append(rec)
    return recs, False


def build_family(cr, quick):
    key = lambda r: (-r["err"], r["na"], r["nb"], r["ia"], r["ib"], r["s0"], r["j"])
    ok = lambda r: r["r22"] is not None and not r["noroot"]
    w1 = sorted([r for r in cr if ok(r) and r["ec"] >= 0.20], key=key)
    top = sorted([r for r in cr if ok(r)], key=key)
    pick = [w1[0]] if quick else [top[0]] + ([w1[0]] if (w1[0]["s0"], round(w1[0]["ec"], 4)) != (top[0]["s0"], round(top[0]["ec"], 4)) else [])
    return pick


def pyphi_block(fam_pairs, jobs):
    fam, byp = [], []
    for r in fam_pairs:
        c = round(r["r22"], 2)
        got = {}
        for eta in (round(c - 0.01, 4), round(c + 0.01, 4)):
            for role, nm, d in (("A", r["na"], r["ia"]), ("B", r["nb"], r["ib"])):
                nm2 = P.register_first(nm, d)
                wr, q = RULES[nm2]
                x = lone_x(len(wr), 0, 0)
                if nhl.a_of(wr, q, eta, r["s0"], x, 0) != 1:
                    print(f"  root family {nm2} eta {eta} hub {r['s0']}: a != 1, not scored", flush=True)
                    continue
                rs = roots_t(fam_g(nm2, eta, r["s0"], x))
                if len(rs) == 1:
                    got[(role, eta)] = len(fam)
                    fam.append((nm2, r["s0"], x, rs[0], eta, wr, q))
                else:
                    print(f"  root family {nm2} eta {eta} hub {r['s0']}: {len(rs)} roots, not scored", flush=True)
        byp.append((r, got))
    c1 = all(lib.control1(f[0]) for f in fam)
    print(f"C1 (PyPhi rules) TPM builder equals input_tpm at eps = 0 for the {len(set(f[0] for f in fam))} PyPhi rules: {'PASS' if c1 else 'FAIL'}", flush=True)
    if not c1:
        raise SystemExit("CONTROL FAILED")
    ct = []
    for fi, (nm, s0, x, es, eta, wr, q) in enumerate(fam):
        for dl in DL:
            ct.append((nm, s0, x, eta, fam_ev(len(x), 0, es + dl), "root", f"{fi}:{dl}"))
    print(f"PyPhi roots (dissenter = voter 1, others {OTHER}): {len(fam)}; cut points {len(ct)}", flush=True)
    with Pool(jobs) as pool:
        crr = pool.map(cutpt, ct, chunksize=1)
    print(f"every partition evaluated by PyPhi: {sum(r['n_cuts'] for r in crr)} partitions", flush=True)
    h = len(fam) >= 4
    for fi, (nm, s0, x, es, eta, wr, q) in enumerate(fam):
        rr = {r["tag"].split(":")[1]: r for r in crr if r["tag"].split(":")[0] == str(fi)}
        lo, mid, hi = rr[str(-1e-6)], rr["0.0"], rr[str(1e-6)]
        bside = hi if hi["win"] == "B" else lo
        ms = cond(specs(wr, q, eta, bside["ev"], s0, x), bside["c0"])["msets"]
        eg = eps_inf(kappa_closed_G(wr, q, eta, s0, x, 0, 1))
        good = (lo["win"] in ("A", "B") and hi["win"] in ("A", "B") and lo["win"] != hi["win"] and lo["ok"] and hi["ok"] and mid["ok"] and mid["classes"] == ["A", "B"]
                and ms == [(0,)] and all(r["h1"] for r in (lo, mid, hi)) and abs(es - eg) <= 1e-4)
        h &= good
        print(f"  root {nm} eta {eta} hub {s0} e*={es:.9f}: {lo['win']} below, {hi['win']} above, PyPhi at e* {mid['classes']}, B cut severs voters {[m + 1 for m in ms[0]]}; eps_inf from G {eg:.6f}: {good}", flush=True)
    nflip = 0
    for r, got in byp:
        c = round(r["r22"], 2)
        signs = []
        for eta in (round(c - 0.01, 4), round(c + 0.01, 4)):
            if ("A", eta) in got and ("B", eta) in got:
                eA, eB = fam[got[("A", eta)]][3], fam[got[("B", eta)]][3]
                p = P.G_pair_at((r["na"], r["nb"], 0, r["ia"], r["ib"]), r["s0"], eta)
                sg = 1 if eB > eA else -1
                okp = p is not None and sg == (-1 if p[1] > p[0] else 1)
                h &= okp
                signs.append(sg)
                print(f"  pair {r['na']} -> {r['nb']} d={r['ia'] + 1},{r['ib'] + 1} hub {r['s0']} eta {eta}: e* {eA:.6f} (A) -> {eB:.6f} (B), G {p[0]:.5f} -> {p[1]:.5f}: {okp}", flush=True)
        if len(signs) == 2:
            h &= signs[0] != signs[1]
            nflip += signs[0] != signs[1]
    h &= nflip > 0
    return fam, byp, crr, h, nflip


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--write", action="store_true")
    ap.add_argument("--jobs", type=int, default=2)
    ap.add_argument("--stride", type=int, default=1)
    a_ = ap.parse_args()
    jobs = max(1, min(a_.jobs, 2))
    quick = a_.quick
    f55, f45, L = build_sets(quick, a_.stride)
    tasks = [(*p, s0) for p in L for s0 in (0, 1)]
    used = {}
    for nm in {t[0] for t in tasks} | {t[1] for t in tasks}:
        n, m = P.mask_of(nm)
        used[nm] = (n, m)
    c1 = all(R.true_fraction(n, m) > 0.5 and not R.has_dummy_mask(n, m) and P.is_monotone(n, m) and Num(*RULES[nm], 0.25).f > 0.5 and not has_dummy(*RULES[nm])
             for nm, (n, m) in used.items())
    c2 = all(ordered_cuts(k) == pyphi_order(k) for k in (4, 5, 6))
    c4 = len(P.universe(5)) == 84 and len(f55) == 39802 and len(f45) == 4579
    print(f"C1 f > 1/2, no dummy voter and monotone for all {len(used)} rules of the sets: {'PASS' if c1 else 'FAIL'}", flush=True)
    print(f"C2 derived ordered partition list equals PyPhi's as a sequence (N = 4, 5, 6): {'PASS' if c2 else 'FAIL'}", flush=True)
    print(f"C4 the S55 list holds {len(f55)} pairs and the unnested 4-vs-5 list {len(f45)}: {'PASS' if c4 else 'FAIL'}; scanning {len(L)} pairs (stride {a_.stride}), both hubs", flush=True)
    if not (c1 and c2 and c4):
        raise SystemExit("CONTROL FAILED")
    with Pool(jobs) as pool:
        res = pool.map(scan, tasks, chunksize=8)
    cr = [r for rs, _ in res for r in rs]
    nid = sum(1 for _, i in res if i)
    c3 = all(r["c3"] for r in cr)
    print(f"C3 the exact polynomial form equals the closed-form G within 1e-9 at all {len(cr)} exact crossovers (A and B): {'PASS' if c3 else 'FAIL'}", flush=True)
    if not c3:
        raise SystemExit("CONTROL FAILED")
    W1 = [r for r in cr if r["ec"] >= 0.20]
    W2 = [r for r in cr if r["ec"] < 0.20]
    nor = [r for r in cr if r["noroot"]]
    print(f"C5 {len(nor)} of {len(cr)} crossovers have no R22 root within delta_c +- {WIN} (counted as error {WIN})", flush=True)
    print(f"sets: {len(L)} pairs, {nid} (pair, hub) rows with G_B = G_A to rounding error (no crossover scored); {len(cr)} crossovers: {len(W1)} in [0.20, 0.495], {len(W2)} in [0.10, 0.20); {sum(r['j'] > 0 for r in cr)} are not the first of their row", flush=True)
    mean = lambda rs: sum(r["err"] for r in rs) / len(rs) if rs else 0.0
    mx = lambda rs: max((r["err"] for r in rs), default=0.0)
    out = {}
    lo25 = [r for r in W1 if r["ec"] < 0.25]
    hi25 = [r for r in W1 if r["ec"] >= 0.25]
    mid = [r for r in W2 if False]
    b2 = [r for r in W1 if r["ec"] < 0.25]
    out["H1"] = None if len(cr) < 100 or not lo25 or not hi25 else (mean(lo25) > mean(hi25) and (len(W2) < 50 or mean(W2) > mean(b2)))
    print(f"H1 mean error: eta_c in [0.20, 0.25) {mean(lo25):.6f} ({len(lo25)}), [0.25, 0.495] {mean(hi25):.6f} ({len(hi25)}), [0.10, 0.20) {mean(W2):.6f} ({len(W2)}): "
          + ("not scored" if out["H1"] is None else str(out["H1"])), flush=True)
    from scipy.stats import spearmanr
    srt = sorted(cr, key=lambda r: (-r["err"], r["na"], r["nb"], r["ia"], r["ib"], r["s0"], r["j"]))
    med = sorted(r["maxz"] for r in cr)[len(cr) // 2] if cr else 0
    rho = spearmanr([r["err"] for r in cr], [r["maxz"] for r in cr])[0] if len(cr) > 2 else 0.0
    top20 = srt[:20]
    out["H2"] = None if len(cr) < 100 else (rho > 0.5 and all(r["maxz"] > med for r in top20))
    print(f"H2 Spearman correlation of the error with max |z| over {len(cr)} crossovers: {rho:.3f}; the 20 largest errors all have max |z| above the median {med:.4f}: {all(r['maxz'] > med for r in top20)}: "
          + ("not scored" if out["H2"] is None else str(out["H2"])), flush=True)
    out["H3"] = len(W2) > 0 and mx(W2) > TOL_E
    print(f"H3 largest error in [0.10, 0.20) is {mx(W2):.6f} over {len(W2)} crossovers; above 0.002: {out['H3']}", flush=True)
    out["H4"] = len(W1) > 0 and mx(W1) <= TOL_E
    print(f"H4 largest error in [0.20, 0.495] is {mx(W1):.6f} over {len(W1)} crossovers; at most 0.002: {out['H4']}", flush=True)
    fr = [r for r in cr if r["j"] == 0]
    nfo = sum(bool(r["first_ok"]) for r in fr)
    out["H5"] = len(fr) > 0 and nfo >= 0.99 * len(fr)
    print(f"H5 the first root of the R22 form difference is the root nearest eta_c at {nfo} of {len(fr)} first crossovers ({100 * nfo / max(1, len(fr)):.2f}%); the bar is 99%: {out['H5']}", flush=True)
    later = [r for r in W1 if r["j"] > 0]
    out["H6"] = None if not later else mx(later) <= TOL_E
    print(f"H6 largest error at the {len(later)} later crossovers of [0.20, 0.495] is {mx(later):.6f}: " + ("not scored" if not later else str(out["H6"])), flush=True)
    for r in top20:
        print(f"  worst {r['na']} -> {r['nb']} d={r['ia'] + 1},{r['ib'] + 1} hub {r['s0']} crossover {r['j'] + 1}: eta_c {r['ec']:.4f}, error {r['err']:.6f}, max |z| {r['maxz']:.4f}", flush=True)
    fam, byp, crr, h7, nflip = pyphi_block(build_family(cr, quick), jobs)
    out["H7"] = h7
    print(f"H7 PyPhi's weakest cut switches from branch A to out({{voter 1}}) at {len(fam)} roots with both at e* (per-partition phi as derived, max abs error {max(r['err'] for r in crr):.1e}), "
          f"e* equals eps_inf(G) within 1e-4, sign(e*_B - e*_A) = -sign(G_B - G_A) and it flips across the predicted crossover at {nflip} of {len(byp)} pairs: {h7}", flush=True)
    gaps = [r["sia_gap"] for r in crr]
    out["H8"] = all(r["h7"] for r in crr)
    print(f"H8 PyPhi's sia equals the list-order scan that stops at the first non-positive partition at {sum(r['h7'] for r in crr)} of {len(crr)} points; sia equals the true minimum at "
          f"{sum(abs(gg) <= TOL for gg in gaps)} of {len(crr)} points; sia - true minimum ranges over [{min(gaps):+.6f}, {max(gaps):+.6f}]: {out['H8']}", flush=True)
    show = lambda v: "N" if v is None else ("S" if v else "R")
    print("tally: " + ", ".join(f"{k} {show(out[k])}" for k in ["H1", "H2", "H3", "H4", "H5", "H6", "H7", "H8"]), flush=True)
    edges = [0.10 + 0.05 * i for i in range(9)]
    cnt = [sum(lo <= r["ec"] < hi for r in cr) for lo, hi in zip(edges, edges[1:])]
    mxb = [mx([r for r in cr if lo <= r["ec"] < hi]) for lo, hi in zip(edges, edges[1:])]
    print("D1 (descriptive) crossovers per 0.05 bin of eta_c from 0.10: " + str(cnt) + "; largest error per bin: " + str([round(v, 6) for v in mxb]), flush=True)
    ze = [0, 0.1, 0.3, 1.0, 3.0, float("inf")]
    cz = [sum(lo <= r["maxz"] < hi for r in cr) for lo, hi in zip(ze, ze[1:])]
    mz = [mx([r for r in cr if lo <= r["maxz"] < hi]) for lo, hi in zip(ze, ze[1:])]
    print("D2 (descriptive) crossovers per bin of max |z| (0, 0.1, 0.3, 1, 3, inf): " + str(cz) + "; largest error per bin: " + str([round(v, 6) for v in mz]), flush=True)
    print(f"D3 (descriptive) largest error overall {mx(cr):.6f}; at most 0.002 at {sum(r['err'] <= TOL_E for r in cr)} of {len(cr)}", flush=True)
    if quick:
        done = len(cr) > 0 and len(fam) >= 4
        print("QUICK RUN COMPLETE: controls pass, crossovers found, PyPhi roots found; the verdicts are the tally line" if done else "QUICK RUN INCOMPLETE", flush=True)
    if a_.write:
        rd = lambda r: {k: (round(v, 7) if isinstance(v, float) else v) for k, v in r.items()}
        res_ = dict(scores=out, stride=a_.stride, n_pairs=len(L), n_crossovers=len(cr), w1=len(W1), w2=len(W2), rho=rho, max_all=mx(cr), max_w1=mx(W1), max_w2=mx(W2),
                    top200=[rd(r) for r in srt[:200]],
                    roots=[dict(rule=nm, s0=s0, x="".join(map(str, x)), e_star=es_, eta=eta) for nm, s0, x, es_, eta, wr, q in fam],
                    sia_gap=dict(min=min(gaps), max=max(gaps), equal=sum(abs(gg) <= TOL for gg in gaps), points=len(crr)))
        HERE.joinpath("results").mkdir(exist_ok=True)
        HERE.joinpath("results", "results.json").write_text(json.dumps(res_, separators=(",", ":"), default=str) + "\n")


if __name__ == "__main__":
    main()
