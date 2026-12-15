"""crossover_r22_worst: (a) the n = 2 binomial form with the flipped state from the dissenter's value, (b) the threshold scan to 1/2, (c) a sign condition for when
adding a fifth voter lowers or raises eps_inf, on fresh eta values.

python -m org_frontier.studies.crossover_r22_worst.study --jobs 2 --write   # full run
python -m org_frontier.studies.crossover_r22_worst.study --quick            # CI check
Hypotheses fixed in hypotheses.md (commit 0436aaea) before any code; derive.py makes no PyPhi call; PyPhi is used for the TPM check, Subsystem,
intrinsic information, evaluate_partition (every partition) and sia, with no patch.
"""

import argparse
import json
import math
import os
from itertools import product
from math import comb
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
from org_frontier.studies.crossover_r22_worst.cuts import Num, ordered_cuts  # noqa: E402
from org_frontier.studies.crossover_r22_worst.derive import (  # noqa: E402
    TIE, TOL, branch_B, classify, cond, derived_list, noisy_tpm, out_cut_matrix, specs, weakest)

pyphi.config.PROGRESS_BARS = False
pyphi.config.PARALLEL = False

RULES = {
    "1of2": ((1, 1), 1), "1of3": ((1, 1, 1), 1), "w211q2": ((2, 1, 1), 2), "1of4": ((1,) * 4, 1), "2of4": ((1,) * 4, 2),
    "w2111q2": ((2, 1, 1, 1), 2), "w3211q2": ((3, 2, 1, 1), 2), "w3211q3": ((3, 2, 1, 1), 3),
    "w2211q2": ((2, 2, 1, 1), 2), "w2211q3": ((2, 2, 1, 1), 3), "w3111q3": ((3, 1, 1, 1), 3),
    "1of5": ((1,) * 5, 1), "2of5": ((1,) * 5, 2), "w21111q2": ((2, 1, 1, 1, 1), 2), "w32111q2": ((3, 2, 1, 1, 1), 2), "w32111q3": ((3, 2, 1, 1, 1), 3),
    "w22111q2": ((2, 2, 1, 1, 1), 2), "w22111q3": ((2, 2, 1, 1, 1), 3), "w31111q3": ((3, 1, 1, 1, 1), 3),
}
SYM = {"1of2": 1, "1of3": 1, "1of4": 1, "2of4": 2, "1of5": 1, "2of5": 2}
PAIRS = (("1of4", "1of5"), ("2of4", "2of5"), ("w2211q2", "w22111q2"), ("w2211q3", "w22111q3"), ("w3111q3", "w31111q3"),
         ("w3211q2", "w32111q2"), ("w3211q3", "w32111q3"), ("w2111q2", "w21111q2"))
CHAINS = (("1of2", "1of3"), ("1of3", "1of4"), ("1of4", "1of5"), ("2of4", "2of5"))
GRID = (0.02, 0.04, 0.06, 0.08, 0.12, 0.14, 0.16, 0.18, 0.22, 0.24, 0.26, 0.28, 0.32, 0.34, 0.36, 0.38, 0.42, 0.44, 0.46, 0.48)
H2_ETAS = (0.02, 0.06, 0.12, 0.18, 0.28, 0.34, 0.42, 0.48)
QUICK_RULES = ("1of2", "1of4", "2of4", "2of5")
QUICK_GRID = (0.04, 0.12, 0.34, 0.44, 0.48)
QUICK_H2 = (0.04, 0.12, 0.34, 0.48)
ETA_SMALL = (0.02, 0.04)
OTHER = 1e-6
DL = (-1e-6, 0.0, 1e-6)
LN2 = math.log(2)


def disagreeing(n):
    return [x for x in product((0, 1), repeat=n) if 0 < sum(x) < n]


def vec_str(ev):
    return "(" + ",".join(f"{e:.7g}" for e in ev) + ")"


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


