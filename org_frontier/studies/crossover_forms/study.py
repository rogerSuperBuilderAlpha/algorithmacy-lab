"""crossover_forms: the log-[2/2] form of the crossover eta_c on many more fresh rules and pairs (non-threshold rules, unnested pairs, tied pairs), and why the Pade [4/4] missed once.

python -m org_frontier.studies.crossover_forms.study --jobs 2 --write   # full run
python -m org_frontier.studies.crossover_forms.study --quick            # CI check
Hypotheses fixed in hypotheses.md (commit ab448589) before any code. expand.py and pairs.py make no PyPhi call; PyPhi (lib.py, nhl.py copied from crossover_resum) is used for the TPM check,
Subsystem, intrinsic information, evaluate_partition (every partition) and sia, with no patch.
"""

import argparse
import json
import math
from multiprocessing import Pool
from pathlib import Path

import numpy as np

from org_frontier.studies.crossover_forms import expand as X
from org_frontier.studies.crossover_forms import lib, nhl
from org_frontier.studies.crossover_forms import pairs as P
from org_frontier.studies.crossover_forms import rules as R
from org_frontier.studies.crossover_forms.cuts import Num, ordered_cuts
from org_frontier.studies.crossover_forms.derive import TOL, cond, specs
from org_frontier.studies.crossover_forms.lib import DL, OTHER, cutpt, eps_inf, fam_ev, fam_g, has_dummy, kappa_closed_G, lone_x, pyphi_order, roots_t

RULES = lib.RULES
NEW37 = (((5, 4, 3, 2, 2), 8), ((5, 4, 3, 2, 1), 7), ((5, 4, 2, 2, 1), 6), ((5, 3, 3, 2, 1), 7), ((5, 3, 3, 1, 1), 6), ((5, 3, 2, 2, 1), 5), ((5, 3, 2, 1, 1), 5), ((5, 2, 2, 2, 1), 6), ((5, 2, 2, 1, 1), 5))
USED_RULES = tuple(nhl.OLD.values()) + tuple(nhl.FRESH.values()) + NEW37  # the rules of #1531 (19), #1534 (29) and #1537 (9)
TOL_E = 0.002
POLE = 0.03
HI = 0.62


def thr_mask(w, q):
    n = len(w)
    return sum(1 << p for p in range(1 << n) if sum(w[i] * ((p >> (n - 1 - i)) & 1) for i in range(n)) >= q)


def thr_name(w, q):
    return "t" + "".join(map(str, w)) + "q" + str(q)


def old_pairs():
    """Every pair of #1531, #1534 and #1537 (and more): B a weighted threshold rule of the rules used there with 4 or 5 voters, A = B without voter j (f_A > 1/2, no dummy), d one voter per distinct weight."""
    rs = {}
    for w, q in USED_RULES:
        if len(w) in (4, 5):
            rs[(w, q)] = None
    out = []
    for w, q in rs:
        for j in range(len(w)):
            wa = w[:j] + w[j + 1:]
            if not (Num(wa, q, 0.25).f > 0.5 and not has_dummy(wa, q)):
                continue
            for i in range(len(wa)):
                out.append((w, q, j, wa, i))
    return out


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


def scan(task):
    """One (pair, hub): the exact grid, the exact crossover, the sign check of the [2/2] form on the grid, and, if there is a crossover, every prediction."""
    na, nb, ia, ib, s0, tag = task
    (wa, qa), (wb, qb) = RULES[na], RULES[nb]
    nA, nB = len(wa), len(wb)
    pr = (na, nb, 0, ia, ib)
    xa, xb = lone_x(nA, ia, 0), lone_x(nB, ib, 0)
    plA, plB = X.polys(wa, qa, s0, xa, ia, 1), X.polys(wb, qb, s0, xb, ib, 1)
    rec = dict(tag=tag, na=na, nb=nb, ia=ia, ib=ib, s0=s0, nA=nA, ec=None, h6n=0, h6bad=0, nch=0)
    prev, found = None, None
    for k in range(60):
        eta = 0.495 - 0.005 * k
        p = P.G_pair_at(pr, s0, eta)
        if p is None:
            prev = None
            continue
        v = p[1] - p[0]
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
    if found is None:
        return rec
    ec = found
    de_c = 1 - 2 * ec
    ga, gb = X.series(wa, qa, s0, xa, ia, 1, 9), X.series(wb, qb, s0, xb, ib, 1, 9)
    a = [gb[k] - ga[k] for k in range(1, 10)]
    ca = P.G_pair_at(pr, s0, ec)
    c3 = ca is not None and abs(X.G_form(plA, nA, de_c, "exact") / ca[0] - 1) <= 1e-9 and abs(X.G_form(plB, nB, de_c, "exact") / ca[1] - 1) <= 1e-9
    zs, ps = zeros_poles44(a)
    rec.update(ec=ec, tied=P.pivot_of(na, ia) == P.pivot_of(nb, ib), c3=c3, t44=eta_of(X.pade_root(ga, gb, 4, 4)), t53=eta_of(X.pade_root(ga, gb, 5, 3)),
               r22=eta_of(form_root(plA, nA, plB, nB, "p22")), r11=eta_of(form_root(plA, nA, plB, nB, "p11")), poles=ps, zeros=zs)
    return rec


