"""Triangle k = 6 (n = 7): prospective test of whole Φ = k(k + 1) and of the halving of the mismatched value.

Run from the repo root: python org_frontier/studies/triangle_k6/run.py [--quick] [--write]
Hypotheses are fixed in hypotheses.md. Builds on platform_triangle and triangle_k5.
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

from org_frontier.classifier.classifier import PHI_EPS  # noqa: E402
from org_frontier.studies.mutual_core import run as mc  # noqa: E402
from org_frontier.studies.platform_triangle import run as pt  # noqa: E402

PAIRS = [("AND", "AND"), ("OR", "OR"), ("AND", "OR")]
K = 6


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--write", action="store_true")
    ap.add_argument("--procs", type=int, default=3)
    args = ap.parse_args()
    c = pt.job((3, "triangle", "AND", "AND"))
    if abs(c["whole_phi"] - 12.0) > 1e-6:
        raise SystemExit(f"control failed: k=3 AND/AND whole Φ {c['whole_phi']}")
    print("C1 k=3 complete AND/AND whole Φ=12.000000: PASS", flush=True)
    if args.quick:
        return QUICK_HOOK(args)
    with Pool(args.procs) as pool:
        rows = pool.map(pt.job, [(K, "triangle", o, s) for o, s in PAIRS], chunksize=1)
    for x in rows:
        mc.show(x)
    g = {(x["op"], x["shared"]): x for x in rows}
    and_and, or_or, mism = g[("AND", "AND")], g[("OR", "OR")], g[("AND", "OR")]
    scores = {
        "H1": abs(and_and["whole_phi"] - 42.0) < 1e-6,
        "H2": abs(or_or["whole_phi"] - 42.0) < 1e-6,
        "H3": and_and["full_bound"] and or_or["full_bound"],
        "H4": 0.0215 < mism["whole_phi"] < 0.0235,
        "H5": 0.022533 < mism["whole_phi"] <= 0.022902,
        "H6": abs(mism["top"] - 30.0) < 1e-6 and "P1P2P3P4P5P6" in mism["pooled_ties"],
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


def quick(args):
    """CI subset: AND/OR k = 6, all-ones state, the six platforms P1..P6 (top φ 30.0). The full-group values
    (42.0 and 0.022720) are in results.json; recomputing them takes minutes."""
    import pyphi
    from pyphi import new_big_phi
    from org_frontier.classifier.classifier import cm_from_rules, tpm_from_rules
    rules, labels = pt.system(K, "triangle", "AND", "OR")
    n = len(rules)
    net = pyphi.Network(tpm_from_rules(rules, n), cm=cm_from_rules(rules, n), node_labels=labels)
    phi = float(new_big_phi.sia(pyphi.Subsystem(net, (1,) * n, tuple(range(K)))).phi)
    print(f"AND OR k6 all-ones P1..P6 φ={phi:.6f}", flush=True)


QUICK_HOOK = quick


if __name__ == "__main__":
    main()
