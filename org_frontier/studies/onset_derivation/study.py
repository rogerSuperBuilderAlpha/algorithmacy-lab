"""onset_derivation: derive #1476's onset equation from the IIT 4.0 effect-side definitions.

python -m org_frontier.studies.onset_derivation.study --jobs 2 --write   # full run
python -m org_frontier.studies.onset_derivation.study --quick            # CI check
Hypotheses fixed in hypotheses.md (commit 0cd36679) before this file existed; Amendment 1 changes C2's eta only. derive.py (from #1478) makes no
PyPhi call; PyPhi is used only to list partitions with normalization factors, and to check.

Derived, from state 0...0 (n voters, table t, f = share of 1s):
  p(10..0 | 0..0) = p1 = P(S'=1 | voters 0),  p(0..0 | 0..0) = 1 - p1
  p_unc(10..0) = f/2,  p_unc(0..0) = (1-f)/2         (joint, uniform prior: voters copy S -> one bit)
  ii(10..0) = p1 [log2(p1/f) + 1],  ii(0..0) = (1-p1) [log2((1-p1)/(1-f)) + 1]
  cut {S}/{voters}: p_cut(10..0) = f, p_cut(0..0) = 1-f;  phi_effect = p1 log2(p1/f) once 10..0 is specified
  onset eta*: first eta in (0, 0.5) with ii(10..0) > ii(0..0)
"""

import argparse
import json
import math
import os
import time
from fractions import Fraction as F
from multiprocessing import Pool
from pathlib import Path

os.environ.setdefault("PYPHI_WELCOME_OFF", "true")

import numpy as np  # noqa: E402
import pyphi  # noqa: E402
from pyphi import new_big_phi  # noqa: E402
from pyphi.conf import config  # noqa: E402
from pyphi.partition import system_partitions  # noqa: E402

from org_frontier.probes.weighted_quorum.input_noise.probe_input_noise import input_tpm  # noqa: E402
from org_frontier.probes.weighted_quorum.probe_weighted_quorum import table_of  # noqa: E402
from org_frontier.studies.onset_derivation.census import network  # noqa: E402
from org_frontier.studies.onset_derivation.derive import Hub, Poly  # noqa: E402

RULES = {
    "1of2": ((1, 1), 1, 0.409062235), "1of3": ((1, 1, 1), 1, 0.357989281), "1of4": ((1,) * 4, 1, 0.320830270),
    "2of4": ((1,) * 4, 2, 0.451808471), "w211q2": ((2, 1, 1), 2, 0.459929629), "w2111q2": ((2, 1, 1, 1), 2, 0.426717458),
    "w3211q2": ((3, 2, 1, 1), 2, 0.395245001), "w3211q3": ((3, 2, 1, 1), 3, 0.442093477),
    "1of5": ((1,) * 5, 1, 0.291647825), "2of5": ((1,) * 5, 2, 0.416772830), "w21111q2": ((2, 1, 1, 1, 1), 2, 0.398633733),
    "w21111q3": ((2, 1, 1, 1, 1), 3, 0.469249350), "w22111q2": ((2, 2, 1, 1, 1), 2, 0.376718620),
}
TOL = 1e-12


def p1_1476(t, n, e):  # #1476's p1, re-run verbatim (table index bit i = voter i)
    return sum(t[x] * e ** bin(x).count("1") * (1 - e) ** (n - bin(x).count("1")) for x in range(2 ** n))


def gap_1476(t, n, e):
    a, f = p1_1476(t, n, e), sum(t) / 2 ** n
    ii = lambda p, u: p * (math.log2(p / u) + 1) if p > 0 else 0.0
    return ii(a, f) - ii(1 - a, 1 - f)


