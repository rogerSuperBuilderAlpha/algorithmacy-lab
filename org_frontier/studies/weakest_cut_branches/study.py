"""weakest_cut_branches: the two branches of the weakest cut with per-voter reliabilities, derived in closed form and tested on new eps vectors.

python -m org_frontier.studies.weakest_cut_branches.study --jobs 2 --write   # full run
python -m org_frontier.studies.weakest_cut_branches.study --quick            # CI check
Hypotheses fixed in hypotheses.md (commit ea2980d5) before any code of this study; derive.py makes no PyPhi call, PyPhi is used for the TPM check,
Subsystem, intrinsic information, evaluate_partition (every partition) and sia, with no patch.
"""

import argparse
import json
import math
import os
from itertools import combinations, product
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
from org_frontier.studies.weakest_cut_branches.cuts import Num, ordered_cuts  # noqa: E402
from org_frontier.studies.weakest_cut_branches.derive import (  # noqa: E402
    TIE, TOL, branch_B, classify, crossings, cut_phis, cuts, derived_list, family, gbar, mask_J, noisy_tpm, out_cut_matrix, predict, specs, vectors, weakest)

pyphi.config.PROGRESS_BARS = False
pyphi.config.PARALLEL = False

RULES = {
    "1of2": ((1, 1), 1), "1of3": ((1, 1, 1), 1), "1of4": ((1,) * 4, 1), "2of4": ((1,) * 4, 2),
    "w211q2": ((2, 1, 1), 2), "w2111q2": ((2, 1, 1, 1), 2), "w3211q2": ((3, 2, 1, 1), 2), "w3211q3": ((3, 2, 1, 1), 3),
}
ETAS_CHEAP = (0.25, 0.45)
ETA_CUT = 0.25
ETA_P = (0.05, 0.15, 0.25, 0.35, 0.45)
CUT_RULES = {2: ("1of2",), 3: ("1of3", "w211q2"), 4: ("1of4", "2of4", "w3211q3")}
DL = (-1e-4, -1e-6, 0.0, 1e-6, 1e-4)
REPLAY = [  # the 14 cut points of #1511 where its closed form failed: (rule, hub value, voters, eps)
    ("1of2", 1, (0, 1), (0.01, 0.45)), ("1of2", 1, (1, 0), (0.01, 0.45)), ("1of3", 1, (0, 1, 0), (0.45, 0.45, 0.02)), ("1of3", 1, (1, 0, 0), (0.45, 0.45, 0.02)),
    ("w211q2", 0, (0, 1, 1), (0.4, 0.02, 0.1)), ("w211q2", 1, (0, 1, 1), (0.4, 0.02, 0.1)), ("w211q2", 0, (0, 1, 1), (0.4, 0.1, 0.02)), ("w211q2", 1, (0, 1, 1), (0.4, 0.1, 0.02)),
    ("w211q2", 0, (0, 1, 1), (0.45, 0.45, 0.02)), ("w211q2", 1, (0, 1, 1), (0.45, 0.45, 0.02)), ("1of4", 1, (1, 0, 0, 0), (0.4, 0.2, 0.05, 0.02)),
    ("w3211q3", 1, (1, 0, 0, 0), (0.4, 0.2, 0.05, 0.02)), ("w3211q3", 0, (0, 1, 1, 1), (0.4, 0.2, 0.05, 0.02)), ("w3211q3", 1, (0, 1, 1, 1), (0.4, 0.2, 0.05, 0.02))]
FAMILIES = [  # (rule, voters, others): one unreliable voter eps_1 = e beside the others; x = lone dissenter (voter 1) against the rest, both hub values, eta = 0.25
    ("1of2", (0.01,)), ("1of2", (0.003,)), ("1of3", (0.01, 0.01)), ("1of3", (0.005, 0.03)), ("w211q2", (0.01, 0.01)), ("w211q2", (0.005, 0.03)),
    ("1of4", (0.01, 0.01, 0.01)), ("w3211q3", (0.01, 0.01, 0.01))]


def disagreeing(n):
    return [x for x in product((0, 1), repeat=n) if 0 < sum(x) < n]


def vec_str(ev):
    return "(" + ",".join(f"{e:.7g}" for e in ev) + ")"


