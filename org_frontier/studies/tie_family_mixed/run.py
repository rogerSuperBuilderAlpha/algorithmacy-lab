"""Does the tie-family rule predict mixed listener rules? Prospective test.

Run from the repo root: python org_frontier/studies/tie_family_mixed/run.py [--quick] [--write] [--procs N]
Hypotheses are fixed in hypotheses.md (commit 9156cfd5). Builds on a_copy_listener_cuts, listeners_matching_four and listeners_matching_reader.
"""
import argparse
import json
import os
import sys
import time
from importlib.metadata import version
from multiprocessing import Pool
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))
os.environ.setdefault("PYPHI_WELCOME_OFF", "true")

import pyphi  # noqa: E402
from pyphi import new_big_phi  # noqa: E402

from org_frontier.classifier.classifier import PHI_EPS, cm_from_rules, tpm_from_rules  # noqa: E402
from org_frontier.studies.listeners_matching_four import run as lm4  # noqa: E402
from org_frontier.studies.listeners_matching_reader import run as lmr  # noqa: E402
from org_frontier.studies.platform_triangle import run as pt  # noqa: E402

pyphi.config.PROGRESS_BARS = False
pyphi.config.PARALLEL = False
LOG = 0.4150374992788438
_G = {}
SYSTEMS = [(("AND", "AND", "OR"), False), (("OR", "AND", "AND"), False), (("AND", "OR", "OR"), False),
           (("AND", "AND", "OR"), True), (("AND", "OR", "OR"), True)]


def rules_for(rules3, copy):
    rules, labels = lmr.system("AND", "P1") if copy else lm4.system(3, "AND", "P1")
    rules = list(rules)
    for i, rule in enumerate(rules3):
        rules[4 + i] = (lambda t, r: lambda s: pt.OPS[r]([s[t], s[3]]))(i, rule)
    return rules, labels


def build(rules3, copy):
    rules, labels = rules_for(rules3, copy)
    n = len(rules)
    net = pyphi.Network(tpm_from_rules(rules, n), cm=cm_from_rules(rules, n), node_labels=labels)
    return pyphi.Subsystem(net, (1,) * n, tuple(range(n))), labels, n


def init(rules3, copy):
    sub, labels, n = build(rules3, copy)
    _G.update(sub=sub, labels=labels, n=n, state=new_big_phi.system_intrinsic_information(sub))


def ev(p):
    e = new_big_phi.evaluate_partition(p, _G["sub"], _G["state"])
    return (float(e.normalized_phi), float(e.phi))


def scan(rules3, copy, procs):
    sub, labels, n = build(rules3, copy)
    plist = list(new_big_phi.system_partitions(tuple(range(n)), node_labels=sub.node_labels))
    t0 = time.time()
    with Pool(procs, initializer=init, initargs=(rules3, copy)) as pool:
        rows = pool.map(ev, plist, chunksize=64)
    mn = min(r[0] for r in rows)
    tied = [i for i, r in enumerate(rows) if abs(r[0] - mn) < PHI_EPS]
    best = min(tied, key=lambda i: -rows[i][1])
    parts = sorted(sorted(labels[i] for i in q) for q in plist[best].parts)
    singles = sorted(q[0] for q in parts if len(q) == 1)
    want = sorted(f"E{i + 1}" for i, r in enumerate(rules3) if r == "OR")
    return dict(rules=list(rules3), copy=copy, n=n, n_partitions=len(rows), seconds=round(time.time() - t0), min_normalized=mn, n_at_min=len(tied),
                chosen_raw_phi=rows[best][1], chosen_parts=parts, singles=singles, singles_are_OR_listeners=singles == want and len(parts) == len(want) + 1,
                n_or=len(want))


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--write", action="store_true")
    ap.add_argument("--procs", type=int, default=6)
    args = ap.parse_args()
    c = lm4.whole_phi_all_ones((2, "AND", "P1"))
    if abs(c["whole_phi_all_ones"] - 2.0) > 1e-9:
        raise SystemExit(f"control failed: m=2 AND-rule all-ones whole φ {c['whole_phi_all_ones']}")
    print("C1 m=2 AND-rule listeners, all-ones whole φ is 2.0: PASS", flush=True)
    if args.quick:
        return
    res = []
    for rules3, copy in SYSTEMS:
        r = scan(rules3, copy, args.procs)
        res.append(r)
        print(f"{'/'.join(rules3)} copy={copy} n={r['n']} partitions={r['n_partitions']} {r['seconds']}s min normalized={r['min_normalized']:.9f} at {r['n_at_min']}; "
              f"chosen raw φ={r['chosen_raw_phi']:.9f} parts={r['chosen_parts']}", flush=True)
    scores = {
        "H1": all(abs(r["chosen_raw_phi"] - r["n_or"] * LOG) < 1e-6 for r in res),
        "H2": all(r["n_at_min"] == 2 ** r["n_or"] - 1 for r in res),
        "H3": all(r["singles_are_OR_listeners"] for r in res),
    }
    for h, v in scores.items():
        print(f"{h}: {'SUPPORTED' if v else 'REFUTED'}")
    if args.write:
        out = Path(__file__).with_name("results")
        out.mkdir(exist_ok=True)
        (out / "results.json").write_text(json.dumps(dict(pyphi_version=version("pyphi"), phi_eps=PHI_EPS,
                                                            hypotheses={h: "SUPPORTED" if v else "REFUTED" for h, v in scores.items()}, systems=res), indent=1) + "\n")


if __name__ == "__main__":
    main()