def first_root(g):
    """#1476's root finder: scan from 1e-6 in 1e-4 steps, then bisect to 1e-13."""
    prev = 1e-6
    if g(prev) > 0:
        return 0.0
    k = 1
    while prev < 0.5 - 1e-4:
        cur = min(1e-6 + k * 1e-4, 0.5 - 1e-9)
        if g(cur) > 0:
            lo, hi = prev, cur
            while hi - lo > 1e-13:
                m = (lo + hi) / 2
                lo, hi = (lo, m) if g(m) > 0 else (m, hi)
            return hi
        prev, k = cur, k + 1
    return None


def s_cut(N):
    return [[1 if (j == 0 and i >= 1) else 0 for j in range(N)] for i in range(N)]


def derive(name):
    w, q, _ = RULES[name]
    hub = Hub(w, q)
    n, N = hub.n, hub.N
    z = (0,) * N
    e1, e0 = (1,) + (0,) * n, z
    S = hub.states()
    f = F(hub.count_commit(1), 2 ** n)
    p1 = hub.fwd(e1, z)
    p0 = hub.fwd(e0, z)
    unc = {}
    for lab, e in (("1", e1), ("0", e0)):
        acc = Poly([0])
        for s in S:
            acc = acc + hub.fwd(e, s)
        unc[lab] = acc * F(1, len(S))
    ind = {}
    for lab, e in (("1", e1), ("0", e0)):
        prod = Poly([1])
        for j in range(N):
            acc = Poly([0])
            for s in S:
                acc = acc + hub.node_prob(j, e[j], s)
            prod = prod * (acc * F(1, len(S)))
        ind[lab] = prod
    cut = s_cut(N)
    pc1, pc0 = hub.fwd(e1, z, cut), hub.fwd(e0, z, cut)
    return dict(hub=hub, f=f, p1=p1, p0=p0, unc=unc, ind=ind, pc1=pc1, pc0=pc0, cut=cut)


def ii_d(d, e):
    a, f = d["p1"].ev(e), float(d["f"])
    u1, u0 = d["unc"]["1"].ev(e), d["unc"]["0"].ev(e)
    return a * math.log2(a / u1), (1 - a) * math.log2((1 - a) / u0)


def symbolic(name):
    w, q, pub = RULES[name]
    d = derive(name)
    f = d["f"]
    h1 = (d["unc"]["1"] == Poly([f / 2]) and d["unc"]["0"] == Poly([(1 - f) / 2])
          and d["ind"]["1"] == Poly([f / 2 ** d["hub"].n]) and d["ind"]["0"] == Poly([(1 - f) / 2 ** d["hub"].n])
          and d["p0"] == Poly([1]) - d["p1"])
    h2 = d["pc1"] == Poly([f]) and d["pc0"] == Poly([1 - f])
    root = first_root(lambda e: (lambda a, b: a - b)(*ii_d(d, e)))
    t = table_of(w, q)
    n = len(w)
    r1476 = first_root(lambda e: gap_1476(t, n, e))
    p1_same = max(abs(d["p1"].ev(e) - p1_1476(t, n, e)) for e in (0.1, 0.25, 0.4)) <= 1e-15
    a = d["p1"].ev(root)
    return dict(rule=name, n=n, f=str(f), p1=str(d["p1"]), unc1=str(d["unc"]["1"]), unc0=str(d["unc"]["0"]),
                ind1=str(d["ind"]["1"]), pc1=str(d["pc1"]), h1=h1, h2=h2, eta_star=root, published=pub,
                diff_pub=abs(root - pub), eta_1476=r1476, diff_1476=abs(root - r1476), p1_same=p1_same,
                p1_at_root=a, p1_lt_f=a < float(f))