def xs_for(grp, ev, n):
    """Voter patterns of the cut points: all disagreeing patterns for n <= 3; for n = 4 three patterns around the most unreliable voter p (it alone against the rest, both ways; it with the next voter)."""
    if n <= 3:
        return disagreeing(n)
    if grp == "danger":
        p = max(range(n), key=lambda j: ev[j])
        a = [1] * n
        a[p] = 0
        b = [0] * n
        b[p] = 1
        c = [0] * n
        c[p] = 1
        c[(p + 1) % n] = 1
        return [tuple(a), tuple(b), tuple(c)]
    return [(1, 0, 0, 0), (0, 1, 1, 1), (1, 1, 0, 0)]


def pick(n, quick):
    vs = vectors(n)
    if quick:
        if n == 2:
            vs = [v for v in vs if v[0] in ("danger", "mid")][:8]
        elif n == 3:
            vs = [v for v in vs if v[0] == "danger"][:4:1] + [v for v in vs if v[0] == "two"][:1] + [v for v in vs if v[0] == "mid"][:3]
        else:
            vs = []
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
    pred = predict(sp, c0)
    classes = sorted({classify(cm) for cm in set_true})
    margins = [r[4] - best for r in pyr if classify(r[0]) == "mixed"]
    bph = None
    if pred["msets"]:
        cmB = out_cut_matrix(n, tuple(j + 1 for j in pred["msets"][0]))
        bph = [r[3] for r in pyr if r[0] == cmB][0] / sp["V0"]
    raw = None
    if pred["phiB"] is not None:
        raw = "A" if pred["phiA"] < pred["phiB"] - 1e-12 else ("B" if pred["phiB"] < pred["phiA"] - 1e-12 else "AB")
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
                h2=same_set and err_c <= TOL and err_e <= TOL, err=max(err_c, err_e), win=pred["win"], phi_pred=pred["phi"], phiA=pred["phiA"], phiB=pred["phiB"],
                valA=pred["valA"], valB=pred["valB"], ok_phi=abs(phi_true - pred["phi"]) <= TOL, ok_set=set_true == pred["cutset"], classes=classes,
                n_true=len(set_true), mixed_margin=min(margins) if margins else None, bph=bph, raw=raw, neg=phi_true < -TOL,
                sia_phi=float(so.phi), sia_gap=float(so.phi) - phi_true,
                h8=abs(float(so.phi) - brow[4]) <= TOL and (sia_cm in prefix_tied if sia_cm is not None else False))


def derived_grid(args):
    """H3, H4, H5(a), H6 and the branch statistics, no PyPhi: all new vectors and the five eta for one (rule, s0, x)."""
    nm, s0, x, quick = args
    w, q = RULES[nm]
    n = len(w)
    N = n + 1
    tot = ok5 = h3b = h3c = h3d = 0
    maxg = 0.0
    bad = []
    groups = {}
    h4bad = 0
    wins = {"A": 0, "B": 0, "AB": 0}
    bemins = []
    rawdiff = 0
    low = []
    msz = {}
    for grp, ev in pick(n, quick):
        for eta in ETA_P:
            sp = specs(w, q, eta, ev, s0, x)
            for c0 in sp["c0s"]:
                rows = derived_list(sp, c0)
                phi, st, _ = weakest(rows)
                pred = predict(sp, c0)
                tot += 1
                good = abs(phi - pred["phi"]) <= TOL and st == pred["cutset"]
                ok5 += good
                if not good and len(bad) < 3:
                    bad.append((nm, s0, "".join(map(str, x)), eta, vec_str(ev), c0, phi, pred["phi"], pred["win"]))
                okb = okc = True
                for m in range(1, n + 1):
                    for M in combinations(range(n), m):
                        mask = sum(1 << j for j in M)
                        okb &= cut_phis(sp, c0, mask, 0)[0] >= -1e-12
                        ge = sp["h"].p_s1(x, mask)
                        ge = ge if sp["a"] == 1 else 1 - ge
                        d = abs(gbar(sp, M) - ge)
                        maxg = max(maxg, d)
                        okc &= d <= 1e-12
                h3b += okb
                h3c += okc
                h3d += pred["phiB"] is not None
                key = (sp["a"], eta)
                cur = (pred["beta"], tuple(pred["msets"]) if pred["msets"] else None)
                if key not in groups:
                    groups[key] = cur
                elif not (groups[key][1] == cur[1] and groups[key][0] is not None and cur[0] is not None and abs(groups[key][0] - cur[0]) <= 1e-12):
                    h4bad += 1
                wins[pred["win"]] += 1
                if pred["win"] == "B":
                    em = min(ev[j] for j in range(n) if x[j] != c0)
                    bemins.append(em)
                    k_ = len(pred["msets"][0])
                    msz[k_] = msz.get(k_, 0) + 1
                    if em < 0.25:
                        low.append((nm, s0, "".join(map(str, x)), eta, vec_str(ev), round(em, 4), [j + 1 for j in pred["msets"][0]]))
                if pred["phiB"] is not None and pred["win"] in ("A", "B"):
                    raw = "A" if pred["phiA"] < pred["phiB"] - 1e-12 else ("B" if pred["phiB"] < pred["phiA"] - 1e-12 else "AB")
                    rawdiff += raw != pred["win"]
    return dict(tot=tot, ok5=ok5, h3b=h3b, h3c=h3c, h3d=h3d, maxg=maxg, bad=bad, ngroups=len(groups), h4bad=h4bad, wins=wins, bemins=bemins, rawdiff=rawdiff, low=low, msz=msz)


