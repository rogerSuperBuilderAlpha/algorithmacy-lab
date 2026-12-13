"""competency_ces_relations (FS-33): where the cause-effect structure of the platform triad collapses, and what its relations are made of.

python -m org_frontier.studies.competency_ces_relations.study --quick            # CI: controls + a few levels (about 10 s)
python -m org_frontier.studies.competency_ces_relations.study --compute --jobs 2 # full sweep, writes results/results.json
python -m org_frontier.studies.competency_ces_relations.study --report           # re-read results/results.json, print tables + verdicts

Hypotheses fixed in hypotheses.md (first commit on the branch, pushed before this file existed).
Model identical to org_frontier/studies/competency_ces_noise (PR #1447), platform_competency_triad and
competency_ces: nodes 0 = A, 1 = P, 2 = C; every noisy node is on with probability 1 - eta when its rule says on
and eta when it says off. Exact IIT 4.0, PyPhi new_big_phi.

Relations need PyPhi's graphillion setset to enumerate which distinction sets overlap. When graphillion is a stub
(the pinned box venv), the same enumeration is done here in pure Python (union of the power sets of the
purview-inclusion groups, which is exactly what combinatorics.union_powerset_family returns); control C1 checks that this
reproduces #1447's 39 relations and its sum of relation phi to 1e-6. With real graphillion (CI) PyPhi is used unmodified.
"""

import argparse
import itertools
import json
import math
import os
import sys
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
STATES = [tuple((k >> i) & 1 for i in range(3)) for k in range(8)]  # little-endian: (A, P, C)
ETAS = (0.01, 0.1, 0.2, 0.3, 0.35, 0.4, 0.42, 0.44, 0.45, 0.46, 0.47, 0.48, 0.49, 0.495, 0.499, 0.4999, 0.49999, 0.5)
FORMS = (("S", "AND"), ("S", "XOR"), ("S+I", "AND"), ("S+I", "XOR"), ("S+I+K", "AND"), ("S+I+K", "XOR"),
         ("I+K", "AND"), ("I+K", "XOR"))
FLAGS = {"S": (1, 0, 0), "S+I": (1, 1, 0), "S+I+K": (1, 1, 1), "I+K": (0, 1, 1)}
BELOW = tuple(e for e in ETAS if e <= 0.499)  # the 16 levels H1, H3, H6, H7, H10 speak about
HIGH = tuple(e for e in ETAS if 0.3 <= e <= 0.499)  # 12 levels of the fine grid (H4, H8)
MECH_LABEL = lambda m: "".join("APC"[i] for i in m)  # noqa: E731
SIK, SI = ("S+I+K", "AND"), ("S+I", "AND")


# ---------------------------------------------------------------- graphillion stub fallback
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


# ---------------------------------------------------------------- model (copied from competency_ces_noise)
def rules(S, I, K, gate, eta):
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
        for f in (a, p, c):
            row.append(0.5 if f is None else (1 - eta if f(s) else eta))
        tpm.append(row)
    return np.array(tpm), cm


def sia_phi(sub):
    try:
        r = new_big_phi.sia(sub)
        return float(r.phi), r
    except Exception:  # reducible / null system
        return 0.0, None


def structure(sub):
    phi, s = sia_phi(sub)
    try:
        dist = compute.ces(sub)
        if s is not None and getattr(s, "system_state", None) is not None:
            dist = dist.resolve_congruence(s.system_state)
        rels = new_big_phi.compute_relations(dist)
    except Exception as ex:  # nothing left to compute (eta = 0.5)
        return dict(phi=phi, n_d=0, sum_d=0.0, n_r=0, sum_r=0.0, triadic=False, dists=[], rels=[], note=repr(ex)[:80])
    dists = sorted(({"m": MECH_LABEL(d.mechanism), "phi": float(d.phi), "cause": MECH_LABEL(d.cause.purview),
                     "effect": MECH_LABEL(d.effect.purview), "phi_c": float(d.cause.phi), "phi_e": float(d.effect.phi)}
                    for d in dist), key=lambda x: (len(x["m"]), x["m"]))
    rl = sorted(({"m": sorted((MECH_LABEL(d.mechanism) for d in r), key=lambda x: (len(x), x)),
                  "deg": len(r), "phi": float(r.phi), "purview": MECH_LABEL(sorted(getattr(u, "index", u) for u in r.purview)),
                  "faces": int(r.num_faces)} for r in rels), key=lambda x: (x["deg"], x["m"], x["purview"]))
    return dict(phi=phi, n_d=len(dists), sum_d=float(dist.sum_phi()), n_r=len(rl), sum_r=float(rels.sum_phi()),
                triadic=any(d["m"] == "APC" for d in dists), dists=dists, rels=rl)


