"""voter_reliability: voters with their own flip probabilities eps_j; the weakest cut targets the most reliable disagreeing voters.

python -m org_frontier.studies.voter_reliability.study --jobs 2 --write   # full run
python -m org_frontier.studies.voter_reliability.study --quick            # CI check
Hypotheses fixed in hypotheses.md (commit 51b64fac) before any code of this study; derive.py makes no PyPhi call, PyPhi is used for the TPM check,
Subsystem, intrinsic information, evaluate_partition (every partition) and sia, with no patch.
"""

import argparse
import json
import math
import os
from itertools import product
from multiprocessing import Pool
from pathlib import Path

os.environ.setdefault("PYPHI_WELCOME_OFF", "true")

import numpy as np  # noqa: E402
import pyphi  # noqa: E402
from pyphi import new_big_phi  # noqa: E402
from pyphi.conf import config  # noqa: E402
from pyphi.exceptions import StateUnreachableError  # noqa: E402
from pyphi.partition import system_partitions  # noqa: E402
from pyphi.utils import is_positive  # noqa: E402

from org_frontier.probes.weighted_quorum.input_noise.probe_input_noise import input_tpm  # noqa: E402
from org_frontier.probes.weighted_quorum.probe_weighted_quorum import cm_numeric, labels_for, table_of  # noqa: E402
from org_frontier.studies.voter_reliability.cuts import Num, ordered_cuts  # noqa: E402
from org_frontier.studies.voter_reliability.derive import (  # noqa: E402
    G_lam, TIE, TOL, a_star, cut_phis, derived_list, effect_argmax, eta_star, family, homog_partner, lam, mask_J, noisy_tpm, old_family, specs, t_of, targeting, tval,
    vectors, weakest)

pyphi.config.PROGRESS_BARS = False
pyphi.config.PARALLEL = False

RULES = {
    "1of2": ((1, 1), 1), "1of3": ((1, 1, 1), 1), "1of4": ((1,) * 4, 1), "2of4": ((1,) * 4, 2),
    "w211q2": ((2, 1, 1), 2), "w2111q2": ((2, 1, 1, 1), 2), "w3211q2": ((3, 2, 1, 1), 2), "w3211q3": ((3, 2, 1, 1), 3),
}
ETAS = (0.15, 0.25, 0.45)
ETA_D = (0.15, 0.45)
ETA_P = (0.05, 0.15, 0.25, 0.35, 0.45)
ETA_CUT = 0.25
CUT_RULES = {2: ("1of2",), 3: ("1of3", "w211q2"), 4: ("1of4", "w3211q3")}
CUT_X4 = [(1, 0, 0, 0), (1, 1, 0, 0), (0, 1, 1, 1)]
KX = {3: [(0, 0, 1), (1, 1, 0)], 4: [(0, 0, 0, 1), (1, 1, 1, 0)]}


def disagreeing(n):
    return [x for x in product((0, 1), repeat=n) if 0 < sum(x) < n]


def vec_str(ev):
    return "(" + ",".join(f"{e:.7g}" for e in ev) + ")"


def pick(n, quick):
    """Vectors used for n voters; the quick run uses a subset for n = 3."""
    vs = vectors(n)
    if quick and n == 3:
        vs = [v for v in vs if (v[0] == "hom" and v[2][0] == 0.25) or (v[0] == "graded" and v[2] == (0.02, 0.1, 0.4)) or (v[0] in ("cswitch", "kswitch") and (v[1] is None or abs(v[1]) <= 1e-6))]
    return vs


def network(w, q, eta, ev):
    tpm = noisy_tpm(w, q, eta, ev)
    return tpm, pyphi.Network(tpm, cm=cm_numeric(tpm), node_labels=labels_for(len(w)))


def prob_of_state(tpm, s):
    out = []
    for k in range(tpm.shape[0]):
        p = 1.0
        for j in range(len(s)):
            p *= tpm[k, j] if s[j] == 1 else 1 - tpm[k, j]
        out.append(p)
    return out


def cm_of(part, N):
    return tuple(tuple(int(v) for v in r) for r in np.array(part.cut_matrix(N), dtype=int))


