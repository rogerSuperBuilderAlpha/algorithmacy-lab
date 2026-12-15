"""cut_normalization_derivation: derive the system-partition list and cut normalization, and check the weakest cut at the onset.

python -m org_frontier.studies.cut_normalization_derivation.study --jobs 2 --write   # full run
python -m org_frontier.studies.cut_normalization_derivation.study --quick            # CI check
Hypotheses fixed in hypotheses.md (commit c34088e1) before this file existed; Amendments 1-2 add A4 (tie handling) and compare C2 on the minimum normalized phi. cuts.py makes no PyPhi call; PyPhi is used
only to list its partitions, read its normalization factors, run sia, and check.
"""

import argparse
import json
import math
import os
import time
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
from org_frontier.studies.cut_normalization_derivation.census import network  # noqa: E402
from org_frontier.studies.cut_normalization_derivation.cuts import Num, enumerate_cuts, norm_factor  # noqa: E402
from org_frontier.studies.cut_normalization_derivation.derive import Hub  # noqa: E402

RULES = {
    "1of2": ((1, 1), 1), "1of3": ((1, 1, 1), 1), "1of4": ((1,) * 4, 1), "2of4": ((1,) * 4, 2),
    "w211q2": ((2, 1, 1), 2), "w2111q2": ((2, 1, 1, 1), 2), "w3211q2": ((3, 2, 1, 1), 2), "w3211q3": ((3, 2, 1, 1), 3),
    "1of5": ((1,) * 5, 1), "2of5": ((1,) * 5, 2), "w21111q2": ((2, 1, 1, 1, 1), 2), "w21111q3": ((2, 1, 1, 1, 1), 3),
    "w22111q2": ((2, 2, 1, 1, 1), 2),
}
TOL = 1e-12
_CUTS = {}


def cuts(N):
    if N not in _CUTS:
        _CUTS[N] = enumerate_cuts(N)
    return _CUTS[N]


def p1_f(t, n, e):
    return sum(t[x] * e ** bin(x).count("1") * (1 - e) ** (n - bin(x).count("1")) for x in range(2 ** n))


def eta_star(w, q):
    """#1476/#1480 onset: first eta where p1 [log2(p1/f)+1] > (1-p1) [log2((1-p1)/(1-f))+1]; scan then bisect."""
    n, t = len(w), table_of(w, q)
    f = sum(t) / 2 ** n

    def gap(e):
        a = p1_f(t, n, e)
        ii = lambda p, u: p * (math.log2(p / u) + 1) if p > 0 else 0.0
        return ii(a, f) - ii(1 - a, 1 - f)
    prev, k = 1e-6, 1
    while prev < 0.5 - 1e-4:
        cur = min(1e-6 + k * 1e-4, 0.5 - 1e-9)
        if gap(cur) > 0:
            lo, hi = prev, cur
            while hi - lo > 1e-13:
                m = (lo + hi) / 2
                lo, hi = (lo, m) if gap(m) > 0 else (m, hi)
            return hi
        prev, k = cur, k + 1
    return None


def pyphi_cuts(N):
    _, net = network((1,) * (N - 1), 1, 0.1)
    sub = pyphi.Subsystem(net, (0,) * N)
    out = {}
    for p in system_partitions(sub.node_indices, node_labels=sub.node_labels, partition_scheme=config.SYSTEM_PARTITION_TYPE):
        out[tuple(tuple(int(v) for v in r) for r in np.array(p.cut_matrix(N), dtype=int))] = new_big_phi.normalization_factor(p)
    return out


def part1(Ns):
    res = []
    for N in Ns:
        mine, theirs = cuts(N), pyphi_cuts(N)
        same_set = set(mine) == set(theirs) and len(mine) == len(theirs)
        maxdiff = max(abs(norm_factor(cm) - theirs[cm]) for cm in mine if cm in theirs)
        res.append(dict(N=N, n_mine=len(mine), n_pyphi=len(theirs), same_set=same_set, max_norm_diff=maxdiff))
        print(f"  N={N}: derived {len(mine)} cuts, PyPhi {len(theirs)}, same set of cut matrices: {same_set}, "
              f"max |1/#severed - PyPhi norm| = {maxdiff:.1e}", flush=True)
    return res


def vS_cut(N):
    return tuple(tuple(1 if (j == 0 and i >= 1) else 0 for j in range(N)) for i in range(N))


