"""Minimum-cut shapes of the AND/AND ring and complete wirings, k = 3..6, all-ones state.

Run from the repo root: python org_frontier/studies/cut_shapes/run.py [--quick] [--write]
Hypotheses are fixed in hypotheses.md. Builds on platform_triangle. One exact computation per system.
"""
import argparse
import json
import os
import sys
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

SYSTEMS = [(w, k) for w in ("ring", "triangle") for k in (3, 4, 5, 6)]


def cut(args):
    w, k = args
    rules, labels = pt.system(k, w, "AND", "AND")
    n = len(rules)
    net = pyphi.Network(tpm_from_rules(rules, n), cm=cm_from_rules(rules, n), node_labels=labels)
    sia = new_big_phi.sia(pyphi.Subsystem(net, (1,) * n, tuple(range(n))))
    parts = sorted(sorted(labels[i] for i in p) for p in sia.partition.parts)
    parts.sort(key=lambda p: (len(p), p))
    return dict(wiring="complete" if w == "triangle" else w, k=k, phi=float(sia.phi), n_parts=len(parts),
                parts=["".join(p) for p in parts], single_nodes=["".join(p) for p in parts if len(p) == 1])


def show(r):
    print(f"{r['wiring']:<8} k={r['k']} φ={r['phi']:.6f} parts={r['n_parts']} {' | '.join(r['parts'])}", flush=True)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--write", action="store_true")
    ap.add_argument("--procs", type=int, default=4)
    args = ap.parse_args()
    for w, k, want in (("ring", 3, 5.0), ("ring", 4, 5.0)):
        r = cut((w, k))
        if abs(r["phi"] - want) > 1e-6:
            raise SystemExit(f"control failed: {w} k={k} φ {r['phi']}")
    print("C1 ring k=3 and k=4 full-group φ are 5.0 and 5.0: PASS", flush=True)
    if args.quick:
        show(cut(("ring", 5)))
        return
    with Pool(args.procs) as pool:
        rows = pool.map(cut, SYSTEMS, chunksize=1)
    for r in rows:
        show(r)
    g = {(r["wiring"], r["k"]): r for r in rows}
    shape3 = lambda r: r["n_parts"] == 3 and len(r["single_nodes"]) == 2
    scores = {
        "H1": g[("ring", 5)]["n_parts"] == 3,
        "H2": g[("ring", 6)]["n_parts"] == 3,
        "H3": shape3(g[("ring", 5)]) and shape3(g[("ring", 6)]),
        "H4": all(g[("complete", k)]["n_parts"] == 2 and len(g[("complete", k)]["single_nodes"]) >= 1 for k in (3, 4, 5, 6)),
        "H5": all(any(s.startswith("P") for s in g[("complete", k)]["single_nodes"]) for k in (3, 4, 5, 6)),
    }
    for h, v in scores.items():
        print(f"{h}: {'SUPPORTED' if v else 'REFUTED'}")
    if args.write:
        out = Path(__file__).with_name("results")
        out.mkdir(exist_ok=True)
        (out / "results.json").write_text(json.dumps(dict(
            pyphi_version=version("pyphi"), phi_eps=PHI_EPS,
            hypotheses={h: "SUPPORTED" if v else "REFUTED" for h, v in scores.items()},
            rows=rows), indent=1) + "\n")


if __name__ == "__main__":
    main()
