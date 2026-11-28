"""Holdout test of the post-hoc "a second parity node rescues the form" pattern (see hypotheses.md, fixed before computation).

Run from the repo root: python org_frontier/studies/second_parity_holdout/run.py [--quick] [--write] [--jobs N]
"""
import argparse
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

from org_frontier.classifier.classifier import PHI_EPS, cm_from_rules  # noqa: E402
from org_frontier.studies.holdout_connectivity_parity.run import strongly_connected  # noqa: E402
from org_frontier.studies.holistic_residual_n4_unconstrained import analyze_unconstrained_n4 as P4  # noqa: E402
from org_frontier.studies.holistic_residual_n5_unconstrained import analyze_unconstrained_n5 as P5  # noqa: E402
from org_frontier.tie_aware import classify_rules_ties  # noqa: E402

HERE = Path(__file__).parent
SAMPLES = {4: dict(mod=P4, n=900, seed=290), 5: dict(mod=P5, n=450, seed=291)}
JOBS = []  # forms hold closures, which do not pickle; workers inherit this list by fork and get an index


def parity_count(cm, tables, n):
    c = 0
    for j in range(n):
        if int(cm[:, j].sum()) == 2:
            tt = [int(x) for x in np.asarray(tables[j][0]).ravel()]
            if sum(tt) == 2 and tt[0] == tt[3]:
                c += 1
    return c


def forms(n_nodes, limit=None):
    cfg = SAMPLES[n_nodes]
    rng = np.random.default_rng(cfg["seed"])
    out = []
    for k in range(cfg["n"] if limit is None else limit):
        rules, tables = cfg["mod"].sample_unconstrained_k2(rng)
        cm = cm_from_rules(rules)
        sc = bool(strongly_connected(cm, n_nodes))
        out.append((n_nodes, k, rules, sc, parity_count(cm, tables, n_nodes)))
    return out


def read_form(j):
    n_nodes, k, rules, sc, npar = JOBS[j]
    if not (sc and npar >= 1):  # the predictions only concern strongly connected forms with a parity node
        return dict(n_nodes=n_nodes, idx=k, strongly_connected=sc, n_parity=npar, scored=False)
    v = classify_rules_ties(rules)
    return dict(n_nodes=n_nodes, idx=k, strongly_connected=sc, n_parity=npar, scored=True,
                phi_default=v.phi_default, phi_every=v.phi_every, phi_some=v.phi_some,
                n_tied_states=v.n_tied_states)


def split(rows):
    par = [r for r in rows if r["scored"]]
    b = lambda r: r["phi_some"] > PHI_EPS
    single = [r for r in par if r["n_parity"] == 1]
    multi = [r for r in par if r["n_parity"] >= 2]
    sh = lambda xs: (sum(map(b, xs)) / len(xs)) if xs else 0.0
    return dict(n=len(rows), strongly_connected=sum(r["strongly_connected"] for r in rows), parity_forms=len(par),
                single=len(single), single_binding=sum(map(b, single)), single_share=sh(single),
                multi=len(multi), multi_binding=sum(map(b, multi)), multi_share=sh(multi),
                multi_fail=len(multi) - sum(map(b, multi)),
                multi_fail_idx=[r["idx"] for r in multi if not b(r)],
                single_fail_idx=[r["idx"] for r in single if not b(r)],
                tie_dependent_parity=sum(b(r) != (r["phi_every"] > PHI_EPS) for r in par))


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--write", action="store_true")
    ap.add_argument("--jobs", type=int, default=4)
    args = ap.parse_args()
    JOBS.extend(forms(4, 40 if args.quick else None))
    if not args.quick:
        JOBS.extend(forms(5))
    with Pool(args.jobs) as pool:
        rows = pool.map(read_form, range(len(JOBS)), chunksize=1)
    s4 = split([r for r in rows if r["n_nodes"] == 4])
    print(f"n=4 first {s4['n']} forms: strongly connected {s4['strongly_connected']}, with a parity node "
          f"{s4['parity_forms']}, single {s4['single']}, multi {s4['multi']}")
    if args.quick:
        return
    s5 = split([r for r in rows if r["n_nodes"] == 5])
    for n, s in ((4, s4), (5, s5)):
        print(f"n={n}: forms {s['n']}; strongly connected {s['strongly_connected']}; with a parity node {s['parity_forms']}")
        print(f"n={n}: single parity {s['single_binding']}/{s['single']} = {s['single_share']:.4f}; "
              f"multi {s['multi_binding']}/{s['multi']} = {s['multi_share']:.4f}; multi failing {s['multi_fail']}; "
              f"tie-dependent {s['tie_dependent_parity']}")
    pooled_fail = s4["multi_fail"] + s5["multi_fail"]
    print(f"pooled multi failing: {pooled_fail} of {s4['multi'] + s5['multi']}")
    h = {"H1": s4["multi"] >= 40 and s4["multi_fail"] <= 2,
         "H2": s5["multi"] >= 20 and s5["multi_share"] >= 0.85,
         "H3": 0.70 <= s4["single_share"] <= 0.92 and 0.45 <= s5["single_share"] <= 0.80,
         "H4": s4["multi_share"] > s4["single_share"] and s5["multi_share"] > s5["single_share"],
         "H5": pooled_fail <= 4}
    for k, ok in h.items():
        print(f"{k}: {'SUPPORTED' if ok else 'REFUTED'}")
    if args.write:
        out = HERE / "results"
        out.mkdir(exist_ok=True)
        (out / "results.json").write_text(json.dumps(dict(
            pyphi_version=version("pyphi"), phi_eps=PHI_EPS,
            hypotheses={k: "SUPPORTED" if v else "REFUTED" for k, v in h.items()},
            n4=s4, n5=s5, pooled_multi_fail=pooled_fail, rows=[r for r in rows if r["scored"]]), indent=1) + "\n")


if __name__ == "__main__":
    main()
