"""Ring at k = 6 (n = 7): whole Φ over every reachable state, predicted ahead of time.

Run from the repo root: python org_frontier/studies/ring_k6/run.py [--quick] [--write]
Hypotheses are fixed in hypotheses.md. Builds on platform_triangle and triangle_k5. Only the full-group φ is
computed per state (no subset φ).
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
from org_frontier.studies.platform_triangle import run as pt  # noqa: E402

PAIRS = [("AND", "AND"), ("OR", "OR")]
K = 6


def build(k, op, sh):
    rules, labels = pt.system(k, "ring", op, sh)
    n = len(rules)
    tpm = tpm_from_rules(rules, n)
    return n, tpm, pyphi.Network(tpm, cm=cm_from_rules(rules, n), node_labels=labels)


def full_phi(args):
    k, op, sh, state = args
    n, _, net = build(k, op, sh)
    return float(new_big_phi.sia(pyphi.Subsystem(net, tuple(state), tuple(range(n)))).phi)


def states_of(k, op, sh):
    n, tpm, _ = build(k, op, sh)
    return [tuple((i >> b) & 1 for b in range(n)) for i in reachable_states(tpm, n)]


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--write", action="store_true")
    ap.add_argument("--procs", type=int, default=5)
    args = ap.parse_args()
    c = full_phi((3, "AND", "AND", (1, 1, 1, 1)))
    if abs(c - 5.0) > 1e-6:
        raise SystemExit(f"control failed: k=3 AND/AND ring all-ones φ {c}")
    print("C1 k=3 ring AND/AND all-ones full-group φ=5.000000: PASS", flush=True)
    if args.quick:
        print(f"AND AND ring6 all-ones full-group φ={full_phi((K, 'AND', 'AND', (1,) * 7)):.6f}", flush=True)
        return
    jobs = [(K, o, s, st) for o, s in PAIRS for st in states_of(K, o, s)]
    with Pool(args.procs) as pool:
        phis = pool.map(full_phi, jobs, chunksize=1)
    rows = []
    for o, s in PAIRS:
        st = [(j[3], p) for j, p in zip(jobs, phis) if j[1] == o]
        pos = [(a, p) for a, p in st if p > PHI_EPS]
        rows.append(dict(op=o, shared=s, k=K, n_states=len(st), whole_phi=max(p for _, p in st),
                         positive_states=[dict(state=list(a), full_phi=p) for a, p in pos],
                         states=[dict(state=list(a), full_phi=p) for a, p in st]))
        print(f"{o} {s} ring6 states={len(st)} whole={rows[-1]['whole_phi']:.6f} positive_states="
              f"{[''.join(map(str, a)) + ':' + format(p, '.6f') for a, p in pos]}", flush=True)
    g = {r["op"]: r for r in rows}
    a, o = g["AND"], g["OR"]
    scores = {
        "H1": abs(a["whole_phi"] - 7.0) < 1e-6,
        "H2": a["whole_phi"] >= 6.0 - 1e-6,
        "H3": len(a["positive_states"]) == 1 and len(o["positive_states"]) == 1,
        "H4": abs(a["whole_phi"] - o["whole_phi"]) < 1e-6,
        "H5": [s["state"] for s in o["positive_states"]] == [[0] * 7] and [s["state"] for s in a["positive_states"]] == [[1] * 7],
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
