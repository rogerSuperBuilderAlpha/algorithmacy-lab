"""Do the ring's tied cuts stay the k rotations of one grouping at k = 6 (n = 7)?

Run from the repo root: python org_frontier/studies/ring_k6_ties/run.py [--quick] [--write]
Hypotheses are fixed in hypotheses.md. Reuses ring_ties.run.analyse.
"""
import argparse
import json
import os
import sys
from importlib.metadata import version
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))
os.environ.setdefault("PYPHI_WELCOME_OFF", "true")

from org_frontier.classifier.classifier import PHI_EPS  # noqa: E402
from org_frontier.studies.ring_ties.run import analyse  # noqa: E402


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--write", action="store_true")
    ap.add_argument("--procs", type=int, default=3)
    args = ap.parse_args()
    c = analyse(4, args.procs)
    ok = c["n_partitions"] == 1061 and c["n_tied"] == 8 and abs(c["reported_phi"] - 5.0) < 1e-6
    print(f"C1 k=4 ring AND/AND: {c['n_partitions']} partitions, {c['n_tied']} tied, reported φ={c['reported_phi']:.6f}: "
          f"{'PASS' if ok else 'FAIL'}", flush=True)
    if not ok:
        raise SystemExit("control failed")
    if args.quick:
        return
    r = analyse(6, args.procs)
    print(f"k=6 n={r['n']} partitions={r['n_partitions']} tied={r['n_tied']} rotations={r['n_rotations']} shapes={r['shapes']} "
          f"reported φ={r['reported_phi']:.6f} min_norm={r['min_norm_phi']:.6f} tied φ={sorted(set(round(t['phi'], 9) for t in r['tied']))} "
          f"variants/grouping tied={r['variants_per_grouping']} all={r['variants_all_partitions']} lowest raw={r['lowest_raw_phi']:.1f} "
          f"in tied={r['lowest_in_tied']} lowest cut={' | '.join(r['lowest_raw_parts'])}", flush=True)
    for t in r["tied"]:
        print(f"   order {t['order']:>6}  φ={t['phi']:.6f}  cut pairs={t['cut_pairs']}  {' | '.join(t['parts'])}", flush=True)
    scores = {
        "H1": r["shapes"] == [tuple([1, 1, 5])],
        "H2": r["tied_equals_rotations"] and r["n_rotations"] == 6,
        "H3": r["n_tied"] == 6 and r["variants_per_grouping"] == [1],
        "H4": abs(r["reported_phi"] - 6.0) < 1e-6 and all(abs(t["phi"] - 6.0) < PHI_EPS for t in r["tied"]),
        "H5": abs(r["lowest_raw_phi"] - 2.0) < 1e-6 and not r["lowest_in_tied"],
        "H6": r["min_norm_phi"] < 0.352941,
        "H7": r["variants_all_partitions"] == [13],
    }
    for h, v in scores.items():
        print(f"{h}: {'SUPPORTED' if v else 'REFUTED'}")
    if args.write:
        out = Path(__file__).with_name("results")
        out.mkdir(exist_ok=True)
        (out / "results.json").write_text(json.dumps(dict(
            pyphi_version=version("pyphi"), phi_eps=PHI_EPS,
            hypotheses={h: "SUPPORTED" if v else "REFUTED" for h, v in scores.items()}, system=r), indent=1, default=list) + "\n")


if __name__ == "__main__":
    main()