def err(r, k):
    return math.inf if r.get(k) is None else abs(r[k] - r["ec"])


def kind(r):
    """Descriptive class of a [4/4] miss: doublet (a numerator root and a denominator root within 1e-4, the prediction is that root), near-pole (a pole within 0.03 of the exact delta_c), no pole in (0, 0.8], other."""
    de = 1 - 2 * r["ec"]
    if r["t44"] is not None and any(abs(z - p) <= 1e-4 and abs(z - (1 - 2 * r["t44"])) <= 1e-4 for z in r["zeros"] for p in r["poles"]):
        return "doublet"
    if any(abs(p - de) <= POLE for p in r["poles"]):
        return "near-pole"
    return "no pole" if not r["poles"] else "other"


def groups(rs):
    """The [4/4] misses grouped by (hub, exact eta_c, T44, poles): the same function pair of rules appears under several (A, B, d) names."""
    g = {}
    for r in rs:
        g.setdefault((r["s0"], round(r["ec"], 4), None if r["t44"] is None else round(r["t44"], 4), tuple(round(p, 4) for p in r["poles"])), []).append(r)
    return sorted(g.items(), key=lambda kv: (kv[0][1], kv[0][0]))


def has_pole_near(r, de, tol=POLE):
    return any(abs(p - de) <= tol for p in r["poles"])


