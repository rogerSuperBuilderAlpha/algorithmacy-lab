"""Is k(k + 1) the number of ordered node pairs? Raw φ against the cut-matrix count, matching-rule complete triangle, k = 2..6.

Run from the repo root: python org_frontier/studies/pairs_cut/run.py [--quick] [--write]
Hypotheses are fixed in hypotheses.md. Reuses per-partition scoring from cut_ties.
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

from pyphi import new_big_phi  # noqa: E402
from org_frontier.classifier.classifier import PHI_EPS  # noqa: E402
from org_frontier.studies.cut_ties import run as ct  # noqa: E402

SYSTEMS = [("AND", "AND", 1), ("OR", "OR", 0)]


def ev(p):
    N = len(ct._G["labels"])
    r = ct.ev(p)
    r["pairs"] = int(p.cut_matrix(N).sum())
    return r


def study(k, op, sh, bit, procs):
    sub, labels, n = ct.build(k, "complete", op, sh, bit)
    plist = list(new_big_phi.system_partitions(tuple(range(n)), node_labels=sub.node_labels))
    with Pool(procs, initializer=ct.init, initargs=(k, "complete", op, sh, bit)) as pool:
        rows = pool.map(ev, plist, chunksize=8)
    chosen = new_big_phi.sia(sub)
    rep_pairs = int(chosen.partition.cut_matrix(n).sum())
    mx = max(r["pairs"] for r in rows)
    at_max = [r for r in rows if r["pairs"] == mx]
    return dict(
        op=op, shared=sh, k=k, n=n, state=bit, n_partitions=len(rows),
        n_identity=sum(1 for r in rows if abs(r["phi"] - r["pairs"]) < PHI_EPS),
        max_pairs=mx, min_pairs=min(r["pairs"] for r in rows), n_at_max=len(at_max),
        at_max_all_alone=all(len(r["parts"]) == n for r in at_max),
        reported_phi=float(chosen.phi), reported_pairs=rep_pairs, reported_n_parts=len(chosen.partition.parts),
        reported_norm_phi=float(chosen.normalized_phi),
    )


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--write", action="store_true")
    ap.add_argument("--procs", type=int, default=6)
    args = ap.parse_args()
    c = study(3, "AND", "AND", 1, args.procs)
    ok = c["n_partitions"] == 150 and c["n_identity"] == 150 and abs(c["reported_phi"] - 12.0) < 1e-6
    print(f"C1 k=3 complete AND/AND: {c['n_identity']} of {c['n_partitions']} partitions have raw φ = cut count, reported φ={c['reported_phi']:.6f}: "
          f"{'PASS' if ok else 'FAIL'}", flush=True)
    if not ok:
        raise SystemExit("control failed")
    if args.quick:
        return
    res = []
    for op, sh, bit in SYSTEMS:
        for k in (2, 3, 4, 5, 6):
            r = study(k, op, sh, bit, args.procs)
            res.append(r)
            print(f"{op}/{sh} k={k} n={r['n']} partitions={r['n_partitions']} identity={r['n_identity']} max pairs={r['max_pairs']} "
                  f"min pairs={r['min_pairs']} at_max={r['n_at_max']} all alone={r['at_max_all_alone']} reported φ={r['reported_phi']:.6f} "
                  f"reported pairs={r['reported_pairs']} reported parts={r['reported_n_parts']}", flush=True)
    scores = {
        "H1": all(r["n_identity"] == r["n_partitions"] for r in res),
        "H2": all(r["max_pairs"] == r["k"] * (r["k"] + 1) and abs(r["reported_phi"] - r["max_pairs"]) < 1e-6 for r in res),
        "H3": all(r["n_at_max"] == 1 and r["at_max_all_alone"] for r in res),
        "H4": all(r["reported_n_parts"] == r["n"] for r in res),
        "H5": all(r["min_pairs"] == r["k"] for r in res),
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