def form(job):
    name, gate, eta = job
    S, I, K = FLAGS[name]
    tpm, cm = rules(S, I, K, gate, eta)
    net = pyphi.Network(tpm, cm=cm, node_labels=("A", "P", "C"))
    best = None
    for st in STATES:
        phi, _ = sia_phi(pyphi.Subsystem(net, st))
        if best is None or phi > best[0] + 1e-12:
            best = (phi, st)
    r = structure(pyphi.Subsystem(net, best[1]))
    r.update(set=name, gate=gate, eta=eta, state=list(best[1]), phi_struct=r["sum_d"] + r["sum_r"])
    return r


def run_jobs(jobs, nproc):
    if nproc <= 1:
        return [form(j) for j in jobs]
    with Pool(min(nproc, 2)) as pool:  # never more than 2 workers
        return pool.map(form, jobs, chunksize=1)


def index(rows):
    return {(r["eta"], r["set"], r["gate"]): r for r in rows}


def fmt(r):
    return (f"state={''.join(map(str, r['state']))} phi={r['phi']:.6f} n_d={r['n_d']} sum_d={r['sum_d']:.6f} "
            f"n_r={r['n_r']} sum_r={r['sum_r']:.6f} triad={r['triadic']}")


# ---------------------------------------------------------------- controls
def close(a, b):
    return abs(a - b) <= TOL


def control_c1(R):
    ok = True
    a = R[(0.4, "S+I+K", "AND")]
    ok &= (a["state"] == [1, 1, 1] and close(a["phi"], 0.089648) and a["n_d"] == 6 and close(a["sum_d"], 0.646282)
           and a["n_r"] == 39 and close(a["sum_r"], 1.638687) and a["triadic"]
           and {d["m"] for d in a["dists"]} == {"A", "P", "C", "AP", "PC", "APC"})
    b = R[(0.4, "S+I", "AND")]
    ok &= (b["state"] == [1, 1, 1] and close(b["phi"], 0.089648) and b["n_d"] == 4 and close(b["sum_d"], 0.539371)
           and b["n_r"] == 8 and close(b["sum_r"], 0.843378))
    c = R[(0.4, "S+I+K", "XOR")]
    ok &= (c["state"] == [0, 1, 1] and close(c["phi"], 0.056815) and c["n_d"] == 2 and close(c["sum_d"], 0.181837)
           and c["n_r"] == 1 and close(c["sum_r"], 0.026303))
    if (0.01, "S+I+K", "AND") in R:
        d, e = R[(0.01, "S+I", "AND")], R[(0.01, "S+I+K", "AND")]
        ok &= (close(d["phi"], 1.898808) and close(e["phi"], 1.898808) and close(e["sum_d"], 5.825776)
               and close(e["sum_r"], 17.216396) and e["n_r"] == 39)
    return bool(ok)


def control_c2(R):
    cells = [R[(0.5, n, g)] for n, g in FORMS]
    return all(abs(r["phi"]) < 5e-7 and r["n_d"] == 0 and r["n_r"] == 0 for r in cells)


def control_c3(R, etas):
    keys = ("phi", "n_d", "sum_d", "n_r", "sum_r", "triadic")
    return all(all(R[(e, "I+K", "AND")][k] == R[(e, "I+K", "XOR")][k] for k in keys) for e in etas)


def control_c4(rows):
    return all(r["n_r"] == len(r["rels"]) and abs(sum(x["phi"] for x in r["rels"]) - r["sum_r"]) <= TOL for r in rows)