def control1(nm):
    w, q = RULES[nm]
    n = len(w)
    ok = np.array_equal(noisy_tpm(w, q, 0.25, (0.0,) * n), input_tpm(table_of(w, q), n, 0.25))
    h = Num(tuple(w), q, 0.25)
    for ev in ((0.1,) * n, tuple(0.4 / (j + 1) for j in range(n))):
        t = noisy_tpm(w, q, 0.25, ev)
        for k in range(t.shape[0]):
            st = tuple((k >> i) & 1 for i in range(n + 1))
            ok &= abs(h.pS1[st[1:]] - t[k, 0]) <= 1e-15 and all(t[k, j + 1] == ((1 - ev[j]) if st[0] else ev[j]) for j in range(n))
    return bool(ok)


def cheap(args):
    nm, s0, x, eta, ev, grp = args
    w, q = RULES[nm]
    n = len(w)
    s = (s0,) + x
    tpm, net = network(w, q, eta, ev)
    ps = prob_of_state(tpm, s)
    sp = specs(w, q, eta, ev, s0, x)
    out = dict(rule=nm, s0=s0, x="".join(map(str, x)), eta=eta, ev=ev, grp=grp, n=n, h1=min(ps) > 0)
    try:
        sub = pyphi.Subsystem(net, s)
    except StateUnreachableError:
        out["built"] = False
        return out
    out["built"] = True
    ss = new_big_phi.system_intrinsic_information(sub)
    es, cs = tuple(ss.effect.state), tuple(ss.cause.state)
    iie, iic = float(ss.effect.intrinsic_information), float(ss.cause.intrinsic_information)
    out.update(h2=es == sp["eff"] and abs(iie - sp["ii_e"]) <= TOL, h5=any(cs == (c0,) + sp["ystar"] for c0 in sp["c0s"]) and abs(iic - sp["ii_c"]) <= TOL)
    return out


def cutpt(args):
    nm, s0, x, eta, ev, grp, tag = args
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
    cd = cond(sp, c0)
    classes = sorted({classify(cm) for cm in set_true})
    want = ["A", "B"] if cd["win"] == "AB" else [cd["win"]]
    cmB = out_cut_matrix(n, tuple(j + 1 for j in cd["msets"][0]))
    kap = [r[3] for r in pyr if r[0] == cmB][0] / (sp["V0"] * sp["pi_y"])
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
    return dict(rule=nm, s0=s0, x="".join(map(str, x)), eta=eta, ev=ev, grp=grp, tag=tag, n=n, c0=c0, a=sp["a"], n_cuts=len(pyr), phi_true=phi_true,
                h1=same_set and err_c <= TOL and err_e <= TOL, err=max(err_c, err_e), win=cd["win"], g=cd["g"], A=cd["A"], K=cd["K"], eD=cd["eD"],
                phi_pred=cd["phi"], phiA=cd["phiA"], phiB=cd["phiB"], ok=abs(phi_true - cd["phi"]) <= TOL and set_true == cd["cutset"] and classes == want,
                classes=classes, kap=kap, sia_phi=float(so.phi), sia_gap=float(so.phi) - phi_true,
                h7=abs(float(so.phi) - brow[4]) <= TOL and (sia_cm in prefix_tied if sia_cm is not None else False))


def has_dummy(w, q):
    n = len(w)
    for j in range(n):
        if all((sum(a * b for a, b in zip(w, z)) >= q) == (sum(a * b for a, b in zip(w, z[:j] + (1 - z[j],) + z[j + 1:])) >= q) for z in product((0, 1), repeat=n)):
            return True
    return False


def lone_states(n):
    """(s0, x, d) for every lone dissenter d (x_d differs from all other voters)."""
    out = []
    for d in range(n):
        for xd in (0, 1):
            x = tuple(xd if j == d else 1 - xd for j in range(n))
            for s0 in (0, 1):
                out.append((s0, x, d))
    return out


def with_a(sp, a):
    sp = dict(sp)
    sp["a"] = a
    sp["pa"] = sp["P"] if a == 1 else 1 - sp["P"]
    return sp


