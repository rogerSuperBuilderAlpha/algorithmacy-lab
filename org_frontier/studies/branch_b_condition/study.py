"""branch_b_condition: a closed-form condition for when branch B (input severing) beats branch A, tested on fresh eps vectors.

python -m org_frontier.studies.branch_b_condition.study --jobs 2 --write   # full run
python -m org_frontier.studies.branch_b_condition.study --quick            # CI check
Hypotheses fixed in hypotheses.md (commit 824e62ae) before any code of this study; derive.py makes no PyPhi call, PyPhi is used for the TPM check,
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
from org_frontier.studies.branch_b_condition.cuts import Num, ordered_cuts  # noqa: E402
from org_frontier.studies.branch_b_condition.derive import (  # noqa: E402
    TIE, TOL, classify, cond, crossings, derived_list, e_roots, noisy_tpm, out_cut_matrix, s_roots, specs, vectors, weakest)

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
FAM_RULES = ("1of2", "1of3", "w211q2", "1of4", "2of4", "w3211q3")
E_OTHERS = {2: (0.0002,), 3: (0.002, 0.004), 4: (0.002, 0.003, 0.004)}
S_E1 = (0.18, 0.2, 0.22, 0.24)
OLD_FAMILIES = [  # #1518's crossing families (for C3)
    ("1of2", (0.01,)), ("1of2", (0.003,)), ("1of3", (0.01, 0.01)), ("1of3", (0.005, 0.03)), ("w211q2", (0.01, 0.01)), ("w211q2", (0.005, 0.03)),
    ("1of4", (0.01, 0.01, 0.01)), ("w3211q3", (0.01, 0.01, 0.01))]
CEX = ("2of4", 1, (0, 0, 1, 0), (0.01, 0.01, 0.22, 0.005))  # #1518's H6 counterexample


def disagreeing(n):
    return [x for x in product((0, 1), repeat=n) if 0 < sum(x) < n]


def vec_str(ev):
    return "(" + ",".join(f"{e:.7g}" for e in ev) + ")"


def xs_for(grp, ev, n):
    """Voter patterns of the cut points: all disagreeing patterns for n <= 3; for n = 4 three patterns around the most unreliable voter p (it alone against the rest, both ways; it with the next voter)."""
    if n <= 3:
        return disagreeing(n)
    if grp == "near":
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
            vs = vs[:8]
        elif n == 3:
            vs = [v for v in vs if v[0] == "near"][:4] + [v for v in vs if v[0] == "two"][:1]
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


def derived_grid(args):
    """H2 (derived), H3a, H4, H6, no PyPhi: all fresh vectors and the five eta for one (rule, s0, x)."""
    nm, s0, x, quick = args
    w, q = RULES[nm]
    n = len(w)
    tot = ok3 = 0
    bad = []
    groups = {}
    h2bad = 0
    wins = {"A": 0, "B": 0, "AB": 0}
    suff_n = suff_bad = nec_bad = between = 0
    bem = []
    lowB = []
    for grp, ev in pick(n, quick):
        for eta in ETA_P:
            sp = specs(w, q, eta, ev, s0, x)
            for c0 in sp["c0s"]:
                phi, st, _ = weakest(derived_list(sp, c0))
                cd = cond(sp, c0)
                tot += 1
                good = abs(phi - cd["phi"]) <= TOL and st == cd["cutset"]
                ok3 += good
                if not good and len(bad) < 3:
                    bad.append((nm, s0, "".join(map(str, x)), eta, vec_str(ev), c0, phi, cd["phi"], cd["win"], cd["g"]))
                key = (sp["a"], eta)
                if key not in groups:
                    groups[key] = cd["kappa"]
                elif abs(groups[key] - cd["kappa"]) > 1e-12:
                    h2bad += 1
                wins[cd["win"]] += 1
                isB = cd["win"] == "B"
                if cd["eD"] > cd["suff_thr"]:
                    suff_n += 1
                    suff_bad += not isB
                elif not (cd["eD"] <= cd["nec"]):
                    between += 1
                if isB:
                    nec_bad += not (cd["eD"] > cd["nec"])
                    bem.append(cd["eD"])
                    if cd["eD"] <= 0.21:
                        lowB.append((nm, s0, "".join(map(str, x)), eta, vec_str(ev), cd["eD"]))
    return dict(tot=tot, ok3=ok3, bad=bad, ngroups=len(groups), h2bad=h2bad, wins=wins, suff_n=suff_n, suff_bad=suff_bad, nec_bad=nec_bad, between=between, bem=bem, lowB=lowB)


def fam_list(quick):
    out = []
    for nm in FAM_RULES:
        w, q = RULES[nm]
        n = len(w)
        if quick and nm not in ("1of2", "w211q2"):
            continue
        for s0 in (0, 1):
            for x in ((0,) + (1,) * (n - 1), (1,) + (0,) * (n - 1)):
                for es in e_roots(w, q, ETA_CUT, s0, x, E_OTHERS[n]):
                    out.append(("e", nm, s0, x, es, None))
                for e1 in S_E1:
                    for ss in s_roots(w, q, ETA_CUT, s0, x, e1):
                        out.append(("s", nm, s0, x, ss, e1))
    return out


def fam_ev(kind, n, root, e1, dl):
    if kind == "e":
        return (root + dl,) + E_OTHERS[n]
    return (e1,) + (root + dl,) * (n - 1)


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
        print(f"fresh vectors n = {n}: " + "; ".join(f"{g} {vec_str(ev)}" for g, ev in pick(n, quick)), flush=True)
    # C3 (formulas only)
    c3n = 0
    c3err = 0.0
    for nm, others in OLD_FAMILIES:
        if quick and nm not in ("1of2", "w211q2"):
            continue
        w, q = RULES[nm]
        n = len(w)
        for s0 in (0, 1):
            for x in ((0,) + (1,) * (n - 1), (1,) + (0,) * (n - 1)):
                old = crossings(w, q, ETA_CUT, s0, x, others)
                new = e_roots(w, q, ETA_CUT, s0, x, others)
                c3n += len(old)
                if len(old) != len(new):
                    c3err = math.inf
                else:
                    c3err = max([c3err] + [abs(u - v) for u, v in zip(old, new)])
    cx = []
    for eta in (0.15, 0.25):
        w, q = RULES[CEX[0]]
        sp = specs(w, q, eta, CEX[3], CEX[1], CEX[2])
        cd = cond(sp, sp["c0s"][0])
        cx.append(f"eta {eta}: A - K = {cd['g']:+.6f}, necessary bound {cd['nec']:.4f}, sufficient bound {cd['suff_thr']:.4f}")
    print(f"C3 (replay, not in the tally) roots of A - K equal #1518's crossing e* at {c3n} families (max difference {c3err:.1e}); #1518's counterexample 2of4 hub 1 voters 0010 eps=(0.01,0.01,0.22,0.005): " + "; ".join(cx), flush=True)
    # cheap points (H1 first part)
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
    h1a = all(r["h1"] and r["built"] and r["h2"] and r["h5"] for r in crow)
    print(f"H1a effect state and ii_e, cause state (reliability-weighted majority) and ii_c equal the formulas, p(s | c) > 0 and Subsystem accepted with no patch, at "
          f"{sum(r['h1'] and r['built'] and r['h2'] and r['h5'] for r in crow)} of {len(crow)} cheap points: {h1a}", flush=True)
    # derived grid
    gtasks = [(nm, s0, x, quick) for nm in names for x in disagreeing(len(RULES[nm][0])) for s0 in (0, 1)]
    with Pool(jobs) as pool:
        dg = pool.map(derived_grid, gtasks, chunksize=1)
    tot = sum(d["tot"] for d in dg)
    ngr = sum(d["ngroups"] for d in dg)
    h2bad = sum(d["h2bad"] for d in dg)
    print(f"H2a (derived) kappa = beta*/pi_y is the same for all fresh vectors within each of {ngr} (rule, hub value, voters, eta, a) groups: {h2bad == 0} ({h2bad} mismatches)", flush=True)
    ok3 = sum(d["ok3"] for d in dg)
    wins = {k: sum(d["wins"][k] for d in dg) for k in ("A", "B", "AB")}
    print(f"H3a derived list (no PyPhi): the sign of A - K gives the winner, Phi and tie set of the minimum at {ok3} of {tot} (state, vector, eta, c0) combinations: {ok3 == tot}; "
          f"A wins {wins['A']}, B wins {wins['B']}, tie {wins['AB']}", flush=True)
    for d in dg:
        for b in d["bad"]:
            print("  H3a miss:", b, flush=True)
    sn = sum(d["suff_n"] for d in dg)
    sb = sum(d["suff_bad"] for d in dg)
    nb = sum(d["nec_bad"] for d in dg)
    btw = sum(d["between"] for d in dg)
    h4 = sb == 0 and nb == 0
    print(f"H4 bounds: eps_D above the sufficient bound at {sn} combinations, B wins at {sn - sb} of them; B wins with eps_D above the necessary bound at {wins['B'] - nb} of {wins['B']}; "
          f"combinations between the bounds: {btw}: {h4}", flush=True)
    bem = [e for d in dg for e in d["bem"]]
    lowB = [z for d in dg for z in d["lowB"]]
    h6 = len(lowB) > 0
    print(f"H6 branch B wins at {len(lowB)} derived combinations with eps_D <= 0.21; smallest eps_D at a B win {min(bem) if bem else float('nan'):.4g}: {h6}", flush=True)
    for z in sorted(lowB, key=lambda z: z[5])[:6]:
        print(f"  H6 {z[0]} hub {z[1]} voters {z[2]} eta {z[3]} eps={z[4]} eps_D {z[5]:.4g}", flush=True)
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
    fam = fam_list(quick)
    print(f"family roots found (formulas only): {len(fam)} ({sum(f[0] == 'e' for f in fam)} e-families, {sum(f[0] == 's' for f in fam)} s-families)", flush=True)
    for fi, (kind, nm, s0, x, root, e1) in enumerate(fam):
        n = len(x)
        for dl in DL:
            ct.append((nm, s0, x, ETA_CUT, fam_ev(kind, n, root, e1, dl), "fam", f"{fi}:{dl}"))
    with Pool(jobs) as pool:
        cr = pool.map(cutpt, ct, chunksize=1)
    main_ = [r for r in cr if r["grp"] != "fam"]
    fr = [r for r in cr if r["grp"] == "fam"]
    print(f"cut points: {len(cr)} ({len(main_)} on fresh vectors, {len(fr)} family points), every partition evaluated by PyPhi: {sum(r['n_cuts'] for r in cr)} partitions", flush=True)
    summ = {}
    for r in main_:
        summ.setdefault((r["rule"], r["grp"]), []).append(r)
    for (nm, g), rs in summ.items():
        print(f"  {nm:7s} {g:6s} points {len(rs):3d} sign of A - K: A {sum(r['win'] == 'A' for r in rs):3d} B {sum(r['win'] == 'B' for r in rs):3d} tie {sum(r['win'] == 'AB' for r in rs)} "
              f"match {sum(r['ok'] for r in rs):3d} max |Phi true - implied| {max(abs(r['phi_true'] - r['phi_pred']) for r in rs):.1e}", flush=True)
    h1b = all(r["h1"] for r in cr)
    h1 = h1a and h1b
    print(f"H1b PyPhi's cause phi and effect phi equal the derived phi_c and phi_e for every partition, at {sum(r['h1'] for r in cr)} of {len(cr)} cut points (max abs error {max(r['err'] for r in cr):.1e}): {h1}", flush=True)
    g2 = {}
    for r in cr:
        g2.setdefault((r["rule"], r["s0"], r["x"], r["eta"], r["a"]), []).append(r["kap"])
    spread = max((max(v) - min(v) for v in g2.values() if len(v) > 1), default=0.0)
    n2 = sum(1 for v in g2.values() if len(v) > 1)
    h2 = h2bad == 0 and spread <= 1e-9 and n2 > 0
    print(f"H2b PyPhi's phi of out(M*) divided by V0 pi_y is the same across the vectors of {n2} groups (max spread {spread:.1e}): {h2}", flush=True)
    okc = sum(r["ok"] for r in cr)
    h3 = ok3 == tot and okc == len(cr)
    print(f"H3b PyPhi's true weakest-cut set and Phi follow the sign of A - K at {okc} of {len(cr)} cut points: {okc == len(cr)}; "
          f"sign gives A {sum(r['win'] == 'A' for r in cr)}, B {sum(r['win'] == 'B' for r in cr)}, tie {sum(r['win'] == 'AB' for r in cr)}", flush=True)
    for r in cr:
        if not r["ok"]:
            print(f"  H3b miss: {r['rule']} hub {r['s0']} voters {r['x']} eps={vec_str(r['ev'])} Phi true {r['phi_true']:+.9f} implied {r['phi_pred']:+.9f} sign {r['win']} PyPhi {r['classes']}", flush=True)
    print(f"H3 (main): derived {ok3} of {tot}, PyPhi {okc} of {len(cr)}: {h3}", flush=True)
    h5 = len(fam) > 0
    jerr = 0.0
    lines = []
    for fi, (kind, nm, s0, x, root, e1) in enumerate(fam):
        rows = {r["tag"].split(":")[1]: r for r in fr if r["tag"].split(":")[0] == str(fi)}
        rr = {dl: rows[str(dl)] for dl in DL}
        lo, hi, mid = rr[-1e-6], rr[1e-6], rr[0.0]
        design = lo["win"] in ("A", "B") and hi["win"] in ("A", "B") and lo["win"] != hi["win"]
        side = rr[-1e-4]["win"] == lo["win"] and rr[1e-4]["win"] == hi["win"]
        cls_ok = all(rr[dd]["ok"] for dd in DL) and mid["classes"] == ["A", "B"]
        jump = hi["phi_true"] - lo["phi_true"]
        pjump = hi["phi_pred"] - lo["phi_pred"]
        good = design and side and cls_ok and abs(jump - pjump) <= 1e-4
        jerr = max(jerr, abs(jump - pjump))
        h5 &= good
        what = f"e*={root:.9f} others {vec_str(E_OTHERS[len(x)])}" if kind == "e" else f"eps_1={e1} s*={root:.9f}"
        lines.append(f"  {kind}-family {nm} hub {s0} x={''.join(map(str, x))} {what}: {lo['win']} below, {hi['win']} above, PyPhi at the root {mid['classes']}; Phi true {lo['phi_true']:+.9f} -> {hi['phi_true']:+.9f}, jump {jump:+.6f} predicted {pjump:+.6f}: {good}")
    for ln in lines:
        print(ln, flush=True)
    print(f"H5 the boundary: PyPhi's weakest cut switches branch at the roots of A - K, with both branches at the root and the predicted jump (largest difference {jerr:.1e}), at {len(fam)} roots: {h5}", flush=True)
    h7 = all(r["h7"] for r in cr)
    gaps = [r["sia_gap"] for r in cr]
    print(f"H7 PyPhi's sia equals the list-order scan that stops at the first non-positive partition at {sum(r['h7'] for r in cr)} of {len(cr)} points; sia equals the true minimum at "
          f"{sum(abs(gg) <= TOL for gg in gaps)} of {len(cr)} points; sia - true minimum ranges over [{min(gaps):+.6f}, {max(gaps):+.6f}]: {h7}", flush=True)
    sc = dict(H1=h1, H2=h2, H3=h3, H4=h4, H5=h5, H6=h6, H7=h7)
    print("tally: " + ", ".join(f"{k} {'S' if v else 'R'}" for k, v in sc.items()), flush=True)
    if a.write:
        res = dict(scores=sc, roots=[dict(kind=k, rule=nm, s0=s0, x="".join(map(str, x)), root=rt, eps_1=e1) for k, nm, s0, x, rt, e1 in fam],
                   derived=dict(total=tot, ok=ok3, wins=wins, between=btw, suff=sn, b_min_eps_D=min(bem) if bem else None, low_B=lowB),
                   cut=dict(points=len(cr), ok=okc, misses=[{k: v for k, v in r.items()} for r in cr if not r["ok"]]),
                   sia_gap=dict(min=min(gaps), max=max(gaps), equal=sum(abs(gg) <= TOL for gg in gaps), points=len(cr)))
        Path(__file__).parent.joinpath("results").mkdir(exist_ok=True)
        Path(__file__).parent.joinpath("results", "results.json").write_text(json.dumps(res, separators=(",", ":"), default=str) + "\n")
    if quick:
        # H6 is a claim about the full fresh grid; the quick subset has no B win, so it is not part of the quick verdict
        print("QUICK PASS" if all(v for k, v in sc.items() if k != "H6") else "QUICK FAIL", flush=True)


if __name__ == "__main__":
    main()