def pyphi_check(args):
    name, e, with_cut = args
    w, q, _ = RULES[name]
    d = derive(name)
    N = d["hub"].N
    _, net = network(w, q, e)
    sub = pyphi.Subsystem(net, (0,) * N)
    ss = new_big_phi.system_intrinsic_information(sub)
    i1, i0 = ii_d(d, e)
    spec = (1,) + (0,) * (N - 1) if i1 > i0 else (0,) * N
    out = dict(rule=name, eta=e, pyphi_state="".join(map(str, ss.effect.state)), derived_state="".join(map(str, spec)),
               pyphi_ii=float(ss.effect.intrinsic_information), derived_ii=max(i1, i0))
    out["ok"] = tuple(ss.effect.state) == spec and abs(out["pyphi_ii"] - out["derived_ii"]) <= TOL
    if with_cut:
        part = next(p for p in system_partitions(sub.node_indices, node_labels=sub.node_labels,
                                                 partition_scheme=config.SYSTEM_PARTITION_TYPE)
                    if np.array(p.cut_matrix(N), dtype=int).tolist() == d["cut"])
        ev = new_big_phi.evaluate_partition(part, sub, ss)
        a = d["p1"].ev(e)
        out.update(cut=" / ".join(x.strip() for x in str(part).splitlines())[:40], pyphi_phi_e=float(ev.effect.phi),
                   derived_phi_e=a * math.log2(a / d["pc1"].ev(e)), formula=a * math.log2(a / float(d["f"])))
        out["ok_cut"] = abs(out["pyphi_phi_e"] - out["derived_phi_e"]) <= TOL and abs(out["pyphi_phi_e"] - out["formula"]) <= TOL
    return out


def cuts_for(N):
    _, net = network((1,) * (N - 1), 1, 0.1)
    sub = pyphi.Subsystem(net, (0,) * N)
    return [(" / ".join(x.strip() for x in str(p).splitlines())[:60], np.array(p.cut_matrix(N), dtype=int).tolist(),
             float(new_big_phi.normalization_factor(p)))
            for p in system_partitions(sub.node_indices, node_labels=sub.node_labels,
                                       partition_scheme=config.SYSTEM_PARTITION_TYPE)]


