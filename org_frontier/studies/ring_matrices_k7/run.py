"""The ring's 13 cut matrices at k = 7 (eight nodes): prediction checked against ring_matrices.

Run from the repo root: python org_frontier/studies/ring_matrices_k7/run.py [--quick] [--write]
Hypotheses are fixed in hypotheses.md. Reuses ring_matrices.run.study.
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
from org_frontier.studies.ring_matrices import run as rm  # noqa: E402


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--write", action="store_true")
    args = ap.parse_args()
    c = rm.study(3)
    ok = c["n_partitions"] == 13 and c["n_tied"] == 2 and abs(c["min_norm_phi"] - 0.625) < 1e-9
    print(f"C1 k=3 ring grouping P1 | P2 | A P3: {c['n_partitions']} partitions, {c['n_tied']} at the lowest normalized φ {c['min_norm_phi']:.6f}: "
          f"{'PASS' if ok else 'FAIL'}", flush=True)
    if not ok:
        raise SystemExit("control failed")
    if args.quick:
        return
    r = rm.study(7)
    n = r["n"]
    by = {round(float(v)): d for v, d in r["post_hoc_by_raw_phi"].items()}
    print(f"k=7 n={n} partitions={r['n_partitions']} distinct matrices={r['n_distinct_matrices']} raw φ values={sorted(by)} "
          f"matrices per raw φ={[by[v]['n_matrices'] for v in sorted(by)]} best pairs={[by[v]['max_pairs'] for v in sorted(by)]}", flush=True)
    print(f"tied={r['n_tied']} min norm={r['min_norm_phi']:.6f} tied raw φ={r['tied_phi']} tied pairs={r['tied_pairs']} k-form={r['tied_kform']} "
          f"next norm={r['next_norm_phi']:.6f} reported cut in tied set={r['reported_in_tied']}", flush=True)
    scores = {
        "H1": r["n_partitions"] == 13 and r["n_distinct_matrices"] == 13,
        "H2": sorted(by) == [4, 5, 6, 7] and [by[v]["n_matrices"] for v in (4, 5, 6, 7)] == [2, 6, 3, 2],
        "H3": [by[v]["max_pairs"] for v in (4, 5, 6, 7)] == [2 * n - 2, 3 * n - 4, 4 * n - 7, 4 * n - 6],
        "H4": r["n_tied"] == 1 and abs(r["min_norm_phi"] - 0.24) < 1e-9 and r["tied_phi"] == [6.0] and r["tied_pairs"] == [25] and r["tied_kform"] == [True],
        "H5": abs((r["next_norm_phi"] or 0) - 0.25) < 1e-9,
        "H6": bool(r["reported_in_tied"]),
    }
    for h, v in scores.items():
        print(f"{h}: {'SUPPORTED' if v else 'REFUTED'}")
    if args.write:
        out = Path(__file__).with_name("results")
        out.mkdir(exist_ok=True)
        (out / "results.json").write_text(json.dumps(dict(
            pyphi_version=version("pyphi"), phi_eps=PHI_EPS,
            hypotheses={h: "SUPPORTED" if v else "REFUTED" for h, v in scores.items()}, system=r), indent=1) + "\n")


if __name__ == "__main__":
    main()
