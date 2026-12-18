"""competency_unequal_noise (FS-37): put one party of the platform triad at the coin-flip limit (eta = 0.5) and the
others below it. Does a finite collapse appear, and which distinctions, relations and complexes survive?

python -m org_frontier.studies.competency_unequal_noise.study --quick              # CI: controls + a few cells (seconds)
python -m org_frontier.studies.competency_unequal_noise.study --compute --jobs 2   # full run, writes results/results.json

Hypotheses fixed in hypotheses.md (commit 95950204) before this file existed. Model identical to competency_ces_relations
(#1454) / competency_ces_noise (#1447): nodes 0 = A (arbiter), 1 = P (worker), 2 = C (client). The only change is one noise
rate per node. Exact IIT 4.0, PyPhi new_big_phi. At most 2 worker processes.

With a stub graphillion (the pinned box venv) the overlap enumeration for relations is done in pure Python exactly as in
#1454; control C1 checks it reproduces #1454's 39 relations and sum of relation phi. With real graphillion (CI) PyPhi runs unmodified.
"""

import argparse
import itertools
import json
import math
import os
import sys
from importlib.metadata import version
from multiprocessing import Pool
from pathlib import Path

os.environ.setdefault("PYPHI_WELCOME_OFF", "true")

import numpy as np  # noqa: E402
import pyphi  # noqa: E402
from pyphi import compute, new_big_phi  # noqa: E402
from pyphi import relations as _relations  # noqa: E402

pyphi.config.PROGRESS_BARS = False
pyphi.config.PARALLEL = False

TOL = 1e-6
ZERO = 1e-9
STATES = [tuple((k >> i) & 1 for i in range(3)) for k in range(8)]  # little-endian: (A, P, C)
NODES = ("A", "P", "C")
BASE = (0.01, 0.1, 0.2, 0.3, 0.4, 0.45, 0.49)
APPROACH = (0.4, 0.45, 0.49, 0.499, 0.4999, 0.5)
FORMS = (("S+I+K", "AND"), ("S+I", "AND"), ("S+I+K", "XOR"))
FLAGS = {"S": (1, 0, 0), "S+I": (1, 1, 0), "S+I+K": (1, 1, 1), "I+K": (0, 1, 1)}
REF = {("S+I+K", "AND"): (1, 1, 1), ("S+I", "AND"): (1, 1, 1), ("S+I+K", "XOR"): (0, 1, 1)}
MECH_LABEL = lambda m: "".join("APC"[i] for i in m)  # noqa: E731
SIK = ("S+I+K", "AND")
SUBSETS = [(0, 1), (0, 2), (1, 2), (0, 1, 2)]


def _stub_graphillion():
    try:
        from graphillion import setset
        setset.set_universe(range(2))
        return False
    except Exception:
        return True


GRAPHILLION_STUB = _stub_graphillion()


def _combos_pure_python(components, min_degree=2, max_degree=None):
    mapping = {c: i for i, c in enumerate(components)}
    groups = [list(map(mapping.get, subset)) for _, subset in components.purview_inclusion(max_order=1)]
    out = set()
    for g in groups:
        g = sorted(set(g))
        hi = len(g) if max_degree is None else min(max_degree, len(g))
        for k in range(min_degree, hi + 1):
            out.update(itertools.combinations(g, k))
    return sorted(out)


if GRAPHILLION_STUB:
    _relations._combinations_with_nonempty_congruent_overlap = _combos_pure_python


def rules(S, I, K, gate, etas):
    """Same rules and cm as #1454; etas = (eta_A, eta_P, eta_C)."""
    g = (lambda p, c: p & c) if gate == "AND" else (lambda p, c: p ^ c)
    a = (lambda s: g(s[1], s[2])) if S else (lambda s: s[2])
    if I and K:
        p = lambda s: s[0] & s[1]  # noqa: E731
    elif I:
        p = lambda s: s[0]  # noqa: E731
    elif K:
        p = lambda s: s[1]  # noqa: E731
    else:
        p = None
    c = lambda s: s[0]  # noqa: E731
    cm = np.zeros((3, 3), dtype=int)
    cm[2, 0] = 1
    cm[0, 2] = 1
    if S:
        cm[1, 0] = 1
    if I:
        cm[0, 1] = 1
    if K:
        cm[1, 1] = 1
    tpm = []
    for s in STATES:
        row = []
        for f, e in zip((a, p, c), etas):
            row.append(0.5 if f is None else (1 - e if f(s) else e))
        tpm.append(row)
    return np.array(tpm), cm