def both_cut(N):
    return tuple(tuple(1 if ((j == 0) != (i == 0)) else 0 for j in range(N)) for i in range(N))


def desc(cm):
    N = len(cm)
    if cm == vS_cut(N):
        return "voters->S only"
    if cm == both_cut(N):
        return "{S}/{voters} both directions"
    return "other"


def case(args):
    name, e, tag = args
    w, q = RULES[name]
    N = len(w) + 1
    z = (0,) * N
    hub = Num(w, q, e)
    d = hub.whole(z, cuts(N))
    _, net = network(w, q, e)
    s = new_big_phi.sia(pyphi.Subsystem(net, z))
    pm = tuple(tuple(int(v) for v in r) for r in np.array(s.partition.cut_matrix(N), dtype=int))
    t = table_of(w, q)
    n = len(w)
    a, f = p1_f(t, n, e), sum(t) / 2 ** n
    return dict(rule=name, tag=tag, eta=e, derived_phi=d["phi"], pyphi_phi=float(s.phi), phi_err=abs(d["phi"] - float(s.phi)),
                derived_cut=desc(d["cut"]), same_cut=d["cut"] == pm, pyphi_in_ties=pm in d["tied_cuts"], derived_norm=d["norm_phi"], second_norm=d["second"],
                n_ties=d["n_ties"], n_cuts=d["n_cuts"], n_severed=sum(sum(r) for r in d["cut"]),
                formula=a * math.log2(a / f), is_vS=d["cut"] == vS_cut(N), spec_eff="".join(map(str, d["spec"]["eff"])),
                spec_cause="".join(map(str, d["spec"]["c"])))


def sign_change(name):
    w, q = RULES[name]
    N = len(w) + 1
    z = (0,) * N
    ph = lambda e: Num(w, q, e).whole(z, cuts(N))["phi"]
    prev, pe = None, 0.02
    k = 0
    while pe < 0.5 - 1e-9:
        v = ph(pe)
        if v < 0:
            lo, hi = prev, pe
            while hi - lo > 1e-10:
                m = (lo + hi) / 2
                lo, hi = (m, hi) if ph(m) >= 0 else (lo, m)
            return dict(rule=name, lo=lo, hi=hi, eta_star=eta_star(w, q), ok=lo - 1e-9 <= eta_star(w, q) <= hi + 1e-9, grid_prev=prev, grid_cur=pe)
        prev = pe
        k += 1
        pe = round(0.02 + 0.005 * k, 6)
    return dict(rule=name, lo=None, hi=None, eta_star=eta_star(w, q), ok=False)


