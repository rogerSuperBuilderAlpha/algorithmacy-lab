"""Triangle k = 5: prospective test of whole Φ = k(k + 1) for the complete wiring.

Run from the repo root: python org_frontier/studies/triangle_k5/run.py [--quick] [--write]
Hypotheses are fixed in hypotheses.md. Builds on platform_triangle.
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

PAIRS5 = [("AND", "AND"), ("OR", "OR"), ("AND", "OR"), ("OR", "AND"), ("OR", "XOR")]
QUICK = [("triangle", "AND", "AND")]


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--write", action="store_true")
    ap.add_argument("--procs", type=int, default=3)
    args = ap.parse_args()
    c = pt.job((4, "triangle", "AND", "AND"))
    if abs(c["whole_phi"] - 20.0) > 1e-6:
        raise SystemExit(f"control failed: k=4 AND/AND whole Φ {c['whole_phi']}")
    print("C1 k=4 complete AND/AND whole Φ=20.000000: PASS")
    systems = QUICK if args.quick else [(w, o, s) for w in ("triangle", "ring") for o, s in PAIRS5]
    with Pool(args.procs) as pool:
        rows = pool.map(pt.job, [(5, w, o, s) for w, o, s in systems], chunksize=1)
    for x in rows:
        mc.show(x)
    if args.quick:
        return
    g = {(x["wiring"], x["op"], x["shared"]): x for x in rows}
    t = lambda o, s: g[("triangle", o, s)]
    scores = {
        "H1": abs(t("AND", "AND")["whole_phi"] - 30.0) < 1e-6,
        "H2": abs(t("OR", "OR")["whole_phi"] - 30.0) < 1e-6,
        "H3": t("AND", "AND")["full_bound"] and t("OR", "OR")["full_bound"],
        "H4": abs(g[("ring", "AND", "AND")]["whole_phi"] - 5.0) < 1e-6,
        "H5": 1e-6 < t("AND", "OR")["whole_phi"] < 0.093109 - 1e-6,
        "H6": t("OR", "XOR")["whole_phi"] <= 1.0 + 1e-6,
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
