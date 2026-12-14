"""crossover_pade55: the cancel rule with the Pade [5/5] of the order-11 series (T55c), on the 156 remaining misses of #1546 and on fresh pairs of rules with 5 voters.

python -m org_frontier.studies.crossover_pade55.study --jobs 2 --write   # full run
python -m org_frontier.studies.crossover_pade55.study --quick            # CI check
Hypotheses fixed in hypotheses.md (commit 518f30f4) before any code. expand.py and pairs.py make no PyPhi call; PyPhi (lib.py, nhl.py copied from crossover_resum) is used for the TPM check,
Subsystem, intrinsic information, evaluate_partition (every partition) and sia, with no patch.
"""

import argparse
import collections
import json
import math
from multiprocessing import Pool
from pathlib import Path

import numpy as np

from org_frontier.studies.crossover_pade55 import expand as X
from org_frontier.studies.crossover_pade55 import lib, nhl
from org_frontier.studies.crossover_pade55 import pairs as P
from org_frontier.studies.crossover_pade55 import rules as R
from org_frontier.studies.crossover_pade55.cuts import Num, ordered_cuts
from org_frontier.studies.crossover_pade55.derive import TOL, cond, specs
from org_frontier.studies.crossover_pade55.lib import DL, OTHER, cutpt, eps_inf, fam_ev, fam_g, has_dummy, kappa_closed_G, lone_x, pyphi_order, roots_t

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


def cancelled(z, poles):
    return any(abs(z - p) <= CANCEL for p in poles)


def tc_of(zeros, poles):
    """The smallest real numerator root in (0.002, 0.7] that is not within 1e-4 of a real denominator root (delta); eta = (1 - delta) / 2."""
    zs = [z for z in zeros if 0.002 < z <= 0.7 and not cancelled(z, poles)]
    return eta_of(zs[0]) if zs else None


def gap_of(zeros, poles):
    g = [abs(z - p) for z in zeros for p in poles if abs(z - p) <= CANCEL]
    return min(g) if g else None


def pad(a, L, M):
    """(plain root as eta, cancelled root as eta, zeros, poles, gap); all None / empty if the Hankel system is singular."""
    try:
        zs, ps = zeros_poles(a, L, M)
    except np.linalg.LinAlgError:
        return None, None, [], [], None, True
    plain = [z for z in zs if 0.002 < z <= 0.7]
    return (eta_of(plain[0]) if plain else None), tc_of(zs, ps), zs, ps, gap_of(zs, ps), False


def scan(task):
    """One (pair, hub): the exact grid, the exact crossover, the sign check of the [2/2] form on the grid, and, if there is a crossover, every prediction."""
    na, nb, ia, ib, s0, tag = task
    (wa, qa), (wb, qb) = RULES[na], RULES[nb]
    nA, nB = len(wa), len(wb)
    pr = (na, nb, 0, ia, ib)
    xa, xb = lone_x(nA, ia, 0), lone_x(nB, ib, 0)
    plA, plB = X.polys(wa, qa, s0, xa, ia, 1), X.polys(wb, qb, s0, xb, ib, 1)
    rec = dict(tag=tag, na=na, nb=nb, ia=ia, ib=ib, s0=s0, nA=nA, nB=nB, ec=None, h6n=0, h6bad=0, nch=0)
    prev, found, vmax = None, None, 0.0
    for k in range(60):
        eta = 0.495 - 0.005 * k
        p = P.G_pair_at(pr, s0, eta)
        if p is None:
            prev = None
            continue
        v = p[1] - p[0]
        vmax = max(vmax, abs(v))
        if prev is not None and prev[1] * v < 0:
            rec["nch"] += 1
            if found is None:
                lo, hi, vl = eta, prev[0], v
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
        prev = (eta, v)
    if vmax <= 1e-10 and prev is not None:  # G_B = G_A to rounding error: no crossover
        rec.update(ident=True, nch=0)
        return rec
    if found is None:
        return rec
    ec = found
    de_c = 1 - 2 * ec
    ga, gb = X.series(wa, qa, s0, xa, ia, 1, ORDER), X.series(wb, qb, s0, xb, ib, 1, ORDER)
    a = [gb[k] - ga[k] for k in range(1, ORDER + 1)]
    ca = P.G_pair_at(pr, s0, ec)
    c3 = ca is not None and abs(X.G_form(plA, nA, de_c, "exact") / ca[0] - 1) <= 1e-9 and abs(X.G_form(plB, nB, de_c, "exact") / ca[1] - 1) <= 1e-9
    t44, t44c, z4, p4, g4, s4 = pad(a, 4, 4)
    t55, t55c, z5, p5, g5, s5 = pad(a, 5, 5)
    t53 = pad(a, 5, 3)[0]
    A = np.array(a)
    cnd = float(np.linalg.cond(np.array([[A[5 + i - j] for j in range(1, 6)] for i in range(1, 6)])))
    rec.update(ec=ec, c3=c3, t44=t44, t44c=t44c, t55=t55, t55c=t55c, t53=t53, sing55=s5, cond55=cnd,
               r22=eta_of(form_root(plA, nA, plB, nB, "p22")), z5=z5, p5=p5, gap5=g5, gap4=g4)
    return rec