# ---------------------------------------------------------------- quick (CI)
def quick():
    jobs = [(n, g, e) for e in (0.01, 0.4) for n, g in FORMS[2:6]]
    jobs += [("S+I+K", "AND", 0.45), ("S+I+K", "AND", 0.499)]
    jobs += [(n, g, 0.5) for n, g in FORMS]
    jobs += [("I+K", "AND", 0.4), ("I+K", "XOR", 0.4)]
    rows = run_jobs(jobs, 1)
    R = index(rows)
    for r in rows:
        print(f"eta={r['eta']} {r['set']:>6} {r['gate']}: {fmt(r)}")
    c1, c2, c3, c4 = control_c1(R), control_c2(R), control_c3(R, (0.4,)), control_c4(rows)
    print(f"graphillion stub replaced by pure-Python enumeration: {GRAPHILLION_STUB}")
    print(f"C1 reproduces #1447 (eta 0.4 and 0.01, S+I / S+I+K): {'PASS' if c1 else 'FAIL'}")
    print(f"C2 eta = 0.5 gives phi = 0, 0 distinctions, 0 relations in all 8 cells: {'PASS' if c2 else 'FAIL'}")
    print(f"C3 I+K identical under AND and XOR: {'PASS' if c3 else 'FAIL'}")
    print(f"C4 relation list sums to reported count and sum: {'PASS' if c4 else 'FAIL'}")
    if not (c1 and c2 and c3 and c4):
        raise SystemExit("CONTROL FAILED")
    for e in (0.45, 0.499):
        r = R[(e, "S+I+K", "AND")]
        print(f"quick eta={e} S+I+K AND: {r['n_d']} distinctions, {r['n_r']} relations, triad={r['triadic']}, "
              f"phi_struct/phi={r['phi_struct'] / r['phi']:.3f}")


# ---------------------------------------------------------------- analysis
def relkey(r):
    return (tuple(r["m"]), r["purview"])


def slope(R, form_, key, e0, e1):
    q0, q1 = R[(e0, *form_)][key], R[(e1, *form_)][key]
    return math.log(q1 / q0) / math.log((1 - 2 * e1) / (1 - 2 * e0))


def analyse(rows):
    R = index(rows)
    etas = sorted({r["eta"] for r in rows})
    out = {}
    c1, c2, c3, c4 = control_c1(R), control_c2(R), control_c3(R, etas), control_c4(rows)
    for k, v in (("C1 reproduces #1447", c1), ("C2 eta = 0.5 empty", c2), ("C3 I+K gate-irrelevant", c3),
                 ("C4 relation list consistent", c4)):
        print(f"{k}: {'PASS' if v else 'FAIL'}")
    out["controls"] = dict(C1=c1, C2=c2, C3=c3, C4=c4)
    if not (c1 and c2 and c3 and c4):
        raise SystemExit("CONTROL FAILED")
    below_all = [e for e in etas if e < 0.5]
    h = {}
    h["H1"] = (all(R[(e, *SIK)]["phi"] > 0 and R[(e, *SIK)]["n_d"] == 6 and R[(e, *SIK)]["n_r"] == 39
                   and R[(e, *SIK)]["triadic"] for e in BELOW)
               and R[(0.5, *SIK)]["phi"] < 5e-7 and R[(0.5, *SIK)]["n_d"] == 0 and R[(0.5, *SIK)]["n_r"] == 0
               and not R[(0.5, *SIK)]["triadic"])
    h["H2"] = not any(R[(e, n, g)]["triadic"] for e in below_all for n, g in FORMS if (n, g) != SIK)
    ik = [R[(e, "I+K", "AND")]["n_r"] for e in etas]
    h["H3"] = (all(R[(e, *SI)]["n_d"] == 4 and R[(e, *SI)]["n_r"] == 8 and R[(e, "S+I+K", "XOR")]["n_d"] == 2
                   and R[(e, "S+I+K", "XOR")]["n_r"] == 1 and R[(e, *SIK)]["n_r"] == 39 for e in BELOW)
               and R[(0.1, "I+K", "AND")]["n_r"] == 4 and R[(0.4, "I+K", "AND")]["n_r"] == 3
               and len({R[(e, "I+K", "AND")]["n_r"] for e in BELOW if e >= 0.4}) == 1)
    ratio = [R[(e, *SIK)]["phi_struct"] / R[(e, *SIK)]["phi"] for e in HIGH]
    h["H4"] = (all(ratio[i + 1] > ratio[i] for i in range(len(ratio) - 1))
               and all(R[(e, *SIK)]["phi_struct"] > 0 for e in below_all if R[(e, *SIK)]["phi"] > 0))
    sl = {k: slope(R, SIK, k, 0.49, 0.499) for k in ("phi", "sum_d", "sum_r", "phi_struct")}
    h["H5"] = all(0.9 <= sl[k] <= 2.1 for k in ("phi", "sum_d", "sum_r")) and sl["phi"] > sl["sum_d"]
    ref = {relkey(r) for r in R[(0.4, *SIK)]["rels"]}
    h["H6"] = all({relkey(r) for r in R[(e, *SIK)]["rels"]} == ref for e in BELOW)

    def n_with(e, labels):
        return sum(1 for r in R[(e, *SIK)]["rels"] if any(m in labels for m in r["m"]))
    h["H7"] = all(n_with(e, {"APC"}) >= 20 and n_with(e, {"AP", "APC"}) >= 31 for e in BELOW)

    def rank(e):
        return [d["m"] for d in sorted(R[(e, *SIK)]["dists"], key=lambda d: (-round(d["phi"], 12), d["m"]))]

    def argmin(e):
        rs = R[(e, *SIK)]["rels"]
        lo = min(x["phi"] for x in rs)
        return [relkey(x) for x in rs if x["phi"] <= lo + 1e-12]
    h8a = all(rank(e) == rank(0.4) for e in HIGH)
    h8b = all(len(argmin(e)) == 1 for e in HIGH if e >= 0.4) and len({argmin(e)[0] for e in HIGH if e >= 0.4
                                                                       and len(argmin(e)) == 1}) == 1
    h["H8"] = h8a and h8b
    dx = {e: R[(e, "S+I+K", "XOR")]["phi"] - R[(e, "S+I", "XOR")]["phi"] for e in etas}
    from_02 = [e for e in etas if 0.2 <= e <= 0.499]
    h["H9"] = (all(dx[e] > 0 for e in etas if e <= 0.45)
               and all(dx[from_02[i + 1]] <= dx[from_02[i]] + 1e-9 for i in range(len(from_02) - 1)))
    want = {SI: [1, 1, 1], SIK: [1, 1, 1], ("S+I", "XOR"): [0, 0, 0], ("S+I+K", "XOR"): [0, 1, 1]}
    h["H10"] = all(R[(e, *f)]["state"] == st for e in BELOW for f, st in want.items())
    out["detail"] = dict(ratio_phi_struct_over_phi={str(e): round(x, 6) for e, x in zip(HIGH, ratio)},
                         slopes_049_to_0499={k: round(v, 4) for k, v in sl.items()},
                         rank_0p4=rank(0.4), rank_0p499=rank(0.499), h8a_ranking_stable=h8a, h8b_unique_min_same=h8b,
                         argmin_sizes={str(e): len(argmin(e)) for e in HIGH},
                         dPhi_xor={str(e): round(dx[e], 9) for e in etas}, ik_relations=dict(zip(map(str, etas), ik)))
    for k, v in h.items():
        print(f"{k}: {'SUPPORTED' if v else 'REFUTED'}")
    out["hypotheses"] = {k: "SUPPORTED" if v else "REFUTED" for k, v in h.items()}
    return out, R