def kappa_closed(w, q, eta, s0, x, d, a):
    """kappa_a = -(2^n f_s0 / q0) P_a(x) log2((1 + R)/2) / n, R = P_a(x^d)/P_a(x)."""
    n = len(w)
    h = Num(tuple(w), q, eta)
    xd = tuple(1 - v if j == d else v for j, v in enumerate(x))
    Pa = h.pS1[x] if a == 1 else 1 - h.pS1[x]
    Pd = h.pS1[xd] if a == 1 else 1 - h.pS1[xd]
    fs = h.f if s0 == 1 else 1 - h.f
    ys = (s0,) * n
    q0 = h.pS1[ys] if s0 == 1 else 1 - h.pS1[ys]
    return -(2 ** n * fs / q0) * Pa * math.log2((1 + Pd / Pa) / 2) / n


def kappa_closed_G(w, q, eta, s0, x, d, a):
    return -len(w) * kappa_closed(w, q, eta, s0, x, d, a)


def G_binom(n, k, eta, s0, xd, a):
    """G_n from binomial sums only; the flipped state has u - 1 ones if x_d = 1 and u + 1 ones if x_d = 0 (u = 1 if x_d = 1, n - 1 if x_d = 0, for n >= 3; u = 1 at n = 2)."""
    def P1(u_):
        return sum(comb(u_, i) * (1 - eta) ** i * eta ** (u_ - i) * comb(n - u_, j) * eta ** j * (1 - eta) ** (n - u_ - j)
                   for i in range(u_ + 1) for j in range(n - u_ + 1) if i + j >= k)
    u = 1 if xd == 1 else n - 1
    ud = u - 1 if xd == 1 else u + 1
    f1 = sum(comb(n, i) for i in range(k, n + 1)) / 2 ** n
    Pa = P1(u) if a == 1 else 1 - P1(u)
    Pd = P1(ud) if a == 1 else 1 - P1(ud)
    fs = f1 if s0 == 1 else 1 - f1
    q0 = P1(n) if s0 == 1 else 1 - P1(0)
    return (2 ** n * fs / q0) * Pa * math.log2((1 + Pd / Pa) / 2)


def eps_inf(G):
    """Root of log2(2e) = -G (1 - e) on (0, 1/2), by bisection."""
    lo, hi = 1e-15, 0.5
    for _ in range(200):
        m = (lo + hi) / 2
        if math.log2(2 * m) + G * (1 - m) < 0:
            lo = m
        else:
            hi = m
    return (lo + hi) / 2


def fam_ev(n, d, e):
    return tuple(e if j == d else OTHER for j in range(n))


def lone_x(n, d, xd):
    return tuple(xd if j == d else 1 - xd for j in range(n))


def roots_t(fn, steps=120):
    """Roots of fn(e) on [0.001, 1/2 - 1e-7]: scan uniform in t = -ln(1/2 - e), then bisection in t."""
    t0, t1 = -math.log(0.5 - 0.001), -math.log(1e-7)
    ts = [t0 + (t1 - t0) * k / steps for k in range(steps + 1)]
    ev = lambda t: 0.5 - math.exp(-t)
    out = []
    g0 = fn(ev(ts[0]))
    for k in range(1, len(ts)):
        g1 = fn(ev(ts[k]))
        if g0 is not None and g1 is not None and g0 * g1 < 0:
            a_, b_, ga = ts[k - 1], ts[k], g0
            for _ in range(70):
                m_ = (a_ + b_) / 2
                gm = fn(ev(m_))
                if gm is None:
                    break
                if ga * gm <= 0:
                    b_ = m_
                else:
                    a_, ga = m_, gm
            r = ev((a_ + b_) / 2)
            gr = fn(r)
            if gr is not None and abs(gr) < 1e-9:
                out.append(r)
        g0 = g1
    return out


def fam_g(nm, eta, s0, x):
    w, q = RULES[nm]
    n = len(w)

    def g(e):
        sp = specs(w, q, eta, fam_ev(n, 0, e), s0, x)
        return None if sp["tie"] else cond(sp, sp["c0s"][0])["g"]
    return g