def sia_phi(sub):
    try:
        return float(new_big_phi.sia(sub).phi)
    except Exception:  # reducible / null system
        return 0.0


def structure(sub):
    phi = sia_phi(sub)
    try:
        dist = compute.ces(sub)
        try:
            s = new_big_phi.sia(sub)
            if getattr(s, "system_state", None) is not None:
                dist = dist.resolve_congruence(s.system_state)
        except Exception:
            pass
        rels = new_big_phi.compute_relations(dist)
        n_r, sum_r = len(rels), float(rels.sum_phi())
        rl = sorted(({"m": sorted((MECH_LABEL(d.mechanism) for d in r), key=lambda x: (len(x), x)), "deg": len(r),
                      "phi": float(r.phi)} for r in rels), key=lambda x: (x["deg"], x["m"]))
    except Exception as ex:
        dist, rl, n_r, sum_r = (dist if "dist" in dir() else []), [], 0, 0.0
        if not len(dist):
            return dict(phi=phi, n_d=0, sum_d=0.0, n_r=0, sum_r=0.0, dists=[], rels=[], note=repr(ex)[:80])
    dists = sorted(({"m": MECH_LABEL(d.mechanism), "phi": float(d.phi), "cause": MECH_LABEL(d.cause.purview),
                     "effect": MECH_LABEL(d.effect.purview)} for d in dist), key=lambda x: (len(x["m"]), x["m"]))
    return dict(phi=phi, n_d=len(dists), sum_d=float(sum(d["phi"] for d in dists)), n_r=n_r, sum_r=sum_r,
                dists=dists, rels=rl)


def cell(job):
    """job = (part, form name, gate, (eta_A, eta_P, eta_C), coin label)."""
    part, name, gate, etas, coin = job
    S, I, K = FLAGS[name]
    tpm, cm = rules(S, I, K, gate, etas)
    net = pyphi.Network(tpm, cm=cm, node_labels=NODES)
    whole = {"".join(map(str, st)): sia_phi(pyphi.Subsystem(net, st)) for st in STATES}
    best = (0.0, None, None)
    sub_phi = {}
    for nodes in SUBSETS:
        for st in STATES:
            v = sia_phi(pyphi.Subsystem(net, st, nodes=nodes))
            sub_phi[MECH_LABEL(nodes) + "@" + "".join(map(str, st))] = v
            if v > ZERO and (v > best[0] + 1e-12 or (abs(v - best[0]) <= 1e-12 and len(nodes) > len(best[1] or ()))):
                best = (v, nodes, st)
    r = structure(pyphi.Subsystem(net, REF[(name, gate)]))
    r.update(part=part, set=name, gate=gate, etas=list(etas), coin=coin, whole=whole, max_whole=max(whole.values()),
             complex=MECH_LABEL(best[1]) if best[1] else "none", complex_phi=best[0],
             complex_state="".join(map(str, best[2])) if best[2] else "", sub_phi=sub_phi,
             phi_struct=r["sum_d"] + r["sum_r"], triadic=any(d["m"] == "APC" for d in r["dists"]))
    return r


def run_jobs(jobs, nproc):
    if nproc <= 1:
        return [cell(j) for j in jobs]
    with Pool(min(nproc, 2)) as pool:
        return pool.map(cell, jobs, chunksize=1)


def coin_etas(x, base, coin_eta=0.5):
    e = [base, base, base]
    e[NODES.index(x)] = coin_eta
    return tuple(e)


def fmt(r):
    return (f"{r['set']} {r['gate']} etas(A,P,C)={tuple(r['etas'])}: maxPhi={r['max_whole']:.6f} ref: n_d={r['n_d']} "
            f"sum_d={r['sum_d']:.6f} n_r={r['n_r']} sum_r={r['sum_r']:.6f} dists={[d['m'] for d in r['dists']]} "
            f"complex={r['complex']} {r['complex_phi']:.6f}")


