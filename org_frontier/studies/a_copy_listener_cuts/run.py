"""Which cut decides the whole φ when the A-copying listener is added? Descriptive all-partition scan.

Run from the repo root: python org_frontier/studies/a_copy_listener_cuts/run.py [--quick] [--write] [--procs N]
Hypotheses are fixed in hypotheses.md (commit 5de3b644). Builds on listeners_matching_four and listeners_matching_reader.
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

pyphi.config.PROGRESS_BARS = False
pyphi.config.PARALLEL = False
_G = {}


def build(rule, copy):
    rules, labels = lmr.system(rule, "P1") if copy else lm4.system(3, rule, "P1")
    n = len(rules)
    net = pyphi.Network(tpm_from_rules(rules, n), cm=cm_from_rules(rules, n), node_labels=labels)
    return pyphi.Subsystem(net, (1,) * n, tuple(range(n))), labels, n


def init(rule, copy):
    sub, labels, n = build(rule, copy)
    _G.update(sub=sub, labels=labels, n=n, state=new_big_phi.system_intrinsic_information(sub))


def ev(p):
    e = new_big_phi.evaluate_partition(p, _G["sub"], _G["state"])
    return (float(e.normalized_phi), float(e.phi), float(e.cause.phi), float(e.effect.phi))


def describe(p, labels, n):
    cm = p.cut_matrix(n)
    links = [f"{labels[i]}>{labels[j]}" for i in range(n) for j in range(n) if cm[i, j]]
    parts = sorted(sorted(labels[i] for i in q) for q in p.parts)
    return parts, links


def scan(rule, copy, procs):
    sub, labels, n = build(rule, copy)
    plist = list(new_big_phi.system_partitions(tuple(range(n)), node_labels=sub.node_labels))
    t0 = time.time()
    with Pool(procs, initializer=init, initargs=(rule, copy)) as pool:
        rows = pool.map(ev, plist, chunksize=64)
    mn = min(r[0] for r in rows)
    tied = [i for i, r in enumerate(rows) if abs(r[0] - mn) < PHI_EPS]
    best = min(tied, key=lambda i: -rows[i][1])
    parts, links = describe(plist[best], labels, n)
    return dict(rule=rule, copy=copy, n=n, n_partitions=len(rows), seconds=round(time.time() - t0), min_normalized=mn, n_at_min=len(tied),
                raw_phis_at_min=sorted({round(rows[i][1], 9) for i in tied}), chosen_raw_phi=rows[best][1], chosen_cause=rows[best][2],
                chosen_effect=rows[best][3], chosen_parts=parts, chosen_cut_links=links,
                chosen_touches_E4="E4" in "".join(links), n_distinct_cuts_with_E4_at_min=sum(
                    any("E4" in l for l in describe(plist[i], labels, n)[1]) for i in tied))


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
    for copy in (False, True):
        for rule in ("AND", "OR"):
            r = scan(rule, copy, args.procs)
            res.append(r)
            print(f"{rule} copy={copy} n={r['n']} partitions={r['n_partitions']} {r['seconds']}s min normalized={r['min_normalized']:.9f} at {r['n_at_min']} partitions, "
                  f"raw φ values there={r['raw_phis_at_min']}; chosen raw φ={r['chosen_raw_phi']:.9f} cause={r['chosen_cause']:.9f} effect={r['chosen_effect']:.9f}", flush=True)
            print(f"   chosen parts={r['chosen_parts']} cut links={r['chosen_cut_links']}", flush=True)
    g = {(r["copy"], r["rule"]): r for r in res}
    LOG = 0.4150374992788438
    scores = {
        "H1": abs(g[(False, "AND")]["chosen_raw_phi"] - 3.0) < 1e-6 and abs(g[(False, "OR")]["chosen_raw_phi"] - 3 * LOG) < 1e-6
        and abs(g[(True, "AND")]["chosen_raw_phi"] - 4.0) < 1e-6 and abs(g[(True, "OR")]["chosen_raw_phi"] - 3 * LOG) < 1e-6,
        "H2": not g[(True, "OR")]["chosen_touches_E4"],
        "H3": g[(True, "AND")]["chosen_touches_E4"],
        "H4": all(r["n_at_min"] > 1 for r in res),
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