def fam_a(nm, eta, s0, x):
    w, q = RULES[nm]
    return specs(w, q, eta, fam_ev(len(w), 0, 0.25), s0, x)["a"]


def pivot_count(w, q):
    n = len(w)
    f = lambda z: sum(a * b for a, b in zip(w, z)) >= q
    return sum(f((1,) + z) != f((0,) + z) for z in product((0, 1), repeat=n - 1))


def h1_task(args):
    nm, eta = args
    w, q = RULES[nm]
    n = len(w)
    k = q
    tot = ok = 0
    seen = {}
    bad = []
    err = 0.0
    for d in range(n):
        for xd in (0, 1):
            x = lone_x(n, d, xd)
            for s0 in (0, 1):
                sp0 = specs(w, q, eta, (0.1,) * n, s0, x)
                for a in (0, 1):
                    if xd == a:
                        continue
                    tot += 1
                    sp = with_a(sp0, a)
                    bb = branch_B(sp)
                    g18 = -n * (bb[4] / sp["pi_y"])
                    gc = kappa_closed_G(w, q, eta, s0, x, d, a)
                    gb = G_binom(n, k, eta, s0, xd, a)
                    key = (s0, xd, a)
                    same = key not in seen or abs(seen[key] - gb) <= 1e-12
                    seen.setdefault(key, gb)
                    e1, e2 = abs(gb - gc), abs(gb - g18)
                    err = max(err, e1 / max(1.0, abs(gc)), e2 / max(1.0, abs(g18)))
                    good = (e1 <= 1e-12 or e1 <= 1e-10 * abs(gc)) and (e2 <= 1e-12 or e2 <= 1e-10 * abs(g18)) and same and bb[2] == [(d,)]
                    ok += good
                    if not good and len(bad) < 3:
                        bad.append((nm, eta, s0, "".join(map(str, x)), d + 1, a, gb, gc, g18))
    return dict(nm=nm, eta=eta, tot=tot, ok=ok, err=err, bad=bad)


def h2_task(args):
    nm, eta = args
    w, q = RULES[nm]
    n = len(w)
    tot = ok = excl = near = 0
    bad = []
    err = 0.0
    for xd in (0, 1):
        x = lone_x(n, 0, xd)
        for s0 in (0, 1):
            a = fam_a(nm, eta, s0, x)
            if xd == a:
                continue
            ei = eps_inf(kappa_closed_G(w, q, eta, s0, x, 0, a))
            if ei > 0.5 - 1e-5:
                excl += 1
                continue
            tot += 1
            near += ei > 0.499
            rs = roots_t(fam_g(nm, eta, s0, x))
            good = len(rs) == 1 and abs(rs[0] - ei) <= 1e-4 and specs(w, q, eta, fam_ev(n, 0, rs[0]), s0, x)["a"] == a
            if len(rs) == 1:
                err = max(err, abs(rs[0] - ei))
            ok += good
            if not good and len(bad) < 3:
                bad.append((nm, eta, s0, "".join(map(str, x)), rs, ei))
    return dict(nm=nm, eta=eta, tot=tot, ok=ok, excl=excl, near=near, err=err, bad=bad)


def pair_G(nm, eta, s0, xd):
    """(a, G) at voter 1 as the dissenter for the rule nm, or None if x_d = a."""
    w, q = RULES[nm]
    x = lone_x(len(w), 0, xd)
    a = fam_a(nm, eta, s0, x)
    if xd == a:
        return None
    return a, kappa_closed_G(w, q, eta, s0, x, 0, a)


def pair_rows(grid, pairs):
    rows = []
    skipped = 0
    for r4, r5 in pairs:
        for xd in (0, 1):
            for s0 in (0, 1):
                for eta in grid:
                    p4, p5 = pair_G(r4, eta, s0, xd), pair_G(r5, eta, s0, xd)
                    if p4 is None or p5 is None or p4[0] != p5[0]:
                        skipped += 1
                        continue
                    rows.append(dict(r4=r4, r5=r5, xd=xd, s0=s0, eta=eta, a=p4[0], G4=p4[1], G5=p5[1], e4=eps_inf(p4[1]), e5=eps_inf(p5[1])))
    return rows, skipped