def close(a, b):
    return abs(a - b) <= TOL


def controls(nproc):
    jobs = [("C", n, g, (0.4, 0.4, 0.4), "none") for n, g in FORMS] + [("C", n, g, (0.5, 0.5, 0.5), "all") for n, g in FORMS]
    rows = run_jobs(jobs, nproc)
    a, b, c = rows[0], rows[1], rows[2]
    c1 = (close(a["phi"], 0.089648) and a["n_d"] == 6 and close(a["sum_d"], 0.646282) and a["n_r"] == 39
          and close(a["sum_r"], 1.638687) and close(b["phi"], 0.089648) and b["n_d"] == 4 and b["n_r"] == 8
          and close(c["phi"], 0.056815) and c["n_d"] == 2 and c["n_r"] == 1)
    c2 = all(r["max_whole"] <= ZERO and r["n_d"] == 0 and r["n_r"] == 0 for r in rows[3:])
    print(f"graphillion stub replaced by pure-Python enumeration: {GRAPHILLION_STUB}")
    print(f"C1 equal eta=0.4 reproduces #1454: S+I+K AND phi={a['phi']:.6f} {a['n_d']}d/{a['n_r']}r sum_d={a['sum_d']:.6f} "
          f"sum_r={a['sum_r']:.6f}; S+I AND {b['n_d']}d/{b['n_r']}r; S+I+K XOR phi={c['phi']:.6f} {c['n_d']}d/{c['n_r']}r "
          f"{'PASS' if c1 else 'FAIL'}")
    print(f"C2 all nodes at 0.5 empty in 3 forms: {'PASS' if c2 else 'FAIL'}")
    return c1 and c2, rows