def controls():
    c1 = True
    for name, (w, q) in RULES.items():
        n = len(w)
        t = table_of(w, q)
        for e in (0.25, 0.45):
            tpm = input_tpm(t, n, e)
            h = Num(w, q, e)
            for k in range(2 ** (n + 1)):
                s = tuple((k >> i) & 1 for i in range(n + 1))
                c1 &= abs(h.p_s1(tuple(s[1:]), 0) - tpm[k, 0]) <= 1e-15
    c2 = True
    for name in ("1of2", "w211q2"):
        w, q = RULES[name]
        N = len(w) + 1
        cl = [(str(i), [list(r) for r in cm], norm_factor(cm)) for i, cm in enumerate(cuts(N))]
        for e in (0.2, 0.45):
            exact = Hub(w, q).big_phi((0,) * N, e, cl)["norm"]  # Hub breaks ties by list order, so compare the minimum
            c2 &= abs(exact - Num(w, q, e).whole((0,) * N, cuts(N))["norm_phi"]) <= 1e-12
    return c1, c2


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--write", action="store_true")
    ap.add_argument("--jobs", type=int, default=2)
    a = ap.parse_args()
    jobs = max(1, min(a.jobs, 2))
    t0 = time.time()
    c1, c2 = controls()
    print(f"C1 float TPM equals input_tpm (13 rules): {'PASS' if c1 else 'FAIL'}", flush=True)
    print(f"C2 float derived Phi equals exact-polynomial Hub.big_phi: {'PASS' if c2 else 'FAIL'}", flush=True)
    if not (c1 and c2):
        raise SystemExit("CONTROL FAILED")
    print("partition list and normalization:", flush=True)
    p1 = part1((3, 4, 5) if a.quick else (3, 4, 5, 6))
    h1 = all(r["same_set"] for r in p1)
    h2 = all(r["max_norm_diff"] <= 1e-15 for r in p1)
    n6 = next((r["n_mine"] for r in p1 if r["N"] == 6), None)
    h1 &= (next(r["n_mine"] for r in p1 if r["N"] == 4) == 150) and (n6 in (None, 7896))
    N5 = 5
    v = vS_cut(N5)
    sev = sum(sum(r) for r in v)
    fac = {"voters->S only (n=4)": 1 / sev, "both directions (n=4)": 1 / sum(sum(r) for r in both_cut(N5))}
    print(f"  factor of voters->S-only cut for n=4: {fac['voters->S only (n=4)']} (=1/n); both directions: "
          f"{fac['both directions (n=4)']} (=1/2n)", flush=True)
    h2 &= abs(fac["voters->S only (n=4)"] - 1 / 4) < 1e-15 and abs(fac["both directions (n=4)"] - 1 / 8) < 1e-15
    names = ["1of2", "w211q2", "w2111q2", "1of5"] if a.quick else list(RULES)
    es = {nm: eta_star(*RULES[nm]) for nm in names}
    tasks = [(nm, es[nm] + 1e-6, "above") for nm in names] + [(nm, es[nm] - 1e-6, "below") for nm in names]
    with Pool(jobs) as pool:
        rows = pool.map(case, tasks, chunksize=1)
        for r in rows:
            print(f"  {r['rule']:9s} {r['tag']:5s} eta={r['eta']:.9f} derived Phi {r['derived_phi']:.12f} PyPhi {r['pyphi_phi']:.12f} "
                  f"cut: {r['derived_cut']} ({r['n_severed']} severed of {r['n_cuts']} cuts), same matrix as PyPhi: {r['same_cut']}, "
                  f"PyPhi's cut among the {r['n_ties']} tied minimizers: {r['pyphi_in_ties']}, next norm. value {r['second_norm']:.6f} vs {r['derived_norm']:.6f}", flush=True)
        sc = [] if a.quick else pool.map(sign_change, names, chunksize=1)
    above = [r for r in rows if r["tag"] == "above"]
    below = [r for r in rows if r["tag"] == "below"]
    h3 = all(r["is_vS"] and r["n_ties"] == 1 and abs(r["derived_phi"] - r["formula"]) <= TOL and r["phi_err"] <= TOL and r["same_cut"]
             for r in above)
    h4 = all(r["same_cut"] and r["phi_err"] <= TOL and r["derived_phi"] > 0 for r in below)
    a4 = all(r["pyphi_in_ties"] and r["phi_err"] <= TOL and r["derived_phi"] > 0 for r in below)
    for r in sc:
        print(f"  sign change {r['rule']:9s} derived whole-system Phi turns negative in ({r['lo']:.10f}, {r['hi']:.10f}]; "
              f"onset eta* = {r['eta_star']:.10f}: {'match' if r['ok'] else 'MISMATCH'}", flush=True)
    h5 = bool(sc) and all(r["ok"] for r in sc)
    print(f"H1 partition list equals PyPhi's (N=3..{'5' if a.quick else '6'}): {h1}", flush=True)
    print(f"H2 normalization = 1/#severed for every cut: {h2}", flush=True)
    print(f"H3 weakest cut at eta*+1e-6 is the voters->S cut, unique, derived = formula = PyPhi ({len(above)} rules): {h3}", flush=True)
    print(f"H4 below the onset derived cut and Phi equal PyPhi's, Phi > 0 ({len(below)} rules): {h4}", flush=True)
    print(f"A4 (Amendment 1) below the onset PyPhi's cut is among the derived tied minimizers, Phi equal, > 0: {a4}", flush=True)
    if a.quick:
        if not (h1 and h2 and h3 and a4):
            raise SystemExit("CHECK FAILED")
        print("QUICK PASS")
        return
    h = dict(H1=h1, H2=h2, H3=h3, H4=h4, A4=a4, H5=h5)
    for k, vv in h.items():
        print(f"{k}: {'SUPPORTED' if vv else 'REFUTED'}")
    print(f"total {time.time() - t0:.0f} s")
    if a.write:
        out = Path(__file__).with_name("results")
        out.mkdir(exist_ok=True)
        (out / "results.json").write_text(json.dumps(dict(hypotheses={k: "SUPPORTED" if vv else "REFUTED" for k, vv in h.items()},
                                                           partition_lists=p1, cases=rows, sign_changes=sc), indent=2, default=str) + "\n")


if __name__ == "__main__":
    main()
