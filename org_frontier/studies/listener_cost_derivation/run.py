"""Listener isolation costs: derivation test and the no-OR branch. Prospective.

Run from the repo root: python org_frontier/studies/listener_cost_derivation/run.py [--quick] [--write] [--procs N]
Hypotheses are fixed in hypotheses.md (commit f60c06df). Builds on tie_family_mixed.
"""
import argparse
import json
import math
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

pyphi.config.PROGRESS_BARS = False
pyphi.config.PARALLEL = False
_G = {}
SYSTEMS = {"S1": (("AND", "AND", "XNOR"), False), "S2": (("XNOR", "XNOR", "XNOR"), False),
           "S3": (("AND", "XNOR", "XNOR"), True), "S4": (("OR3", "AND", "AND"), False)}


def listener_rule(i, name):
    a = 3
    if name == "AND":
        return lambda s: int(s[i] and s[a])
    if name == "OR":
        return lambda s: int(s[i] or s[a])
    if name == "XNOR":
        return lambda s: int(s[i] == s[a])
    if name == "OR3":  # E1 only: reads P1, A, P2
        return lambda s: int(s[0] or s[a] or s[1])
    raise ValueError(name)


def build(names, copy):
    rules, labels = lmr.system("AND", "P1") if copy else lm4.system(3, "AND", "P1")
    rules = list(rules)
    for i, name in enumerate(names):
        rules[4 + i] = listener_rule(i, name)
    n = len(rules)
    net = pyphi.Network(tpm_from_rules(rules, n), cm=cm_from_rules(rules, n), node_labels=labels)
    return pyphi.Subsystem(net, (1,) * n, tuple(range(n))), labels, n


def init(names, copy):
    sub, labels, n = build(names, copy)
    _G.update(sub=sub, labels=labels, n=n, state=new_big_phi.system_intrinsic_information(sub))


def ev(p):
    e = new_big_phi.evaluate_partition(p, _G["sub"], _G["state"])
    return (float(e.normalized_phi), float(e.phi))


def scan(key, procs):
    names, copy = SYSTEMS[key]
    sub, labels, n = build(names, copy)
    plist = list(new_big_phi.system_partitions(tuple(range(n)), node_labels=sub.node_labels))
    t0 = time.time()
    with Pool(procs, initializer=init, initargs=(names, copy)) as pool:
        rows = pool.map(ev, plist, chunksize=64)
    mn = min(r[0] for r in rows)
    tied = [i for i, r in enumerate(rows) if abs(r[0] - mn) < PHI_EPS]
    best = min(tied, key=lambda i: -rows[i][1])
    parts = sorted(sorted(labels[i] for i in q) for q in plist[best].parts)
    singles = sorted(q[0] for q in parts if len(q) == 1)
    return dict(system=key, rules=list(names), copy=copy, n=n, n_partitions=len(rows), seconds=round(time.time() - t0), min_normalized=mn,
                n_at_min=len(tied), chosen_raw_phi=rows[best][1], chosen_parts=parts, singles=singles)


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
    res = {}
    for key in ("S1", "S2", "S4", "S3"):
        r = scan(key, args.procs)
        res[key] = r
        print(f"{key} {'/'.join(r['rules'])} copy={r['copy']} n={r['n']} partitions={r['n_partitions']} {r['seconds']}s min normalized={r['min_normalized']:.9f} at {r['n_at_min']}; "
              f"chosen raw φ={r['chosen_raw_phi']:.9f} parts={r['chosen_parts']}", flush=True)
    want_s = {"S1": ["E1", "E2", "E3"], "S2": ["E1", "E2", "E3"], "S3": ["E1", "E2", "E3", "E4"], "S4": ["E1"]}
    scores = {
        "H1": abs(res["S1"]["chosen_raw_phi"] - 3.0) < 1e-6 and abs(res["S2"]["chosen_raw_phi"] - 3.0) < 1e-6 and abs(res["S3"]["chosen_raw_phi"] - 4.0) < 1e-6,
        "H2": abs(res["S4"]["chosen_raw_phi"] - math.log2(8 / 7)) < 1e-6,
        "H3": all(res[k]["singles"] == v and len(res[k]["chosen_parts"]) == len(v) + 1 for k, v in want_s.items()),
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
