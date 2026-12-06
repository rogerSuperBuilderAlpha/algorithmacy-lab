"""Anatomy of the strongly connected parity forms that do not bind (predictions: hypotheses.md, fixed before computation).

Reuses the stored scores of holdout_connectivity_parity (no new Φ computation); recomputes structure from the same seeds.
Run from the repo root: python org_frontier/studies/parity_nonbinder_anatomy/run.py [--write]
"""
import argparse
import json
import os
import sys
import warnings
from pathlib import Path
from statistics import median

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))
os.environ.setdefault("PYPHI_WELCOME_OFF", "true")
warnings.filterwarnings("ignore")

import numpy as np  # noqa: E402

from org_frontier.classifier.classifier import PHI_EPS, cm_from_rules  # noqa: E402
from org_frontier.studies.holdout_connectivity_parity import run as HCP  # noqa: E402

HERE = Path(__file__).parent
STORED = ROOT / "org_frontier/studies/holdout_connectivity_parity/results/results.json"


def features(n, rules, tables):
    cm = cm_from_rules(rules)
    nxt = []
    for s in range(2 ** n):
        x = tuple((s >> k) & 1 for k in range(n))
        nxt.append(sum(int(rules[j](x)) << j for j in range(n)))
    reach = sorted(set(nxt))
    frozen = any(len({(s >> j) & 1 for s in reach}) == 1 for j in range(n))
    n_parity = 0
    for j in range(n):
        if int(cm[:, j].sum()) == 2:
            tt = [int(v) for v in np.asarray(tables[j][0]).ravel()]
            if sum(tt) == 2 and tt[0] == tt[3]:
                n_parity += 1
    one_input = any(int(cm[:, j].sum()) == 1 for j in range(n))
    return dict(frozen=bool(frozen), n_reach=len(reach), n_parity=n_parity, one_input=bool(one_input),
                n_edges=int(cm.sum()))


