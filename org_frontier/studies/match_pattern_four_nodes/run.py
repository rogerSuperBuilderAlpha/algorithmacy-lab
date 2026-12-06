"""Carry the three-node match-pattern statements to four AND-type nodes (see hypotheses.md, fixed before computation).

Run from the repo root: python org_frontier/studies/match_pattern_four_nodes/run.py [--quick] [--write] [--jobs N]
"""
import argparse
import itertools
import json
import os
import sys
import warnings
from importlib.metadata import version
from multiprocessing import Pool
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))
os.environ.setdefault("PYPHI_WELCOME_OFF", "true")
warnings.filterwarnings("ignore")

import numpy as np  # noqa: E402

from org_frontier.classifier.classifier import PHI_EPS  # noqa: E402
from org_frontier.tie_aware import classify_rules_ties  # noqa: E402

HERE = Path(__file__).parent
N_NODES, N_DRAWS, SEED, N_CONTROL = 4, 800, 300, 30
# AND-type two-input tables: little-endian key = a | b << 1; exactly one or exactly three 1s.
AND_TABLES = [t for t in itertools.product((0, 1), repeat=4) if sum(t) in (1, 3)]
JOBS = []  # (rules, subset-or-None); closures do not pickle, so workers inherit this list by fork


def make_rule(table, ins):
    def f(x, table=table, ins=ins):
        return table[(x[ins[0]] & 1) | ((x[ins[1]] & 1) << 1)]
    return f


def special(table):
    """(key, value) of the odd-one-out entry of an AND-type table."""
    for k in range(4):
        if table.count(table[k]) == 1:
            return k, table[k]


def strongly_connected(reads, n):
    adj = {i: set() for i in range(n)}
    for i, ins in enumerate(reads):
        for j in ins:
            adj[j].add(i)
    for s in range(n):
        seen, stack = {s}, [s]
        while stack:
            for w in adj[stack.pop()]:
                if w not in seen:
                    seen.add(w)
                    stack.append(w)
        if len(seen) < n:
            return False
    return True


def draw_forms():
    rng = np.random.default_rng(SEED)
    out = []
    for k in range(N_DRAWS):
        reads, tables = [], []
        for i in range(N_NODES):
            others = [j for j in range(N_NODES) if j != i]
            ins = tuple(int(v) for v in rng.choice(others, size=2, replace=False))
            reads.append(ins)
            tables.append(AND_TABLES[int(rng.integers(len(AND_TABLES)))])
        out.append((k, tuple(reads), tuple(tables)))
    return out


def match_info(reads, tables):
    """out-match count per node, and the matched-edge count."""
    sp = [special(t) for t in tables]
    outm = [0] * N_NODES
    for i, ins in enumerate(reads):
        key, _ = sp[i]
        for pos, j in enumerate(ins):
            wanted = (key >> pos) & 1
            if sp[j][1] == wanted:
                outm[j] += 1
    return outm


def rules_of(reads, tables, subset=()):
    base = [make_rule(t, ins) for t, ins in zip(tables, reads)]
    if not subset:
        return base
    mask = [1 if i in subset else 0 for i in range(N_NODES)]

    def wrap(i):
        return lambda x, i=i: base[i](tuple(int(x[k]) ^ mask[k] for k in range(N_NODES))) ^ mask[i]
    return [wrap(i) for i in range(N_NODES)]