def c3(rows):
    return all(r["n_r"] == len(r["rels"]) and abs(sum(x["phi"] for x in r["rels"]) - r["sum_r"]) <= TOL for r in rows)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--compute", action="store_true")
    ap.add_argument("--jobs", type=int, default=2)
    a = ap.parse_args()
    nproc = max(1, min(a.jobs, 2))
    ok, crow = controls(1 if a.quick else nproc)
    if not ok:
        raise SystemExit("CONTROL FAILED")
    if a.quick:
        rows = run_jobs([("1", *SIK, coin_etas(x, 0.1), x) for x in ("C", "P", "A")], 1)
        for r in rows:
            print(f"quick coin={r['coin']} " + fmt(r))
        print(f"C3 relation lists consistent: {'PASS' if c3(rows + crow) else 'FAIL'}")
        return
    if not a.compute:
        ap.error("choose --quick or --compute")
    jobs = [("1", n, g, coin_etas(x, b), x) for n, g in FORMS for x in ("C", "P", "A") for b in BASE]
    jobs += [("2", *SIK, coin_etas(x, 0.1, ex), x) for x in ("C", "P", "A") for ex in APPROACH]
    rows = run_jobs(jobs, nproc)
    p1 = [r for r in rows if r["part"] == "1"]
    p2 = [r for r in rows if r["part"] == "2"]
    okc3 = c3(rows + crow)
    print(f"C3 relation lists consistent: {'PASS' if okc3 else 'FAIL'}")
    if not okc3:
        raise SystemExit("CONTROL FAILED")
    print("\n== Part 1: one node at eta = 0.5, others at base eta ==")
    for r in p1:
        b = min(r["etas"])
        print(f"  coin={r['coin']} base={b:<5} " + fmt(r) + f" Phi_struct={r['phi_struct']:.6f}")
    print("\n== Part 1 distinction phi at the reference state (S+I+K AND) ==")
    for r in p1:
        if (r["set"], r["gate"]) == SIK:
            print(f"  coin={r['coin']} base={min(r['etas']):<5} " + " ".join(
                f"{d['m']}:{d['phi']:.6f}[c={d['cause']},e={d['effect']}]" for d in r["dists"])
                + " | rels " + "; ".join(f"{'+'.join(x['m'])}:{x['phi']:.6f}" for x in r["rels"]))
    print("\n== Part 2: S+I+K AND, others at 0.1, one node approaches 0.5 ==")
    for r in p2:
        ex = r["etas"][NODES.index(r["coin"])]
        d = 1 - 2 * ex
        print(f"  coin={r['coin']} eta_X={ex:<7} Phi(ref)={r['phi']:.9f} maxPhi={r['max_whole']:.9f} "
              f"Phi/delta={(r['phi'] / d) if d > 0 else float('nan'):.6f} n_d={r['n_d']} n_r={r['n_r']} "
              f"triad={r['triadic']} Phi_struct={r['phi_struct']:.9f} complex={r['complex']} {r['complex_phi']:.9f}")

    def has_coin(m, x):
        return x in m

    h = {}
    h["H1"] = all(r["max_whole"] <= ZERO for r in p1)
    print(f"\nH1 check: cells with whole Phi > 1e-9 at some state: {[(r['set'], r['gate'], r['coin'], min(r['etas']), round(r['max_whole'], 9)) for r in p1 if r['max_whole'] > ZERO][:10]}")
    bad2 = [(r["set"], r["gate"], r["coin"], min(r["etas"]), [d["m"] for d in r["dists"] if has_coin(d["m"], r["coin"])])
            for r in p1 if any(has_coin(d["m"], r["coin"]) for d in r["dists"])]
    h["H2"] = not bad2
    print(f"H2 check: cells with a distinction containing the coin node: {len(bad2)} {bad2[:10]}")
    sik1 = [r for r in p1 if (r["set"], r["gate"]) == SIK]
    h["H3"] = all(r["n_d"] >= 1 and max(d["phi"] for d in r["dists"]) > ZERO for r in sik1 if r["dists"]) and all(r["dists"] for r in sik1)
    want = {"C": "AP", "P": "AC", "A": "none"}
    cx = [(r["coin"], min(r["etas"]), r["complex"], round(r["complex_phi"], 6)) for r in sik1]
    h["H4"] = all(r["complex"] == want[r["coin"]] for r in sik1)
    print(f"H4 check: surviving complex (coin, base, complex, Phi): {cx}")
    ps = {}
    for r in sik1:
        ps.setdefault(min(r["etas"]), {})[r["coin"]] = r["phi_struct"]
    h["H5"] = all(v["A"] < v["P"] and v["A"] < v["C"] for v in ps.values())
    print("H5 check: Phi_structure at ref state by coin (C/P/A): " + "; ".join(
        f"{b}: {v['C']:.6f}/{v['P']:.6f}/{v['A']:.6f}" for b, v in sorted(ps.items())))
    h6 = True
    sl = {}
    for x in ("C", "P", "A"):
        rs = {r["etas"][NODES.index(x)]: r for r in p2 if r["coin"] == x}
        h6 &= all(rs[e]["phi"] > ZERO and rs[e]["triadic"] for e in APPROACH if e < 0.5)
        h6 &= rs[0.5]["max_whole"] <= ZERO and not rs[0.5]["triadic"]
        if rs[0.499]["phi"] > 0 and rs[0.4999]["phi"] > 0:
            sl[x] = math.log(rs[0.4999]["phi"] / rs[0.499]["phi"]) / math.log((1 - 2 * 0.4999) / (1 - 2 * 0.499))
        else:
            sl[x] = float("nan")
    h["H6"] = h6
    h["H7"] = all(0.9 <= sl[x] <= 1.1 for x in sl)
    print(f"H7 check: log-log slope of Phi vs delta_X between 0.499 and 0.4999: " + ", ".join(f"{x}={v:.4f}" for x, v in sl.items()))
    for k, v in h.items():
        print(f"{k}: {'SUPPORTED' if v else 'REFUTED'}")
    out = Path(__file__).with_name("results") / "results.json"
    out.parent.mkdir(exist_ok=True)
    out.write_text(json.dumps(dict(pyphi=version("pyphi"), graphillion_stub=GRAPHILLION_STUB,
                                   hypotheses={k: "SUPPORTED" if v else "REFUTED" for k, v in h.items()},
                                   slopes=sl, controls=crow, rows=rows), separators=(",", ":"), default=str) + "\n")


if __name__ == "__main__":
    main()