def derived_onset(args):
    name, es = args
    d = derive(name)
    hub = d["hub"]
    cuts = cuts_for(hub.N)
    z = (0,) * hub.N
    lo = hub.big_phi(z, es - 1e-6, cuts)
    hi = hub.big_phi(z, es + 1e-6, cuts)
    return dict(rule=name, phi_below=lo["phi"], cut_below=lo["cut"], phi_above=hi["phi"], cut_above=hi["cut"],
                ok=lo["phi"] >= 0 and hi["phi"] < 0)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--write", action="store_true")
    ap.add_argument("--jobs", type=int, default=2)
    a = ap.parse_args()
    jobs = max(1, min(a.jobs, 2))
    t0 = time.time()
    c1 = True
    for name, (w, q, _) in RULES.items():
        hub = Hub(w, q)
        for e in (0.25, 0.45):
            tpm = input_tpm(table_of(w, q), len(w), e)
            for k, s in enumerate(hub.states()):
                for j in range(hub.N):
                    c1 &= abs(hub.node_prob(j, 1, s).ev(e) - tpm[k, j]) <= 1e-15
    print(f"C1 derived TPM equals input_tpm (13 rules): {'PASS' if c1 else 'FAIL'}", flush=True)
    d12 = derive("1of2")
    ehi = 0.40906249999999994  # unrounded 1of2 bracket end (Amendment 1)
    pa = d12["p1"].ev(ehi)
    c2v = pa * math.log2(pa / d12["pc1"].ev(ehi))
    c2 = abs(c2v - (-0.133212191)) < 5e-10
    print(f"C2 1of2 Phi at {ehi} from derived terms = {c2v:.9f}: {'PASS' if c2 else 'FAIL'}", flush=True)
    if not (c1 and c2):
        raise SystemExit("CONTROL FAILED")
    names = list(RULES) if not a.quick else ["1of2", "w211q2", "w2111q2"]
    sym = [symbolic(nm) for nm in names]
    for r in sym:
        print(f"  {r['rule']:9s} n={r['n']} f={r['f']:>5s} p1={r['p1']}", flush=True)
        print(f"            p_unc(10..0)={r['unc1']} p_unc(0..0)={r['unc0']} independent p_unc(10..0)={r['ind1']} "
              f"p_cut(10..0)={r['pc1']}", flush=True)
        print(f"            derived eta*={r['eta_star']:.12f} #1476 published {r['published']:.9f} (|d|={r['diff_pub']:.1e}) "
              f"#1476 re-run {r['eta_1476']:.12f} (|d|={r['diff_1476']:.1e}) p1*={r['p1_at_root']:.6f}", flush=True)
    h1 = all(r["h1"] for r in sym)
    h2 = all(r["h2"] for r in sym)
    h3 = all(r["diff_pub"] <= 1e-9 and r["diff_1476"] <= 1e-12 and r["p1_same"] for r in sym)
    h6 = all(r["p1_lt_f"] for r in sym)
    print(f"p_unc = f/2, (1-f)/2 exactly (one bit for the voters); independent = f/2^n: {h1}", flush=True)
    print(f"p_cut at {{S}}/{{voters}} = f, 1-f exactly: {h2}", flush=True)
    print(f"derived eta* = #1476 eta* (1e-9 published, 1e-12 re-run): {h3}", flush=True)
    es = {r["rule"]: r["eta_star"] for r in sym}
    if a.quick:
        qc = pyphi_check(("1of2", es["1of2"] + 1e-6, True))
        print(f"PyPhi check 1of2 at eta*+1e-6: state {qc['pyphi_state']} ii match {qc['ok']}, cut phi_e {qc['pyphi_phi_e']:.12f} match {qc['ok_cut']}")
        if not (h1 and h2 and h3 and qc["ok"] and qc["ok_cut"]):
            raise SystemExit("CHECK FAILED")
        print("QUICK PASS")
        return
    tasks = [(nm, e, e == es[nm] + 1e-6) for nm in names for e in (es[nm] - 1e-6, es[nm] + 1e-6, 0.25, 0.45)]
    with Pool(jobs) as pool:
        chk = pool.map(pyphi_check, tasks, chunksize=1)
        small = [nm for nm in names if len(RULES[nm][0]) <= 4]
        ons = pool.map(derived_onset, [(nm, es[nm]) for nm in small], chunksize=1)
    for r in chk:
        extra = f" cut phi_e PyPhi {r['pyphi_phi_e']:.12f} derived {r['derived_phi_e']:.12f}" if "pyphi_phi_e" in r else ""
        print(f"  PyPhi {r['rule']:9s} eta={r['eta']:.9f} state {r['pyphi_state']} (derived {r['derived_state']}) "
              f"ii {r['pyphi_ii']:.12f} vs {r['derived_ii']:.12f}{extra}", flush=True)
    h4 = all(r["ok"] for r in chk) and all(r["ok_cut"] for r in chk if "ok_cut" in r)
    for r in ons:
        print(f"  derived onset {r['rule']:9s} Phi(eta*-1e-6)={r['phi_below']:.9f} [{r['cut_below'][:24]}] "
              f"Phi(eta*+1e-6)={r['phi_above']:.9f} [{r['cut_above'][:24]}]", flush=True)
    h5 = all(r["ok"] for r in ons) and len(ons) == 8
    h = dict(H1=h1, H2=h2, H3=h3, H4=h4, H5=h5, H6=h6)
    for k, v in h.items():
        print(f"{k}: {'SUPPORTED' if v else 'REFUTED'}")
    print(f"total {time.time() - t0:.0f} s")
    if a.write:
        out = Path(__file__).with_name("results")
        out.mkdir(exist_ok=True)
        (out / "results.json").write_text(json.dumps(dict(
            hypotheses={k: "SUPPORTED" if v else "REFUTED" for k, v in h.items()}, symbolic=sym, pyphi_checks=chk,
            derived_onsets=ons), indent=2) + "\n")


if __name__ == "__main__":
    main()
