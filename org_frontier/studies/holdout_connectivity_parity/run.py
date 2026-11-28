"""Holdout test of two three-node findings on fresh n=4 and n=5 forms (see hypotheses.md, fixed before computation).

Run from the repo root: python org_frontier/studies/holdout_connectivity_parity/run.py [--quick] [--write] [--jobs N]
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
from org_frontier.studies.holistic_residual_n4_unconstrained import analyze_unconstrained_n4 as P4  # noqa: E402
from org_frontier.studies.holistic_residual_n5_unconstrained import analyze_unconstrained_n5 as P5  # noqa: E402
from org_frontier.tie_aware import classify_rules_ties  # noqa: E402

HERE = Path(__file__).parent
SAMPLES = {4: dict(mod=P4, n=600, seed=280), 5: dict(mod=P5, n=300, seed=281)}
JOBS = []  # forms hold closures, which do not pickle; workers inherit this list by fork and get an index


def strongly_connected(cm, n):
    for s in range(n):
        r, ch = {s}, True
        while ch:
            ch = False
            for a in range(n):
                for b in range(n):
                    if cm[a, b] and a in r and b not in r:
                        r.add(b)
                        ch = True
        if len(r) < n:
            return False
    return True


def has_parity(cm, tables, n):
    for j in range(n):
        if int(cm[:, j].sum()) == 2:
            tt = [int(x) for x in np.asarray(tables[j][0]).ravel()]
            if sum(tt) == 2 and tt[0] == tt[3]:
                return True
    return False


def forms(n_nodes, limit=None):
    cfg = SAMPLES[n_nodes]
    rng = np.random.default_rng(cfg["seed"])
    out = []
    for k in range(cfg["n"] if limit is None else limit):
        rules, tables = cfg["mod"].sample_unconstrained_k2(rng)
        cm = cm_from_rules(rules)
        out.append((n_nodes, k, rules, bool(strongly_connected(cm, n_nodes)), has_parity(cm, tables, n_nodes)))
    return out


def read_form(j):
    n_nodes, k, rules, sc, par = JOBS[j]
    v = classify_rules_ties(rules)
    return dict(n_nodes=n_nodes, idx=k, strongly_connected=sc, parity=par, phi_default=v.phi_default,
                phi_every=v.phi_every, phi_some=v.phi_some, n_tied_states=v.n_tied_states)


def summarize(rows):
    sc = [r for r in rows if r["strongly_connected"]]
    nsc = [r for r in rows if not r["strongly_connected"]]
    b = lambda r: r["phi_some"] > PHI_EPS
    par = [r for r in sc if r["parity"]]
    nop = [r for r in sc if not r["parity"]]
    sh = lambda xs: (sum(map(b, xs)) / len(xs)) if xs else 0.0
    dep = sum(b(r) != (r["phi_every"] > PHI_EPS) for r in sc)
    return dict(n=len(rows), strongly_connected=len(sc), binds_total=sum(map(b, rows)),
                non_sc=len(nsc), non_sc_binding=sum(map(b, nsc)),
                sc_binding=sum(map(b, sc)), sc_share=sh(sc),
                sc_parity=len(par), sc_parity_binding=sum(map(b, par)), sc_parity_share=sh(par),
                sc_no_parity=len(nop), sc_no_parity_binding=sum(map(b, nop)), sc_no_parity_share=sh(nop),
                sc_tie_dependent=dep, sc_tie_dependent_share=(dep / len(sc) if sc else 0.0),
                parity_non_binders=[r["idx"] for r in par if not b(r)])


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
    r4 = [r for r in rows if r["n_nodes"] == 4]
    r5 = [r for r in rows if r["n_nodes"] == 5]
    s4 = summarize(r4)
    print(f"n=4 first {s4['n']} forms: strongly connected {s4['strongly_connected']}, binding {s4['binds_total']}, "
          f"non-strongly-connected binding {s4['non_sc_binding']}")
    if args.quick:
        return
    s5 = summarize(r5)
    for n, s in ((4, s4), (5, s5)):
        print(f"n={n}: forms {s['n']}; strongly connected {s['strongly_connected']}; binding {s['binds_total']}; "
              f"non-strongly-connected binding {s['non_sc_binding']} of {s['non_sc']}")
        print(f"n={n}: strongly connected binding share {s['sc_share']:.4f}; with parity {s['sc_parity_binding']}/"
              f"{s['sc_parity']} = {s['sc_parity_share']:.4f}; without {s['sc_no_parity_binding']}/"
              f"{s['sc_no_parity']} = {s['sc_no_parity_share']:.4f}; tie-dependent share {s['sc_tie_dependent_share']:.4f}")
    h = {"H1": s4["non_sc_binding"] == 0 and s5["non_sc_binding"] == 0,
         "H2": len(s4["parity_non_binders"]) >= 1,
         "H3": (0.85 <= s4["sc_parity_share"] <= 0.97 and 0.45 <= s4["sc_no_parity_share"] <= 0.70
                and 0.70 <= s5["sc_parity_share"] <= 0.92 and 0.35 <= s5["sc_no_parity_share"] <= 0.65
                and s4["sc_parity_share"] > s4["sc_no_parity_share"]
                and s5["sc_parity_share"] > s5["sc_no_parity_share"]),
         "H4": 0.65 <= s4["sc_share"] <= 0.85 and 0.55 <= s5["sc_share"] <= 0.80,
         "H5": s4["sc_tie_dependent_share"] < 0.05 and s5["sc_tie_dependent_share"] < 0.05}
    for k, ok in h.items():
        print(f"{k}: {'SUPPORTED' if ok else 'REFUTED'}")
    if args.write:
        out = HERE / "results"
        out.mkdir(exist_ok=True)
        (out / "results.json").write_text(json.dumps(dict(
            pyphi_version=version("pyphi"), phi_eps=PHI_EPS,
            hypotheses={k: "SUPPORTED" if v else "REFUTED" for k, v in h.items()},
            n4=s4, n5=s5, rows=rows), indent=1) + "\n")


if __name__ == "__main__":
    main()
