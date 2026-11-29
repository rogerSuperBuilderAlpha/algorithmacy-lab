"""Post-hoc (not pre-registered, written after H5 failed): which state sets whole Phi at the bracket ends, and how large is it next to the all-on state?

Run from the repo root: python org_frontier/studies/weighted_state_step/posthoc.py --write
"""
import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))

from org_frontier.studies.weighted_state_step.run import Q, W, whole_mip, state_phi  # noqa: E402

HERE = Path(__file__).parent


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--write", action="store_true")
    args = ap.parse_args()
    R = json.loads((HERE / "results" / "results.json").read_text())["cases"]
    out = {}
    for c in ("G1", "G2", "G3"):
        eta = R[c]["eta"]
        rows = []
        for eps in R[c]["bracket"]:
            w = whole_mip(W, Q, eta, eps)
            a = state_phi(eta, eps, (1, 1, 1, 1, 1))[0]
            rows.append(dict(eps=eps, whole=w[0], whole_state="".join(map(str, w[3])), all_on_state=a))
            print(c, "eta", eta, "eps %.7f" % eps, "whole %.6f set by state %s; all-on state %.6f" % (w[0], rows[-1]["whole_state"], a))
        out[c] = rows
    if args.write:
        (HERE / "results" / "posthoc.json").write_text(json.dumps(out, indent=1) + "\n")


if __name__ == "__main__":
    main()