def tables(R):
    etas = sorted({e for e, _, _ in R})
    print("\n== whole-form table (eta, state, Phi, n_d, sum_d, n_r, sum_r, Phi_structure, triad) ==")
    for n, g in FORMS:
        print(f"-- {n} {g}")
        for e in etas:
            r = R[(e, n, g)]
            print(f"  eta={e:<8} state={''.join(map(str, r['state']))} Phi={r['phi']:.6f} n_d={r['n_d']} sum_d={r['sum_d']:.6f} "
                  f"n_r={r['n_r']} sum_r={r['sum_r']:.6f} Phi_struct={r['phi_struct']:.6f} triad={r['triadic']}")
    print("\n== S+I+K AND anatomy by relation degree: count, sum phi_r (eta ->) ==")
    for e in etas:
        rs = R[(e, *SIK)]["rels"]
        by = {}
        for x in rs:
            c, s = by.get(x["deg"], (0, 0.0))
            by[x["deg"]] = (c + 1, s + x["phi"])
        apc = sum(x["phi"] for x in rs if "APC" in x["m"])
        ap = sum(x["phi"] for x in rs if "AP" in x["m"])
        tot = sum(x["phi"] for x in rs) or 1.0
        print(f"  eta={e:<8} " + " ".join(f"d{k}:{c}/{s:.6f}" for k, (c, s) in sorted(by.items()))
              + f" | share with APC={apc / tot:.4f} share with AP={ap / tot:.4f}")
    print("\n== S+I+K AND distinction phi by eta ==")
    for e in etas:
        print(f"  eta={e:<8} " + " ".join(f"{d['m']}:{d['phi']:.6g}" for d in R[(e, *SIK)]["dists"]))
    print("\n== S+I AND and S+I+K XOR distinction phi by eta ==")
    for f in (SI, ("S+I+K", "XOR")):
        for e in etas:
            print(f"  {f} eta={e:<8} " + " ".join(f"{d['m']}:{d['phi']:.6g}" for d in R[(e, *f)]["dists"]))