def pyphi_order(N):
    _, net = network((1,) * (N - 1), 1, 0.25, (0.1,) * (N - 1))
    sub = pyphi.Subsystem(net, (0,) * N)
    return [cm_of(p, N) for p in system_partitions(sub.node_indices, node_labels=sub.node_labels, partition_scheme=config.SYSTEM_PARTITION_TYPE)]


def control1(args):
    nm, ev0 = args
    w, q = RULES[nm]
    n = len(w)
    ok = np.array_equal(noisy_tpm(w, q, 0.25, (0.0,) * n), input_tpm(table_of(w, q), n, 0.25))
    h = Num(tuple(w), q, 0.25)
    for ev in (ev0, tuple(0.4 / (j + 1) for j in range(n))):
        t = noisy_tpm(w, q, 0.25, ev)
        for k in range(t.shape[0]):
            st = tuple((k >> i) & 1 for i in range(n + 1))
            ok &= abs(h.pS1[st[1:]] - t[k, 0]) <= 1e-15 and all(t[k, j + 1] == ((1 - ev[j]) if st[0] else ev[j]) for j in range(n))
    return bool(ok)


def cheap(args):
    nm, s0, x, tag, eta, ev, vg, dl = args
    w, q = RULES[nm]
    n = len(w)
    s = (s0,) + x
    tpm, net = network(w, q, eta, ev)
    ps = prob_of_state(tpm, s)
    sp = specs(w, q, eta, ev, s0, x)
    out = dict(rule=nm, s0=s0, x="".join(map(str, x)), tag=tag, eta=eta, ev=ev, vg=vg, dl=dl, n=n, h1=min(ps) > 0)
    try:
        sub = pyphi.Subsystem(net, s)
        out["built"] = True
    except StateUnreachableError:
        out["built"] = False
        return out
    ss = new_big_phi.system_intrinsic_information(sub)
    es, cs = tuple(ss.effect.state), tuple(ss.cause.state)
    iie, iic = float(ss.effect.intrinsic_information), float(ss.cause.intrinsic_information)
    plain = 1 if 2 * sum(x) > n else (0 if 2 * sum(x) < n else None)
    out.update(eff="".join(map(str, es)), cau="".join(map(str, cs)), h2=es == sp["eff"] and abs(iie - sp["ii_e"]) <= TOL,
               h5=any(cs == (c0,) + sp["ystar"] for c0 in sp["c0s"]) and abs(iic - sp["ii_c"]) <= TOL, tie=sp["tie"],
               wdiff=plain is not None and sp["c0s"] != (plain,), c0=cs[0], c0s=sp["c0s"])
    return out


