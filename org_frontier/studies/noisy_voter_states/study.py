"""noisy_voter_states: voters that copy the hub with a flip probability eps; states whose voters disagree become reachable.

python -m org_frontier.studies.noisy_voter_states.study --jobs 2 --write   # full run
python -m org_frontier.studies.noisy_voter_states.study --quick            # CI check
Hypotheses fixed in hypotheses.md (commit c3df11f1) before any code of this study; derive.py makes no PyPhi call, PyPhi is used for the TPM check,
Subsystem, intrinsic information, evaluate_partition (every partition) and sia, with no patch.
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
from org_frontier.studies.noisy_voter_states.cuts import Num, ordered_cuts  # noqa: E402
from org_frontier.studies.noisy_voter_states.derive import (  # noqa: E402
    G_lam, TIE, TOL, a_star, cut_phis, derived_list, eta_star, family, lam, mask_J, noisy_tpm, specs, tval, weakest)

pyphi.config.PROGRESS_BARS = False
pyphi.config.PARALLEL = False

RULES = {
    "1of2": ((1, 1), 1), "1of3": ((1, 1, 1), 1), "1of4": ((1,) * 4, 1), "2of4": ((1,) * 4, 2),
    "w211q2": ((2, 1, 1), 2), "w2111q2": ((2, 1, 1, 1), 2), "w3211q2": ((3, 2, 1, 1), 2), "w3211q3": ((3, 2, 1, 1), 3),
}
EPS_CHEAP = (1e-6, 0.01, 0.1, 0.25, 0.4)
EPS_ONSET = (0.0, 1e-6, 0.01, 0.05, 0.1, 0.25, 0.4)
ETAS = (0.15, 0.25, 0.45)
EPS_CUT = (1e-6, 0.05, 0.25, 0.4)
ETA_CUT = (0.15, 0.45)
CUT_N3 = ("1of2", "1of3", "w211q2")
CUT_N4 = ("1of4", "w3211q3")
CUT_X4 = [(1, 0, 0, 0), (1, 1, 0, 0), (0, 1, 1, 1)]
AGREE = {"A": (1, 1), "B": (1, 0), "C": (0, 1)}
OLD_MIN = -0.1713  # most negative #1502 counterfactual Phi


def disagreeing(n):
    return [x for x in product((0, 1), repeat=n) if 0 < sum(x) < n]


def network(w, q, eta, eps):
    tpm = noisy_tpm(w, q, eta, eps)
    return tpm, pyphi.Network(tpm, cm=cm_numeric(tpm), node_labels=labels_for(len(w)))


def prob_of_state(tpm, s):
    """p(s | c) for all previous states c (row k of the state-by-node TPM, node j = bit j of k)."""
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
    _, net = network((1,) * (N - 1), 1, 0.25, 0.1)
    sub = pyphi.Subsystem(net, (0,) * N)
    return [cm_of(p, N) for p in system_partitions(sub.node_indices, node_labels=sub.node_labels, partition_scheme=config.SYSTEM_PARTITION_TYPE)]


def cheap(args):
    nm, s0, x, tag, eta, eps = args
    w, q = RULES[nm]
    n = len(w)
    s = (s0,) + x
    tpm, net = network(w, q, eta, eps)
    ps = prob_of_state(tpm, s)
    sp = specs(w, q, eta, eps, s0, x)
    out = dict(rule=nm, s0=s0, x="".join(map(str, x)), tag=tag, eta=eta, eps=eps, n=n, h1=min(ps) > 0)
    try:
        sub = pyphi.Subsystem(net, s)
        out["built"] = True
    except StateUnreachableError:
        out["built"] = False
        return out
    ss = new_big_phi.system_intrinsic_information(sub)
    es, cs = tuple(ss.effect.state), tuple(ss.cause.state)
    iie, iic = float(ss.effect.intrinsic_information), float(ss.cause.intrinsic_information)
    ok_c = any(cs == (c0,) + sp["ystar"] for c0 in sp["c0s"])
    out.update(eff="".join(map(str, es)), cau="".join(map(str, cs)), ii_e=iie, ii_c=iic, pred_eff="".join(map(str, sp["eff"])), pred_ii_e=sp["ii_e"],
               pred_ii_c=sp["ii_c"], h2=es == sp["eff"] and abs(iie - sp["ii_e"]) <= TOL, h6=ok_c and abs(iic - sp["ii_c"]) <= TOL, tie=sp["tie"],
               maxp=max(ps), pred_maxp=sp["pmax"], lim_ii_c=sp["pi0"] * math.log2(2 ** sp["N"] * sp["pi0"]), mu=sp["mu"])
    f = sp["h"].f
    a0 = 1 if G_lam(sp["P"], f, 1.0) > 0 else 0
    pe0, fa0 = (sp["P"], f) if a0 == 1 else (1 - sp["P"], 1 - f)
    out.update(a_old=a0, ii_e_old=pe0 * (math.log2(pe0 / fa0) + 1), a_new=sp["a"])
    return out


def cutpt(args):
    nm, s0, x, eta, eps, grp = args
    w, q = RULES[nm]
    n = len(w)
    N = n + 1
    s = (s0,) + x
    _, net = network(w, q, eta, eps)
    sub = pyphi.Subsystem(net, s)
    ss = new_big_phi.system_intrinsic_information(sub)
    cs = tuple(ss.cause.state)
    c0 = cs[0]
    sp = specs(w, q, eta, eps, s0, x)
    rows = derived_list(sp, c0)
    dmap = {r[0]: r for r in rows}
    pyr = []
    for p in system_partitions(sub.node_indices, node_labels=sub.node_labels, partition_scheme=config.SYSTEM_PARTITION_TYPE):
        ev = new_big_phi.evaluate_partition(p, sub, ss)
        pyr.append((cm_of(p, N), float(ev.cause.phi), float(ev.effect.phi), float(ev.phi), float(ev.normalized_phi)))
    same_set = {r[0] for r in pyr} == set(dmap)
    err_c = max(abs(r[1] - dmap[r[0]][2]) for r in pyr if r[0] in dmap)
    err_e = max(abs(r[2] - dmap[r[0]][3]) for r in pyr if r[0] in dmap)
    best = min(r[4] for r in pyr)
    tied = [r for r in pyr if r[4] - best <= TIE]
    phi_true = max(r[3] for r in tied)
    set_true = {r[0] for r in tied}
    phi_der, set_der, _ = weakest(rows)
    so = new_big_phi.sia(sub)
    null = isinstance(so, new_big_phi.NullSystemIrreducibilityAnalysis)
    sia_cm = cm_of(so.partition, N) if so.partition is not None else None
    # H12 rule: scan in PyPhi's list order, keep the smallest (normalized phi, -phi), stop after the first partition whose phi is not positive (PyPhi's is_positive)
    seq, bkey, brow = [], (math.inf, math.inf), None
    for cm in ordered_cuts(N):
        r = dmap[cm]
        key = (r[4] / r[1], -r[4])
        if key < bkey:
            bkey, brow = key, r
        seq.append((cm, key))
        if not is_positive(r[4]):
            break
    pred_sia_phi = brow[4]
    prefix_tied = {cm for cm, key in seq if key[0] - bkey[0] <= TIE and abs(key[1] - bkey[1]) <= TOL}
    out = dict(rule=nm, s0=s0, x="".join(map(str, x)), eta=eta, eps=eps, grp=grp, n=n, c0=c0, tie=sp["tie"], mu=sp["mu"], n_cuts=len(pyr),
               phi_true=phi_true, phi_der=phi_der, h9=same_set and err_c <= TOL and err_e <= TOL, err_c=err_c, err_e=err_e,
               n_true=len(set_true), neg_true=phi_true < -TOL, true_eq_der=abs(phi_true - phi_der) <= TOL and set_true == set_der,
               sia_phi=float(so.phi), sia_null=null, sia_gap=float(so.phi) - phi_true, pred_sia_phi=pred_sia_phi,
               h12=abs(float(so.phi) - pred_sia_phi) <= TOL and (sia_cm in prefix_tied if sia_cm is not None else False))
    if grp == "dis":
        fphi, fset, rs, _ = family(sp, c0)
        out.update(phi_fam=fphi, n_fam=len(fset), r_star=rs, h10b=abs(phi_true - fphi) <= TOL and set_true == fset)
    else:
        out["min_phi_c"] = min(r[1] for r in pyr)
        neg_pred = any(cut_phis(sp, c0, m, 0)[1] < -TOL for m in range(1, 2 ** n))
        out.update(neg_pred=neg_pred, h11=min(r[1] for r in pyr) >= -TOL and (phi_true < -TOL) == neg_pred and abs(phi_true - phi_der) <= TOL)
    return out


def derived_grid(args):
    """H10(a) and the derived sign, no PyPhi: all (eps, eta) of the cheap grid for one (rule, s0, x)."""
    nm, s0, x = args
    w, q = RULES[nm]
    tot = ok = neg = 0
    bad = []
    for eps in EPS_CHEAP:
        for eta in ETAS:
            sp = specs(w, q, eta, eps, s0, x)
            for c0 in sp["c0s"]:
                rows = derived_list(sp, c0)
                phi, st, _ = weakest(rows)
                fphi, fset, rs, _ = family(sp, c0)
                tot += 1
                good = abs(phi - fphi) <= TOL and st == fset
                ok += good
                neg += phi < -TOL
                if not good:
                    bad.append((nm, s0, "".join(map(str, x)), eta, eps, c0, phi, fphi, len(st), len(fset)))
    return tot, ok, neg, bad


def controls(nm):
    w, q = RULES[nm]
    n = len(w)
    ok1 = np.array_equal(noisy_tpm(w, q, 0.25, 0.0), input_tpm(table_of(w, q), n, 0.25))
    h = Num(tuple(w), q, 0.25)
    t = noisy_tpm(w, q, 0.25, 0.1)
    for k in range(t.shape[0]):
        st = tuple((k >> i) & 1 for i in range(n + 1))
        ok1 &= abs(h.pS1[st[1:]] - t[k, 0]) <= 1e-15 and all(t[k, j] == ((0.9) if st[0] else 0.1) for j in range(1, n + 1))
    raises = 0
    for x in disagreeing(n):
        for s0 in (0, 1):
            _, net = network(w, q, 0.25, 0.0)
            try:
                pyphi.Subsystem(net, (s0,) + x)
            except StateUnreachableError:
                raises += 1
    acc = 0
    for st in ((0,) * (n + 1), (1,) * (n + 1), (1,) + (0,) * n, (0,) + (1,) * n):
        _, net = network(w, q, 0.25, 0.0)
        pyphi.Subsystem(net, st)
        acc += 1
    return ok1, raises, 2 * len(disagreeing(n)), acc


def onset_table(names):
    """For every (rule, x) with t(x) = 0: eta*(x; eps) over EPS_ONSET; and the H3 scan for every (rule, x), eps in EPS_ONSET[1:]."""
    tab, h3, npat, nflip = {}, True, 0, 0
    for nm in names:
        w, q = RULES[nm]
        n = len(w)
        for x in disagreeing(n):
            for eps in EPS_ONSET[1:]:
                signs = {a_star(w, q, x, 0.0005 + 0.001 * k, eps) for k in range(499)}
                h3 &= (len(signs) == 2) == (tval(w, q, x) == 0)
            if tval(w, q, x) == 0:
                tab[(nm, x)] = [eta_star(w, q, x, e) for e in EPS_ONSET]
        npat += len(disagreeing(n))
    return tab, h3, npat


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--write", action="store_true")
    ap.add_argument("--jobs", type=int, default=2)
    a = ap.parse_args()
    jobs = max(1, min(a.jobs, 2))
    names = ["1of2", "w211q2"] if a.quick else list(RULES)
    with Pool(jobs) as pool:
        cl = pool.map(controls, names, chunksize=1)
    c1 = all(c[0] for c in cl)
    c2 = all(c[1] == c[2] and c[3] == 4 for c in cl)
    c3 = all(ordered_cuts(N) == pyphi_order(N) for N in (3, 4, 5))
    print(f"C1 the TPM builder equals input_tpm at eps = 0 and the derived hub and voter columns at eps = 0.1 ({len(names)} rules): {'PASS' if c1 else 'FAIL'}", flush=True)
    print(f"C2 at eps = 0 PyPhi raises StateUnreachableError at {sum(c[1] for c in cl)} of {sum(c[2] for c in cl)} disagreeing states and accepts O, A, B, C: {'PASS' if c2 else 'FAIL'}", flush=True)
    print(f"C3 derived ordered partition list equals PyPhi's as a sequence (N = 3, 4, 5): {'PASS' if c3 else 'FAIL'}", flush=True)
    if not (c1 and c2 and c3):
        raise SystemExit("CONTROL FAILED")
    fgt = all(Num(tuple(RULES[nm][0]), RULES[nm][1], 0.25).f > 0.5 for nm in RULES)
    tab, h3, npat = onset_table(names)
    print(f"f > 1/2 for all 8 rules: {fgt}", flush=True)
    print(f"H3 the derived scan of the effect hub value over eta changes sign exactly for the {len(tab)} patterns with t(x) = 0 of {npat}, at {len(EPS_ONSET) - 1} values of eps: {h3 and fgt}", flush=True)
    h5a = all(all(v is not None for v in row) for row in tab.values())
    h5b = h5a and all(all(row[i] <= row[i + 1] + 1e-13 for i in range(len(row) - 1)) and all(row[i] < row[i + 1] for i in range(2, len(row) - 1)) for row in tab.values())
    h5c = h5a and all(abs(row[1] - row[0]) < 1e-9 for row in tab.values())
    print("onset eta*(x; eps) for eps = " + ", ".join(f"{e:g}" for e in EPS_ONSET) + ":", flush=True)
    for (nm, x), row in tab.items():
        print(f"  {nm:8s} x={''.join(map(str, x))} " + " ".join(f"{v:.9f}" for v in row), flush=True)
    print(f"H5 eta*(x; eps) non-decreasing in eps, strictly increasing from 0.01 on, at {len(tab)} patterns: {h5b}; |eta*(1e-6) - eta*(0)| < 1e-9: {h5c}", flush=True)
    tasks, nst = [], 0
    for nm in names:
        w, q = RULES[nm]
        for x in disagreeing(len(w)):
            for s0 in (0, 1):
                nst += 1
                for eps in EPS_CHEAP:
                    for eta in ETAS:
                        tasks.append((nm, s0, x, f"{eta}", eta, eps))
                    row = tab.get((nm, x))
                    if row is not None:
                        e_star = row[EPS_ONSET.index(eps)]
                        tasks.append((nm, s0, x, "onset-5e-6", e_star - 5e-6, eps))
                        tasks.append((nm, s0, x, "onset+5e-6", e_star + 5e-6, eps))
    with Pool(jobs) as pool:
        rows = pool.map(cheap, tasks, chunksize=4)
        dg = pool.map(derived_grid, [(nm, s0, x) for nm in names for x in disagreeing(len(RULES[nm][0])) for s0 in (0, 1)], chunksize=1)
    print(f"states tested: {nst} disagreeing states of {len(names)} rules, {len(rows)} points", flush=True)
    h1 = all(r["h1"] and r["built"] for r in rows)
    print(f"H1 every previous state has p(s | c) > 0 and Subsystem accepts the state, with no patch, at {sum(r['h1'] and r['built'] for r in rows)} of {len(rows)} points: {h1}", flush=True)
    rr = [r for r in rows if r["built"]]
    h2 = all(r["h2"] for r in rr)
    print(f"H2 PyPhi's effect state and ii_e equal (a*, s0^n) and V0 P_a [log2(P_a/f_a) + lambda] at {sum(r['h2'] for r in rr)} of {len(rr)} points: {h2}", flush=True)
    on = [r for r in rr if r["tag"].startswith("onset")]
    h4b = all((r["eff"][0] == "0") == (r["tag"] == "onset-5e-6") and r["eff"][1:] == str(r["s0"]) * r["n"] for r in on)
    no = [r for r in rr if not r["tag"].startswith("onset") and (r["rule"], tuple(int(c) for c in r["x"])) not in tab]
    h4c = all(r["eff"] == "1" + str(r["s0"]) * r["n"] for r in no)
    print(f"H4 effect state (0, s0^n) below and (1, s0^n) above at {len(on)} onset probes: {h4b}; (1, s0^n) at {len(no)} points of patterns without an onset: {h4c}", flush=True)
    h6 = all(r["h6"] for r in rr)
    nt = sum(r["tie"] for r in rr)
    print(f"H6 PyPhi's cause state is (c0*, y*) and ii_c = pi* log2(2^N pi*) at {sum(r['h6'] for r in rr)} of {len(rr)} points ({nt} with a tie 2k = n): {h6}", flush=True)
    lo = [r for r in rr if r["eps"] == 1e-6 and not r["tag"].startswith("onset")]
    h7a = all(r["ii_c"] > 0 and abs(r["ii_c"] - r["lim_ii_c"]) <= 1e-5 for r in lo)
    h7b = all(abs(r["maxp"] - r["pred_maxp"]) <= 1e-9 * r["pred_maxp"] for r in lo)
    same = [r for r in lo if r["a_old"] == r["a_new"]]
    h7c = all(abs(r["ii_e"] - r["ii_e_old"]) <= 2 * r["n"] * r["eps"] * r["ii_e_old"] for r in same)
    print(f"H7 at eps = 1e-6 ({len(lo)} points): ii_c within 1e-5 of its eps -> 0 limit and positive: {h7a}; max_c p(s | c) = P_s0(y*) eps^mu (1 - eps)^(n - mu): {h7b}; "
          f"ii_e within 2 n eps (relative) of #1502's effect-side formula where the two hub values agree ({len(same)} points): {h7c}", flush=True)
    tot = sum(d[0] for d in dg)
    ok = sum(d[1] for d in dg)
    negd = sum(d[2] for d in dg)
    print(f"H10a derived list (no PyPhi): minimum equals the closed form, Phi and tie set, at {ok} of {tot} (state, eps, eta, c0) combinations: {ok == tot}; Phi negative at {negd} of {tot}", flush=True)
    for d in dg:
        for b in d[3][:3]:
            print("  H10a miss:", b, flush=True)
    ct = []
    for nm in CUT_N3:
        if nm not in names:
            continue
        w, q = RULES[nm]
        for x in disagreeing(len(w)):
            for s0 in (0, 1):
                for eps in ((1e-6, 0.25) if a.quick else EPS_CUT):
                    for eta in ((0.15,) if a.quick else ETA_CUT):
                        if a.quick and nm != "1of2" and not ((x, s0, eps) in (((1, 0, 0), 0, 0.25), ((0, 1, 1), 1, 0.25))):
                            continue
                        ct.append((nm, s0, x, eta, eps, "dis"))
    if not a.quick:
        for nm in CUT_N4:
            for x in CUT_X4:
                for s0 in (0, 1):
                    for eps in (0.05, 0.25):
                        ct.append((nm, s0, x, 0.25, eps, "dis"))
    for nm in CUT_N3:
        if nm not in names:
            continue
        w, q = RULES[nm]
        n = len(w)
        for st, (s0, v) in AGREE.items():
            for eps in ((0.25,) if a.quick else (0.05, 0.25)):
                for eta in ((0.25,) if a.quick else ETAS):
                    if a.quick and nm != "1of2":
                        continue
                    ct.append((nm, s0, (v,) * n, eta, eps, "agr"))
    with Pool(jobs) as pool:
        cr = pool.map(cutpt, ct, chunksize=1)
    dis = [r for r in cr if r["grp"] == "dis"]
    agr = [r for r in cr if r["grp"] == "agr"]
    print(f"cut checks: {len(dis)} disagreeing-state points and {len(agr)} agreeing-state points; every partition evaluated by PyPhi", flush=True)
    for r in cr:
        extra = (f"closed form {r['phi_fam']:+.9f} ties PyPhi {r['n_true']} closed {r['n_fam']} r* {r['r_star']}" if r["grp"] == "dis" else f"min phi_c {r['min_phi_c']:+.3e} negative predicted {r['neg_pred']}")
        print(f"  {r['grp']} {r['rule']:7s} hub {r['s0']} voters {r['x']:4s} eps={r['eps']:g} eta={r['eta']} c0={r['c0']} cuts {r['n_cuts']} Phi true {r['phi_true']:+.9f} derived {r['phi_der']:+.9f} {extra} "
              f"sia {r['sia_phi']:+.9f} gap {r['sia_gap']:+.9f}", flush=True)
    h8 = all(r["neg_true"] for r in dis)
    h9 = all(r["h9"] for r in cr)
    h10b = all(r["h10b"] for r in dis)
    print(f"H8 the true minimum over all cuts is negative at {sum(r['neg_true'] for r in dis)} of {len(dis)} disagreeing-state points: {h8}", flush=True)
    print(f"H9 PyPhi's cause phi and effect phi equal the derived phi_c and phi_e for every partition, at {sum(r['h9'] for r in cr)} of {len(cr)} points ({sum(r['n_cuts'] for r in cr)} partitions): {h9}", flush=True)
    print(f"H10b PyPhi's true minimum equals the closed form (Phi and tie set) at {sum(r['h10b'] for r in dis)} of {len(dis)} points: {h10b}", flush=True)
    for r in dis:
        if not r["h10b"]:
            print(f"  H10b miss: {r['rule']} hub {r['s0']} voters {r['x']} eps={r['eps']:g} eta={r['eta']} Phi true {r['phi_true']:+.9f} closed {r['phi_fam']:+.9f} ties {r['n_true']} vs {r['n_fam']}", flush=True)
    h11 = all(r["h11"] for r in agr)
    print(f"H11 agreeing states: every phi_c >= 0 and the sign of Phi true follows 'some M has g_e(M) > P_a' at {sum(r['h11'] for r in agr)} of {len(agr)} points: {h11}", flush=True)
    h12 = all(r["h12"] for r in cr)
    gaps = [r["sia_gap"] for r in cr]
    print(f"H12 PyPhi's sia equals the list-order scan that stops at the first non-positive partition at {sum(r['h12'] for r in cr)} of {len(cr)} points; sia equals the true minimum at "
          f"{sum(abs(g) <= TOL for g in gaps)} of {len(cr)} points; sia - true minimum ranges over [{min(gaps):+.6f}, {max(gaps):+.6f}]: {h12}", flush=True)
    lo13 = [r for r in dis if r["eps"] == 1e-6]
    below = all(r["phi_true"] < OLD_MIN for r in lo13)
    groups = {}
    for r in dis:
        groups.setdefault((r["rule"], r["s0"], r["x"], r["eta"]), []).append(r)
    mono = True
    for g in groups.values():
        v = [r["phi_true"] for r in sorted(g, key=lambda r: r["eps"])]
        mono &= all(v[i] < v[i + 1] for i in range(len(v) - 1))
    h13 = below and mono
    print(f"H13 at eps = 1e-6 Phi true is below {OLD_MIN} at {sum(r['phi_true'] < OLD_MIN for r in lo13)} of {len(lo13)} points: {below}; Phi true rises strictly with eps in {len(groups)} groups: {mono}", flush=True)
    sc = dict(H1=h1, H2=h2, H3=h3 and fgt, H4=h4b and h4c, H5=h5b and h5c, H6=h6, H7=h7a and h7b and h7c, H8=h8, H9=h9, H10=(ok == tot) and h10b, H11=h11, H12=h12, H13=h13)
    print("tally: " + ", ".join(f"{k} {'S' if v else 'R'}" for k, v in sc.items()), flush=True)
    if a.write:
        res = dict(onset={f"{nm}:{''.join(map(str, x))}": row for (nm, x), row in tab.items()}, eps_onset=list(EPS_ONSET), scores=sc,
                   cheap_failures=[r for r in rr if not (r["h2"] and r["h6"])][:50], cut=cr, derived_grid_misses=[b for d in dg for b in d[3]][:50])
        Path(__file__).parent.joinpath("results").mkdir(exist_ok=True)
        Path(__file__).parent.joinpath("results", "results.json").write_text(json.dumps(res, separators=(",", ":")) + "\n")
    if a.quick:
        print("QUICK PASS" if all(v for k, v in sc.items() if k in ("H1", "H2", "H3", "H6", "H8", "H9", "H11")) else "QUICK FAIL", flush=True)


if __name__ == "__main__":
    main()
