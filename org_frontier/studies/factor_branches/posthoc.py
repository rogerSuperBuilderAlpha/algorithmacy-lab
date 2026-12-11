"""Post-hoc look at the extreme rules (found AFTER the run; not pre-registered).

Run from the repo root: python org_frontier/studies/factor_branches/posthoc.py [--write]
Reads results/results.json only; no PyPhi. For R = 1 rules the predicted second curve is (1 - eps)^n; this
prints measured ratio / (1 - eps)^n for 1-of-4, OR3 and AND3 and checks whether it is the same number for all three.
"""
import argparse
import json
from pathlib import Path

HERE = Path(__file__).parent


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--write", action="store_true")
    args = ap.parse_args()
    d = json.load(open(HERE / "results" / "results.json"))
    rows = {}
    for r in d["detail"]:
        if r["claim"] == "H3":
            rows.setdefault(r["eps"], {})[r["form"]] = r["ratio"] / (1 - r["eps"]) ** r["n"]
    out = []
    for eps in sorted(rows):
        g = rows[eps]
        spread = max(g.values()) - min(g.values())
        out.append(dict(eps=eps, g=g, spread=spread))
        print(f"eps={eps:<4} " + " ".join(f"{k}={v:.6f}" for k, v in sorted(g.items())) + f" spread={spread:.2e}")
    if args.write:
        (HERE / "results" / "posthoc.json").write_text(json.dumps(dict(rows=out), indent=1) + "\n")


if __name__ == "__main__":
    main()