def build_family(cr, quick):
    key = lambda r: (r["na"], r["nb"], r["ia"], r["ib"], r["s0"])
    ok = lambda r: r["r22"] is not None and r["nA"] == 4
    tied = sorted([r for r in cr if r["tag"] == "UT" and ok(r) and 0.20 <= r["ec"] < 0.40], key=key)
    nest = sorted([r for r in cr if r["tag"] == "N" and ok(r) and 0.30 <= r["ec"] < 0.40], key=key)
    unt = sorted([r for r in cr if r["tag"] == "UU" and ok(r) and 0.30 <= r["ec"] < 0.40], key=key)
    return tied[:1] if quick else tied[:2] + nest[:2] + unt[:1]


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
    nest = [(na, nb, ia, ib) for na, nb, j, ia, ib in P.pairs_for(5) + P.pairs_for(4)]
    uni = P.unnested_pairs(4, 5) + P.unnested_pairs(3, 4)
    tied = [p for p in uni if P.pivot_of(p[0], p[2]) == P.pivot_of(p[1], p[3])]
    untied = [p for p in uni if P.pivot_of(p[0], p[2]) != P.pivot_of(p[1], p[3])]
    if quick:
        tied, untied = tied[::6], untied[::60]
    tasks = [(*p, s0, tag) for tag, ps in (("N", nest), ("UT", tied), ("UU", untied)) for p in ps for s0 in (0, 1)]
    # ---- controls
    used = {}
    for nm in {t[0] for t in tasks} | {t[1] for t in tasks}:
        w, q = RULES[nm]
        n, m = P.mask_of(nm)
        used[nm] = (n, m)
    c1 = all(R.true_fraction(n, m) > 0.5 and not R.has_dummy_mask(n, m) and all(((m >> p) & 1) <= ((m >> (p | (1 << i))) & 1) for p in range(1 << n) for i in range(n)) and Num(*RULES[nm], 0.25).f > 0.5 and not has_dummy(*RULES[nm])
             for nm, (n, m) in used.items())
    c2 = all(ordered_cuts(k) == pyphi_order(k) for k in (4, 5, 6))
    op = old_pairs()
    older = {(R.canon_mask(len(wa), thr_mask(wa, q)), R.canon_mask(len(w), thr_mask(w, q))) for w, q, j, wa, i in op}
    allthr = {n: set() for n in (3, 4, 5)}
    for w, q in USED_RULES:
        if len(w) in allthr:
            allthr[len(w)].add(R.canon_mask(len(w), thr_mask(w, q)))
    thr_cls = {n: {c for c, t in P.universe(n).items() if t} for n in (5, 4, 3)}
    c4 = tuple(len(thr_cls[n]) for n in (5, 4, 3)) == (44, 8, 2) and all(thr_cls[n] <= allthr[n] for n in (5, 4, 3))
    c5 = all((R.canon_mask(*used[t[0]]), R.canon_mask(*used[t[1]])) not in older for t in tasks)
    print(f"C1 f > 1/2, no dummy voter and monotone for all {len(used)} rules of the sets: {'PASS' if c1 else 'FAIL'}", flush=True)
    print(f"C2 derived ordered partition list equals PyPhi's as a sequence (N = 4, 5, 6): {'PASS' if c2 else 'FAIL'}", flush=True)
    print(f"C4 the universes hold 44, 8, 2 threshold classes (LP) for n = 5, 4, 3 and all of them are functions of rules of #1531, #1534 and #1537: {'PASS' if c4 else 'FAIL'}", flush=True)
    print(f"C5 none of the {len(tasks) // 2} scored pairs is a pair of #1531, #1534 or #1537 ({len(older)} pairs there up to renaming voters): {'PASS' if c5 else 'FAIL'}", flush=True)
    if not (c1 and c2 and c4 and c5):
        raise SystemExit("CONTROL FAILED")
    # ---- scan
    with Pool(jobs) as pool:
        recs = pool.map(scan, tasks, chunksize=8)
    cr = [r for r in recs if r["ec"] is not None]
    c3 = all(r["c3"] for r in cr)
    print(f"C3 the exact polynomial form equals the closed-form G within 1e-9 at all {len(cr)} exact crossovers (A and B): {'PASS' if c3 else 'FAIL'}", flush=True)
    if not c3:
        raise SystemExit("CONTROL FAILED")
    sub = lambda tag: [r for r in cr if r["tag"] == tag]
    sizes = {t: (sum(r["tag"] == t for r in recs), len(sub(t))) for t in ("N", "UT", "UU")}
    print(f"sets: N {len(nest)} pairs, {sizes['N'][1]} crossovers; U-tied {len(tied)} pairs, {sizes['UT'][1]} crossovers; U-untied {len(untied)} pairs, {sizes['UU'][1]} crossovers; "
          f"{sum(r['tag'] != 'N' and r['nA'] == 3 for r in cr)} crossovers at 3 -> 4 voters; {sum(r['nch'] > 1 for r in recs)} (pair, hub) with more than one sign change; {sum(r['ec'] < 0.40 for r in cr)} of {len(cr)} crossovers below 0.40", flush=True)
    out = {}
    nonempty = all(sizes[t][1] > 0 for t in sizes)
    for hn, tag, nm in (("H1", "N", "nested fresh pairs"), ("H2", "UU", "unnested untied pairs"), ("H3", "UT", "tied pairs")):
        s = sub(tag)
        ok = sum(err(r, "r22") <= TOL_E for r in s)
        out[hn] = len(s) > 0 and ok == len(s)
        mx = max([err(r, "r22") for r in s] or [0])
        print(f"{hn} log-[2/2] eta_c within 0.002 of the exact eta_c at {ok} of {len(s)} crossovers of {nm} ({sum(r['ec'] < 0.40 for r in s)} below 0.40; largest error {mx:.6f}): {out[hn]}", flush=True)
        for r in s:
            if err(r, "r22") > TOL_E:
                print(f"  {hn} miss: {r['na']} -> {r['nb']} d={r['ia'] + 1},{r['ib'] + 1} hub {r['s0']}: eta_c {r['ec']:.4f}, predicted {r['r22']}", flush=True)
    mx = max(err(r, "r22") for r in cr)
    out["H4"] = len(cr) > 0 and mx <= 0.001
    print(f"H4 the largest log-[2/2] error over all {len(cr)} crossovers is at most 0.001 (largest {mx:.6f}): {out['H4']}", flush=True)
    ok5 = sum(err(r, "r11") <= 0.005 for r in cr)
    out["H5"] = len(cr) > 0 and ok5 == len(cr)
    print(f"H5 log-[1/1] eta_c within 0.005 at {ok5} of {len(cr)} crossovers (largest error {max(err(r, 'r11') for r in cr):.6f}): {out['H5']}", flush=True)
    n6, b6 = sum(r["h6n"] for r in recs), sum(r["h6bad"] for r in recs)
    out["H6"] = n6 > 0 and b6 == 0
    print(f"H6 sign(G_B[2/2] - G_A[2/2]) equals sign(G_B - G_A) at {n6 - b6} of {n6} grid points (eta 0.200 ... 0.495, a = 1 at both, difference above 1e-6) of {len(recs)} (pair, hub) rows: {out['H6']}", flush=True)
    for r in recs:
        if r["h6bad"]:
            print(f"  H6 miss: {r['na']} -> {r['nb']} d={r['ia'] + 1},{r['ib'] + 1} hub {r['s0']}: eta, exact G_B - G_A, [2/2] form difference at the grid point(s): "
                  + "; ".join(f"{e}, {a:+.2e}, {b:+.2e}" for e, a, b in r["h6miss"]) + (f"; exact eta_c {r['ec']:.4f}, log-[2/2] eta_c {r['r22']:.4f}" if r["ec"] is not None and r["r22"] is not None else "; no exact crossover in range"), flush=True)
    miss = [r for r in cr if err(r, "t44") > TOL_E]
    nopole = [r for r in cr if not has_pole_near(r, 1 - 2 * r["ec"])]
    ok7 = sum(err(r, "t44") <= TOL_E for r in nopole)
    out["H7"] = len(nopole) > 0 and ok7 == len(nopole)
    print(f"H7 at every crossover with no [4/4] pole within 0.03 (in delta) of the exact delta_c the [4/4] eta_c is within 0.002: {ok7} of {len(nopole)} crossovers; "
          f"[4/4] misses {len(miss)} of {len(cr)} ({sum(not has_pole_near(r, 1 - 2 * r['ec']) for r in miss)} of them with no such pole): {out['H7']}", flush=True)
    for (s0_, ec_, t44_, pl_), rs_ in groups(miss):
        print(f"  [4/4] miss (hub {s0_}, {len(rs_)} (A, B, d) rows, tied {sum(r['tied'] for r in rs_)}, e.g. {rs_[0]['na']} -> {rs_[0]['nb']} d={rs_[0]['ia'] + 1},{rs_[0]['ib'] + 1}): eta_c {ec_}, T44 {t44_}, poles {list(pl_)}, delta_c {1 - 2 * ec_:.4f}, T53 {rs_[0]['t53']}", flush=True)
    m8 = [r for r in miss if r["t44"] is not None]
    ok8 = sum(has_pole_near(r, 1 - 2 * r["t44"]) for r in m8)
    out["H8"] = None if not m8 else ok8 == len(m8)
    print(f"H8 every [4/4] miss that has a predicted root has a pole within 0.03 (in delta) of it: {ok8} of {len(m8)} ({len(miss) - len(m8)} misses without a root, not scored): {out['H8'] if m8 else 'not scored'}", flush=True)
    ok9 = sum(err(r, "t53") <= TOL_E for r in miss)
    out["H9"] = None if not miss else ok9 == len(miss)
    print(f"H9 Pade [5/3] of the same coefficients is within 0.002 at {ok9} of {len(miss)} [4/4] misses: {out['H9'] if miss else 'not scored'}", flush=True)
    # ---- PyPhi
    fam, byp, crr, h10, nflip = pyphi_block(build_family(cr, quick), jobs)
    out["H10"] = h10
    print(f"H10 PyPhi's weakest cut switches from branch A to out({{voter 1}}) at {len(fam)} roots with both at e* (per-partition phi as derived, max abs error {max(r['err'] for r in crr):.1e}), "
          f"e* equals eps_inf(G) within 1e-4, sign(e*_B - e*_A) = -sign(G_B - G_A) and it flips across the predicted crossover at {nflip} of {len(byp)} pairs: {h10}", flush=True)
    gaps = [r["sia_gap"] for r in crr]
    out["H11"] = all(r["h7"] for r in crr)
    print(f"H11 PyPhi's sia equals the list-order scan that stops at the first non-positive partition at {sum(r['h7'] for r in crr)} of {len(crr)} points; sia equals the true minimum at "
          f"{sum(abs(gg) <= TOL for gg in gaps)} of {len(crr)} points; sia - true minimum ranges over [{min(gaps):+.6f}, {max(gaps):+.6f}]: {out['H11']}", flush=True)
    show = lambda v: "N" if v is None else ("S" if v else "R")
    print("tally: " + ", ".join(f"{k} {show(out[k])}" for k in ["H1", "H2", "H3", "H4", "H5", "H6", "H7", "H8", "H9", "H10", "H11"]), flush=True)
    if not quick:
        d1 = []
        for w, q, j, wa, i in op:
            if not (R.true_fraction(len(w), thr_mask(w, q)) > 0.5):
                continue
            na, nb = thr_name(wa, q), thr_name(w, q)
            RULES.setdefault(na, (wa, q))
            RULES.setdefault(nb, (w, q))
            ib = i if i < j else i + 1
            for s0 in (0, 1):
                d1.append((na, nb, i, ib, s0, "OLD"))
        seen, d1u = set(), []
        for t in d1:
            if t not in seen:
                seen.add(t)
                d1u.append(t)
        with Pool(jobs) as pool:
            old = [r for r in pool.map(scan, d1u, chunksize=8) if r["ec"] is not None]
        om = [r for r in old if err(r, "t44") > TOL_E]
        print(f"D1 (descriptive, every threshold pair of #1531, #1534 and #1537, {len(old)} crossovers in [0.20, 0.495]) log-[2/2] within 0.002 at {sum(err(r, 'r22') <= TOL_E for r in old)} (largest error {max(err(r, 'r22') for r in old):.6f}), "
              f"log-[1/1] within 0.005 at {sum(err(r, 'r11') <= 0.005 for r in old)}, Pade [4/4] within 0.002 at {sum(err(r, 't44') <= TOL_E for r in old)}, Pade [5/3] within 0.002 at {sum(err(r, 't53') <= TOL_E for r in old)}; "
              f"{sum(r['tied'] for r in old)} of the crossovers are at tied P_d", flush=True)
        import collections
        for nmx, rs_ in (("fresh sets", cr), ("threshold pairs of #1531, #1534, #1537", old)):
            ms_ = [r for r in rs_ if err(r, "t44") > TOL_E]
            cnt = collections.Counter(kind(r) for r in ms_)
            print(f"D4 (descriptive, written after the first quick run) [4/4] misses in the {nmx}: {len(ms_)} of {len(rs_)}; by kind: " + ", ".join(f"{k} {cnt.get(k, 0)}" for k in ("doublet", "near-pole", "no pole", "other"))
                  + f"; [5/3] within 0.002 at {sum(err(r, 't53') <= TOL_E for r in ms_)} of them; tied pairs among them {sum(r['tied'] for r in ms_)}", flush=True)
            for (s0_, ec_, t44_, pl_), rs2 in groups(ms_):
                r = rs2[0]
                print(f"  D4 {kind(r)} (hub {s0_}, {len(rs2)} (A, B, d) rows, tied {sum(x['tied'] for x in rs2)}): eta_c {ec_}, T44 {t44_}, error {err(r, 't44'):.4f}, zeros {[round(z, 4) for z in r['zeros']]}, poles {list(pl_)}, T53 error {err(r, 't53'):.5f}", flush=True)
        errs = sorted(err(r, "r22") for r in cr)
        print(f"D2 (descriptive) log-[2/2] error over the {len(cr)} fresh crossovers: median {errs[len(errs) // 2]:.2e}, 99th percentile {errs[int(0.99 * (len(errs) - 1))]:.2e}, largest {errs[-1]:.2e}; "
              f"log-[1/1] largest {max(err(r, 'r11') for r in cr):.2e}; Pade [4/4] within 0.002 at {sum(err(r, 't44') <= TOL_E for r in cr)}", flush=True)
        for tag in ("N", "UT", "UU"):
            s = sub(tag)
            lo = [r for r in s if r["ec"] < 0.30]
            print(f"D3 (descriptive) {tag}: {len(s)} crossovers, {len(lo)} below 0.30, largest log-[2/2] error below 0.30 {max([err(r, 'r22') for r in lo] or [0]):.2e}, "
                  f"[4/4] within 0.002 at {sum(err(r, 't44') <= TOL_E for r in s)}, [4/4] poles in (0, 0.8] at {sum(bool(r['poles']) for r in s)}", flush=True)
    if a_.write:
        rd = lambda r: {k: (round(v, 8) if isinstance(v, float) else v) for k, v in r.items()}
        res = dict(scores=out, crossovers=[rd(r) for r in cr], h6=dict(points=n6, bad=b6, rows=len(recs)),
                   roots=[dict(rule=nm, s0=s0, x="".join(map(str, x)), e_star=es, eta=eta) for nm, s0, x, es, eta, wr, q in fam], cut_rows=crr,
                   sia_gap=dict(min=min(gaps), max=max(gaps), equal=sum(abs(gg) <= TOL for gg in gaps), points=len(crr)))
        Path(__file__).parent.joinpath("results").mkdir(exist_ok=True)
        Path(__file__).parent.joinpath("results", "results.json").write_text(json.dumps(res, separators=(",", ":"), default=str) + "\n")
    if quick:
        done = all(sizes[t][1] > 0 for t in sizes) and len(fam) >= 4
        print("QUICK RUN COMPLETE: controls pass, every set non-empty, PyPhi roots found; the verdicts are the tally line" if done else "QUICK RUN INCOMPLETE", flush=True)


if __name__ == "__main__":
    main()
