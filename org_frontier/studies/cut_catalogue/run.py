"""Every cut of the complete AND/AND platform triangle, all-ones state, k = 3, 4, 5: the φ of each partition on its own.

Run from the repo root: python org_frontier/studies/cut_catalogue/run.py [--quick] [--write]
Hypotheses are fixed in hypotheses.md. Builds on cut_shapes and platform_triangle.
"""
import argparse
import json
import os
import sys
from collections import Counter
from importlib.metadata import version
from multiprocessing import Pool
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))
os.environ.setdefault("PYPHI_WELCOME_OFF", "true")

import pyphi  # noqa: E402
from pyphi import new_big_phi  # noqa: E402
from org_frontier.classifier.classifier import PHI_EPS, cm_from_rules, tpm_from_rules  # noqa: E402
from org_frontier.studies.platform_triangle import run as pt  # noqa: E402

_G = {}


def build(k):
    rules, labels = pt.system(k, "triangle", "AND", "AND")
    n = len(rules)
    net = pyphi.Network(tpm_from_rules(rules, n), cm=cm_from_rules(rules, n), node_labels=labels)
    sub = pyphi.Subsystem(net, (1,) * n, tuple(range(n)))
    return sub, labels, n


def init(k):
    sub, labels, n = build(k)
    _G.update(sub=sub, labels=labels, n=n, state=new_big_phi.system_intrinsic_information(sub))


def ev(p):
    sia = new_big_phi.evaluate_partition(p, _G["sub"], _G["state"])
    parts = sorted(sorted(_G["labels"][i] for i in q) for q in p.parts)
    parts.sort(key=lambda q: (len(q), q))
    return dict(parts=["".join(q) for q in parts], sizes=sorted(len(q) for q in parts), kind=str(p).split(":")[0], phi=float(sia.phi),
                norm_phi=float(sia.normalized_phi))


def catalogue(k, procs):
    sub, labels, n = build(k)
    parts = list(new_big_phi.system_partitions(tuple(range(n)), node_labels=sub.node_labels))
    with Pool(procs, initializer=init, initargs=(k,)) as pool:
        rows = pool.map(ev, parts, chunksize=8)
    mn = min(r["phi"] for r in rows)
    at_min = [r for r in rows if abs(r["phi"] - mn) < PHI_EPS]
    distinct = sorted({round(r["phi"], 9) for r in rows})
    singles = [r for r in rows if r["sizes"] == [1] * n]
    mnn = min(r["norm_phi"] for r in rows)
    at_norm = [r for r in rows if abs(r["norm_phi"] - mnn) < PHI_EPS]
    chosen = new_big_phi.sia(sub)
    post_hoc = dict(min_norm_phi=mnn, n_at_min_norm=len(at_norm), raw_phi_at_min_norm=sorted({r["phi"] for r in at_norm}),
                    parts_at_min_norm=[r["parts"] for r in at_norm], sia_phi=float(chosen.phi),
                    sia_norm_phi=float(chosen.normalized_phi))
    return dict(k=k, n=n, n_partitions=len(rows), min_phi=mn, post_hoc=post_hoc, n_at_min=len(at_min), at_min=[r["parts"] for r in at_min],
                lowest_distinct=distinct[:6], all_singletons_phi=[r["phi"] for r in singles],
                a_alone=[r for r in rows if len(r["parts"]) == 2 and "A" in r["parts"]],
                rows=rows if k == 3 else None)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--write", action="store_true")
    ap.add_argument("--procs", type=int, default=3)
    args = ap.parse_args()
    init(3)
    singles = [p for p in new_big_phi.system_partitions((0, 1, 2, 3), node_labels=_G["sub"].node_labels) if len(p.parts) == 4]
    phi = float(new_big_phi.evaluate_partition(singles[0], _G["sub"], _G["state"]).phi)
    print(f"C1 k=3 all-singletons partition φ={phi:.6f}: {'PASS' if abs(phi - 12.0) < 1e-6 else 'FAIL'}", flush=True)
    if args.quick:
        return
    res = {}
    for k in (3, 4, 5):
        res[k] = catalogue(k, args.procs)
        r = res[k]
        print(f"k={k} n={r['n']} partitions={r['n_partitions']} min φ={r['min_phi']:.6f} at_min={r['n_at_min']} "
              f"singletons n={len(r['all_singletons_phi'])} raw φ {min(r['all_singletons_phi']):.1f}..{max(r['all_singletons_phi']):.1f} "
              f"lowest distinct={r['lowest_distinct']}", flush=True)
        p = r["post_hoc"]
        print(f"  post hoc: min normalized φ={p['min_norm_phi']:.6f} at {p['n_at_min_norm']} partitions, raw φ there {p['raw_phi_at_min_norm']}, "
              f"sia φ={p['sia_phi']:.6f}", flush=True)
    r3 = res[3]
    d3 = r3["lowest_distinct"]
    scores = {
        "H1": abs(r3["min_phi"] - 12.0) < 1e-6 and r3["n_at_min"] == 1,
        "H2": all(r["all_singletons_phi"] and all(abs(x - k * (k + 1)) < 1e-6 for x in r["all_singletons_phi"]) for k, r in res.items()),
        "H3": all(res[k]["n_at_min"] == 1 for k in (4, 5)),
        "H4": len(d3) > 1 and 12.0 + 1e-6 < d3[1] <= 20.0,
        "H5": all(x["phi"] > 12.0 + 1e-6 for x in r3["a_alone"]) and bool(r3["a_alone"]),
    }
    for h, v in scores.items():
        print(f"{h}: {'SUPPORTED' if v else 'REFUTED'}")
    if args.write:
        out = Path(__file__).with_name("results")
        out.mkdir(exist_ok=True)
        (out / "results.json").write_text(json.dumps(dict(
            pyphi_version=version("pyphi"), phi_eps=PHI_EPS,
            hypotheses={h: "SUPPORTED" if v else "REFUTED" for h, v in scores.items()},
            systems=[res[k] for k in (3, 4, 5)]), indent=1) + "\n")


if __name__ == "__main__":
    main()
