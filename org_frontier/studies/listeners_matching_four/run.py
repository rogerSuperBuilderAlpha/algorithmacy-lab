"""A fourth own-rule listener on the matching-rule triangle (k = 3, AND/AND), whole-system φ in the all-ones state.

Run from the repo root: python org_frontier/studies/listeners_matching_four/run.py [--quick] [--write]
Hypotheses are fixed in hypotheses.md. Builds on listeners_matching_own_rule.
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
from org_frontier.studies.platform_triangle import run as pt  # noqa: E402

pyphi.config.PROGRESS_BARS = False
pyphi.config.PARALLEL = False
K = 3
LOG = math.log2(4 / 3)


def system(m, lrule, place="P1"):
    """k = 3 AND/AND triangle plus m listeners (m <= 3: Ei on Pi). m = 4 adds E4 on P1 or on A. Pi reads every listener of Pi."""
    on = list(range(min(m, K))) + ([0 if place == "P1" else K] if m == 4 else [])
    labels = ("P1", "P2", "P3", "A") + tuple(f"E{i + 1}" for i in range(len(on)))
    a = K
    rules = []
    for i in range(K):
        reads = [a] + [j for j in range(K) if j != i] + [K + 1 + e for e, tgt in enumerate(on) if tgt == i]
        rules.append((lambda r: lambda s: pt.OPS["AND"]([s[x] for x in r]))(reads))
    rules.append(lambda s: pt.SH["AND"]([s[x] for x in range(K)]))
    for e, tgt in enumerate(on):
        rules.append((lambda t: lambda s: pt.OPS[lrule]([s[t], s[a]]))(tgt))
    return rules, labels


def whole_phi_all_ones(args):
    m, lrule, place = args
    rules, labels = system(m, lrule, place)
    n = len(rules)
    net = pyphi.Network(tpm_from_rules(rules, n), cm=cm_from_rules(rules, n), node_labels=labels)
    sub = pyphi.Subsystem(net, (1,) * n, tuple(range(n)))
    r = new_big_phi.sia(sub)
    return dict(m=m, listener_rule=lrule, place=place, n=n, whole_phi_all_ones=float(r.phi))


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--write", action="store_true")
    args = ap.parse_args()
    c = whole_phi_all_ones((2, "AND", "P1"))
    if abs(c["whole_phi_all_ones"] - 2.0) > 1e-9:
        raise SystemExit(f"control failed: m=2 AND-rule all-ones whole φ {c['whole_phi_all_ones']}")
    print("C1 m=2 AND-rule listeners, all-ones whole φ is 2.0: PASS", flush=True)
    if args.quick:
        return
    jobs = [(4, "AND", "P1"), (4, "OR", "P1"), (4, "AND", "A"), (4, "OR", "A")]
    with Pool(4) as pool:
        rows = pool.map(whole_phi_all_ones, jobs, chunksize=1)
    for r in rows:
        print(f"m=4 place={r['place']:<2} listener rule={r['listener_rule']:<3} n={r['n']} whole φ (all ones) = {r['whole_phi_all_ones']:.6f}", flush=True)
    g = {(r["place"], r["listener_rule"]): r["whole_phi_all_ones"] for r in rows}
    scores = {
        "H1": abs(g[("P1", "AND")] - 4.0) < 1e-6,
        "H2": abs(g[("P1", "OR")] - 4 * LOG) < 1e-6,
        "H3": abs(g[("A", "AND")] - 4.0) < 1e-6 and abs(g[("A", "OR")] - (3 * LOG + 1)) < 1e-6,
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