def score(job):
    rules = rules_of(*JOBS[job][1:])
    v = classify_rules_ties(rules)
    return dict(phi_default=v.phi_default, phi_every=v.phi_every, phi_some=v.phi_some, n_tied_states=v.n_tied_states)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--write", action="store_true")
    ap.add_argument("--jobs", type=int, default=4)
    args = ap.parse_args()
    forms = draw_forms()[:40 if args.quick else None]
    sc = [(k, r, t) for k, r, t in forms if strongly_connected(r, N_NODES)]
    zero = [f for f in sc if min(match_info(f[1], f[2])) == 0]
    print(f"draws {len(forms)}: strongly connected {len(sc)}; with a node of zero out-matches {len(zero)}")
    if args.quick:
        return
    rng = np.random.default_rng(SEED + 1)
    ctrl = []
    for k, r, t in sc[:N_CONTROL]:
        sub = tuple(int(i) for i in range(N_NODES) if rng.integers(2))
        ctrl.append((k, sub))
    JOBS.extend((k, r, t) for k, r, t in sc)
    JOBS.extend((k, r, t, sub) for (k, r, t), (_, sub) in zip(sc[:N_CONTROL], ctrl))
    with Pool(args.jobs) as pool:
        res = pool.map(score, range(len(JOBS)), chunksize=1)
    rows = []
    for (k, r, t), s in zip(sc, res[:len(sc)]):
        outm = match_info(r, t)
        rows.append(dict(idx=k, reads=[list(x) for x in r], tables=[list(x) for x in t], out_matches=outm,
                         zero_out_match=min(outm) == 0, **s))
    controls = []
    for (k, sub), s in zip(ctrl, res[len(sc):]):
        base = next(x for x in rows if x["idx"] == k)
        controls.append(dict(idx=k, subset=list(sub), phi_some=s["phi_some"], base_phi_some=base["phi_some"],
                             same=bool((s["phi_some"] > PHI_EPS) == (base["phi_some"] > PHI_EPS)
                                       and abs(s["phi_some"] - base["phi_some"]) < 1e-9)))
    b = lambda r: r["phi_some"] > PHI_EPS
    z = [r for r in rows if r["zero_out_match"]]
    a = [r for r in rows if not r["zero_out_match"]]
    dep = sum(b(r) != (r["phi_every"] > PHI_EPS) for r in rows)
    out = dict(draws=len(forms), strongly_connected=len(rows), binding=sum(map(b, rows)),
               binding_share=sum(map(b, rows)) / len(rows),
               zero=dict(n=len(z), binding=sum(map(b, z))),
               all_matched=dict(n=len(a), binding=sum(map(b, a)), share=sum(map(b, a)) / len(a) if a else 0.0),
               tie_dependent=dep, tie_dependent_share=dep / len(rows),
               control_same=sum(c["same"] for c in controls), control_n=len(controls))
    print(f"strongly connected {out['strongly_connected']}; binding {out['binding']} = {out['binding_share']:.4f}")
    print(f"zero out-match node: {out['zero']['binding']}/{out['zero']['n']} bind")
    print(f"every node has an out-match: {out['all_matched']['binding']}/{out['all_matched']['n']} bind = "
          f"{out['all_matched']['share']:.4f}")
    print(f"tie-dependent: {dep} ({out['tie_dependent_share']:.4f}); renaming control same: "
          f"{out['control_same']}/{out['control_n']}")
    h = {"H1": out["zero"]["n"] >= 20 and out["zero"]["binding"] == out["zero"]["n"],
         "H2": 0.20 <= out["all_matched"]["share"] <= 0.60,
         "H3": 0.55 <= out["binding_share"] <= 0.85,
         "H4": out["tie_dependent_share"] <= 0.05,
         "H5": out["control_same"] == out["control_n"] == N_CONTROL}
    for kk, ok in h.items():
        print(f"{kk}: {'SUPPORTED' if ok else 'REFUTED'}")
    if args.write:
        o = HERE / "results"
        o.mkdir(exist_ok=True)
        (o / "results.json").write_text(json.dumps(dict(
            pyphi_version=version("pyphi"), phi_eps=PHI_EPS, seed=SEED,
            hypotheses={kk: "SUPPORTED" if v else "REFUTED" for kk, v in h.items()},
            summary=out, controls=controls, rows=rows), indent=1) + "\n")


if __name__ == "__main__":
    main()
