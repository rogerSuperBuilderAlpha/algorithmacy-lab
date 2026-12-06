"""Does a reader remove the zero of the A-placed fourth listener? Whole φ (all-ones state), eight nodes.

Run from the repo root: python org_frontier/studies/listeners_matching_reader/run.py [--quick] [--write]
Hypotheses are fixed in hypotheses.md. Builds on listeners_matching_four.
"""
import argparse
import json
import math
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
from org_frontier.studies.listeners_matching_four import run as lm4  # noqa: E402
from org_frontier.studies.platform_triangle import run as pt  # noqa: E402

pyphi.config.PROGRESS_BARS = False
pyphi.config.PARALLEL = False
K = 3
LOG = math.log2(4 / 3)
E4 = 7  # node index of the fourth listener (P1 P2 P3 A E1 E2 E3 E4)


def system(lrule, reader):
    """lm4 placement-A system (E4' = A) where `reader` ('P1' or 'A') also reads E4."""
    rules, labels = lm4.system(4, lrule, "A")
    rules = list(rules)
    if reader == "P1":
        rules[0] = lambda s: pt.OPS["AND"]([s[3], s[1], s[2], s[4], s[E4]])
    else:
        rules[3] = lambda s: pt.SH["AND"]([s[0], s[1], s[2], s[E4]])
    return rules, labels


def whole_phi_all_ones(args):
    lrule, reader = args
    rules, labels = system(lrule, reader)
    n = len(rules)
    net = pyphi.Network(tpm_from_rules(rules, n), cm=cm_from_rules(rules, n), node_labels=labels)
    r = new_big_phi.sia(pyphi.Subsystem(net, (1,) * n, tuple(range(n))))
    return dict(listener_rule=lrule, reader=reader, n=n, whole_phi_all_ones=float(r.phi))


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--write", action="store_true")
    args = ap.parse_args()
    c = lm4.whole_phi_all_ones((2, "AND", "P1"))
    if abs(c["whole_phi_all_ones"] - 2.0) > 1e-9:
        raise SystemExit(f"control failed: m=2 AND-rule all-ones whole φ {c['whole_phi_all_ones']}")
    print("C1 m=2 AND-rule listeners, all-ones whole φ is 2.0: PASS", flush=True)
    if args.quick:
        return
    jobs = [(lr, rd) for rd in ("P1", "A") for lr in ("AND", "OR")]
    with Pool(4) as pool:
        rows = pool.map(whole_phi_all_ones, jobs, chunksize=1)
    for r in rows:
        print(f"reader={r['reader']:<2} E1..E3 rule={r['listener_rule']:<3} n={r['n']} whole φ (all ones) = {r['whole_phi_all_ones']:.6f}", flush=True)
    g = {(r["reader"], r["listener_rule"]): r["whole_phi_all_ones"] for r in rows}
    scores = {
        "H1": all(v > PHI_EPS for v in g.values()),
        "H2": abs(g[("P1", "AND")] - 4.0) < 1e-6,
        "H3": abs(g[("P1", "OR")] - (3 * LOG + 1)) < 1e-6,
        "H4": all(abs(g[("A", lr)] - g[("P1", lr)]) < 1e-6 for lr in ("AND", "OR")) and abs(g[("A", "AND")] - 4.0) < 1e-6
              and abs(g[("A", "OR")] - (3 * LOG + 1)) < 1e-6,
    }
    for h, v in scores.items():
        print(f"{h}: {'SUPPORTED' if v else 'REFUTED'}")
    if args.write:
        out = Path(__file__).with_name("results")
        out.mkdir(exist_ok=True)
        (out / "results.json").write_text(json.dumps(dict(
            pyphi_version=version("pyphi"), phi_eps=PHI_EPS,
            hypotheses={h: "SUPPORTED" if v else "REFUTED" for h, v in scores.items()}, rows=rows), indent=1) + "\n")


if __name__ == "__main__":
    main()
