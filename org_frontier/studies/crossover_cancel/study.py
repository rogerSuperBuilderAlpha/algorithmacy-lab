"""crossover_cancel: the rule "drop every Pade [4/4] numerator root within 1e-4 of a denominator root" (T44c) on rule pairs of the same size and two sizes apart, which no earlier study used.

python -m org_frontier.studies.crossover_cancel.study --jobs 2 --write   # full run
python -m org_frontier.studies.crossover_cancel.study --quick            # CI check
Hypotheses fixed in hypotheses.md (commit 7c305223) before any code. expand.py and pairs.py make no PyPhi call; PyPhi (lib.py, nhl.py copied from crossover_resum) is used for the TPM check,
Subsystem, intrinsic information, evaluate_partition (every partition) and sia, with no patch.
"""

import argparse
import collections
import json
import math
from multiprocessing import Pool
from pathlib import Path

import numpy as np

from org_frontier.studies.crossover_cancel import expand as X
from org_frontier.studies.crossover_cancel import lib, nhl
from org_frontier.studies.crossover_cancel import pairs as P
from org_frontier.studies.crossover_cancel import rules as R
from org_frontier.studies.crossover_cancel.cuts import Num, ordered_cuts
from org_frontier.studies.crossover_cancel.derive import TOL, cond, specs
from org_frontier.studies.crossover_cancel.lib import DL, OTHER, cutpt, eps_inf, fam_ev, fam_g, has_dummy, kappa_closed_G, lone_x, pyphi_order, roots_t

RULES = lib.RULES
TOL_E = 0.002
POLE = 0.03
HI = 0.62
CANCEL = 1e-4
SIZES = {"S55": 39802, "S35": 852, "S44": 142}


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


def zeros_poles44(a):
    """Real roots in (0, 0.8] of the numerator and of the denominator of the Pade [4/4] of a."""
    p, b = X.pade(a, 4, 4)
    rr = lambda c: sorted(float(z.real) for z in np.roots(c[::-1]) if abs(z.imag) < 1e-9 and 0 < z.real <= 0.8)
    return rr(p), rr(b)


def cancelled(z, poles):
    return any(abs(z - p) <= CANCEL for p in poles)


def t44c_of(zeros, poles):
    """T44c: the smallest real numerator root in (0.002, 0.7] that is not within 1e-4 of a real denominator root (delta); eta = (1 - delta) / 2."""
    zs = [z for z in zeros if 0.002 < z <= 0.7 and not cancelled(z, poles)]
    return eta_of(zs[0]) if zs else None


def gap_of(zeros, poles):
    g = [abs(z - p) for z in zeros for p in poles if abs(z - p) <= CANCEL]
    return min(g) if g else None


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
        if abs(v) > 1e-6:
            de = 1 - 2 * eta
            sf = X.G_form(plB, nB, de, "p22") - X.G_form(plA, nA, de, "p22")
            rec["h6n"] += 1
            if (sf > 0) != (v > 0):
                rec["h6bad"] += 1
                rec.setdefault("h6miss", []).append((round(eta, 3), v, sf))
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
    if vmax <= 1e-10 and prev is not None:  # G_B and G_A agree to rounding error on the whole grid: the sign changes are noise, no crossover (deviation from hypotheses.md, see FINDINGS.md)
        rec.update(ident=True, nch=0)
        return rec
    if found is None:
        return rec
    ec = found
    de_c = 1 - 2 * ec
    ga, gb = X.series(wa, qa, s0, xa, ia, 1, 9), X.series(wb, qb, s0, xb, ib, 1, 9)
    a = [gb[k] - ga[k] for k in range(1, 10)]
    ca = P.G_pair_at(pr, s0, ec)
    c3 = ca is not None and abs(X.G_form(plA, nA, de_c, "exact") / ca[0] - 1) <= 1e-9 and abs(X.G_form(plB, nB, de_c, "exact") / ca[1] - 1) <= 1e-9
    try:
        zs, ps = zeros_poles44(a)
        t44 = eta_of(X.pade_root(ga, gb, 4, 4))
    except np.linalg.LinAlgError:  # the Hankel system of the [4/4] is singular: no [4/4]; T44 and T44c are None (a miss)
        zs, ps, t44 = [], [], None
        rec["sing44"] = True
    try:
        t53 = eta_of(X.pade_root(ga, gb, 5, 3))
    except np.linalg.LinAlgError:
        t53 = None
    rec.update(ec=ec, c3=c3, t44=t44, t44c=t44c_of(zs, ps), t53=t53,
               r22=eta_of(form_root(plA, nA, plB, nB, "p22")), r11=eta_of(form_root(plA, nA, plB, nB, "p11")), poles=ps, zeros=zs, gap=gap_of(zs, ps))
    return rec