def h3a():
    """For N = 3, 4, 5 and every non-empty M: exactly one cut with voter-to-hub set M, no hub-to-voter link, and minimum nsev m(N - m), equal to out(M)."""
    ok = True
    n_ = 0
    for N in (3, 4, 5):
        n = N - 1
        for m in range(1, n + 1):
            for M in combinations(range(n), m):
                mask = sum(1 << j for j in M)
                c = [(ns, cm) for cm, ns in cuts(N).items() if mask_J(cm) == (mask, 0)]
                mn = min(ns for ns, _ in c)
                at = [cm for ns, cm in c if ns == mn]
                ok &= mn == m * (N - m) and at == [out_cut_matrix(n, tuple(j + 1 for j in M))]
                n_ += 1
    return ok, n_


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
        c1l = pool.map(control1, names, chunksize=1)
    c1 = all(c1l)
    c2 = all(ordered_cuts(N) == pyphi_order(N) for N in (3, 4, 5))
    print(f"C1 the TPM builder equals input_tpm at eps = 0 and the voter columns are eps_j or 1 - eps_j by the hub bit, the hub column the derived P(x; eta) ({len(names)} rules): {'PASS' if c1 else 'FAIL'}", flush=True)
    print(f"C2 derived ordered partition list equals PyPhi's as a sequence (N = 3, 4, 5): {'PASS' if c2 else 'FAIL'}", flush=True)
    if not (c1 and c2):
        raise SystemExit("CONTROL FAILED")
    for n in (2, 3, 4):
        print(f"new vectors n = {n}: " + "; ".join(f"{g} {vec_str(ev)}" for g, ev in pick(n, quick)), flush=True)
    # H1: cheap points
    ctasks = []
    for nm in names:
        w, q = RULES[nm]
        n = len(w)
        for grp, ev in pick(n, quick):
            for x in disagreeing(n):
                for s0 in (0, 1):
                    for eta in ETAS_CHEAP:
                        ctasks.append((nm, s0, x, eta, ev, grp))
    with Pool(jobs) as pool:
        crow = pool.map(cheap, ctasks, chunksize=8)
    h1 = all(r["h1"] and r["built"] and r["h2"] and r["h5"] for r in crow)
    print(f"H1 effect state and ii_e, cause state (reliability-weighted majority) and ii_c equal the formulas, p(s | c) > 0 and Subsystem accepted with no patch, at "
          f"{sum(r['h1'] and r['built'] and r['h2'] and r['h5'] for r in crow)} of {len(crow)} cheap points: {h1}", flush=True)
    # derived grid
    gtasks = [(nm, s0, x, quick) for nm in names for x in disagreeing(len(RULES[nm][0])) for s0 in (0, 1)]
    with Pool(jobs) as pool:
        dg = pool.map(derived_grid, gtasks, chunksize=1)
    tot = sum(d["tot"] for d in dg)
    a_ok, a_n = h3a()
    h3b = sum(d["h3b"] for d in dg)
    h3c = sum(d["h3c"] for d in dg)
    h3d = sum(d["h3d"] for d in dg)
    h3 = a_ok and h3b == tot and h3c == tot and h3d == tot
    print(f"H3 (derived, no PyPhi) (a) exactly one cut per non-empty M with no hub-to-voter link and minimum nsev m(N - m), equal to out(M), at {a_n} (N, M) pairs: {a_ok}; "
          f"(b) phi_c(M, no hub-to-voter link) >= 0 for every M at {h3b} of {tot} (state, vector, eta, c0) combinations; (c) the closed form of the effect-side probability equals the derived one for every M "
          f"at {h3c} of {tot} (max abs difference {max(d['maxg'] for d in dg):.1e}); (d) branch B has a negative value at {h3d} of {tot}: {h3}", flush=True)
    ngr = sum(d["ngroups"] for d in dg)
    h4bad = sum(d["h4bad"] for d in dg)
    print(f"H4a (derived) the minimizing M* and b_val/V0 are the same for all vectors within each of {ngr} (rule, hub value, voters, eta, a) groups: {h4bad == 0} ({h4bad} mismatches)", flush=True)
    ok5 = sum(d["ok5"] for d in dg)
    wins = {k: sum(d["wins"][k] for d in dg) for k in ("A", "B", "AB")}
    print(f"H5a derived list (no PyPhi): minimum equals the two-branch rule, Phi and tie set, at {ok5} of {tot} (state, vector, eta, c0) combinations: {ok5 == tot}; "
          f"branch A wins {wins['A']}, branch B wins {wins['B']}, tie {wins['AB']}; raw phi would pick the other branch at {sum(d['rawdiff'] for d in dg)}", flush=True)
    for d in dg:
        for b in d["bad"]:
            print("  H5a miss:", b, flush=True)
    bem = [e for d in dg for e in d["bemins"]]
    h6 = len(bem) > 0 and min(bem) >= 0.25
    print(f"H6 branch B wins at {len(bem)} derived combinations; the smallest eps among the disagreeing voters over them is {min(bem) if bem else float('nan'):.4g} (threshold 0.25): {h6}", flush=True)
    low = [z for d in dg for z in d["low"]]
    msz = {}
    for d in dg:
        for k_, v_ in d["msz"].items():
            msz[k_] = msz.get(k_, 0) + v_
    print(f"P1 (post hoc, not scored) sizes |M*| of the branch-B cut over the {len(bem)} derived B wins: " + ", ".join(f"{k_}: {v_}" for k_, v_ in sorted(msz.items())), flush=True)
    print(f"P2 (post hoc, not scored) {len(low)} of the {len(bem)} derived B wins have a most reliable disagreeing voter with eps < 0.25; {len({(z[0], z[4]) for z in low})} distinct (rule, vector) pairs, e.g.:", flush=True)
    for z in sorted(low, key=lambda z: z[5])[:10]:
        print(f"  P2 {z[0]} hub {z[1]} voters {z[2]} eta {z[3]} eps={z[4]} smallest eps among disagreeing voters {z[5]} M* = voters {z[6]}", flush=True)
    # cut points
    ct = []
    for n in (2, 3, 4):
        for nm in CUT_RULES[n]:
            if nm not in names:
                continue
            for grp, ev in pick(n, quick):
                for x in xs_for(grp, ev, n):
                    for s0 in (0, 1):
                        ct.append((nm, s0, x, ETA_CUT, ev, grp, ""))
    fam = []
    for nm, others in FAMILIES:
        n = len(others) + 1
        if quick and (n == 4 or nm not in ("1of2", "w211q2")):
            continue
        w, q = RULES[nm]
        for s0 in (0, 1):
            for x in ((0,) + (1,) * (n - 1), (1,) + (0,) * (n - 1)):
                for es in crossings(w, q, ETA_CUT, s0, x, others):
                    fam.append((nm, s0, x, others, es))
    print(f"crossing families found (formulas only): {len(fam)}: " + "; ".join(f"{nm} hub {s0} x={''.join(map(str, x))} others {vec_str(o)} e*={es:.9f}" for nm, s0, x, o, es in fam), flush=True)
    for fi, (nm, s0, x, others, es) in enumerate(fam):
        for dl in DL:
            ct.append((nm, s0, x, ETA_CUT, (es + dl,) + tuple(others), "cross", f"{fi}:{dl}"))
    for nm, s0, x, ev in REPLAY:
        if quick and len(x) > 3:
            continue
        ct.append((nm, s0, x, ETA_CUT, ev, "replay", ""))
    with Pool(jobs) as pool:
        cr = pool.map(cutpt, ct, chunksize=1)
    main_ = [r for r in cr if r["grp"] not in ("cross", "replay")]
    crs = [r for r in cr if r["grp"] == "cross"]
    rep = [r for r in cr if r["grp"] == "replay"]
    print(f"cut points: {len(cr)} ({len(main_)} on new vectors, {len(crs)} crossing, {len(rep)} replay), every partition evaluated by PyPhi: {sum(r['n_cuts'] for r in cr)} partitions", flush=True)
    summ = {}
    for r in main_:
        summ.setdefault((r["rule"], r["grp"]), []).append(r)
    for (nm, g), rs in summ.items():
        print(f"  {nm:7s} {g:7s} points {len(rs):3d} predicted winner A {sum(r['win'] == 'A' for r in rs):3d} B {sum(r['win'] == 'B' for r in rs):3d} tie {sum(r['win'] == 'AB' for r in rs)} "
              f"match {sum(r['ok_phi'] and r['ok_set'] for r in rs):3d} max |Phi true - rule| {max(abs(r['phi_true'] - r['phi_pred']) for r in rs):.1e} "
              f"Phi true in [{min(r['phi_true'] for r in rs):+.6f}, {max(r['phi_true'] for r in rs):+.6f}]", flush=True)
    h2 = all(r["h2"] for r in cr)
    print(f"H2 PyPhi's cause phi and effect phi equal the derived phi_c and phi_e for every partition, at {sum(r['h2'] for r in cr)} of {len(cr)} points (max abs error {max(r['err'] for r in cr):.1e}): {h2}", flush=True)
    # H4b
    g4 = {}
    for r in cr:
        if r["bph"] is not None and r["grp"] != "replay":
            g4.setdefault((r["rule"], r["s0"], r["x"], r["eta"], r["a"]), []).append(r["bph"])
    spread = max((max(v) - min(v) for v in g4.values() if len(v) > 1), default=0.0)
    n4 = sum(1 for v in g4.values() if len(v) > 1)
    h4 = h4bad == 0 and spread <= 1e-9 and n4 > 0
    print(f"H4 PyPhi's phi of the cut out(M*) divided by V0 is the same across the vectors of {n4} groups (max spread {spread:.1e}); derived-grid mismatches {h4bad}: {h4}", flush=True)
    # H5b
    allr = main_ + crs
    ok_all = [r for r in allr if r["ok_phi"] and r["ok_set"]]
    h5b = len(ok_all) == len(allr) and all("mixed" not in r["classes"] for r in allr)
    wA = sum(r["win"] == "A" for r in allr)
    wB = sum(r["win"] == "B" for r in allr)
    wAB = sum(r["win"] == "AB" for r in allr)
    rawd = sum(1 for r in allr if r["raw"] in ("A", "B") and r["win"] in ("A", "B") and r["raw"] != r["win"])
    mm = [r["mixed_margin"] for r in allr if r["mixed_margin"] is not None]
    h5 = ok5 == tot and h5b and wA > 0 and wB > 0
    print(f"H5b PyPhi's true minimum equals the two-branch rule (Phi and tie set, no mixed cut in the tie set) at {len(ok_all)} of {len(allr)} cut points: {h5b}; predicted winner: branch A {wA}, branch B {wB}, tie {wAB}; "
          f"raw phi would pick the other branch at {rawd}; smallest margin of a mixed cut above the true minimum (normalized phi) {min(mm):.3e}", flush=True)
    for r in allr:
        if not (r["ok_phi"] and r["ok_set"]):
            print(f"  H5b miss: {r['rule']} hub {r['s0']} voters {r['x']} eps={vec_str(r['ev'])} Phi true {r['phi_true']:+.9f} rule {r['phi_pred']:+.9f} (win {r['win']}) PyPhi classes {r['classes']}", flush=True)
    print(f"H5 (main): derived minimum matches at {ok5} of {tot}, PyPhi at {len(ok_all)} of {len(allr)}, both branches win somewhere: {h5}", flush=True)
    # H7 crossing
    h7 = len(fam) > 0
    nfam = 0
    jerr = 0.0
    for fi, (nm, s0, x, others, es) in enumerate(fam):
        rows = {r["tag"].split(":")[1]: r for r in crs if r["tag"].split(":")[0] == str(fi)}
        rr = {dl: rows[str(dl)] for dl in DL}
        lo, hi = rr[-1e-6], rr[1e-6]
        design = lo["win"] in ("A", "B") and hi["win"] in ("A", "B") and lo["win"] != hi["win"]
        side = (rr[-1e-4]["win"] == lo["win"]) and (rr[1e-4]["win"] == hi["win"])
        cls_ok = all(rr[d]["classes"] == [rr[d]["win"]] for d in (-1e-4, -1e-6, 1e-6, 1e-4))
        mid = rr[0.0]
        tie_ok = mid["classes"] == ["A", "B"] and mid["ok_phi"] and mid["ok_set"] and abs(mid["phi_true"] - max(mid["phiA"], mid["phiB"])) <= TOL
        jump = hi["phi_true"] - lo["phi_true"]
        pjump = hi["phi_pred"] - lo["phi_pred"]
        good = design and side and cls_ok and tie_ok and abs(jump - pjump) <= 1e-4
        jerr = max(jerr, abs(jump - pjump))
        h7 &= good
        nfam += 1
        print(f"  crossing {nm} hub {s0} x={''.join(map(str, x))} others {vec_str(others)} e*={es:.9f}: branch {lo['win']} below, {hi['win']} above; PyPhi classes at -1e-6 {lo['classes']}, at e* {mid['classes']}, at +1e-6 {hi['classes']}; "
              f"Phi true {lo['phi_true']:+.9f} -> {hi['phi_true']:+.9f}, jump {jump:+.6f} predicted {pjump:+.6f}: {good}", flush=True)
    print(f"H7 the crossing: PyPhi's weakest cut switches branch at e* as the formulas say, with a tie of both at e* and the predicted jump (largest difference between measured and predicted jump {jerr:.1e}), at {nfam} crossings: {h7}", flush=True)
    # H8
    h8 = all(r["h8"] for r in cr)
    gaps = [r["sia_gap"] for r in cr]
    print(f"H8 PyPhi's sia equals the list-order scan that stops at the first non-positive partition at {sum(r['h8'] for r in cr)} of {len(cr)} points; sia equals the true minimum at "
          f"{sum(abs(g) <= TOL for g in gaps)} of {len(cr)} points; sia - true minimum ranges over [{min(gaps):+.6f}, {max(gaps):+.6f}]: {h8}", flush=True)
    # C3
    rok = sum(r["ok_phi"] and r["ok_set"] for r in rep)
    print(f"C3 (replay of the #1511 miss points, not in the tally) the two-branch rule equals PyPhi's true minimum at {rok} of {len(rep)} points; branch chosen: "
          f"A {sum(r['win'] == 'A' for r in rep)}, B {sum(r['win'] == 'B' for r in rep)}", flush=True)
    sc = dict(H1=h1, H2=h2, H3=h3, H4=h4, H5=h5, H6=h6, H7=h7, H8=h8)
    print("tally: " + ", ".join(f"{k} {'S' if v else 'R'}" for k, v in sc.items()), flush=True)
    if a.write:
        keep = [r for r in cr if r["grp"] in ("cross", "replay") or not (r["ok_phi"] and r["ok_set"] and r["h2"])]
        res = dict(scores=sc, cut_points_kept=keep, summary={f"{k[0]}:{k[1]}": dict(points=len(v), win_A=sum(r["win"] == "A" for r in v), win_B=sum(r["win"] == "B" for r in v)) for k, v in summ.items()},
                   crossings=[dict(rule=nm, s0=s0, x=list(x), others=list(o), e_star=es) for nm, s0, x, o, es in fam], derived=dict(total=tot, ok5=ok5, wins=wins, bwin_min_eps=min(bem) if bem else None),
                   sia_gap=dict(min=min(gaps), max=max(gaps), equal=sum(abs(g) <= TOL for g in gaps), points=len(cr)))
        Path(__file__).parent.joinpath("results").mkdir(exist_ok=True)
        Path(__file__).parent.joinpath("results", "results.json").write_text(json.dumps(res, separators=(",", ":")) + "\n")
    if quick:
        print("QUICK PASS" if all(sc.values()) else "QUICK FAIL", flush=True)


if __name__ == "__main__":
    main()
