"""crossover_resum: (a) resummed forms (Pade of the series difference; Pade of the logarithm with everything else exact) for the crossover eta_c below 0.40, and
(b) the delta^3 term g_3/g_1 with error bounds K delta^2 and K' delta^3 fixed in advance, on fresh rules, pairs and eta.

python -m org_frontier.studies.crossover_resum.study --jobs 2 --write   # full run
python -m org_frontier.studies.crossover_resum.study --quick            # CI check
Hypotheses fixed in hypotheses.md (commit 984d4271; amendment e64f234d) before any code. expand.py makes no PyPhi call; PyPhi (lib.py, nhl.py copied from near_half_limit) is used for the TPM check,
Subsystem, intrinsic information, evaluate_partition (every partition) and sia, with no patch.
"""

import argparse
import json
import math
from multiprocessing import Pool
from pathlib import Path

from org_frontier.studies.crossover_resum import expand as X
from org_frontier.studies.crossover_resum import lib, nhl
from org_frontier.studies.crossover_resum.cuts import Num, ordered_cuts
from org_frontier.studies.crossover_resum.derive import TOL, cond, specs
from org_frontier.studies.crossover_resum.lib import DL, OTHER, control1, cutpt, eps_inf, fam_ev, fam_g, has_dummy, kappa_closed_G, lone_x, pyphi_order, roots_t

PRIOR = list(nhl.OLD) + list(nhl.FRESH)
_NEW = ((5, 4, 3, 2, 2), 8), ((5, 4, 3, 2, 1), 7), ((5, 4, 2, 2, 1), 6), ((5, 3, 3, 2, 1), 7), ((5, 3, 3, 1, 1), 6), ((5, 3, 2, 2, 1), 5), ((5, 3, 2, 1, 1), 5), ((5, 2, 2, 2, 1), 6), ((5, 2, 2, 1, 1), 5)
NEW = {"w" + "".join(map(str, w)) + "q" + str(q): (w, q) for w, q in _NEW}
lib.RULES.update(NEW)
RULES = lib.RULES
ETAS_B = (0.455, 0.475, 0.4875, 0.4975)
GRID = (0.275, 0.325, 0.375, 0.425, 0.455)
K2, K3 = 80.0, 260.0
LN2 = X.LN2
_cache = {}


def ser(w, q, s0, d):
    key = (w, q, s0, d)
    if key not in _cache:
        x = lone_x(len(w), d, 0)
        _cache[key] = (X.series(w, q, s0, x, d, 1, 9), X.polys(w, q, s0, x, d, 1))
    return _cache[key]


def pairs_of(rules):
    out = []
    for w, q in rules:
        for j in nhl.dvals(w):
            wa = w[:j] + w[j + 1:]
            if not (Num(wa, q, 0.25).f > 0.5 and not has_dummy(wa, q)):
                continue
            for i in nhl.dvals(w, skip=j):
                out.append((wa, w, q, j, i, i if i < j else i - 1, "w" + "".join(map(str, w)) + "q" + str(q)))
    return out


def exact_crossover(pr, s0):
    """First sign change of G_B - G_A as eta decreases from 0.495 to 0.20 (a = 1 at both members), by bisection; None if none."""
    prev = None
    for k in range(60):
        eta = 0.495 - 0.005 * k
        p = nhl.G_pair_at(pr, s0, eta)
        if p is None:
            prev = None
            continue
        v = p[1] - p[0]
        if prev is not None and prev[1] * v < 0:
            lo, hi, vl = eta, prev[0], v
            for _ in range(50):
                m = (lo + hi) / 2
                pm = nhl.G_pair_at(pr, s0, m)
                if pm is None:
                    return None
                vm = pm[1] - pm[0]
                if vl * vm <= 0:
                    hi = m
                else:
                    lo, vl = m, vm
            return (lo + hi) / 2
        prev = (eta, v)
    return None


def form_root(plA, nA, plB, nB, form, hi=0.7):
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


def eta_of(de):
    return None if de is None else (1 - de) / 2