def err(r, k):
    return math.inf if r.get(k) is None else abs(r[k] - r["ec"])


def kind(r):
    """Descriptive class of a [4/4] miss: doublet (a numerator root and a denominator root within 1e-4, the prediction is that root), near-pole (a pole within 0.03 of the exact delta_c), no pole in (0, 0.8], other."""
    de = 1 - 2 * r["ec"]
    if r["t44"] is not None and any(abs(z - p) <= CANCEL and abs(z - (1 - 2 * r["t44"])) <= CANCEL for z in r["zeros"] for p in r["poles"]):
        return "doublet"
    if any(abs(p - de) <= POLE for p in r["poles"]):
        return "near-pole"
    return "no pole" if not r["poles"] else "other"


def groups(rs):
    g = {}
    for r in rs:
        g.setdefault((r["s0"], round(r["ec"], 4), None if r["t44"] is None else round(r["t44"], 4), tuple(round(p, 4) for p in r["poles"])), []).append(r)
    return sorted(g.items(), key=lambda kv: (kv[0][1], kv[0][0]))


def build_sets(quick):
    """S55 (every 4th pair; every 80th in quick), S35, S44 (every 4th in quick) and S33; each pair (A name, B name, d_A, d_B), sorted."""
    def pairs(nA, nB):
        out = []
        UA, UB = sorted(P.universe(nA)), sorted(P.universe(nB))
        for ma in UA:
            na = P.register(nA, ma)
            for mb in UB:
                if nA == nB and mb <= ma:
                    continue
                nb = P.register(nB, mb)
                for ia in R.swap_classes(nA, ma):
                    for ib in R.swap_classes(nB, mb):
                        out.append((na, nb, ia, ib))
        return sorted(out)
    full = {"S55": pairs(5, 5), "S35": pairs(3, 5), "S44": pairs(4, 4), "S33": pairs(3, 3)}
    step = {"S55": 80 if quick else 4, "S35": 8 if quick else 1, "S44": 4 if quick else 1, "S33": 1}
    return full, {k: v[::step[k]] for k, v in full.items()}