def anatomy(R):
    """Per-relation and per-distinction retention phi(eta)/phi(0.01) at the highest levels, and set comparisons."""
    out = {}
    base, top = R[(0.01, *SIK)], R[(0.499, *SIK)]
    out["distinction_retention_0499_over_001"] = {d["m"]: d["phi"] / next(x["phi"] for x in base["dists"] if x["m"] == d["m"])
                                                 for d in top["dists"]}
    b = {relkey(r): r["phi"] for r in base["rels"]}
    t = {relkey(r): r["phi"] for r in top["rels"]}
    lab = lambda k: "|".join(k[0]) + "@" + k[1]  # noqa: E731
    out["relation_retention_0499_over_001"] = {lab(k): t[k] / b[k] for k in sorted(t) if k in b}
    out["relations_only_at_001"] = [lab(k) for k in sorted(b) if k not in t]
    out["relations_only_at_0499"] = [lab(k) for k in sorted(t) if k not in b]
    ref = set(t)
    out["relation_set_vs_0499"] = {str(e): [len(set(map(relkey, R[(e, *SIK)]["rels"])) - ref),
                                            len(ref - set(map(relkey, R[(e, *SIK)]["rels"])))]
                                   for e in sorted({e for e, _, _ in R})}
    out["relata_only_same_as_0499"] = {str(e): {tuple(r["m"]) for r in R[(e, *SIK)]["rels"]} == {tuple(r["m"]) for r in top["rels"]}
                                       for e in sorted({e for e, _, _ in R})}
    si = {relkey(r) for r in R[(0.4, *SI)]["rels"]}
    sik = {relkey(r) for r in R[(0.4, *SIK)]["rels"]}
    out["si_relations_in_sik"] = len(si & sik)
    out["si_relations_not_in_sik"] = sorted("|".join(k[0]) + "@" + k[1] for k in si - sik)
    out["sik_relations_without_AP_or_APC"] = sum(1 for k in sik if not ({"AP", "APC"} & set(k[0])))
    out["sik_new_relations_vs_si"] = len(sik - si)
    return out


def extras(R):
    """Anatomy tables that FINDINGS.md quotes: ranking, participation counts, tied minima, shares, per-delta constants."""
    etas = [e for e in sorted({e for e, _, _ in R}) if e < 0.5]
    print("\n== S+I+K AND: distinction ranking by phi, relation participation, tied smallest relation ==")
    for e in etas:
        r = R[(e, *SIK)]
        rk = " > ".join(x["m"] for x in sorted(r["dists"], key=lambda x: (-round(x["phi"], 12), x["m"])))
        lo = min(x["phi"] for x in r["rels"])
        ca = sum(1 for x in r["rels"] if "APC" in x["m"])
        cb = sum(1 for x in r["rels"] if "AP" in x["m"])
        cc = sum(1 for x in r["rels"] if "AP" in x["m"] or "APC" in x["m"])
        ties = [x for x in r["rels"] if x["phi"] <= lo + 1e-12]
        allapc = all("APC" in x["m"] for x in ties)
        print(f"  eta={e:<8} {rk} | with APC {ca}, with AP {cb}, with AP or APC {cc} | smallest relation phi {lo:.6g} tied by {len(ties)} (all join APC: {allapc})")
    print("\n== S+I+K AND: share of sum phi_r by which of AP / APC a relation joins ==")
    for e in etas:
        rs = R[(e, *SIK)]["rels"]
        tot = sum(x["phi"] for x in rs)
        f = lambda c: sum(x["phi"] for x in rs if c(x)) / tot  # noqa: E731
        print(f"  eta={e:<8} both={f(lambda x: 'APC' in x['m'] and 'AP' in x['m']):.4f} APC only={f(lambda x: 'APC' in x['m'] and 'AP' not in x['m']):.4f} "
              f"AP only={f(lambda x: 'AP' in x['m'] and 'APC' not in x['m']):.4f} neither={f(lambda x: 'AP' not in x['m'] and 'APC' not in x['m']):.4f} "
              f"self-relations={f(lambda x: x['deg'] == 1):.4f}")
    print("\n== S+I+K AND: quantity / delta, delta = 1 - 2 eta (flat means linear decay) ==")
    for e in etas:
        r = R[(e, *SIK)]
        d = 1 - 2 * e
        print(f"  eta={e:<8} Phi/d={r['phi'] / d:.6f} sum_d/d={r['sum_d'] / d:.6f} sum_r/d={r['sum_r'] / d:.6f} "
              f"Phi_struct/d={r['phi_struct'] / d:.6f} sum_r/sum_d={r['sum_r'] / r['sum_d']:.4f} Phi_struct/Phi={r['phi_struct'] / r['phi']:.4f}")
    print("\n== relations of the smaller forms (eta 0.01 and 0.4): degree | relata | purview overlap | phi ==")
    for f in (SI, ("S+I+K", "XOR"), ("S+I", "XOR")):
        for e in (0.01, 0.4):
            print(f"  {f[0]} {f[1]} eta={e}: " + "; ".join(f"{x['deg']}|{'+'.join(x['m'])}|{x['purview']}|{x['phi']:.6f}" for x in R[(e, *f)]["rels"]))
    print("\n== I+K relations (gate-irrelevant) and distinction purviews at 0.3 and 0.35 ==")
    for e in (0.3, 0.35):
        r = R[(e, "I+K", "AND")]
        print(f"  eta={e}: dists " + "; ".join(f"{x['m']} cause={x['cause']} effect={x['effect']} phi={x['phi']:.6f}" for x in r["dists"]))
        print(f"  eta={e}: rels  " + "; ".join(f"{x['deg']}|{'+'.join(x['m'])}|{x['purview']}|{x['phi']:.6f}" for x in r["rels"]))


