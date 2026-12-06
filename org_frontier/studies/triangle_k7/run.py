"""Triangle k = 7 (n = 8): prospective test of whole Φ = k(k + 1) and of the halving of the mismatched value.

Run from the repo root: python org_frontier/studies/triangle_k7/run.py [--quick] [--write]
Hypotheses are fixed in hypotheses.md. Only the full-group φ in the one state that is positive at k = 3..6
(all-ones for AND/AND and AND/OR, all-zeros for OR/OR) is computed, because every subset in every state at n = 8 is too slow.
Note: the file that produced results/results.json was deleted by an accident before commit and rewritten with the same
logic from the same hypotheses; the numbers come from the first run (see README).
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

K = 7
JOBS = [(K, "AND", "AND", 1), (K, "OR", "OR", 0), (K, "AND", "OR", 1)]


def full_phi(job):
    k, op, sh, bit = job
    rules, labels = pt.system(k, "triangle", op, sh)
    n = len(rules)
    net = pyphi.Network(tpm_from_rules(rules, n), cm=cm_from_rules(rules, n), node_labels=labels)
    sia = new_big_phi.sia(pyphi.Subsystem(net, (bit,) * n, tuple(range(n))))
    return dict(op=op, shared=sh, k=k, state=[bit] * n, full_phi=float(sia.phi))


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--write", action="store_true")
    ap.add_argument("--procs", type=int, default=3)
    args = ap.parse_args()
    c = full_phi((3, "AND", "AND", 1))
    ok = abs(c["full_phi"] - 12.0) < 1e-6
    print(f"C1 k=3 AND/AND all-ones full-group φ={c['full_phi']:.6f}: {'PASS' if ok else 'FAIL'}", flush=True)
    if not ok:
        raise SystemExit("control failed")
    if args.quick:
        return
    with Pool(args.procs) as pool:
        rows = pool.map(full_phi, JOBS, chunksize=1)
    for r in rows:
        print(f"{r['op']} {r['shared']} k7 state={''.join(map(str, r['state']))} full-group φ={r['full_phi']:.6f}", flush=True)
    g = {(r["op"], r["shared"]): r["full_phi"] for r in rows}
    scores = {
        "H1": abs(g[("AND", "AND")] - 56.0) < 1e-6,
        "H2": abs(g[("OR", "OR")] - 56.0) < 1e-6,
        "H3": 0.0112 < g[("AND", "OR")] < 0.0114,
        "H4": 0.011290 < g[("AND", "OR")] <= 0.011340,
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
