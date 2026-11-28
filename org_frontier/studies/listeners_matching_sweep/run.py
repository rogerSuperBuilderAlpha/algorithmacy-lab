"""Eight-node state sweep for the four-listener case (second listener on P1): whole φ in every reachable state.

Run from the repo root: python org_frontier/studies/listeners_matching_sweep/run.py [--quick] [--write] [--procs N]
Hypotheses are fixed in hypotheses.md. Builds on listeners_matching_four.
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

from foundations.proxy_audit.exact_phi import reachable_states  # noqa: E402
from org_frontier.classifier.classifier import PHI_EPS, cm_from_rules, tpm_from_rules  # noqa: E402
from org_frontier.studies.listeners_matching_four import run as lm4  # noqa: E402

pyphi.config.PROGRESS_BARS = False
pyphi.config.PARALLEL = False


def states(lrule):
    rules, _ = lm4.system(4, lrule, "P1")
    n = len(rules)
    return [tuple((i >> b) & 1 for b in range(n)) for i in reachable_states(tpm_from_rules(rules, n), n)]


def job(args):
    lrule, state = args
    rules, labels = lm4.system(4, lrule, "P1")
    n = len(rules)
    net = pyphi.Network(tpm_from_rules(rules, n), cm=cm_from_rules(rules, n), node_labels=labels)
    r = new_big_phi.sia(pyphi.Subsystem(net, state, tuple(range(n))))
    return dict(listener_rule=lrule, state="".join(map(str, state)), whole_phi=float(r.phi))


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--write", action="store_true")
    ap.add_argument("--procs", type=int, default=4)
    args = ap.parse_args()
    c = lm4.whole_phi_all_ones((2, "AND", "P1"))
    if abs(c["whole_phi_all_ones"] - 2.0) > 1e-9:
        raise SystemExit(f"control failed: m=2 AND-rule all-ones whole φ {c['whole_phi_all_ones']}")
    print("C1 m=2 AND-rule listeners, all-ones whole φ is 2.0: PASS", flush=True)
    if args.quick:
        return
    jobs = []
    for lr in ("AND", "OR"):
        ss = states(lr)
        ss.sort(key=lambda s: -sum(s))  # all-ones first
        jobs += [(lr, s) for s in ss]
    rows = []
    with Pool(args.procs) as pool:
        for r in pool.imap_unordered(job, jobs, chunksize=1):
            rows.append(r)
            print(f"rule={r['listener_rule']:<3} state={r['state']} whole φ = {r['whole_phi']:.6f}", flush=True)
    summary = {}
    for lr in ("AND", "OR"):
        rr = [r for r in rows if r["listener_rule"] == lr]
        mx = max(r["whole_phi"] for r in rr)
        summary[lr] = dict(n_states=len(rr), max_phi=mx, n_positive=sum(r["whole_phi"] > PHI_EPS for r in rr),
                           at_max=sorted(r["state"] for r in rr if abs(r["whole_phi"] - mx) < 1e-6),
                           all_ones=[r["whole_phi"] for r in rr if set(r["state"]) == {"1"}][0])
        print(lr, summary[lr], flush=True)
    scores = {
        "H1": all("1" * 8 in s["at_max"] and abs(s["max_phi"] - s["all_ones"]) < 1e-6 for s in summary.values())
              and abs(summary["AND"]["all_ones"] - 4.0) < 1e-6 and abs(summary["OR"]["all_ones"] - 1.660150) < 1e-6,
        "H2": all(s["n_positive"] == 1 and s["all_ones"] > PHI_EPS for s in summary.values()),
    }
    for h, v in scores.items():
        print(f"{h}: {'SUPPORTED' if v else 'REFUTED'}")
    if args.write:
        out = Path(__file__).with_name("results")
        out.mkdir(exist_ok=True)
        (out / "results.json").write_text(json.dumps(dict(
            pyphi_version=version("pyphi"), phi_eps=PHI_EPS, summary=summary,
            hypotheses={h: "SUPPORTED" if v else "REFUTED" for h, v in scores.items()}, rows=sorted(rows, key=lambda r: (r["listener_rule"], r["state"]))), indent=1) + "\n")


if __name__ == "__main__":
    main()