def extreme(jobs_n):
    """Not pre-registered: how close to 0.5 does the structure survive? S+I+K AND, S+I AND, S+I+K XOR."""
    etas = (0.499999, 0.4999999, 0.49999999, 0.499999999)
    jobs = [(n, g, e) for e in etas for n, g in (SIK, SI, ("S+I+K", "XOR"))]
    rows = run_jobs(jobs, jobs_n)
    for r in rows:
        print(f"eta={r['eta']:.9f} {r['set']:>6} {r['gate']}: state={''.join(map(str, r['state']))} phi={r['phi']:.3e} "
              f"n_d={r['n_d']} sum_d={r['sum_d']:.3e} n_r={r['n_r']} sum_r={r['sum_r']:.3e} triad={r['triadic']}")
    out = Path(__file__).with_name("results") / "extreme.json"
    out.parent.mkdir(exist_ok=True)
    out.write_text(json.dumps(rows, separators=(",", ":")) + "\n")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--quick", action="store_true", help="CI check: controls C1-C4 plus S+I+K AND at 0.45 and 0.499")
    ap.add_argument("--compute", action="store_true", help="full sweep (18 levels x 8 cells), writes results/results.json")
    ap.add_argument("--report", action="store_true", help="re-read results/results.json and print tables and verdicts")
    ap.add_argument("--extreme", action="store_true", help="exploratory: eta from 0.499999 to 0.499999999 (not pre-registered)")
    ap.add_argument("--jobs", type=int, default=2, help="worker processes (capped at 2)")
    a = ap.parse_args()
    out_path = Path(__file__).with_name("results") / "results.json"
    if a.quick:
        return quick()
    if a.extreme:
        return extreme(a.jobs)
    if a.compute:
        jobs = [(n, g, e) for e in ETAS for n, g in FORMS]
        rows = run_jobs(jobs, a.jobs)
        print(f"graphillion stub replaced by pure-Python enumeration: {GRAPHILLION_STUB}; {len(rows)} form-levels, jobs={min(a.jobs, 2)}")
    elif a.report:
        rows = json.loads(out_path.read_text())["rows"]
    else:
        ap.error("choose --quick, --compute or --report")
    res, R = analyse(rows)
    tables(R)
    an = anatomy(R)
    print("\n== anatomy ==")
    print(json.dumps(an, indent=1, default=lambda x: round(x, 6) if isinstance(x, float) else str(x)))
    print("\n== detail ==")
    print(json.dumps(res["detail"], indent=1))
    extras(R)
    if a.compute:
        out_path.parent.mkdir(exist_ok=True)
        out_path.write_text(json.dumps(dict(etas=list(ETAS), graphillion_stub=GRAPHILLION_STUB, controls=res["controls"],
                                            hypotheses=res["hypotheses"], detail=res["detail"], anatomy=an, rows=rows),
                                       separators=(",", ":"), default=str) + "\n")


if __name__ == "__main__":
    main()
