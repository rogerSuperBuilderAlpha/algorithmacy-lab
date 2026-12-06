"""Normalized-φ ties outside AND/AND: complete OR/OR (all-zeros), complete AND/OR (all-ones), ring AND/AND (all-ones), k = 3, 4, 5.

Run from the repo root: python org_frontier/studies/cut_ties/run.py [--quick] [--write]
Hypotheses are fixed in hypotheses.md. Builds on cut_catalogue and platform_triangle.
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

SYSTEMS = [("complete", "OR", "OR", 0), ("complete", "AND", "OR", 1), ("ring", "AND", "AND", 1)]
_G = {}


def build(k, wiring, op, sh, bit):
    rules, labels = pt.system(k, "triangle" if wiring == "complete" else "ring", op, sh)
    n = len(rules)
    net = pyphi.Network(tpm_from_rules(rules, n), cm=cm_from_rules(rules, n), node_labels=labels)
    return pyphi.Subsystem(net, (bit,) * n, tuple(range(n))), labels, n


def init(k, wiring, op, sh, bit):
    sub, labels, n = build(k, wiring, op, sh, bit)
    _G.update(sub=sub, labels=labels, state=new_big_phi.system_intrinsic_information(sub))


def ev(p):
    e = new_big_phi.evaluate_partition(p, _G["sub"], _G["state"])
    parts = sorted(sorted(_G["labels"][i] for i in q) for q in p.parts)
    parts.sort(key=lambda q: (len(q), q))
    return dict(parts=["".join(q) for q in parts], phi=float(e.phi), norm_phi=float(e.normalized_phi))


def catalogue(k, wiring, op, sh, bit, procs):
    sub, labels, n = build(k, wiring, op, sh, bit)
    parts = list(new_big_phi.system_partitions(tuple(range(n)), node_labels=sub.node_labels))
    with Pool(procs, initializer=init, initargs=(k, wiring, op, sh, bit)) as pool:
        rows = pool.map(ev, parts, chunksize=8)
    mnn = min(r["norm_phi"] for r in rows)
    at = [r for r in rows if abs(r["norm_phi"] - mnn) < PHI_EPS]
    chosen = new_big_phi.sia(sub)
    low = min(rows, key=lambda r: r["phi"])
    return dict(wiring=wiring, op=op, shared=sh, k=k, n=n, state=bit, n_partitions=len(rows), min_norm_phi=mnn,
                n_at_min_norm=len(at), n_distinct_norm=len({round(r["norm_phi"], 9) for r in rows}),
                max_raw_at_min_norm=max(r["phi"] for r in at), lowest_raw_phi=low["phi"], lowest_raw_parts=low["parts"],
                sia_phi=float(chosen.phi), sia_norm_phi=float(chosen.normalized_phi),
                sia_parts=sorted("".join(sorted(sub.node_labels[i] for i in q)) for q in chosen.partition.parts))


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--write", action="store_true")
    ap.add_argument("--procs", type=int, default=3)
    args = ap.parse_args()
    c = catalogue(3, "complete", "AND", "AND", 1, args.procs)
    ok = c["n_partitions"] == 150 and c["n_at_min_norm"] == 150 and abs(c["sia_phi"] - 12.0) < 1e-6
    print(f"C1 k=3 complete AND/AND: {c['n_at_min_norm']} of {c['n_partitions']} partitions tie, reported φ={c['sia_phi']:.6f}: "
          f"{'PASS' if ok else 'FAIL'}", flush=True)
    if not ok:
        raise SystemExit("control failed")
    if args.quick:
        return
    res = []
    for wiring, op, sh, bit in SYSTEMS:
        for k in (3, 4, 5):
            r = catalogue(k, wiring, op, sh, bit, args.procs)
            res.append(r)
            print(f"{wiring:<8} {op}/{sh} k={k} partitions={r['n_partitions']} at_min_norm={r['n_at_min_norm']} distinct_norm="
                  f"{r['n_distinct_norm']} min_norm={r['min_norm_phi']:.6f} reported φ={r['sia_phi']:.6f} lowest raw φ={r['lowest_raw_phi']:.6f}",
                  flush=True)
    g = {(r["wiring"], r["op"], r["shared"], r["k"]): r for r in res}
    scores = {
        "H1": all(g[("complete", "OR", "OR", k)]["n_at_min_norm"] == g[("complete", "OR", "OR", k)]["n_partitions"]
                  and abs(g[("complete", "OR", "OR", k)]["sia_phi"] - k * (k + 1)) < 1e-6 for k in (3, 4, 5)),
        "H2": all(g[("complete", "AND", "OR", k)]["n_at_min_norm"] < g[("complete", "AND", "OR", k)]["n_partitions"] for k in (3, 4, 5)),
        "H3": all(g[("ring", "AND", "AND", k)]["n_at_min_norm"] < g[("ring", "AND", "AND", k)]["n_partitions"] for k in (3, 4, 5)),
        "H4": all(abs(r["sia_phi"] - r["max_raw_at_min_norm"]) < 1e-6 for r in res),
        "H5": abs(g[("ring", "AND", "AND", 3)]["sia_phi"] - 5.0) < 1e-6 and g[("ring", "AND", "AND", 3)]["lowest_raw_phi"] < 5.0 - 1e-6,
    }
    for h, v in scores.items():
        print(f"{h}: {'SUPPORTED' if v else 'REFUTED'}")
    if args.write:
        out = Path(__file__).with_name("results")
        out.mkdir(exist_ok=True)
        (out / "results.json").write_text(json.dumps(dict(
            pyphi_version=version("pyphi"), phi_eps=PHI_EPS,
            hypotheses={h: "SUPPORTED" if v else "REFUTED" for h, v in scores.items()}, systems=res), indent=1) + "\n")


if __name__ == "__main__":
    main()
