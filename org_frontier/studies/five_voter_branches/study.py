"""five_voter_branches: the #1518 two-branch rule and the #1523 condition A - K at five voters (N = 6), on fresh eps vectors.

python -m org_frontier.studies.five_voter_branches.study --jobs 2 --write   # full run
python -m org_frontier.studies.five_voter_branches.study --quick            # CI check
Hypotheses fixed in hypotheses.md (commit e0add250) before any code; derive.py makes no PyPhi call; PyPhi is used for the TPM check, Subsystem,
intrinsic information, evaluate_partition (every partition) and sia, with no patch.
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
from org_frontier.studies.five_voter_branches.cuts import Num, ordered_cuts  # noqa: E402
from org_frontier.studies.five_voter_branches.derive import (  # noqa: E402
    TIE, TOL, classify, cond, cuts, derived_list, e_roots, mask_J, noisy_tpm, out_cut_matrix, specs, vectors5, weakest)

pyphi.config.PROGRESS_BARS = False
pyphi.config.PARALLEL = False

RULES = {"1of5": ((1,) * 5, 1), "2of5": ((1,) * 5, 2), "w21111q2": ((2, 1, 1, 1, 1), 2), "w32111q3": ((3, 2, 1, 1, 1), 3)}
ETA_CUT = 0.25
ETA_P = (0.15, 0.25, 0.45)
ETA_PQ = (0.15, 0.25)
OTHERS = (0.002, 0.003, 0.004, 0.005)
ROOT_RULES = ("2of5", "w32111q3")
DL = (-1e-6, 0.0, 1e-6)
N = 6
n5 = 5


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


def one_vs_rest():
    out = []
    for p in range(n5):
        a = [0] * n5
        a[p] = 1
        out.append(tuple(a))
        out.append(tuple(1 - v for v in a))
    return out


def unrel_pattern(ev):
    p = max(range(n5), key=lambda j: ev[j])
    x = [0] * n5
    x[p] = 1
    return tuple(x)


def derived_grid(args):
    nm, s0, x, etas, vecs = args
    w, q = RULES[nm]
    tot = ok3 = 0
    bad = []
    groups = {}
    h2bad = 0
    wins = {"A": 0, "B": 0, "AB": 0}
    suff_n = suff_bad = nec_bad = between = 0
    bem = []
    for grp, ev in vecs:
        for eta in etas:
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
    return dict(tot=tot, ok3=ok3, bad=bad, ngroups=len(groups), h2bad=h2bad, wins=wins, suff_n=suff_n, suff_bad=suff_bad, nec_bad=nec_bad, between=between, bem=bem)


def h2a():
    ok = True
    k = 0
    for m in range(1, n5 + 1):
        for M in combinations(range(n5), m):
            mask = sum(1 << j for j in M)
            c = [(ns, cm) for cm, ns in cuts(N).items() if mask_J(cm) == (mask, 0)]
            mn = min(ns for ns, _ in c)
            at = [cm for ns, cm in c if ns == mn]
            ok &= mn == m * (N - m) and at == [out_cut_matrix(n5, tuple(j + 1 for j in M))]
            k += 1
    return ok, k


def formula_win(nm, s0, x, ev):
    w, q = RULES[nm]
    sp = specs(w, q, ETA_CUT, ev, s0, x)
    return cond(sp, sp["c0s"][0])["win"]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--write", action="store_true")
    ap.add_argument("--jobs", type=int, default=2)
    a = ap.parse_args()
    jobs = max(1, min(a.jobs, 2))
    quick = a.quick
    for nm, (w, q) in RULES.items():
        assert Num(w, q, 0.25).f > 0.5, nm
    names = ["2of5"] if quick else list(RULES)
    vecs = vectors5()
    with Pool(jobs) as pool:
        c1 = all(pool.map(control1, names, chunksize=1))
    c2 = all(ordered_cuts(k) == pyphi_order(k) for k in (3, 4, 5, 6))
    print(f"C1 the TPM builder equals input_tpm at eps = 0 and the voter and hub columns are the derived ones ({len(names)} rules): {'PASS' if c1 else 'FAIL'}", flush=True)
    print(f"C2 derived ordered partition list equals PyPhi's as a sequence (N = 3, 4, 5, 6; {len(ordered_cuts(6))} partitions at N = 6): {'PASS' if c2 else 'FAIL'}", flush=True)
    if not (c1 and c2):
        raise SystemExit("CONTROL FAILED")
    print("fresh vectors: " + "; ".join(f"{g} {vec_str(ev)}" for g, ev in vecs), flush=True)
    # cheap
    pats = one_vs_rest() if quick else disagreeing(n5)
    cv = vecs[:3] if quick else vecs
    ctasks = [(nm, s0, x, ETA_CUT, ev, g) for nm in names for g, ev in cv for x in pats for s0 in (0, 1)]
    with Pool(jobs) as pool:
        crow = pool.map(cheap, ctasks, chunksize=4)
    h1a = len(crow) > 0 and all(r["h1"] and r["built"] and r["h2"] and r["h5"] for r in crow)
    print(f"H1a effect state and ii_e, cause state and ii_c equal the formulas, p(s | c) > 0 and Subsystem accepted with no patch, at "
          f"{sum(r['h1'] and r['built'] and r['h2'] and r['h5'] for r in crow)} of {len(crow)} cheap points: {h1a}", flush=True)
    # derived
    etas = ETA_PQ if quick else ETA_P
    gtasks = [(nm, s0, x, etas, vecs) for nm in names for x in pats for s0 in (0, 1)]
    with Pool(jobs) as pool:
        dg = pool.map(derived_grid, gtasks, chunksize=1)
    tot = sum(d["tot"] for d in dg)
    a_ok, a_n = h2a()
    h2bad = sum(d["h2bad"] for d in dg)
    ngr = sum(d["ngroups"] for d in dg)
    print(f"H2a (derived, N = 6) exactly one cut per non-empty M with no hub-to-voter link and minimum nsev m(6 - m), equal to out(M), at {a_n} sets M: {a_ok}", flush=True)
    print(f"H2b (derived) kappa = beta*/pi_y is the same for all vectors within each of {ngr} (rule, hub value, voters, eta, a) groups: {h2bad == 0} ({h2bad} mismatches)", flush=True)
    h2 = a_ok and h2bad == 0 and ngr > 0
    ok3 = sum(d["ok3"] for d in dg)
    wins = {k: sum(d["wins"][k] for d in dg) for k in ("A", "B", "AB")}
    print(f"H3a derived list (no PyPhi): the minimum (Phi and tie set) equals the two-branch rule and the sign of A - K at {ok3} of {tot} (state, vector, eta, c0) combinations: {ok3 == tot}; "
          f"A wins {wins['A']}, B wins {wins['B']}, tie {wins['AB']}", flush=True)
    for d in dg:
        for b in d["bad"]:
            print("  H3a miss:", b, flush=True)
    sn = sum(d["suff_n"] for d in dg)
    sb = sum(d["suff_bad"] for d in dg)
    nb = sum(d["nec_bad"] for d in dg)
    btw = sum(d["between"] for d in dg)
    bem = [e for d in dg for e in d["bem"]]
    h4 = sb == 0 and nb == 0 and wins["B"] > 0
    print(f"H4 bounds: eps_D above the sufficient bound at {sn} combinations, B wins at {sn - sb} of them; B wins with eps_D above the necessary bound at {wins['B'] - nb} of {wins['B']}; "
          f"between the bounds: {btw}: {h4}", flush=True)
    print(f"  smallest eps_D at a derived B win: {min(bem) if bem else float('nan'):.4g}", flush=True)
    # cut points
    full_ct = [(nm, s0, unrel_pattern(ev), ETA_CUT, ev, g, "") for nm in RULES for g, ev in vecs[:6] for s0 in (0, 1)]
    if quick:
        c2of5 = [t for t in full_ct if t[0] == "2of5"]
        fa = [t for t in c2of5 if formula_win(t[0], t[1], t[2], t[4]) == "A"][:1]
        fb = [t for t in c2of5 if formula_win(t[0], t[1], t[2], t[4]) == "B"][:1]
        ct = fa + fb
    else:
        ct = list(full_ct)
    fam = []
    for nm in ROOT_RULES:
        if quick and nm != "2of5":
            continue
        w, q = RULES[nm]
        for s0 in (0, 1):
            for x in ((0,) + (1,) * 4, (1,) + (0,) * 4):
                for es in e_roots(w, q, ETA_CUT, s0, x, OTHERS):
                    fam.append((nm, s0, x, es))
    if quick:
        fam = fam[:1]
    print(f"cut points on fresh vectors: {len(ct)}; roots of A - K (formulas only): {len(fam)}", flush=True)
    for fi, (nm, s0, x, es) in enumerate(fam):
        for dl in DL:
            ct.append((nm, s0, x, ETA_CUT, (es + dl,) + OTHERS, "root", f"{fi}:{dl}"))
    with Pool(jobs) as pool:
        cr = pool.map(cutpt, ct, chunksize=1)
    main_ = [r for r in cr if r["grp"] != "root"]
    fr = [r for r in cr if r["grp"] == "root"]
    print(f"cut points: {len(cr)} ({len(main_)} on fresh vectors, {len(fr)} root points), every partition evaluated by PyPhi: {sum(r['n_cuts'] for r in cr)} partitions", flush=True)
    for nm in RULES:
        rs = [r for r in main_ if r["rule"] == nm]
        if rs:
            print(f"  {nm:8s} points {len(rs):2d} rule: A {sum(r['win'] == 'A' for r in rs):2d} B {sum(r['win'] == 'B' for r in rs):2d} tie {sum(r['win'] == 'AB' for r in rs)} "
                  f"match {sum(r['ok'] for r in rs):2d} max |Phi true - rule| {max(abs(r['phi_true'] - r['phi_pred']) for r in rs):.1e}", flush=True)
    h1b = all(r["h1"] for r in cr)
    h1 = h1a and h1b
    print(f"H1b PyPhi's cause phi and effect phi equal the derived phi_c and phi_e for every partition, at {sum(r['h1'] for r in cr)} of {len(cr)} cut points (max abs error {max(r['err'] for r in cr):.1e}): {h1}", flush=True)
    okc = sum(r["ok"] for r in cr)
    wA = sum(r["win"] == "A" for r in cr)
    wB = sum(r["win"] == "B" for r in cr)
    h3 = ok3 == tot and okc == len(cr) and wA > 0 and wB > 0
    print(f"H3b PyPhi's true weakest-cut set and Phi equal the two-branch rule (no mixed cut) at {okc} of {len(cr)} cut points: {okc == len(cr)}; rule gives A {wA}, B {wB}, tie {sum(r['win'] == 'AB' for r in cr)}", flush=True)
    for r in cr:
        if not r["ok"]:
            print(f"  H3b miss: {r['rule']} hub {r['s0']} voters {r['x']} eps={vec_str(r['ev'])} Phi true {r['phi_true']:+.9f} rule {r['phi_pred']:+.9f} ({r['win']}) PyPhi {r['classes']}", flush=True)
    print(f"H3 (main): derived {ok3} of {tot}, PyPhi {okc} of {len(cr)}, both branches win at cut points: {h3}", flush=True)
    h5 = len(fam) > 0
    jerr = 0.0
    for fi, (nm, s0, x, es) in enumerate(fam):
        rows = {r["tag"].split(":")[1]: r for r in fr if r["tag"].split(":")[0] == str(fi)}
        lo, mid, hi = rows[str(-1e-6)], rows["0.0"], rows[str(1e-6)]
        design = lo["win"] in ("A", "B") and hi["win"] in ("A", "B") and lo["win"] != hi["win"]
        cls_ok = lo["ok"] and hi["ok"] and mid["ok"] and mid["classes"] == ["A", "B"]
        jump = hi["phi_true"] - lo["phi_true"]
        pjump = hi["phi_pred"] - lo["phi_pred"]
        good = design and cls_ok and abs(jump - pjump) <= 1e-4
        jerr = max(jerr, abs(jump - pjump))
        h5 &= good
        print(f"  root {nm} hub {s0} x={''.join(map(str, x))} e*={es:.9f}: {lo['win']} below, {hi['win']} above, PyPhi at e* {mid['classes']}; Phi true {lo['phi_true']:+.9f} -> {hi['phi_true']:+.9f}, "
              f"jump {jump:+.6f} predicted {pjump:+.6f}: {good}", flush=True)
    print(f"H5 PyPhi's weakest cut switches branch at the roots of A - K with both branches at the root and the predicted jump (largest difference {jerr:.1e}), at {len(fam)} roots: {h5}", flush=True)
    h6 = all(r["h7"] for r in cr)
    gaps = [r["sia_gap"] for r in cr]
    print(f"H6 PyPhi's sia equals the list-order scan that stops at the first non-positive partition at {sum(r['h7'] for r in cr)} of {len(cr)} points; sia equals the true minimum at "
          f"{sum(abs(gg) <= TOL for gg in gaps)} of {len(cr)} points; sia - true minimum ranges over [{min(gaps):+.6f}, {max(gaps):+.6f}]: {h6}", flush=True)
    sc = dict(H1=h1, H2=h2, H3=h3, H4=h4, H5=h5, H6=h6)
    print("tally: " + ", ".join(f"{k} {'S' if v else 'R'}" for k, v in sc.items()), flush=True)
    if a.write:
        res = dict(scores=sc, roots=[dict(rule=nm, s0=s0, x="".join(map(str, x)), e_star=es) for nm, s0, x, es in fam],
                   derived=dict(total=tot, ok=ok3, wins=wins, between=btw, suff=sn, b_min_eps_D=min(bem) if bem else None),
                   cut=dict(points=len(cr), ok=okc, rows=[{k: v for k, v in r.items() if k not in ("classes",)} | {"classes": r["classes"]} for r in cr]),
                   sia_gap=dict(min=min(gaps), max=max(gaps), equal=sum(abs(gg) <= TOL for gg in gaps), points=len(cr)))
        Path(__file__).parent.joinpath("results").mkdir(exist_ok=True)
        Path(__file__).parent.joinpath("results", "results.json").write_text(json.dumps(res, separators=(",", ":"), default=str) + "\n")
    if quick:
        print("QUICK PASS" if all(sc.values()) else "QUICK FAIL", flush=True)


if __name__ == "__main__":
    main()