def cutpt(args):
    nm, s0, x, eta, ev, vg, dl = args
    w, q = RULES[nm]
    n = len(w)
    N = n + 1
    s = (s0,) + x
    _, net = network(w, q, eta, ev)
    sub = pyphi.Subsystem(net, s)
    ss = new_big_phi.system_intrinsic_information(sub)
    c0 = tuple(ss.cause.state)[0]
    sp = specs(w, q, eta, ev, s0, x)
    rows = derived_list(sp, c0)
    dmap = {r[0]: r for r in rows}
    pyr = []
    for p in system_partitions(sub.node_indices, node_labels=sub.node_labels, partition_scheme=config.SYSTEM_PARTITION_TYPE):
        e = new_big_phi.evaluate_partition(p, sub, ss)
        pyr.append((cm_of(p, N), float(e.cause.phi), float(e.effect.phi), float(e.phi), float(e.normalized_phi)))
    same_set = {r[0] for r in pyr} == set(dmap)
    err_c = max(abs(r[1] - dmap[r[0]][2]) for r in pyr if r[0] in dmap)
    err_e = max(abs(r[2] - dmap[r[0]][3]) for r in pyr if r[0] in dmap)
    best = min(r[4] for r in pyr)
    tied = [r for r in pyr if r[4] - best <= TIE]
    phi_true = max(r[3] for r in tied)
    set_true = {r[0] for r in tied}
    phi_der, set_der, _ = weakest(rows)
    fphi, fset, fJ, _ = family(sp, c0)
    jsets = sorted(tuple(j for j in range(n) if cm[0][j + 1]) for cm in set_true)
    m0 = all(mask_J(cm)[0] == 0 for cm in set_true)
    tg = [targeting(sp, c0, set(J)) for J in jsets]
    D = [j for j in range(n) if x[j] != c0]
    so = new_big_phi.sia(sub)
    sia_cm = cm_of(so.partition, N) if so.partition is not None else None
    seq, bkey, brow = [], (math.inf, math.inf), None
    for cm in ordered_cuts(N):
        r = dmap[cm]
        key = (r[4] / r[1], -r[4])
        if key < bkey:
            bkey, brow = key, r
        seq.append((cm, key))
        if not is_positive(r[4]):
            break
    prefix_tied = {cm for cm, key in seq if key[0] - bkey[0] <= TIE and abs(key[1] - bkey[1]) <= TOL}
    t = t_of(sp, c0)
    sub_rows = [r for r in rows if mask_J(r[0])[0] == 0 or mask_J(r[0])[1] == 0]
    p3phi, p3set, _ = weakest(sub_rows)
    wins = [(mask_J(cm)[0], mask_J(cm)[1], dmap[cm][2], dmap[cm][3]) for cm in sorted(set_true)]
    return dict(rule=nm, s0=s0, x="".join(map(str, x)), eta=eta, ev=ev, vg=vg, dl=dl, n=n, c0=c0, D=D, n_cuts=len(pyr), phi_true=phi_true, phi_der=phi_der, phi_fam=fphi,
                h6=same_set and err_c <= TOL and err_e <= TOL, err=max(err_c, err_e), n_true=len(set_true), n_fam=len(fset), jsets=jsets, fam_jsets=fJ, m0=m0,
                neg=phi_true < -TOL, h8b=abs(phi_true - fphi) <= TOL and set_true == fset, der_eq=abs(phi_der - fphi) <= TOL and set_der == fset,
                tg=tg, targ=m0 and all(all(z) for z in tg), proper=any(set(J) < set(D) for J in jsets), pi=sp["pi"], phi_j0=sp["pi"] * t[0],
                wins=wins, p3=abs(p3phi - phi_true) <= TOL and p3set == set_true, sia_phi=float(so.phi), sia_gap=float(so.phi) - phi_true, h12=abs(float(so.phi) - brow[4]) <= TOL and (sia_cm in prefix_tied if sia_cm is not None else False))


def derived_grid(args):
    """H8(a) and H13, no PyPhi: all vectors and both eta of the derived grid for one (rule, s0, x)."""
    nm, s0, x, quick = args
    w, q = RULES[nm]
    tot = ok = neg = t13 = ok13 = ptot = pmiss = pp3 = 0
    bad = []
    pinfo = []
    for vg, dl, ev in pick(len(w), quick):
        for eta in ETA_D:
            sp = specs(w, q, eta, ev, s0, x)
            for c0 in sp["c0s"]:
                phi, st, _ = weakest(derived_list(sp, c0))
                fphi, fset, fJ, _ = family(sp, c0)
                good = abs(phi - fphi) <= TOL and st == fset
                tot += 1
                ok += good
                neg += phi < -TOL
                if not good:
                    bad.append((nm, s0, "".join(map(str, x)), eta, vec_str(ev), c0, phi, fphi, len(st), len(fset)))
                if vg == "hom":
                    ophi, ocnt = old_family(sp, c0)
                    t13 += 1
                    ok13 += abs(ophi - fphi) <= TOL and ocnt == len(fset)
    for vg, dl, ev in pick(len(w), quick):
        for eta in ETA_P:
            sp = specs(w, q, eta, ev, s0, x)
            for c0 in sp["c0s"]:
                rows_ = derived_list(sp, c0)
                phi, st, _ = weakest(rows_)
                fphi, fset, fJ, _ = family(sp, c0)
                ptot += 1
                is_miss = not (abs(phi - fphi) <= TOL and st == fset)
                pmiss += is_miss
                pinfo.append((min(ev[j] for j in range(len(w)) if x[j] != c0), bool(is_miss)))
                s_ = [r for r in rows_ if mask_J(r[0])[0] == 0 or mask_J(r[0])[1] == 0]
                p3phi, p3set, _ = weakest(s_)
                pp3 += abs(p3phi - phi) <= TOL and p3set == st
    return tot, ok, neg, t13, ok13, bad, ptot, pmiss, pp3, pinfo