def build_family(cr, quick):
    key = lambda r: (r["na"], r["nb"], r["ia"], r["ib"], r["s0"])
    ok = lambda r: r["r22"] is not None and 0.30 <= r["ec"] < 0.40
    pick = lambda tag, k: sorted([r for r in cr if r["tag"] == tag and ok(r)], key=key)[:k]
    return pick("S55", 1) if quick else pick("S55", 2) + pick("S35", 1) + pick("S44", 1)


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
    # ---- sets
    full, sets = build_sets(quick)
    tasks = [(*p, s0, tag) for tag, ps in sets.items() for p in ps for s0 in (0, 1)]
    # ---- controls
    used = {}
    for nm in {t[0] for t in tasks} | {t[1] for t in tasks}:
        n, m = P.mask_of(nm)
        used[nm] = (n, m)
    c1 = all(R.true_fraction(n, m) > 0.5 and not R.has_dummy_mask(n, m) and P.is_monotone(n, m) and Num(*RULES[nm], 0.25).f > 0.5 and not has_dummy(*RULES[nm])
             for nm, (n, m) in used.items())
    c2 = all(ordered_cuts(k) == pyphi_order(k) for k in (4, 5, 6))
    c4 = tuple(len(P.universe(n)) for n in (3, 4, 5)) == (2, 9, 84) and all(len(full[k]) == v for k, v in SIZES.items()) and len(full["S33"]) == 2
    c5 = all((used[t[1]][0] - used[t[0]][0]) in (0, 2) for t in tasks)
    print(f"C1 f > 1/2, no dummy voter and monotone for all {len(used)} rules of the sets: {'PASS' if c1 else 'FAIL'}", flush=True)
    print(f"C2 derived ordered partition list equals PyPhi's as a sequence (N = 4, 5, 6): {'PASS' if c2 else 'FAIL'}", flush=True)
    print(f"C4 the universes hold 2, 9, 84 classes (n = 3, 4, 5); the full lists hold S55 {len(full['S55'])}, S35 {len(full['S35'])}, S44 {len(full['S44'])}, S33 {len(full['S33'])} pairs: {'PASS' if c4 else 'FAIL'}", flush=True)
    print(f"C5 no scored pair has A and B on n and n + 1 voters (the pairs of #1534, #1537, #1541); all {len(tasks) // 2} scored pairs have the same size or are 3 vs 5: {'PASS' if c5 else 'FAIL'}", flush=True)
    if not (c1 and c2 and c4 and c5):
        raise SystemExit("CONTROL FAILED")
    # ---- scan
    with Pool(jobs) as pool:
        recs = pool.map(scan, tasks, chunksize=16)
    cr = [r for r in recs if r["ec"] is not None]
    c3 = all(r["c3"] for r in cr)
    print(f"C3 the exact polynomial form equals the closed-form G within 1e-9 at all {len(cr)} exact crossovers (A and B): {'PASS' if c3 else 'FAIL'}", flush=True)
    if not c3:
        raise SystemExit("CONTROL FAILED")
    sub = lambda tag: [r for r in cr if r["tag"] == tag]
    print("sets: " + "; ".join(f"{t} {len(sets[t])} pairs, {len(sub(t))} crossovers" for t in sets) + f"; {sum(bool(r.get('ident')) for r in recs)} (pair, hub) rows with G_B = G_A to rounding error (max |G_B - G_A| <= 1e-10 on the grid; no crossover scored); {sum(r['nch'] > 1 for r in recs)} (pair, hub) with more than one sign change; {sum(r['ec'] < 0.40 for r in cr)} of {len(cr)} crossovers below 0.40", flush=True)
    out = {}
    # H1 no harm
    hit = [r for r in cr if err(r, "t44") <= TOL_E]
    harm = [r for r in hit if err(r, "t44c") > TOL_E]
    out["H1"] = len(cr) > 0 and not harm
    print(f"H1 every crossover that [4/4] hits (within 0.002) is hit by T44c: {len(hit) - len(harm)} of {len(hit)} of {len(cr)} crossovers: {out['H1']}", flush=True)
    for r in harm:
        print(f"  H1 harm: {r['tag']} {r['na']} -> {r['nb']} d={r['ia'] + 1},{r['ib'] + 1} hub {r['s0']}: eta_c {r['ec']:.4f}, T44 {r['t44']}, T44c {r['t44c']}", flush=True)
    miss = [r for r in cr if err(r, "t44") > TOL_E]
    dbl = [r for r in miss if kind(r) == "doublet"]
    rows = [r for r in cr if r["gap"] is not None]
    # H2, H3, H4
    if dbl:
        o2 = sum(err(r, "t44c") <= 0.004 for r in dbl)
        o3 = sum(err(r, "t44c") <= TOL_E for r in dbl)
        o4 = sum(r["gap"] < 1e-5 for r in dbl)
        out["H2"], out["H3"], out["H4"] = o2 == len(dbl), o3 >= 0.8 * len(dbl), o4 == len(dbl)
        print(f"H2 T44c within 0.004 of eta_c at {o2} of {len(dbl)} doublet misses (largest error {max(err(r, 't44c') for r in dbl):.4f}): {out['H2']}", flush=True)
        print(f"H3 T44c within 0.002 of eta_c at {o3} of {len(dbl)} doublet misses (at least 80%): {out['H3']}", flush=True)
        print(f"H4 numerator and denominator root differ by less than 1e-5 at {o4} of {len(dbl)} doublet misses (largest gap {max(r['gap'] for r in dbl):.2e}): {out['H4']}", flush=True)
        for r in dbl:
            if err(r, "t44c") > TOL_E or r["gap"] >= 1e-5:
                print(f"  doublet miss: {r['tag']} {r['na']} -> {r['nb']} d={r['ia'] + 1},{r['ib'] + 1} hub {r['s0']}: eta_c {r['ec']:.4f}, T44 {r['t44']:.4f}, T44c {r['t44c']}, gap {r['gap']:.2e}", flush=True)
    else:
        out["H2"] = out["H3"] = out["H4"] = None
        print("H2, H3, H4 not scored: the sets hold no doublet miss", flush=True)
    # H5, H6
    mx = max(err(r, "r22") for r in cr)
    out["H5"] = len(cr) > 0 and mx <= TOL_E
    print(f"H5 log-[2/2] eta_c within 0.002 of the exact eta_c at {sum(err(r, 'r22') <= TOL_E for r in cr)} of {len(cr)} crossovers (largest error {mx:.6f}): {out['H5']}", flush=True)
    for r in cr:
        if err(r, "r22") > TOL_E:
            print(f"  H5 miss: {r['tag']} {r['na']} -> {r['nb']} d={r['ia'] + 1},{r['ib'] + 1} hub {r['s0']}: eta_c {r['ec']:.4f}, predicted {r['r22']}", flush=True)
    n6, b6 = sum(r["h6n"] for r in recs), sum(r["h6bad"] for r in recs)
    out["H6"] = n6 > 0 and b6 == 0
    print(f"H6 sign(G_B[2/2] - G_A[2/2]) equals sign(G_B - G_A) at {n6 - b6} of {n6} grid points (eta 0.200 ... 0.495, a = 1 at both, difference above 1e-6) of {len(recs)} (pair, hub) rows: {out['H6']}", flush=True)
    for r in recs:
        if r["h6bad"]:
            print(f"  H6 miss: {r['tag']} {r['na']} -> {r['nb']} d={r['ia'] + 1},{r['ib'] + 1} hub {r['s0']}: eta, exact G_B - G_A, [2/2] form difference at the grid point(s): "
                  + "; ".join(f"{e}, {a:+.2e}, {b:+.2e}" for e, a, b in r["h6miss"]), flush=True)
    # ---- PyPhi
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
    # ---- descriptive
    mc = [r for r in cr if err(r, "t44c") > TOL_E]
    print(f"D1 (descriptive) plain [4/4] within 0.002 at {len(cr) - len(miss)} of {len(cr)} crossovers, T44c at {len(cr) - len(mc)}; doublet rows (a numerator and a denominator root within 1e-4, miss or not): {len(rows)}"
          + (f", largest gap {max(r['gap'] for r in rows):.2e}" if rows else "") + f"; doublet misses {len(dbl)}; singular [4/4] systems (T44 and T44c None): {sum(bool(r.get('sing44')) for r in cr)}", flush=True)
    for nmx, ms_ in (("[4/4]", miss), ("T44c", mc)):
        cnt = collections.Counter(kind(r) for r in ms_)
        print(f"D2 (descriptive) {nmx} misses: {len(ms_)}; by kind (kind as for plain [4/4]): " + ", ".join(f"{k} {cnt.get(k, 0)}" for k in ("doublet", "near-pole", "no pole", "other"))
              + f"; [5/3] within 0.002 at {sum(err(r, 't53') <= TOL_E for r in ms_)} of them", flush=True)
    for (s0_, ec_, t44_, pl_), rs2 in groups(mc)[:25]:
        r = rs2[0]
        print(f"  D2 T44c miss {kind(r)} (hub {s0_}, {len(rs2)} rows, e.g. {r['na']} -> {r['nb']} d={r['ia'] + 1},{r['ib'] + 1}): eta_c {ec_}, T44 {t44_}, T44c {None if r['t44c'] is None else round(r['t44c'], 4)}, T53 error {err(r, 't53'):.5f}", flush=True)
    errs = sorted(err(r, "r22") for r in cr)
    print(f"D3 (descriptive) log-[2/2] error over the {len(cr)} crossovers: median {errs[len(errs) // 2]:.2e}, 99th percentile {errs[int(0.99 * (len(errs) - 1))]:.2e}, largest {errs[-1]:.2e}; "
          f"log-[1/1] largest {max(err(r, 'r11') for r in cr):.2e}; within 0.005 at {sum(err(r, 'r11') <= 0.005 for r in cr)}", flush=True)
    for tag in sets:
        s = sub(tag)
        lo = [r for r in s if r["ec"] < 0.30]
        print(f"D4 (descriptive) {tag}: {len(s)} crossovers, {len(lo)} below 0.30, [4/4] within 0.002 at {sum(err(r, 't44') <= TOL_E for r in s)}, T44c at {sum(err(r, 't44c') <= TOL_E for r in s)}, "
              f"log-[2/2] largest error {max([err(r, 'r22') for r in s] or [0]):.2e}, [4/4] poles in (0, 0.8] at {sum(bool(r['poles']) for r in s)}", flush=True)
    if quick:
        done = all(len(sub(t)) > 0 for t in ("S55", "S35", "S44")) and len(fam) >= 4
        print("QUICK RUN COMPLETE: controls pass, every set non-empty, PyPhi roots found; the verdicts are the tally line" if done else "QUICK RUN INCOMPLETE", flush=True)
    if a_.write:
        rd = lambda r: {k: ([round(x, 8) for x in v] if k in ("zeros", "poles") else round(v, 8) if isinstance(v, float) else v) for k, v in r.items()}
        res = dict(scores=out, crossovers=[rd(r) for r in cr], h6=dict(points=n6, bad=b6, rows=len(recs)),
                   roots=[dict(rule=nm, s0=s0, x="".join(map(str, x)), e_star=es, eta=eta) for nm, s0, x, es, eta, wr, q in fam], cut_rows=crr,
                   sia_gap=dict(min=min(gaps), max=max(gaps), equal=sum(abs(gg) <= TOL for gg in gaps), points=len(crr)))
        Path(__file__).parent.joinpath("results").mkdir(exist_ok=True)
        Path(__file__).parent.joinpath("results", "results.json").write_text(json.dumps(res, separators=(",", ":"), default=str) + "\n")


if __name__ == "__main__":
    main()