def err(r, k):
    return math.inf if r.get(k) is None else abs(r[k] - r["ec"])


def kind5(r):
    """Class of a T55 miss: doublet (the T55 root is within 1e-4 of a real denominator root), near-pole (a pole within 0.03 of delta_c), no pole in (0, 0.8], other."""
    de = 1 - 2 * r["ec"]
    if r["t55"] is not None and any(abs((1 - 2 * r["t55"]) - p) <= CANCEL for p in r["p5"]):
        return "doublet"
    if any(abs(p - de) <= POLE for p in r["p5"]):
        return "near-pole"
    return "no pole" if not r["p5"] else "other"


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


def build_sets(quick):
    full = pairs55()
    miss = json.loads(HERE.joinpath("misses_1546.json").read_text())
    seen = {tuple(x) for x in json.loads(HERE.joinpath("seen_1546.json").read_text())}
    for nm in {m[0] for m in miss} | {m[1] for m in miss}:  # register the rules of M (3, 4 and 5 voters)
        n = int(nm[1])
        body = nm[nm.index("[") + 1:-1]
        mask = 0
        for term in body.split("+"):
            pts = [p for p in range(1 << n) if all(((p >> (n - int(c))) & 1) for c in term)]
            for p in pts:
                mask |= 1 << p
        assert P.register(n, mask) == nm, nm
    F = full[1::4]
    M = miss[::6] if quick else miss
    return full, F[::80] if quick else F, M, seen


