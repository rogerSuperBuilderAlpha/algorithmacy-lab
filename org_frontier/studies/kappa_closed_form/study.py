"""kappa_closed_form: a closed form for kappa_a at lone-dissenter states, its k-of-n binomial form, and the reliable-others threshold
log2(2 e) = n kappa_a (1 - e) that explains why branch B wins at lower eps_D with five voters.

python -m org_frontier.studies.kappa_closed_form.study --jobs 2 --write   # full run
python -m org_frontier.studies.kappa_closed_form.study --quick            # CI check
Hypotheses fixed in hypotheses.md (commit 6ee2cc93) before any code; derive.py makes no PyPhi call; PyPhi is used for the TPM check, Subsystem,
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
from org_frontier.studies.kappa_closed_form.cuts import Num, ordered_cuts  # noqa: E402
from org_frontier.studies.kappa_closed_form.derive import (  # noqa: E402
    TIE, TOL, branch_B, classify, cond, derived_list, noisy_tpm, out_cut_matrix, roots, specs, weakest)

pyphi.config.PROGRESS_BARS = False
pyphi.config.PARALLEL = False

RULES = {
    "1of2": ((1, 1), 1), "1of3": ((1, 1, 1), 1), "w211q2": ((2, 1, 1), 2), "1of4": ((1,) * 4, 1), "2of4": ((1,) * 4, 2),
    "w2211q2": ((2, 2, 1, 1), 2), "w2211q3": ((2, 2, 1, 1), 3), "w3111q3": ((3, 1, 1, 1), 3),
    "1of5": ((1,) * 5, 1), "2of5": ((1,) * 5, 2), "w22111q2": ((2, 2, 1, 1, 1), 2), "w22111q3": ((2, 2, 1, 1, 1), 3), "w31111q3": ((3, 1, 1, 1, 1), 3),
}
ETAS = (0.1, 0.2, 0.3, 0.4)
ETA_CUT = 0.2
OTHER = 1e-6
PY_RULES = ("1of2", "1of3", "w211q2", "1of4", "2of4", "w2211q2", "w2211q3", "w3111q3", "w22111q2", "w22111q3", "w31111q3")
PAIRS = (("2of4", "2of5"), ("w2211q2", "w22111q2"))
DL = (-1e-6, 0.0, 1e-6)
QUICK_RULES = ("1of3", "2of4", "w2211q2")
QUICK_ETAS = (0.2, 0.4)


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


def kappa_binom(n, k, eta, s0, u, a):
    """The same for a symmetric k-of-n rule, from binomial sums only (u = number of 1s among the voters)."""
    def P1(u_):
        return sum(comb(u_, i) * (1 - eta) ** i * eta ** (u_ - i) * comb(n - u_, j) * eta ** j * (1 - eta) ** (n - u_ - j)
                   for i in range(u_ + 1) for j in range(n - u_ + 1) if i + j >= k)
    f1 = sum(comb(n, i) for i in range(k, n + 1)) / 2 ** n
    ud = 0 if u == 1 else n
    Pa = P1(u) if a == 1 else 1 - P1(u)
    Pd = P1(ud) if a == 1 else 1 - P1(ud)
    fs = f1 if s0 == 1 else 1 - f1
    q0 = P1(n) if s0 == 1 else 1 - P1(0)
    return -(2 ** n * fs / q0) * Pa * math.log2((1 + Pd / Pa) / 2) / n


def eps_inf(nk):
    """Root of log2(2e) = nk (1 - e) on (0, 1/2), by bisection."""
    lo, hi = 1e-15, 0.5
    for _ in range(200):
        m = (lo + hi) / 2
        if math.log2(2 * m) - nk * (1 - m) < 0:
            lo = m
        else:
            hi = m
    return (lo + hi) / 2


def fam_ev(n, d, e):
    return tuple(e if j == d else OTHER for j in range(n))


def closed_checks(args):
    """H1, H2, H3, H4 for one rule and one eta (formulas only)."""
    nm, eta = args
    w, q = RULES[nm]
    n = len(w)
    sym = all(v == 1 for v in w)
    h1 = h2 = h3 = h4 = tot = tot4 = 0
    err2 = err3 = err4 = 0.0
    bad = []
    kap_by = {}
    for s0, x, d in lone_states(n):
        sp0 = specs(w, q, eta, (0.1,) * n, s0, x)
        for a in (0, 1):
            if x[d] == a:
                continue
            tot += 1
            sp = with_a(sp0, a)
            bb = branch_B(sp)
            ok1 = bb is not None and bb[2] == [(d,)]
            h1 += ok1
            kd = bb[4] / sp["pi_y"] if bb is not None else float("nan")
            kc = kappa_closed(w, q, eta, s0, x, d, a)
            e2 = abs(kd - kc)
            err2 = max(err2, e2 / max(1.0, abs(kd)))
            h2 += ok1 and (e2 <= 1e-12 or e2 <= 1e-10 * abs(kd))
            if sym:
                u = sum(x)
                kb = kappa_binom(n, q, eta, s0, u, a)
                e3 = abs(kb - kc)
                err3 = max(err3, e3 / max(1.0, abs(kc)))
                key = (s0, u, a)
                same = key not in kap_by or abs(kap_by[key] - kb) <= 1e-12
                kap_by.setdefault(key, kb)
                h3 += (e3 <= 1e-12 or e3 <= 1e-10 * abs(kc)) and same
            if not ok1 and len(bad) < 3:
                bad.append((nm, eta, s0, "".join(map(str, x)), d + 1, a, bb[2] if bb else None))
        # H4: limit family for this state (a from the formulas at the family's eps)
        def g(e, s0=s0, x=x, d=d):
            sp = specs(w, q, eta, fam_ev(n, d, e), s0, x)
            if sp["tie"]:
                return None
            return cond(sp, sp["c0s"][0])["g"]
        spm = specs(w, q, eta, fam_ev(n, d, 0.25), s0, x)
        a = spm["a"]
        if x[d] == a:
            continue
        tot4 += 1
        rs = roots(g, 0.001, 0.499, 240)
        ei = eps_inf(n * kappa_closed(w, q, eta, s0, x, d, a))
        ok4 = len(rs) == 1 and abs(rs[0] - ei) <= 1e-4 and specs(w, q, eta, fam_ev(n, d, rs[0]), s0, x)["a"] == a
        if len(rs) == 1:
            err4 = max(err4, abs(rs[0] - ei))
        h4 += ok4
        if not ok4 and len(bad) < 6:
            bad.append(("H4", nm, eta, s0, "".join(map(str, x)), d + 1, a, rs, ei))
    return dict(nm=nm, eta=eta, sym=sym, tot=tot, h1=h1, h2=h2, h3=h3, tot4=tot4, h4=h4, err2=err2, err3=err3, err4=err4, bad=bad)


def pair_rows(etas):
    rows = []
    for r4, r5 in PAIRS:
        for u_kind in ("one", "rest"):
            for s0 in (0, 1):
                for eta in etas:
                    vals = []
                    for nm in (r4, r5):
                        w, q = RULES[nm]
                        n = len(w)
                        x = tuple(1 if j == 0 else 0 for j in range(n)) if u_kind == "one" else tuple(0 if j == 0 else 1 for j in range(n))
                        a = specs(w, q, eta, fam_ev(n, 0, 0.25), s0, x)["a"]
                        nk = n * kappa_closed(w, q, eta, s0, x, 0, a) if x[0] != a else None
                        vals.append((a, nk, eps_inf(nk) if nk is not None else None))
                    if vals[0][0] == vals[1][0] and vals[0][1] is not None and vals[1][1] is not None:
                        rows.append((r4, r5, u_kind, s0, eta, vals[0][0], vals[0][1], vals[1][1], vals[0][2], vals[1][2]))
    return rows


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--write", action="store_true")
    ap.add_argument("--jobs", type=int, default=2)
    a_ = ap.parse_args()
    jobs = max(1, min(a_.jobs, 2))
    quick = a_.quick
    names = list(QUICK_RULES) if quick else list(RULES)
    etas = QUICK_ETAS if quick else ETAS
    c1 = True
    for nm, (w, q) in RULES.items():
        c1 &= Num(w, q, 0.25).f > 0.5 and not has_dummy(w, q)
    with Pool(jobs) as pool:
        c1 &= all(pool.map(control1, list(RULES), chunksize=1))
    c2 = all(ordered_cuts(k) == pyphi_order(k) for k in (3, 4, 5, 6))
    print(f"C1 TPM builder equals input_tpm at eps = 0, f > 1/2 and no dummy voter, for all {len(RULES)} rules: {'PASS' if c1 else 'FAIL'}", flush=True)
    print(f"C2 derived ordered partition list equals PyPhi's as a sequence (N = 3, 4, 5, 6): {'PASS' if c2 else 'FAIL'}", flush=True)
    if not (c1 and c2):
        raise SystemExit("CONTROL FAILED")
    with Pool(jobs) as pool:
        cc = pool.map(closed_checks, [(nm, eta) for nm in names for eta in etas], chunksize=1)
    tot = sum(c["tot"] for c in cc)
    h1n = sum(c["h1"] for c in cc)
    h2n = sum(c["h2"] for c in cc)
    tot3 = sum(c["tot"] for c in cc if c["sym"])
    h3n = sum(c["h3"] for c in cc if c["sym"])
    tot4 = sum(c["tot4"] for c in cc)
    h4n = sum(c["h4"] for c in cc)
    h1 = tot > 0 and h1n == tot
    h2 = tot > 0 and h2n == tot
    h3 = tot3 > 0 and h3n == tot3
    h4 = tot4 > 0 and h4n == tot4
    print(f"H1 branch B's minimizing set is exactly the lone dissenter at {h1n} of {tot} (rule, eta, state, a) combinations with x_d != a ({len(names)} rules, eta {', '.join(map(str, etas))}): {h1}", flush=True)
    print(f"H2 closed-form kappa equals #1518's beta*/pi_y at {h2n} of {tot} (max relative difference {max(c['err2'] for c in cc):.1e}): {h2}", flush=True)
    print(f"H3 the k-of-n binomial form gives the same kappa and depends only on (n, k, eta, s0, u, a) at {h3n} of {tot3} symmetric-rule combinations (max relative difference {max(c['err3'] for c in cc):.1e}): {h3}", flush=True)
    print(f"H4 the root of A - K for the reliable-others families (others {OTHER}) equals eps_inf from log2(2e) = n kappa (1 - e) at {h4n} of {tot4} families (max difference {max(c['err4'] for c in cc):.1e}): {h4}", flush=True)
    for c in cc:
        for b in c["bad"]:
            print("  miss:", b, flush=True)
    pr = pair_rows(etas)
    h5n = sum(r[7] < r[6] and r[9] < r[8] for r in pr)
    h5 = len(pr) > 0 and h5n == len(pr)
    print(f"H5 n kappa more negative and eps_inf lower at n = 5 than at n = 4 (same quota 2, same a) at {h5n} of {len(pr)} (pair, pattern, hub, eta) rows: {h5}", flush=True)
    for r in pr:
        print(f"  {r[0]} vs {r[1]} dissenter {'1 among 0s' if r[2] == 'one' else '0 among 1s'} hub {r[3]} eta {r[4]} a {r[5]}: n kappa {r[6]:+.6f} vs {r[7]:+.6f}, eps_inf {r[8]:.6f} vs {r[9]:.6f}", flush=True)
    # PyPhi roots
    fam = []
    for nm in PY_RULES:
        if quick and nm != "w2211q2":
            continue
        w, q = RULES[nm]
        n = len(w)
        for s0, x, d in lone_states(n):
            if d != 0:
                continue
            a = specs(w, q, ETA_CUT, fam_ev(n, 0, 0.25), s0, x)["a"]
            if x[0] == a:
                continue
            def g(e, s0=s0, x=x):
                sp = specs(w, q, ETA_CUT, fam_ev(n, 0, e), s0, x)
                return None if sp["tie"] else cond(sp, sp["c0s"][0])["g"]
            for es in roots(g, 0.001, 0.499, 240):
                fam.append((nm, s0, x, es))
    if quick:
        fam = fam[:2]
    ct = []
    for fi, (nm, s0, x, es) in enumerate(fam):
        for dl in DL:
            ct.append((nm, s0, x, ETA_CUT, fam_ev(len(x), 0, es + dl), "root", f"{fi}:{dl}"))
    print(f"PyPhi roots (eta {ETA_CUT}, dissenter = voter 1, others {OTHER}): {len(fam)}; cut points {len(ct)}", flush=True)
    with Pool(jobs) as pool:
        cr = pool.map(cutpt, ct, chunksize=1)
    print(f"every partition evaluated by PyPhi: {sum(r['n_cuts'] for r in cr)} partitions", flush=True)
    h6 = len(fam) > 0
    for fi, (nm, s0, x, es) in enumerate(fam):
        rows = {r["tag"].split(":")[1]: r for r in cr if r["tag"].split(":")[0] == str(fi)}
        lo, mid, hi = rows[str(-1e-6)], rows["0.0"], rows[str(1e-6)]
        n = len(x)
        bside = hi if hi["win"] == "B" else lo
        spb = specs(RULES[nm][0], RULES[nm][1], ETA_CUT, bside["ev"], s0, x)
        ms = cond(spb, bside["c0"])["msets"]
        good = (lo["win"] in ("A", "B") and hi["win"] in ("A", "B") and lo["win"] != hi["win"] and lo["ok"] and hi["ok"] and mid["ok"] and mid["classes"] == ["A", "B"]
                and ms == [(0,)] and all(r["h1"] for r in (lo, mid, hi)))
        h6 &= good
        print(f"  root {nm} hub {s0} x={''.join(map(str, x))} e*={es:.9f}: {lo['win']} below, {hi['win']} above, PyPhi at e* {mid['classes']}, B cut severs voters {[m + 1 for m in ms[0]]}; "
              f"Phi true {lo['phi_true']:+.9f} -> {hi['phi_true']:+.9f}: {good}", flush=True)
    print(f"H6 PyPhi's weakest cut switches between branch A and the cut out(dissenter) at the roots, both at e*, per-partition phi as derived (max abs error {max(r['err'] for r in cr):.1e}), at {len(fam)} roots: {h6}", flush=True)
    h7 = all(r["h7"] for r in cr)
    gaps = [r["sia_gap"] for r in cr]
    print(f"H7 PyPhi's sia equals the list-order scan that stops at the first non-positive partition at {sum(r['h7'] for r in cr)} of {len(cr)} points; sia equals the true minimum at "
          f"{sum(abs(gg) <= TOL for gg in gaps)} of {len(cr)} points; sia - true minimum ranges over [{min(gaps):+.6f}, {max(gaps):+.6f}]: {h7}", flush=True)
    sc = dict(H1=h1, H2=h2, H3=h3, H4=h4, H5=h5, H6=h6, H7=h7)
    print("tally: " + ", ".join(f"{k} {'S' if v else 'R'}" for k, v in sc.items()), flush=True)
    if a_.write:
        res = dict(scores=sc, closed=[{k: v for k, v in c.items()} for c in cc], pairs=[list(r) for r in pr], roots=[dict(rule=nm, s0=s0, x="".join(map(str, x)), e_star=es) for nm, s0, x, es in fam],
                   cut_rows=cr, sia_gap=dict(min=min(gaps), max=max(gaps), equal=sum(abs(gg) <= TOL for gg in gaps), points=len(cr)))
        Path(__file__).parent.joinpath("results").mkdir(exist_ok=True)
        Path(__file__).parent.joinpath("results", "results.json").write_text(json.dumps(res, separators=(",", ":"), default=str) + "\n")
    if quick:
        print("QUICK PASS" if all(sc.values()) else "QUICK FAIL", flush=True)


if __name__ == "__main__":
    main()