def sample_forms(n_nodes):
    cfg = HCP.SAMPLES[n_nodes]
    rng = np.random.default_rng(cfg["seed"])
    out = []
    for k in range(cfg["n"]):
        rules, tables = cfg["mod"].sample_unconstrained_k2(rng)
        out.append((k, rules, tables))
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--write", action="store_true")
    args = ap.parse_args()
    stored = json.loads(STORED.read_text())
    rows = {(r["n_nodes"], r["idx"]): r for r in stored["rows"]}
    recs = []
    for n in (4, 5):
        for k, rules, tables in sample_forms(n):
            r = rows[(n, k)]
            if not (r["strongly_connected"] and r["parity"]):
                continue
            f = features(n, rules, tables)
            f.update(n_nodes=n, idx=k, binds=bool(r["phi_some"] > PHI_EPS))
            recs.append(f)
    nb = [r for r in recs if not r["binds"]]
    bd = [r for r in recs if r["binds"]]
    sizes = {n: ([r for r in nb if r["n_nodes"] == n], [r for r in bd if r["n_nodes"] == n]) for n in (4, 5)}
    print(f"parity forms (strongly connected): {len(recs)}; non-binders {len(nb)} (n=4 {len(sizes[4][0])}, "
          f"n=5 {len(sizes[5][0])}); binders {len(bd)}")
    share = lambda xs, key: sum(1 for r in xs if key(r)) / len(xs)
    fr_nb, fr_bd = sum(r["frozen"] for r in nb), sum(r["frozen"] for r in bd)
    print(f"frozen node: non-binders {fr_nb}/{len(nb)}; binders {fr_bd}/{len(bd)}")
    med = {n: (median(r["n_reach"] for r in a), median(r["n_reach"] for r in b)) for n, (a, b) in sizes.items()}
    for n in (4, 5):
        print(f"n={n} median reachable states: non-binders {med[n][0]}, binders {med[n][1]}")
    one_nb, one_bd = share(nb, lambda r: r["n_parity"] == 1), share(bd, lambda r: r["n_parity"] == 1)
    print(f"exactly one parity node: non-binders {one_nb:.4f}; binders {one_bd:.4f}")
    oi_nb, oi_bd = share(nb, lambda r: r["one_input"]), share(bd, lambda r: r["one_input"])
    print(f"has a one-input node: non-binders {oi_nb:.4f}; binders {oi_bd:.4f}; difference {oi_nb - oi_bd:.4f}")
    # battery: (name, predicate) -> accuracy of predicting 'non-binder' when predicate holds
    bat = [("frozen", lambda r: r["frozen"]), ("n_parity == 1", lambda r: r["n_parity"] == 1),
           ("one_input", lambda r: r["one_input"])]
    bat += [(f"n_reach <= {t}", (lambda t: lambda r: r["n_reach"] <= t)(t)) for t in range(1, 33)]
    bat += [(f"n_edges <= {t}", (lambda t: lambda r: r["n_edges"] <= t)(t)) for t in range(1, 21)]
    scores = []
    for name, p in bat:
        for sign in (True, False):
            acc = sum(1 for r in recs if (p(r) == sign) == (not r["binds"])) / len(recs)
            scores.append((acc, name, sign))
    scores.sort(key=lambda t: (-t[0], t[1]))
    best = scores[0]
    base = len(bd) / len(recs)
    print(f"baseline (always binds): {base:.4f}")
    print("top single features (accuracy, rule):")
    for acc, name, sign in scores[:5]:
        print(f"  {acc:.4f}  {'non-binder iff' if sign else 'non-binder iff NOT'} {name}")
    # Post-hoc, descriptive (not one of the predictions): how the parity-node count splits binders and non-binders.
    from collections import Counter
    dist = {str(n): {str(k): dict(binds=c[(k, True)], fails=c[(k, False)]) for k in range(1, n)
                     if c[(k, True)] + c[(k, False)]}
            for n in (4, 5) for c in [Counter((r["n_parity"], r["binds"]) for r in recs if r["n_nodes"] == n)]}
    two_plus = [r for r in recs if r["n_parity"] >= 2]
    print("post hoc: parity-node count -> (binds, fails):", json.dumps(dist))
    print(f"post hoc: forms with two or more parity nodes: {len(two_plus)}, of which fail to bind: "
          f"{sum(not r['binds'] for r in two_plus)}")
    acc_one = sum(1 for r in recs if (r["n_parity"] == 1) == (not r["binds"])) / len(recs)
    print(f"post hoc: accuracy of 'non-binder iff exactly one parity node': {acc_one:.4f}")
    h = {"H1": fr_nb >= 20 and fr_bd <= 19,
         "H2": all(med[n][0] <= med[n][1] - 2 for n in (4, 5)),
         "H3": one_nb > one_bd,
         "H4": oi_nb - oi_bd >= 0.15,
         "H5": best[0] >= 0.90}
    for k, ok in h.items():
        print(f"{k}: {'SUPPORTED' if ok else 'REFUTED'}")
    if args.write:
        out = HERE / "results"
        out.mkdir(exist_ok=True)
        (out / "results.json").write_text(json.dumps(dict(
            hypotheses={k: "SUPPORTED" if v else "REFUTED" for k, v in h.items()},
            counts=dict(parity_forms=len(recs), non_binders=len(nb), binders=len(bd)),
            frozen=dict(non_binders=fr_nb, binders=fr_bd),
            median_reach={str(n): dict(non_binders=med[n][0], binders=med[n][1]) for n in (4, 5)},
            one_parity_share=dict(non_binders=one_nb, binders=one_bd),
            one_input_share=dict(non_binders=oi_nb, binders=oi_bd),
            post_hoc=dict(parity_count_split=dist, two_plus_forms=len(two_plus),
                          two_plus_fail=sum(not r["binds"] for r in two_plus), accuracy_exactly_one_parity=acc_one),
            baseline=base, top_features=[dict(accuracy=a, feature=n, polarity=s) for a, n, s in scores[:10]],
            forms=recs), indent=1) + "\n")


if __name__ == "__main__":
    main()