def crossovers(pl):
    out = []
    for pr in pl:
        wa, wb, q, j, ib, ia, nm = pr
        for s0 in (0, 1):
            ec = exact_crossover(pr, s0)
            if ec is None:
                continue
            ga, pa = ser(wa, q, s0, ia)
            gb, pb = ser(wb, q, s0, ib)
            tied = nhl.parts(wa, q, s0, ia)[0]["Pd"] == nhl.parts(wb, q, s0, ib)[0]["Pd"]
            out.append(dict(pair="w" + "".join(map(str, wa)) + "->" + nm, wa=wa, wb=wb, q=q, ia=ia, ib=ib, s0=s0, ec=ec, tied=tied,
                            t44=eta_of(X.pade_root(ga, gb, 4, 4)), t33=eta_of(X.pade_root(ga, gb, 3, 3)),
                            r22=eta_of(form_root(pa, len(wa), pb, len(wb), "p22")), r11=eta_of(form_root(pa, len(wa), pb, len(wb), "p11"))))
    return out


def within(r, k, tol):
    return r[k] is not None and abs(r[k] - r["ec"]) <= tol


def pade_sign(ga, gb, de):
    a = [gb[k] - ga[k] for k in range(1, 10)]
    p, b = X.pade(a, 4, 4)
    num = sum(c * de ** k for k, c in enumerate(p))
    den = sum(c * de ** k for k, c in enumerate(b))
    return 1 if de * num / den > 0 else -1


def build_pyphi_family(cr_list, quick):
    """Amended family (hypotheses.md, Amendment 1): first 3 fresh 4 -> 5 crossovers with eta_c in [0.20, 0.30) and every fresh 3 -> 4 crossover with eta_c in [0.30, 0.40); quick: the first 3 -> 4."""
    key = lambda r: (r["pair"], r["ib"], r["s0"])
    s34 = sorted([r for r in cr_list if len(r["wa"]) == 3 and r["t44"] is not None and 0.30 <= r["ec"] < 0.40], key=key)
    s45 = sorted([r for r in cr_list if len(r["wa"]) == 4 and r["t44"] is not None and 0.20 <= r["ec"] < 0.30], key=key)
    return s34[:1] if quick else s45[:3] + s34