def h3_scan(nm):
    """For every vector and every disagreeing pattern: does the derived effect hub value change over eta in (0, 1/2) exactly when t(x) = 0?"""
    w, q = RULES[nm]
    n = len(w)
    etas = [0.0005 + 0.001 * k for k in range(499)]
    hs = [Num(tuple(w), q, e) for e in etas]
    res = []
    for vg, dl, ev in vectors(n):
        lm = lam(ev)
        for x in disagreeing(n):
            signs = {1 if G_lam(h.pS1[x], h.f, lm) > 0 else 0 for h in hs}
            res.append((len(signs) == 2) == (tval(w, q, x) == 0))
    return res


def onset_row(args):
    nm, x, quick = args
    w, q = RULES[nm]
    out = []
    for vg, dl, ev in pick(len(w), quick):
        e1 = eta_star(w, q, x, lam(ev))
        e2 = eta_star(w, q, x, lam(homog_partner(ev)))
        full = None
        if e1 is not None:
            full = []
            for s0 in (0, 1):
                lo = effect_argmax(w, q, x, s0, e1 - 1e-7, ev)[0]
                hi = effect_argmax(w, q, x, s0, e1 + 1e-7, ev)[0]
                full.append(lo == (0,) + (s0,) * len(w) and hi == (1,) + (s0,) * len(w))
        out.append((vec_str(ev), ev, e1, e2, full))
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--write", action="store_true")
    ap.add_argument("--jobs", type=int, default=2)
    a = ap.parse_args()
    jobs = max(1, min(a.jobs, 2))
    quick = a.quick
    names = ["1of2", "w211q2"] if quick else list(RULES)
    with Pool(jobs) as pool:
        c1l = pool.map(control1, [(nm, (0.1,) * len(RULES[nm][0])) for nm in names], chunksize=1)
    c1 = all(c1l)
    c2 = all(ordered_cuts(N) == pyphi_order(N) for N in (3, 4, 5))
    print(f"C1 the TPM builder equals input_tpm at eps = 0 and the voter columns are eps_j or 1 - eps_j by the hub bit, the hub column the derived P(x; eta) ({len(names)} rules): {'PASS' if c1 else 'FAIL'}", flush=True)
    print(f"C2 derived ordered partition list equals PyPhi's as a sequence (N = 3, 4, 5): {'PASS' if c2 else 'FAIL'}", flush=True)
    if not (c1 and c2):
        raise SystemExit("CONTROL FAILED")
    fgt = all(Num(tuple(RULES[nm][0]), RULES[nm][1], 0.25).f > 0.5 for nm in RULES)
    print(f"f > 1/2 for all 8 rules: {fgt}", flush=True)
    for n in (2, 3, 4):
        print(f"vectors n = {n}: " + "; ".join(f"{vg}{'' if dl is None else f'[{dl:+g}]'} {vec_str(ev)}" for vg, dl, ev in pick(n, quick)), flush=True)
    # H3
    with Pool(jobs) as pool:
        h3r = pool.map(h3_scan, list(RULES), chunksize=1)
    h3n = sum(len(r) for r in h3r)
    h3 = fgt and all(all(r) for r in h3r)
    print(f"H3 the derived scan of the effect hub value over eta changes sign exactly for the patterns with t(x) = 0, at {sum(sum(r) for r in h3r)} of {h3n} (rule, pattern, vector) combinations: {h3}", flush=True)
    # onset table, H4a
    pats = [(nm, x) for nm in names for x in disagreeing(len(RULES[nm][0])) if tval(*RULES[nm], x) == 0]
    with Pool(jobs) as pool:
        orows = pool.map(onset_row, [(nm, x, quick) for nm, x in pats], chunksize=1)
    tab = {}
    n4a = ok4a = nfull = okfull = 0
    for (nm, x), rows_ in zip(pats, orows):
        for lab, ev, e1, e2, full in rows_:
            tab[(nm, x, ev)] = e1
            n4a += 1
            ok4a += e1 is not None and e2 is not None and abs(e1 - e2) < 1e-11
            if full is not None:
                nfull += len(full)
                okfull += sum(full)
    print(f"onset eta*(x; eps) for the homogeneous controls and one graded vector (the full table is in results.json when written):", flush=True)
    for (nm, x), rows_ in zip(pats, orows):
        sel = [r for r in rows_ if r[1] in {v[2] for v in pick(len(x), quick) if v[0] == "hom"} | {pick(len(x), quick)[2][2]}]
        print(f"  {nm:8s} x={''.join(map(str, x))} " + " ".join(f"{r[0]}:{r[2]:.9f}" for r in sel), flush=True)
    h4a = ok4a == n4a and okfull == nfull
    print(f"H4a eta*(x; eps) equals the onset of the homogeneous vector with the same product of theta_j (|diff| < 1e-11) at {ok4a} of {n4a} (pattern, vector) pairs; and the "
          f"full-definition effect argmax (no shortcut, all 2^N next states) is (0, s0^n) at eta* - 1e-7 and (1, s0^n) at eta* + 1e-7 at {okfull} of {nfull} (pattern, vector, hub value) triples: {h4a}", flush=True)
    # cheap
    tasks, nst = [], 0
    for nm in names:
        w, q = RULES[nm]
        n = len(w)
        for vg, dl, ev in pick(n, quick):
            for x in disagreeing(n):
                for s0 in (0, 1):
                    for eta in ETAS:
                        tasks.append((nm, s0, x, f"{eta}", eta, ev, vg, dl))
                    e1 = tab.get((nm, x, ev))
                    if e1 is not None:
                        tasks.append((nm, s0, x, "onset-5e-6", e1 - 5e-6, ev, vg, dl))
                        tasks.append((nm, s0, x, "onset+5e-6", e1 + 5e-6, ev, vg, dl))
    nst = sum(len(disagreeing(len(RULES[nm][0]))) * 2 for nm in names)
    gtasks = [(nm, s0, x, quick) for nm in names for x in disagreeing(len(RULES[nm][0])) for s0 in (0, 1)]
    with Pool(jobs) as pool:
        rows = pool.map(cheap, tasks, chunksize=8)
        dg = pool.map(derived_grid, gtasks, chunksize=1)
    print(f"states: {nst} (rule, hub value, voters) disagreeing states of {len(names)} rules; {len(rows)} cheap points", flush=True)
    h1 = all(r["h1"] and r["built"] for r in rows)
    print(f"H1 every previous state has p(s | c) > 0 and Subsystem accepts the state, with no patch, at {sum(r['h1'] and r['built'] for r in rows)} of {len(rows)} points: {h1}", flush=True)
    rr = [r for r in rows if r["built"]]
    h2 = all(r["h2"] for r in rr)
    print(f"H2 PyPhi's effect state and ii_e equal (a*, s0^n) and V0 P_a [log2(P_a/f_a) + 1 - log2(1 + prod theta_j)] at {sum(r['h2'] for r in rr)} of {len(rr)} points: {h2}", flush=True)
    on = [r for r in rr if r["tag"].startswith("onset")]
    h4b = all((r["eff"][0] == "0") == (r["tag"] == "onset-5e-6") and r["eff"][1:] == str(r["s0"]) * r["n"] for r in on)
    no = [r for r in rr if not r["tag"].startswith("onset") and not any((r["rule"], tuple(int(c) for c in r["x"]), r["ev"]) == k for k in [])]
    no = [r for r in no if (r["rule"], tuple(int(c) for c in r["x"]), r["ev"]) not in tab]
    h4c = all(r["eff"] == "1" + str(r["s0"]) * r["n"] for r in no)
    print(f"H4b effect state (0, s0^n) at eta* - 5e-6 and (1, s0^n) at eta* + 5e-6 at {len(on)} onset probes: {h4b}; H4c (1, s0^n) at {len(no)} points of patterns without an onset: {h4c}", flush=True)
    wd = [r for r in rr if r["wdiff"]]
    h5 = all(r["h5"] for r in rr) and len(wd) > 0
    print(f"H5 PyPhi's cause state is (c0*, y*) with c0* the reliability-weighted majority and ii_c = pi* log2(2^N pi*) at {sum(r['h5'] for r in rr)} of {len(rr)} points "
          f"({sum(r['tie'] for r in rr)} with an exact tie); points where the weighted and plain majority differ: {len(wd)}, PyPhi follows the weighted one at {sum(r['h5'] for r in wd)}: {h5}", flush=True)
    # H10 c0 switch
    sw = [r for r in rr if r["vg"] == "cswitch" and r["dl"] is not None and r["x"] in ("1" + "0" * (r["n"] - 1), "0" + "1" * (r["n"] - 1))]
    h10 = len(sw) > 0 and all(r["c0"] == (int(r["x"][0]) if r["dl"] < 0 else 1 - int(r["x"][0])) for r in sw)
    print(f"H10 weighted-majority switch: c0* is voter 1's value for eps_1 below b and the opposite above, at {sum(r['c0'] == (int(r['x'][0]) if r['dl'] < 0 else 1 - int(r['x'][0])) for r in sw)} of {len(sw)} points "
          f"(n = 3 and 4, both hub values, three eta, both rules, deltas -1e-4, -1e-6, +1e-6, +1e-4): {h10}", flush=True)
    for dl in sorted({r["dl"] for r in sw}):
        s_ = [r for r in sw if r["dl"] == dl]
        print(f"  delta {dl:+g}: " + ", ".join(f"n={n_} x={x_}: c0 {sorted({r['c0'] for r in s_ if r['n'] == n_ and r['x'] == x_})}" for n_ in sorted({r['n'] for r in s_}) for x_ in sorted({r['x'] for r in s_ if r['n'] == n_})), flush=True)
    # derived grid
    tot, ok, negd = sum(d[0] for d in dg), sum(d[1] for d in dg), sum(d[2] for d in dg)
    t13, ok13 = sum(d[3] for d in dg), sum(d[4] for d in dg)
    print(f"H8a derived list (no PyPhi): minimum equals the closed form, Phi and tie set, at {ok} of {tot} (state, vector, eta, c0) combinations: {ok == tot}; Phi negative at {negd} of {tot}", flush=True)
    for d in dg:
        for b in d[5][:3]:
            print("  H8a miss:", b, flush=True)
    h13 = t13 > 0 and ok13 == t13
    pinfo = [z for d in dg for z in d[9]]
    mm = [e for e, m in pinfo if m]
    if mm:
        lo_e = min(mm)
        sel_ = [m for e, m in pinfo if e >= lo_e - 1e-12]
        print(f"P3 (post hoc) the smallest eps of the most reliable disagreeing voter over the {len(mm)} misses is {lo_e:g}; among the {len(sel_)} combinations with that eps at least as large, {sum(sel_)} miss; "
              f"among the {len(pinfo) - len(sel_)} combinations with a smaller one, 0 miss: {sum(1 for e, m in pinfo if e < lo_e - 1e-12 and m) == 0}", flush=True)
    ptot, pmiss, pp3 = sum(d[6] for d in dg), sum(d[7] for d in dg), sum(d[8] for d in dg)
    print(f"P1 (post hoc, not pre-registered) derived list at eta = {', '.join(map(str, ETA_P))}: the closed form of H8 misses the minimum at {pmiss} of {ptot} (state, vector, eta, c0) combinations; "
          f"the minimum over the union of the cuts with M empty and the cuts with J empty equals the true minimum at {pp3} of {ptot}", flush=True)
    print(f"H13 for the homogeneous vectors the closed form equals #1506's (Phi and tie count) at {ok13} of {t13} combinations: {h13}", flush=True)
    # cut points
    ct = []
    for n in (2, 3, 4):
        for nm in CUT_RULES[n]:
            if nm not in names:
                continue
            for vg, dl, ev in pick(n, quick):
                if vg == "cswitch":
                    xs = [(1,) + (0,) * (n - 1), (0,) + (1,) * (n - 1)]
                elif vg == "kswitch":
                    xs = KX[n]
                else:
                    xs = disagreeing(n) if n <= 3 else CUT_X4
                if quick and n == 3 and nm != "w211q2":
                    continue
                for x in xs:
                    for s0 in (0, 1):
                        ct.append((nm, s0, x, ETA_CUT, ev, vg, dl))
    with Pool(jobs) as pool:
        cr = pool.map(cutpt, ct, chunksize=1)
    print(f"cut points: {len(cr)}, every partition evaluated by PyPhi: {sum(r['n_cuts'] for r in cr)} partitions", flush=True)
    summ = {}
    for r in cr:
        summ.setdefault((r["rule"], vec_str(r["ev"])), []).append(r)
    for (nm, vs), g in summ.items():
        js = sorted({tuple(j + 1 for j in J) for r in g for J in r["jsets"]})
        print(f"  {nm:7s} eps={vs:34s} points {len(g):2d} Phi true in [{min(r['phi_true'] for r in g):+.6f}, {max(r['phi_true'] for r in g):+.6f}] "
              f"max |closed - PyPhi| {max(abs(r['phi_true'] - r['phi_fam']) for r in g):.1e} J sets seen {js} ties {sorted({r['n_true'] for r in g})}", flush=True)
    h7 = all(r["neg"] for r in cr)
    h6 = all(r["h6"] for r in cr)
    h8b = all(r["h8b"] for r in cr)
    print(f"H6 PyPhi's cause phi and effect phi equal the derived phi_c and phi_e for every partition, at {sum(r['h6'] for r in cr)} of {len(cr)} points (max abs error {max(r['err'] for r in cr):.1e}): {h6}", flush=True)
    print(f"H7 the true minimum over all cuts is negative at {sum(r['neg'] for r in cr)} of {len(cr)} points: {h7}", flush=True)
    print(f"H8b PyPhi's true minimum equals the closed form (Phi and tie set) at {sum(r['h8b'] for r in cr)} of {len(cr)} points: {h8b}", flush=True)
    for r in cr:
        if not r["h8b"]:
            print(f"  H8b miss: {r['rule']} hub {r['s0']} voters {r['x']} eps={vec_str(r['ev'])} Phi true {r['phi_true']:+.9f} closed {r['phi_fam']:+.9f} J {r['jsets']} vs {r['fam_jsets']} weakest (M-mask, J-mask, phi_c, phi_e) {[(m_, j_, round(c_, 6), round(e_, 6)) for m_, j_, c_, e_ in r['wins']]}", flush=True)
    miss = [r for r in cr if not r["h8b"]]
    print(f"P2 (post hoc) at the {len(miss)} cut points where H8b fails: the weakest cut has M non-empty and J empty with phi_e < 0 and phi_c > 0 at "
          f"{sum(all(wn[0] != 0 and wn[1] == 0 and wn[3] < 0 < wn[2] for wn in r['wins']) for r in miss)}; at all {len(cr)} cut points the minimum over the union of the M-empty and J-empty cuts "
          f"equals the true minimum at {sum(r['p3'] for r in cr)}", flush=True)
    pp = [r for r in cr if r["proper"]]
    h9 = all(r["targ"] for r in cr) and len(pp) > 0
    print(f"H9 targeting: (T1), (T2), (T3) hold and no cut with M non-empty is weakest at {sum(r['targ'] for r in cr)} of {len(cr)} points; J is a proper subset of the disagreeing voters at {len(pp)} points "
          f"(non-trivial targeting), all of them satisfying (T1)-(T3): {all(r['targ'] for r in pp)}: {h9}", flush=True)
    for r in cr:
        if not r["targ"]:
            print(f"  H9 miss: {r['rule']} hub {r['s0']} voters {r['x']} eps={vec_str(r['ev'])} J {r['jsets']} D {r['D']} T {r['tg']} m0 {r['m0']}", flush=True)
    # H11
    ks = {}
    for r in cr:
        if r["vg"] == "kswitch":
            ks.setdefault((r["rule"], r["s0"], r["x"], r["n"]), {})[r["dl"]] = r
    h11 = len(ks) > 0
    nchk = 0
    for key, d in ks.items():
        n = key[3]
        small = (0,)
        big = tuple(range(n - 1)) if n == 4 else (0, 1)
        big = (0, 1) if n == 3 else (0, 1, 2)
        for dl, r in d.items():
            want = [small] if dl < 0 else ([big] if dl > 0 else sorted([small, big]))
            good = r["jsets"] == want and (dl != 0 or (r["n_true"] == 2 and abs(r["phi_true"] - r["phi_j0"]) <= TOL))
            if dl != 0:
                good &= r["n_true"] == 1
            nchk += 1
            h11 &= good
            if not good:
                print(f"  H11 miss: {key} delta {dl:+g} J {r['jsets']} want {want} ties {r['n_true']}", flush=True)
        lo, hi = d[-1e-6], d[1e-6]
        ev = hi["ev"]
        la = [math.log2(2 * ev[j]) for j in (1,) + ((2,) if n == 4 else ())]
        jump = hi["phi_true"] - lo["phi_true"]
        pred = hi["pi"] * sum(la)
        good = abs(jump - pred) <= 1e-4
        h11 &= good
        print(f"  k* switch {key[0]} hub {key[1]} voters {key[2]} (n = {n}): J below {[tuple(j + 1 for j in J) for J in lo['jsets']]}, at {[tuple(j + 1 for j in J) for J in d[0.0]['jsets']]}, above {[tuple(j + 1 for j in J) for J in hi['jsets']]}; "
              f"Phi true {lo['phi_true']:+.9f} -> {hi['phi_true']:+.9f}, jump {jump:+.6f} predicted {pred:+.6f}", flush=True)
    others = [r for r in cr if r["n_true"] != 1 and not (r["vg"] == "kswitch" and r["dl"] == 0.0)]
    h11 &= not others
    print(f"H11 k* switch: J = {{1}} below, the larger J above, a 2-cut tie at the switch value and the predicted fall of Phi, at {nchk} points; points with a tie set larger than 1 elsewhere: {len(others)}: {h11}", flush=True)
    h12 = all(r["h12"] for r in cr)
    gaps = [r["sia_gap"] for r in cr]
    print(f"H12 PyPhi's sia equals the list-order scan that stops at the first non-positive partition at {sum(r['h12'] for r in cr)} of {len(cr)} points; sia equals the true minimum at "
          f"{sum(abs(g) <= TOL for g in gaps)} of {len(cr)} points; sia - true minimum ranges over [{min(gaps):+.6f}, {max(gaps):+.6f}]: {h12}", flush=True)
    sc = dict(H1=h1, H2=h2, H3=h3, H4=h4a and h4b and h4c, H5=h5, H6=h6, H7=h7, H8=(ok == tot) and h8b, H9=h9, H10=h10, H11=h11, H12=h12, H13=h13)
    print("tally: " + ", ".join(f"{k} {'S' if v else 'R'}" for k, v in sc.items()), flush=True)
    if a.write:
        keep = [r for r in cr if r["vg"] in ("kswitch", "cswitch") or not (r["h6"] and r["h8b"] and r["targ"])]
        res = dict(scores=sc, onset={f"{nm}:{''.join(map(str, x))}:{vec_str(ev)}": e for (nm, x, ev), e in tab.items()},
                   cheap_failures=[r for r in rr if not (r["h2"] and r["h5"])][:50], cut_switch_and_failures=keep, derived_misses=[b for d in dg for b in d[5]][:50],
                   cut_summary={f"{k[0]}:{k[1]}": dict(points=len(g), phi_min=min(r["phi_true"] for r in g), phi_max=max(r["phi_true"] for r in g),
                                                       jsets=sorted({tuple(j + 1 for j in J) for r in g for J in r["jsets"]})) for k, g in summ.items()},
                   sia_gap=dict(min=min(gaps), max=max(gaps), equal=sum(abs(g) <= TOL for g in gaps), points=len(cr)))
        Path(__file__).parent.joinpath("results").mkdir(exist_ok=True)
        Path(__file__).parent.joinpath("results", "results.json").write_text(json.dumps(res, separators=(",", ":")) + "\n")
    if quick:
        print("QUICK PASS" if all(v for k, v in sc.items() if k not in ("H8", "H9", "H12")) else "QUICK FAIL", flush=True)


if __name__ == "__main__":
    main()