def crossover(r4, r5, s0, xd, grid):
    """Formula crossover eta_c of G_5 = G_4 (first sign change of G5 - G4 on a fine eta scan), or None."""
    prev = None
    for k in range(4, 97):
        eta = k * 0.005
        p4, p5 = pair_G(r4, eta, s0, xd), pair_G(r5, eta, s0, xd)
        if p4 is None or p5 is None or p4[0] != p5[0]:
            prev = None
            continue
        v = p5[1] - p4[1]
        if prev is not None and prev[1] * v < 0:
            lo, hi, vl = prev[0], eta, prev[1]
            for _ in range(60):
                m = (lo + hi) / 2
                q4, q5 = pair_G(r4, m, s0, xd), pair_G(r5, m, s0, xd)
                if q4 is None or q5 is None or q4[0] != q5[0]:
                    break
                vm = q5[1] - q4[1]
                if vl * vm <= 0:
                    hi = m
                else:
                    lo, vl = m, vm
            return (lo + hi) / 2
        prev = (eta, v)
    return None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--write", action="store_true")
    ap.add_argument("--jobs", type=int, default=2)
    a_ = ap.parse_args()
    jobs = max(1, min(a_.jobs, 2))
    quick = a_.quick
    grid = QUICK_GRID if quick else GRID
    h2etas = QUICK_H2 if quick else H2_ETAS
    names = [n for n in RULES if (n in QUICK_RULES if quick else True)]
    pairs = (("2of4", "2of5"),) if quick else PAIRS
    chains = (("1of2", "1of3"), ("1of4", "1of5"), ("2of4", "2of5")) if quick else CHAINS
    c1 = True
    for nm, (w, q) in RULES.items():
        c1 &= Num(w, q, 0.25).f > 0.5 and not has_dummy(w, q)
    with Pool(jobs) as pool:
        c1 &= all(pool.map(control1, names, chunksize=1))
    c2 = all(ordered_cuts(k) == pyphi_order(k) for k in (3, 4, 5, 6))
    print(f"C1 TPM builder equals input_tpm at eps = 0, f > 1/2 and no dummy voter, for all {len(RULES)} rules: {'PASS' if c1 else 'FAIL'}", flush=True)
    print(f"C2 derived ordered partition list equals PyPhi's as a sequence (N = 3, 4, 5, 6): {'PASS' if c2 else 'FAIL'}", flush=True)
    if not (c1 and c2):
        raise SystemExit("CONTROL FAILED")
    # H1
    sym = [nm for nm in SYM if nm in names]
    with Pool(jobs) as pool:
        r1 = pool.map(h1_task, [(nm, eta) for nm in sym for eta in grid], chunksize=1)
    t1, o1 = sum(r["tot"] for r in r1), sum(r["ok"] for r in r1)
    n2 = sum(r["tot"] for r in r1 if r["nm"] == "1of2")
    h1 = t1 > 0 and o1 == t1 and n2 > 0
    print(f"H1 the binomial form with the flipped state from the dissenter's value equals the closed form and #1518's beta*/pi_y, and depends only on (n, k, eta, s0, x_d, a), at {o1} of {t1} "
          f"(rule, fresh eta, state, a) combinations, {n2} of them 1of2 (max relative difference {max(r['err'] for r in r1):.1e}): {h1}", flush=True)
    for r in r1:
        for b in r["bad"]:
            print("  H1 miss:", b, flush=True)
    # H2
    with Pool(jobs) as pool:
        r2 = pool.map(h2_task, [(nm, eta) for nm in names for eta in h2etas], chunksize=1)
    t2, o2 = sum(r["tot"] for r in r2), sum(r["ok"] for r in r2)
    ex, nr = sum(r["excl"] for r in r2), sum(r["near"] for r in r2)
    h2 = t2 > 0 and o2 == t2 and nr > 0
    print(f"H2 the root of A - K of the reliable-others family (scan to 1/2 - 1e-7) is unique and equals eps_inf (within 1e-4) at {o2} of {t2} families; {nr} of them have eps_inf > 0.499; "
          f"{ex} families with eps_inf > 1/2 - 1e-5 excluded (max difference {max(r['err'] for r in r2):.1e}): {h2}", flush=True)
    for r in r2:
        for b in r["bad"]:
            print("  H2 miss:", b, flush=True)
    # pairs
    rows, skipped = pair_rows(grid, pairs)
    h3n = sum((r["e5"] < r["e4"]) == (r["G5"] > r["G4"]) and (r["e5"] != r["e4"]) for r in rows)
    h3 = len(rows) > 0 and h3n == len(rows)
    print(f"H3 eps_inf(n = 5) < eps_inf(n = 4) exactly when G_5 > G_4 at {h3n} of {len(rows)} pair rows ({skipped} rows skipped: x_d = a or a differs between the members): {h3}", flush=True)
    # H4
    h4rows = []
    for r4, r5 in chains:
        for s0 in (0, 1):
            for eta in ETA_SMALL:
                p4, p5 = pair_G(r4, eta, s0, 0), pair_G(r5, eta, s0, 0)
                if p4 and p5 and p4[0] == p5[0]:
                    h4rows.append((r4, r5, "0 among 1s", s0, eta, p5[1] / p4[1], None, eps_inf(p5[1]) > eps_inf(p4[1]) and p5[1] / p4[1] < 0.5))
    for s0 in (0, 1):
        for eta in ETA_SMALL:
            p4, p5 = pair_G("2of4", eta, s0, 1), pair_G("2of5", eta, s0, 1)
            if p4 and p5 and p4[0] == p5[0]:
                pred = (4 * (2 ** 5 - 1 - 5) / (3 * (2 ** 4 - 1 - 4))) if s0 == 1 else (4 * 6 / (3 * 5))
                ratio = p5[1] / p4[1]
                h4rows.append(("2of4", "2of5", "1 among 0s", s0, eta, ratio, pred, abs(ratio / pred - 1) <= 0.25))
    h4 = len(h4rows) > 0 and all(r[7] for r in h4rows) and any(r[2] == "1 among 0s" for r in h4rows)
    print(f"H4 small eta (0.02, 0.04): for a dissenting 0 among 1s the next voter divides G by more than 2 and raises eps_inf; for 1 among 0s G_5/G_4 is within 25% of the leading-order ratio, "
          f"at {sum(r[7] for r in h4rows)} of {len(h4rows)} rows: {h4}", flush=True)
    for r in h4rows:
        print(f"  {r[0]} -> {r[1]} dissenter {r[2]} hub {r[3]} eta {r[4]}: G ratio {r[5]:.4f}" + (f" leading-order {r[6]:.4f}" if r[6] else "") + f": {r[7]}", flush=True)
    # H5
    h5rows = []
    pd = {nm: pivot_count(*RULES[nm]) for nm in names}
    for nm in names:
        for xd in (0, 1):
            for s0 in (0, 1):
                p = pair_G(nm, 0.48, s0, xd)
                if p:
                    val = LN2 * p[1] / (1 - 2 * 0.48)
                    h5rows.append(("ratio", nm, xd, s0, 0.48, val, pd[nm], abs(val / pd[nm] - 1) <= 0.15))
    for r4, r5 in pairs:
        if pd[r4] == pd[r5]:
            continue
        for xd in (0, 1):
            for s0 in (0, 1):
                for eta in (0.46, 0.48):
                    p4, p5 = pair_G(r4, eta, s0, xd), pair_G(r5, eta, s0, xd)
                    if p4 and p5 and p4[0] == p5[0]:
                        h5rows.append(("sign", r4 + "->" + r5, xd, s0, eta, p5[1] - p4[1], pd[r5] - pd[r4], (p5[1] - p4[1] > 0) == (pd[r5] > pd[r4])))
    h5 = len(h5rows) > 0 and all(r[7] for r in h5rows) and any(r[0] == "sign" for r in h5rows)
    print(f"H5 near eta = 1/2: ln2 G_n/(1 - 2 eta) is within 15% of P_d(n) at {sum(r[7] for r in h5rows if r[0] == 'ratio')} of {sum(r[0] == 'ratio' for r in h5rows)} rule rows (eta 0.48), and the sign of G_5 - G_4 follows "
          f"sign(P_d(5) - P_d(4)) at {sum(r[7] for r in h5rows if r[0] == 'sign')} of {sum(r[0] == 'sign' for r in h5rows)} pair rows: {h5}", flush=True)
    for r in h5rows:
        if not r[7]:
            print("  H5 miss:", r, flush=True)
    # H6
    seqs = {}
    for r in rows:
        seqs.setdefault((r["r4"], r["xd"], r["s0"]), []).append((r["eta"], 1 if r["G5"] > r["G4"] else -1))
    h6 = len(seqs) > 0
    nsw = 0
    for key, sq in sorted(seqs.items()):
        sq.sort()
        sg = [v for _, v in sq]
        sw = sum(sg[i] != sg[i + 1] for i in range(len(sg) - 1))
        nsw += sw
        mono = all(sg[i] <= sg[i + 1] for i in range(len(sg) - 1)) if key[1] == 0 else all(v == 1 for v in sg)
        h6 &= sw <= 1 and mono
        print(f"  {key[0]} dissenter {'0 among 1s' if key[1] == 0 else '1 among 0s'} hub {key[2]}: raises(-)/lowers(+) over eta: {''.join('+' if v > 0 else '-' for v in sg)} ({len(sg)} etas, {sw} changes): {sw <= 1 and mono}", flush=True)
    print(f"H6 sign(G_5 - G_4) changes at most once over eta, raises -> lowers for a dissenting 0 among 1s and always lowers for 1 among 0s, at {len(seqs)} (pair, kind, hub) sequences, {nsw} changes in all: {h6}", flush=True)
    # PyPhi roots
    items = []
    for s0 in ((1,) if quick else (0, 1)):
        ec = crossover("2of4", "2of5", s0, 0, grid)
        below = max([g for g in grid if ec is not None and g <= ec] or [grid[0]])
        above = min([g for g in grid if ec is not None and g > ec] or [grid[-1]])
        print(f"  crossover of G_5 = G_4, 2of4 -> 2of5, dissenter 0 among 1s, hub {s0}: eta_c = {('%.4f' % ec) if ec is not None else 'none'}; PyPhi at eta {below} and {above}", flush=True)
        for eta in (below, above):
            items.append((eta, s0, 0))
    if not quick:
        for s0 in (0, 1):
            items.append((0.14, s0, 1))
    fam = []
    pairs_idx = []
    for eta, s0, xd in items:
        got = {}
        for nm in ("2of4", "2of5"):
            w, q = RULES[nm]
            x = lone_x(len(w), 0, xd)
            if xd == fam_a(nm, eta, s0, x):
                continue
            rs = roots_t(fam_g(nm, eta, s0, x))
            if len(rs) == 1:
                got[nm] = len(fam)
                fam.append((nm, s0, x, rs[0], eta, xd))
        pairs_idx.append((eta, s0, xd, got))
    ct = []
    for fi, (nm, s0, x, es, eta, xd) in enumerate(fam):
        for dl in DL:
            ct.append((nm, s0, x, eta, fam_ev(len(x), 0, es + dl), "root", f"{fi}:{dl}"))
    print(f"PyPhi roots (dissenter = voter 1, others {OTHER}): {len(fam)}; cut points {len(ct)}", flush=True)
    with Pool(jobs) as pool:
        cr = pool.map(cutpt, ct, chunksize=1)
    print(f"every partition evaluated by PyPhi: {sum(r['n_cuts'] for r in cr)} partitions", flush=True)
    h7 = len(fam) > 0
    for fi, (nm, s0, x, es, eta, xd) in enumerate(fam):
        rr = {r["tag"].split(":")[1]: r for r in cr if r["tag"].split(":")[0] == str(fi)}
        lo, mid, hi = rr[str(-1e-6)], rr["0.0"], rr[str(1e-6)]
        bside = hi if hi["win"] == "B" else lo
        w, q = RULES[nm]
        ms = cond(specs(w, q, eta, bside["ev"], s0, x), bside["c0"])["msets"]
        good = (lo["win"] in ("A", "B") and hi["win"] in ("A", "B") and lo["win"] != hi["win"] and lo["ok"] and hi["ok"] and mid["ok"] and mid["classes"] == ["A", "B"]
                and ms == [(0,)] and all(r["h1"] for r in (lo, mid, hi)))
        h7 &= good
        print(f"  root {nm} eta {eta} hub {s0} x={''.join(map(str, x))} e*={es:.9f}: {lo['win']} below, {hi['win']} above, PyPhi at e* {mid['classes']}, B cut severs voters {[m + 1 for m in ms[0]]}: {good}", flush=True)
    nordered = 0
    for eta, s0, xd, got in pairs_idx:
        if "2of4" in got and "2of5" in got:
            e4, e5 = fam[got["2of4"]][3], fam[got["2of5"]][3]
            p4, p5 = pair_G("2of4", eta, s0, xd), pair_G("2of5", eta, s0, xd)
            okp = (e5 < e4) == (p5[1] > p4[1])
            h7 &= okp
            nordered += 1
            print(f"  pair 2of4 -> 2of5 eta {eta} hub {s0} dissenter {'0 among 1s' if xd == 0 else '1 among 0s'}: e* {e4:.6f} -> {e5:.6f}, G {p4[1]:.5f} -> {p5[1]:.5f}: {okp}", flush=True)
    h7 &= nordered > 0
    print(f"H7 PyPhi's weakest cut switches from branch A to out({{voter 1}}) at {len(fam)} roots with both at e* (per-partition phi as derived, max abs error {max(r['err'] for r in cr):.1e}), and the order of the "
          f"2of4 and 2of5 roots follows sign(G_5 - G_4) at {nordered} pair comparisons: {h7}", flush=True)
    h8 = all(r["h7"] for r in cr)
    gaps = [r["sia_gap"] for r in cr]
    print(f"H8 PyPhi's sia equals the list-order scan that stops at the first non-positive partition at {sum(r['h7'] for r in cr)} of {len(cr)} points; sia equals the true minimum at "
          f"{sum(abs(gg) <= TOL for gg in gaps)} of {len(cr)} points; sia - true minimum ranges over [{min(gaps):+.6f}, {max(gaps):+.6f}]: {h8}", flush=True)
    sc = dict(H1=h1, H2=h2, H3=h3, H4=h4, H5=h5, H6=h6, H7=h7, H8=h8)
    print("tally: " + ", ".join(f"{k} {'S' if v else 'R'}" for k, v in sc.items()), flush=True)
    if a_.write:
        res = dict(scores=sc, h1=r1, h2=r2, pairs=rows, h4=[list(r) for r in h4rows], h5=[list(r) for r in h5rows], seqs={f"{k[0]}|{k[1]}|{k[2]}": v for k, v in seqs.items()},
                   roots=[dict(rule=nm, s0=s0, x="".join(map(str, x)), e_star=es, eta=eta) for nm, s0, x, es, eta, xd in fam], cut_rows=cr,
                   sia_gap=dict(min=min(gaps), max=max(gaps), equal=sum(abs(gg) <= TOL for gg in gaps), points=len(cr)))
        Path(__file__).parent.joinpath("results").mkdir(exist_ok=True)
        Path(__file__).parent.joinpath("results", "results.json").write_text(json.dumps(res, separators=(",", ":"), default=str) + "\n")
    if quick:
        print("QUICK PASS" if all(sc.values()) else "QUICK FAIL", flush=True)


if __name__ == "__main__":
    main()