def pyphi_block(fam_pairs, jobs):
    fam, byp = [], []
    for r in fam_pairs:
        c = round(r["t44"], 2)
        got = {}
        for eta in (round(c - 0.01, 4), round(c + 0.01, 4)):
            for role, wv, i in (("A", r["wa"], r["ia"]), ("B", r["wb"], r["ib"])):
                wr = (wv[i],) + wv[:i] + wv[i + 1:]
                nm = f"{role}_{''.join(map(str, wr))}q{r['q']}"
                lib.RULES[nm] = (wr, r["q"])
                x = lone_x(len(wr), 0, 0)
                if nhl.a_of(wr, r["q"], eta, r["s0"], x, 0) != 1:
                    print(f"  root family {nm} eta {eta} hub {r['s0']}: a != 1, not scored", flush=True)
                    continue
                rs = roots_t(fam_g(nm, eta, r["s0"], x))
                if len(rs) == 1:
                    got[(role, eta)] = len(fam)
                    fam.append((nm, r["s0"], x, rs[0], eta, wr, r["q"]))
                else:
                    print(f"  root family {nm} eta {eta} hub {r['s0']}: {len(rs)} roots, not scored", flush=True)
        byp.append((r, got))
    ct = []
    for fi, (nm, s0, x, es, eta, wr, q) in enumerate(fam):
        for dl in DL:
            ct.append((nm, s0, x, eta, fam_ev(len(x), 0, es + dl), "root", f"{fi}:{dl}"))
    print(f"PyPhi roots (dissenter = voter 1, others {OTHER}): {len(fam)}; cut points {len(ct)}", flush=True)
    with Pool(jobs) as pool:
        crr = pool.map(cutpt, ct, chunksize=1)
    print(f"every partition evaluated by PyPhi: {sum(r['n_cuts'] for r in crr)} partitions", flush=True)
    h11 = len(fam) >= 4
    for fi, (nm, s0, x, es, eta, wr, q) in enumerate(fam):
        rr = {r["tag"].split(":")[1]: r for r in crr if r["tag"].split(":")[0] == str(fi)}
        lo, mid, hi = rr[str(-1e-6)], rr["0.0"], rr[str(1e-6)]
        bside = hi if hi["win"] == "B" else lo
        ms = cond(specs(wr, q, eta, bside["ev"], s0, x), bside["c0"])["msets"]
        eg = eps_inf(kappa_closed_G(wr, q, eta, s0, x, 0, 1))
        good = (lo["win"] in ("A", "B") and hi["win"] in ("A", "B") and lo["win"] != hi["win"] and lo["ok"] and hi["ok"] and mid["ok"] and mid["classes"] == ["A", "B"]
                and ms == [(0,)] and all(r["h1"] for r in (lo, mid, hi)) and abs(es - eg) <= 1e-4)
        h11 &= good
        print(f"  root {nm} eta {eta} hub {s0} x={''.join(map(str, x))} e*={es:.9f}: {lo['win']} below, {hi['win']} above, PyPhi at e* {mid['classes']}, B cut severs voters {[m + 1 for m in ms[0]]}; eps_inf from G {eg:.6f}: {good}", flush=True)
    nflip = 0
    for r, got in byp:
        c = round(r["t44"], 2)
        signs = []
        for eta in (round(c - 0.01, 4), round(c + 0.01, 4)):
            if ("A", eta) in got and ("B", eta) in got:
                eA, eB = fam[got[("A", eta)]][3], fam[got[("B", eta)]][3]
                pr = (r["wa"], r["wb"], r["q"], 0, r["ib"], r["ia"], "")
                p = nhl.G_pair_at(pr, r["s0"], eta)
                sg = 1 if eB > eA else -1
                okp = p is not None and sg == (-1 if p[1] > p[0] else 1)
                h11 &= okp
                signs.append(sg)
                print(f"  pair {r['pair']} d={r['ib']} hub {r['s0']} eta {eta}: e* {eA:.6f} (A) -> {eB:.6f} (B), G {p[0]:.5f} -> {p[1]:.5f}: {okp}", flush=True)
        if len(signs) == 2:
            h11 &= signs[0] != signs[1]
            nflip += signs[0] != signs[1]
    h11 &= nflip > 0
    return fam, byp, crr, h11, nflip


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--write", action="store_true")
    ap.add_argument("--jobs", type=int, default=2)
    a_ = ap.parse_args()
    jobs = max(1, min(a_.jobs, 2))
    quick = a_.quick
    new_n = list(NEW)
    pl45 = pairs_of(list(NEW.values()))
    n4 = [v for k, v in RULES.items() if len(v[0]) == 4 and k in PRIOR]
    pl34 = pairs_of(n4)
    fresh_pairs = pl45 + pl34
    c1 = all(Num(w, q, 0.25).f > 0.5 and not has_dummy(w, q) for w, q in RULES.values())
    c2 = all(ordered_cuts(k) == pyphi_order(k) for k in (4, 5, 6))
    # (b) rows
    rn, skn = nhl.rows_for(new_n, ETAS_B)
    rp, skp = nhl.rows_for(PRIOR, ETAS_B)
    for r in rn + rp:
        w, q = RULES[r["nm"]]
        g, pl = ser(w, q, r["s0"], r["d"])
        r["c2"] = g[3] / g[1]
        r["L2"] = r["L1"] + g[3] * r["de"] ** 3
        r["ident"] = abs(X.G_form(pl, len(w), r["de"], "exact") / r["G"] - 1) <= 1e-9
        r["ser9"] = abs(X.at(g, r["de"]) / r["G"] - 1) <= 1e-9
    c3 = all(r["ident"] for r in rn + rp)
    c4 = all(r["ser9"] for r in rn + rp if r["eta"] == 0.4975)
    print(f"C1 f > 1/2 and no dummy voter for all {len(RULES)} rules used: {'PASS' if c1 else 'FAIL'}", flush=True)
    print(f"C2 derived ordered partition list equals PyPhi's as a sequence (N = 4, 5, 6): {'PASS' if c2 else 'FAIL'}", flush=True)
    print(f"C3 the exact polynomial form equals the closed-form G within 1e-9 at all {len(rn) + len(rp)} rows of (b): {'PASS' if c3 else 'FAIL'}", flush=True)
    print(f"C4 the order-9 series equals G within 1e-9 at eta 0.4975 at all {sum(r['eta'] == 0.4975 for r in rn + rp)} rows: {'PASS' if c4 else 'FAIL'}", flush=True)
    if not (c1 and c2 and c3 and c4):
        raise SystemExit("CONTROL FAILED")
    out = {}
    e1 = lambda r: abs(r["L1"] / r["G"] - 1)
    e2 = lambda r: abs(r["L2"] / r["G"] - 1)
    for tag, rows in (("new", rn), ("prior", rp)):
        pass
    allr = rn + rp
    ok1 = sum(e1(r) <= K2 * r["de"] ** 2 for r in allr)
    out["H1"] = ok1 == len(allr) and len(rn) > 0
    print(f"H1 err(L1) <= 80 delta^2 at {ok1} of {len(allr)} rows ({len(rn)} rows of the 9 new rules, {len(rp)} of the 48 prior rules; eta 0.455, 0.475, 0.4875, 0.4975; "
          f"max err/delta^2 {max(e1(r) / r['de'] ** 2 for r in allr):.2f}, new rules {max(e1(r) / r['de'] ** 2 for r in rn):.2f}): {out['H1']}", flush=True)
    for r in allr:
        if e1(r) > K2 * r["de"] ** 2:
            print(f"  H1 miss: {r['nm']} d={r['d']} hub {r['s0']} eta {r['eta']}: {e1(r) / r['de'] ** 2:.2f}", flush=True)
    ok2 = sum(e2(r) <= K3 * r["de"] ** 3 for r in allr)
    out["H2"] = ok2 == len(allr)
    print(f"H2 err(L2) <= 260 delta^3 at {ok2} of {len(allr)} rows (max err/delta^3 {max(e2(r) / r['de'] ** 3 for r in allr):.1f}, new rules {max(e2(r) / r['de'] ** 3 for r in rn):.1f}): {out['H2']}", flush=True)
    for r in allr:
        if e2(r) > K3 * r["de"] ** 3:
            print(f"  H2 miss: {r['nm']} d={r['d']} hub {r['s0']} eta {r['eta']}: {e2(r) / r['de'] ** 3:.1f}", flush=True)
    sub = [r for r in allr if e1(r) > 1e-9]
    ok3 = sum(e2(r) < e1(r) for r in sub)
    out["H3"] = len(sub) > 0 and ok3 == len(sub)
    print(f"H3 err(L2) < err(L1) at {ok3} of {len(sub)} rows with err(L1) > 1e-9: {out['H3']}", flush=True)
    for r in sub:
        if not e2(r) < e1(r):
            print(f"  H3 miss: {r['nm']} d={r['d']} hub {r['s0']} eta {r['eta']}", flush=True)
    s4 = [r for r in allr if r["eta"] in (0.4875, 0.4975)]
    ok4 = sum(e2(r) <= 0.005 for r in s4)
    out["H4"] = len(s4) > 0 and ok4 == len(s4)
    print(f"H4 err(L2) <= 0.5% at {ok4} of {len(s4)} rows (eta 0.4875, 0.4975; max {max(e2(r) for r in s4):.5f}): {out['H4']}", flush=True)
    for r in s4:
        if e2(r) > 0.005:
            print(f"  H4 miss: {r['nm']} d={r['d']} hub {r['s0']} eta {r['eta']}: {e2(r):.5f}", flush=True)
    s5 = [r for r in allr if r["eta"] in (0.4875, 0.4975) and abs(r["c2"]) * r["de"] ** 2 > 1e-7]
    dev = lambda r: abs((r["L1"] / r["G"] - 1) + r["c2"] * r["de"] ** 2) / (abs(r["c2"]) * r["de"] ** 2)
    ok5 = sum(dev(r) <= (0.10 if r["eta"] == 0.4975 else 0.25) for r in s5)
    out["H5"] = len(s5) > 0 and ok5 == len(s5)
    print(f"H5 the L1 error equals -c_2 delta^2 within 10% at eta 0.4975 and 25% at 0.4875 at {ok5} of {len(s5)} rows (largest deviation {max(dev(r) for r in s5 if r['eta'] == 0.4975):.3f} at 0.4975, "
          f"{max(dev(r) for r in s5 if r['eta'] == 0.4875):.3f} at 0.4875): {out['H5']}", flush=True)
    for r in s5:
        if dev(r) > (0.10 if r["eta"] == 0.4975 else 0.25):
            print(f"  H5 miss: {r['nm']} d={r['d']} hub {r['s0']} eta {r['eta']}: {dev(r):.3f}", flush=True)
    # (a)
    cr = crossovers(fresh_pairs)
    lowc = [r for r in cr if r["ec"] < 0.40]
    print(f"fresh pairs: {len(pl45)} with 4 -> 5 voters (B among the 9 new rules), {len(pl34)} with 3 -> 4 voters; exact crossovers in [0.20, 0.495]: {len(cr)} ({len(lowc)} below 0.40, {sum(r['tied'] for r in cr)} at tied P_d)", flush=True)
    for tag, key, hn in (("H6", "t44", "Pade [4/4] of the series difference"), ("H7", "r22", "Pade [2/2] logarithm form"), ("H8", "r11", "Pade [1/1] logarithm form")):
        ok = sum(within(r, key, 0.002) for r in cr)
        okl = sum(within(r, key, 0.002) for r in lowc)
        errs = [abs(r[key] - r["ec"]) for r in cr if r[key] is not None]
        out[tag] = len(cr) > 0 and ok == len(cr)
        print(f"{tag} {hn}: eta_c within 0.002 of the exact eta_c at {ok} of {len(cr)} fresh crossovers ({okl} of {len(lowc)} below 0.40; largest error {max(errs):.6f}): {out[tag]}", flush=True)
        for r in cr:
            if not within(r, key, 0.002):
                print(f"  {tag} miss: {r['pair']} d={r['ib']} hub {r['s0']}: eta_c {r['ec']:.4f}, predicted {r[key]}", flush=True)
    bad33 = [r for r in cr if not within(r, "t33", 0.005)]
    out["H9"] = len(bad33) > 0
    print(f"H9 Pade [3/3] misses 0.005 at {len(bad33)} of {len(cr)} fresh crossovers (largest error {max([abs(r['t33'] - r['ec']) if r['t33'] is not None else 9 for r in cr]):.4f}): {out['H9']}", flush=True)
    # H10 sign grid
    rows10, sk10 = [], 0
    for pr in fresh_pairs:
        wa, wb, q, j, ib, ia, nm = pr
        for s0 in (0, 1):
            ga, pa = ser(wa, q, s0, ia)
            gb, pb = ser(wb, q, s0, ib)
            for eta in GRID:
                p = nhl.G_pair_at(pr, s0, eta)
                if p is None or abs(p[1] - p[0]) <= 1e-6:
                    sk10 += 1
                    continue
                de = 1 - 2 * eta
                ex = 1 if p[1] > p[0] else -1
                s_pade = pade_sign(ga, gb, de)
                s_r22 = 1 if X.G_form(pb, len(wb), de, "p22") > X.G_form(pa, len(wa), de, "p22") else -1
                rows10.append((s_pade == ex, s_r22 == ex, nm, ib, s0, eta))
    ok10 = sum(a and b for a, b, *_ in rows10)
    out["H10"] = len(rows10) > 0 and ok10 == len(rows10)
    print(f"H10 on the sign grid (eta 0.275 ... 0.455) both the Pade [4/4] sign and the [2/2] logarithm-form sign equal sign(G_B - G_A) at {ok10} of {len(rows10)} (pair, hub, eta) rows "
          f"({sk10} skipped for a != 1 or a difference below 1e-6; Pade alone {sum(a for a, *_ in rows10)}, [2/2] alone {sum(b for _, b, *_ in rows10)}): {out['H10']}", flush=True)
    for a, b, nm, ib, s0, eta in rows10:
        if not (a and b):
            print(f"  H10 miss: {nm} d={ib} hub {s0} eta {eta}: Pade {a}, log form {b}", flush=True)
    # PyPhi
    reg = [r for r in cr if len(r["wa"]) == 4 and r["t44"] is not None and 0.30 <= r["ec"] <= 0.40]
    print(f"H11 (as registered: the first 3 fresh 4 -> 5 crossovers with eta_c in [0.30, 0.40]) the set is empty ({len(reg)} crossovers): not scored", flush=True)
    fam, byp, crr, h11, nflip = pyphi_block(build_pyphi_family(cr, quick), jobs)
    out["H11p"] = h11
    print(f"H11' PyPhi's weakest cut switches from branch A to out({{voter 1}}) at {len(fam)} roots with both at e* (per-partition phi as derived, max abs error {max(r['err'] for r in crr):.1e}), "
          f"e* equals eps_inf(G) within 1e-4, sign(e*_B - e*_A) = -sign(G_B - G_A) and it flips across the predicted crossover at {nflip} of {len(byp)} pairs: {h11}", flush=True)
    gaps = [r["sia_gap"] for r in crr]
    out["H12"] = all(r["h7"] for r in crr)
    print(f"H12 PyPhi's sia equals the list-order scan that stops at the first non-positive partition at {sum(r['h7'] for r in crr)} of {len(crr)} points; sia equals the true minimum at "
          f"{sum(abs(gg) <= TOL for gg in gaps)} of {len(crr)} points; sia - true minimum ranges over [{min(gaps):+.6f}, {max(gaps):+.6f}]: {out['H12']}", flush=True)
    sc = {k: out[k] for k in ["H1", "H2", "H3", "H4", "H5", "H6", "H7", "H8", "H9", "H10", "H11p", "H12"]}
    print("tally: " + ", ".join(f"{k.replace('H11p', 'H11, H11' + chr(39))} {'S' if v else 'R'}" if k != "H11p" else f"H11 N, H11' {'S' if v else 'R'}" for k, v in sc.items()), flush=True)
    if not quick:
        old = crossovers(nhl.pair_list())
        for key, nmx in (("t44", "Pade [4/4]"), ("t33", "Pade [3/3]"), ("r22", "[2/2] log form"), ("r11", "[1/1] log form")):
            print(f"D1 (descriptive, the feasibility set of #1534: {len(old)} crossovers) {nmx} within 0.002 at {sum(within(r, key, 0.002) for r in old)}, within 0.005 at {sum(within(r, key, 0.005) for r in old)}", flush=True)
    if a_.write:
        rd = lambda r: {k: (round(v, 8) if isinstance(v, float) else v) for k, v in r.items() if k not in ("wa", "wb")}
        res = dict(scores=sc, new_rules=NEW, rows_new=[rd(r) for r in rn], rows_prior=[rd(r) for r in rp], crossovers=[rd(r) for r in cr], sign_grid=rows10,
                   roots=[dict(rule=nm, s0=s0, x="".join(map(str, x)), e_star=es, eta=eta) for nm, s0, x, es, eta, wr, q in fam], cut_rows=crr,
                   sia_gap=dict(min=min(gaps), max=max(gaps), equal=sum(abs(gg) <= TOL for gg in gaps), points=len(crr)))
        Path(__file__).parent.joinpath("results").mkdir(exist_ok=True)
        Path(__file__).parent.joinpath("results", "results.json").write_text(json.dumps(res, separators=(",", ":"), default=str) + "\n")
    if quick:
        print("QUICK PASS" if all(sc.values()) else "QUICK FAIL", flush=True)


if __name__ == "__main__":
    main()
