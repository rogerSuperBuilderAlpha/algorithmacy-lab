"""Quorum ratio law at six voters (seven nodes): largest subset phi / whole phi against R.

Run from the repo root: python org_frontier/studies/six_voter_law/run.py [--quick] [--write]
Hypotheses are fixed in hypotheses.md before this script existed. --quick prints only the counting-law numbers R
(the full run needs ~15 min per case on one core).
"""
import argparse
import json
import os
import sys
import time
from importlib.metadata import version
from itertools import combinations
from multiprocessing import Pool
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))
os.environ.setdefault("PYPHI_WELCOME_OFF", "true")

import pyphi  # noqa: E402
from pyphi import new_big_phi  # noqa: E402

from foundations.proxy_audit.exact_phi import reachable_states  # noqa: E402
from org_frontier.classifier.classifier import PHI_EPS  # noqa: E402
from org_frontier.probes.weighted_quorum.input_noise.probe_input_noise import input_tpm  # noqa: E402
from org_frontier.probes.weighted_quorum.probe_weighted_quorum import (  # noqa: E402
    cm_numeric, gate_c1, labels_for, table_of,
)

N = 6
HYPOTHESES_COMMIT = "c23f06ca76b9aa2d6ac418107330c88c75f672f0"
CASES = [("2of6", 2, 0.2), ("3of6", 3, 0.2), ("4of6", 4, 0.2), ("3of6", 3, 0.05)]
REL = 1e-6


def law(weights, q):
    total, n = sum(weights), len(weights)
    return sum(1 for k in range(n + 1) for c in combinations(range(n), k)
               if not (sum(weights[i] for i in c) >= q or sum(weights[i] for i in c) >= total - q + 1))


def job(args):
    name, q, eta, state_index = args
    t0 = time.time()
    weights = (1,) * N
    labels = labels_for(N)
    tpm = input_tpm(table_of(weights, q), N, eta)
    net = pyphi.Network(tpm, cm=cm_numeric(tpm), node_labels=labels)
    index = reachable_states(tpm, N + 1)[state_index]
    state = tuple((index >> i) & 1 for i in range(N + 1))
    phis = {tuple(s.node_indices): float(new_big_phi.sia(s).phi)
            for s in new_big_phi.reachable_subsystems(net, net.node_indices, state)}
    return dict(form=name, q=q, eta=eta, state=list(state), phis={"".join(labels[i] for i in k): v
                                                                     for k, v in phis.items()},
                seconds=round(time.time() - t0, 1))


def n_states(q, eta):
    tpm = input_tpm(table_of((1,) * N, q), N, eta)
    return len(reachable_states(tpm, N + 1))


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--write", action="store_true")
    args = ap.parse_args()
    if not gate_c1():
        raise SystemExit("C1 controls failed")
    if args.quick:
        for name, q, _ in CASES[:3]:
            print(f"{name} n={N} q={q} law R={law((1,) * N, q)}")
        return
    jobs = [(name, q, eta, i) for name, q, eta in CASES for i in range(n_states(q, eta))]
    with Pool(min(len(jobs), os.cpu_count() or 1)) as pool:
        out = pool.map(job, jobs, chunksize=1)
    full = "".join(labels_for(N))
    rows = []
    for name, q, eta in CASES:
        mine = [o for o in out if (o["form"], o["q"], o["eta"]) == (name, q, eta)]
        whole = max(o["phis"].get(full, 0.0) for o in mine)
        top, top_state, ties = 0.0, None, []
        for o in mine:
            t = max(o["phis"].values())
            if t > top + PHI_EPS:
                top, top_state = t, o["state"]
                ties = sorted((k for k, v in o["phis"].items() if t - v <= PHI_EPS), key=lambda k: (len(k), k))
        ratio = top / whole if whole > PHI_EPS else None
        rows.append(dict(form=name, q=q, eta=eta, whole_phi=whole, top_phi=top, ratio=ratio,
                         law=law((1,) * N, q), top_state=top_state, n_ties=len(ties), full_in_ties=full in ties,
                         ties=ties[:40], n_states=len(mine), seconds=round(sum(o["seconds"] for o in mine), 1)))
        r = rows[-1]
        print(f"{name} eta={eta} whole={whole:.6f} top={top:.6f} ratio={ratio if ratio is None else round(ratio, 6)} "
              f"law={r['law']} n_ties={len(ties)} full_in_top={'Y' if r['full_in_ties'] else 'N'}")
    g = {(r["form"], r["eta"]): r for r in rows}
    rel = lambda a, b: abs(a - b) <= REL * max(abs(b), 1e-12)  # noqa: E731
    scores = {
        "H1": g[("2of6", 0.2)]["ratio"] is not None and rel(g[("2of6", 0.2)]["ratio"], 7),
        "H2": all(g[("3of6", e)]["ratio"] is not None and rel(g[("3of6", e)]["ratio"], 22) for e in (0.2, 0.05)),
        "H3": g[("4of6", 0.2)]["ratio"] is not None and rel(g[("4of6", 0.2)]["ratio"], 22)
              and rel(g[("4of6", 0.2)]["whole_phi"], g[("3of6", 0.2)]["whole_phi"])
              and rel(g[("4of6", 0.2)]["top_phi"], g[("3of6", 0.2)]["top_phi"]),
        "H4": not any(r["full_in_ties"] for r in rows),
    }
    scores = {k: "SUPPORTED" if v else "REFUTED" for k, v in scores.items()}
    for k, v in scores.items():
        print(f"{k}: {v}")
    if args.write:
        out_dir = Path(__file__).with_name("results")
        out_dir.mkdir(exist_ok=True)
        (out_dir / "results.json").write_text(json.dumps(dict(
            pyphi=version("pyphi"), phi_eps=PHI_EPS, hypotheses_commit=HYPOTHESES_COMMIT, rel_tol=REL,
            scores=scores, rows=rows), indent=1) + "\n")


if __name__ == "__main__":
    main()