def build_family(cr, quick):
    key = lambda r: (r["na"], r["nb"], r["ia"], r["ib"], r["s0"])
    ok = lambda r: r["tag"] == "F" and r["r22"] is not None and 0.22 <= r["ec"] < 0.30
    return sorted([r for r in cr if ok(r)], key=key)[:1 if quick else 2]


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
    a_ = ap.parse_args()
    jobs = max(1, min(a_.jobs, 2))
    quick = a_.quick
    full, F, M, seen = build_sets(quick)
    ec1546 = {tuple(m[:5]): m[5] for m in M}
    tasks = [(*m[:5], "M") for m in M] + [(*p, s0, "F") for p in F for s0 in (0, 1)]
    # ---- controls
    used = {}
    for nm in {t[0] for t in tasks} | {t[1] for t in tasks}:
        n, m = P.mask_of(nm)
        used[nm] = (n, m)
    c1 = all(R.true_fraction(n, m) > 0.5 and not R.has_dummy_mask(n, m) and P.is_monotone(n, m) and Num(*RULES[nm], 0.25).f > 0.5 and not has_dummy(*RULES[nm])
             for nm, (n, m) in used.items())
    c2 = all(ordered_cuts(k) == pyphi_order(k) for k in (4, 5, 6))
    nmiss = len(json.loads(HERE.joinpath("misses_1546.json").read_text()))
    c4 = len(P.universe(5)) == 84 and len(full) == 39802 and nmiss == 156 and len(seen) == 1094
    older = set(full[0::4])
    c5a = not any(p in older for p in F)
    print(f"C1 f > 1/2, no dummy voter and monotone for all {len(used)} rules of the sets: {'PASS' if c1 else 'FAIL'}", flush=True)
    print(f"C2 derived ordered partition list equals PyPhi's as a sequence (N = 4, 5, 6): {'PASS' if c2 else 'FAIL'}", flush=True)
    print(f"C4 the universe on 5 voters holds 84 classes; the S55 list holds {len(full)} pairs; M holds {nmiss} rows; seen_1546 holds {len(seen)} values: {'PASS' if c4 else 'FAIL'}", flush=True)
    print(f"C5 none of the {len(F)} pairs of F is a pair of #1546's sample (index = 0 mod 4): {'PASS' if c5a else 'FAIL'}", flush=True)
    if not (c1 and c2 and c4 and c5a):
        raise SystemExit("CONTROL FAILED")
    # ---- scan
    with Pool(jobs) as pool:
        recs = pool.map(scan, tasks, chunksize=8)
    cr = [r for r in recs if r["ec"] is not None]
    c3 = all(r["c3"] for r in cr)
    Mc = [r for r in cr if r["tag"] == "M"]
    Fc = [r for r in cr if r["tag"] == "F"]
    c5b = len(Mc) == len(M) and all(abs(r["ec"] - ec1546[(r["na"], r["nb"], r["ia"], r["ib"], r["s0"])]) <= 1e-7 for r in Mc)
    print(f"C3 the exact polynomial form equals the closed-form G within 1e-9 at all {len(cr)} exact crossovers (A and B): {'PASS' if c3 else 'FAIL'}", flush=True)
    print(f"C5 every one of the {len(M)} rows of M has an exact crossover equal to #1546's within 1e-7: {'PASS' if c5b else 'FAIL'}", flush=True)
    if not (c3 and c5b):
        raise SystemExit("CONTROL FAILED")
    print(f"sets: M {len(M)} rows, {len(Mc)} crossovers; F {len(F)} pairs, {len(Fc)} crossovers ({sum(r['ec'] < 0.25 for r in Fc)} below 0.25, {sum(r['ec'] < 0.40 for r in Fc)} below 0.40); "
          f"{sum(bool(r.get('ident')) for r in recs)} (pair, hub) rows with G_B = G_A to rounding error (no crossover scored); {sum(r['nch'] > 1 for r in recs)} (pair, hub) with more than one sign change", flush=True)
    out = {}
    w = lambda rs, k: sum(err(r, k) <= TOL_E for r in rs)
    # H1, H2
    o1 = w(Mc, "t55c")
    out["H1"] = len(Mc) > 0 and o1 >= 0.75 * len(Mc)
    print(f"H1 T55c within 0.002 at {o1} of {len(Mc)} rows of M ({100 * o1 / len(Mc):.1f}%; the bar is 75%): {out['H1']}", flush=True)
    both = [r for r in Mc if r["t55c"] is not None and r["t44c"] is not None]
    o2 = sum(err(r, "t55c") < err(r, "t44c") for r in both)
    out["H2"] = len(both) > 0 and o2 >= 0.9 * len(both)
    print(f"H2 on M the error of T55c is smaller than the error of T44c at {o2} of {len(both)} rows where both exist ({100 * o2 / len(both):.1f}%; the bar is 90%): {out['H2']}", flush=True)
    # H3
    hit4 = [r for r in Fc if err(r, "t44c") <= TOL_E]
    harm = [r for r in hit4 if err(r, "t55c") > TOL_E]
    out["H3"] = len(Fc) > 0 and not harm
    print(f"H3 every crossover of F that T44c hits is hit by T55c: {len(hit4) - len(harm)} of {len(hit4)} of {len(Fc)} crossovers: {out['H3']}", flush=True)
    for r in harm[:20]:
        print(f"  H3 harm: {r['na']} -> {r['nb']} d={r['ia'] + 1},{r['ib'] + 1} hub {r['s0']}: eta_c {r['ec']:.4f}, T44c {r['t44c']}, T55c {r['t55c']}", flush=True)
    # H4
    lo_ = [r for r in Fc if r["ec"] < 0.25]
    m44, m55 = sum(err(r, "t44c") > TOL_E for r in lo_), sum(err(r, "t55c") > TOL_E for r in lo_)
    w44, w55 = w(Fc, "t44c"), w(Fc, "t55c")
    out["H4"] = len(Fc) > 0 and m55 <= 0.5 * m44 and w55 > w44
    print(f"H4 on F below eta_c 0.25 ({len(lo_)} crossovers) T55c misses {m55} against {m44} for T44c; overall T55c is within 0.002 at {w55} and T44c at {w44} of {len(Fc)}: {out['H4']}", flush=True)
    # H5
    out["H5"] = len(Fc) > 0 and w55 >= 0.98 * len(Fc)
    print(f"H5 T55c within 0.002 at {w55} of {len(Fc)} crossovers of F ({100 * w55 / len(Fc):.2f}%; the bar is 98%): {out['H5']}", flush=True)
    # H6
    wp = w(Fc, "t55")
    out["H6"] = len(Fc) > 0 and wp < w55
    print(f"H6 plain T55 is within 0.002 at {wp} of {len(Fc)} crossovers of F, T55c at {w55}: {out['H6']}", flush=True)
    # H7
    mx = max(err(r, "r22") for r in cr)
    out["H7"] = len(cr) > 0 and mx <= TOL_E
    print(f"H7 log-[2/2] eta_c within 0.002 of the exact eta_c at {w(cr, 'r22')} of {len(cr)} crossovers of F and M (largest error {mx:.6f}): {out['H7']}", flush=True)
    # ---- PyPhi
    fam, byp, crr, h8, nflip = pyphi_block(build_family(cr, quick), jobs)
    out["H8"] = h8
    print(f"H8 PyPhi's weakest cut switches from branch A to out({{voter 1}}) at {len(fam)} roots with both at e* (per-partition phi as derived, max abs error {max(r['err'] for r in crr):.1e}), "
          f"e* equals eps_inf(G) within 1e-4, sign(e*_B - e*_A) = -sign(G_B - G_A) and it flips across the predicted crossover at {nflip} of {len(byp)} pairs: {h8}", flush=True)
    gaps = [r["sia_gap"] for r in crr]
    out["H9"] = all(r["h7"] for r in crr)
    print(f"H9 PyPhi's sia equals the list-order scan that stops at the first non-positive partition at {sum(r['h7'] for r in crr)} of {len(crr)} points; sia equals the true minimum at "
          f"{sum(abs(gg) <= TOL for gg in gaps)} of {len(crr)} points; sia - true minimum ranges over [{min(gaps):+.6f}, {max(gaps):+.6f}]: {out['H9']}", flush=True)
    show = lambda v: "N" if v is None else ("S" if v else "R")
    print("tally: " + ", ".join(f"{k} {show(out[k])}" for k in ["H1", "H2", "H3", "H4", "H5", "H6", "H7", "H8", "H9"]), flush=True)
    # ---- descriptive
    for nm_, rs in (("M", Mc), ("F", Fc)):
        for k in ("t44", "t44c", "t55", "t55c", "t53"):
            pass
        print(f"D1 (descriptive) {nm_}: within 0.002 at T44 {w(rs, 't44')}, T44c {w(rs, 't44c')}, T55 {w(rs, 't55')}, T55c {w(rs, 't55c')}, T53 {w(rs, 't53')} of {len(rs)}; no [5/5] root at {sum(r['t55'] is None for r in rs)}; singular [5/5] systems {sum(bool(r['sing55']) for r in rs)}", flush=True)
        ms = [r for r in rs if err(r, "t55c") > TOL_E]
        cnt = collections.Counter(kind5(r) for r in ms)
        print(f"D2 (descriptive) {nm_}: T55c misses {len(ms)}; by kind: " + ", ".join(f"{k} {cnt.get(k, 0)}" for k in ("doublet", "near-pole", "no pole", "other"))
              + f"; below eta_c 0.25: {sum(r['ec'] < 0.25 for r in ms)}; doublet rows of [5/5] (a zero and a pole within 1e-4): {sum(r['gap5'] is not None for r in rs)}", flush=True)
    es = sorted(err(r, "t55c") for r in Fc)
    print(f"D3 (descriptive) F: error of T55c median {es[len(es) // 2]:.2e}, 99th percentile {es[int(0.99 * (len(es) - 1))]:.2e}; largest finite {max(e for e in es if e < math.inf):.4f}; "
          f"log-[2/2] largest {max(err(r, 'r22') for r in Fc):.2e}", flush=True)
    ov = sum((r["s0"], round(r["ec"], 4)) in seen for r in Fc)
    print(f"D4 (descriptive) {ov} of the {len(Fc)} crossovers of F have a (hub, eta_c) value that is already in #1546's crossovers; {len({(r['s0'], round(r['ec'], 4)) for r in Fc})} distinct (hub, eta_c) values in F", flush=True)
    Fn = [r for r in Fc if (r["s0"], round(r["ec"], 4)) not in seen]
    print(f"D4b (descriptive) the {len(Fn)} crossovers of F whose (hub, eta_c) is not in #1546: within 0.002 at T44 {w(Fn, 't44')}, T44c {w(Fn, 't44c')}, T55 {w(Fn, 't55')}, T55c {w(Fn, 't55c')}, T53 {w(Fn, 't53')}; "
          f"{len({(r['s0'], round(r['ec'], 4)) for r in Fn})} distinct (hub, eta_c) values; below 0.25: {sum(r['ec'] < 0.25 for r in Fn)}", flush=True)
    print(f"D5 (descriptive) condition number of the [5/5] Hankel system: median {np.median([r['cond55'] for r in cr]):.1e}, largest {max(r['cond55'] for r in cr):.1e}", flush=True)
    for r in sorted([r for r in Fc if err(r, "t55c") > TOL_E], key=lambda r: -err(r, "t55c") if err(r, "t55c") < math.inf else -9)[:12]:
        print(f"  D3 T55c miss: {r['na']} -> {r['nb']} d={r['ia'] + 1},{r['ib'] + 1} hub {r['s0']}: eta_c {r['ec']:.4f}, T55c {None if r['t55c'] is None else round(r['t55c'], 4)}, T44c {None if r['t44c'] is None else round(r['t44c'], 4)}, kind {kind5(r)}", flush=True)
    if quick:
        done = len(Mc) > 0 and len(Fc) > 0 and len(fam) >= 4
        print("QUICK RUN COMPLETE: controls pass, both sets non-empty, PyPhi roots found; the verdicts are the tally line" if done else "QUICK RUN INCOMPLETE", flush=True)
    if a_.write:
        rd = lambda r: {k: ([round(x, 8) for x in v] if k in ("z5", "p5") else round(v, 8) if isinstance(v, float) else v) for k, v in r.items()}
        res = dict(scores=out, crossovers=[rd(r) for r in cr],
                   roots=[dict(rule=nm, s0=s0, x="".join(map(str, x)), e_star=es_, eta=eta) for nm, s0, x, es_, eta, wr, q in fam], cut_rows=crr,
                   sia_gap=dict(min=min(gaps), max=max(gaps), equal=sum(abs(gg) <= TOL for gg in gaps), points=len(crr)))
        HERE.joinpath("results").mkdir(exist_ok=True)
        HERE.joinpath("results", "results.json").write_text(json.dumps(res, separators=(",", ":"), default=str) + "\n")


if __name__ == "__main__":
    main()
