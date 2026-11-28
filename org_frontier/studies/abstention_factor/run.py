"""Abstention (one-sided party-side noise) versus the two-curve rule from factor_crossover / factor_branches.

Run from the repo root: python org_frontier/studies/abstention_factor/run.py [--quick] [--write]
Hypotheses (with every predicted ratio) are fixed in hypotheses.md before this script existed.
"""
import argparse
import json
import os
import sys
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
from org_frontier.probes.weighted_quorum.probe_weighted_quorum import cm_numeric, gate_c1, labels_for, table_of  # noqa: E402

HYPOTHESES_COMMIT = "844b5c08ed64e2bbf00198bb9355fb4b5e78e268"
ETA = 0.2
TOL = 1e-9
RULES = {
    "MAJ3": ((1, 1, 1), 2, "H1"),
    "1112q3": ((1, 1, 1, 2), 3, "H1"),
    "1113q3": ((1, 1, 1, 3), 3, "H1"),
    "2of4": ((1, 1, 1, 1), 2, "H2"),
    "1122q3": ((1, 1, 2, 2), 3, "H2"),
    "1112q2": ((1, 1, 1, 2), 2, "H2"),
}
GRID = (0.0, 0.1, 0.2, 0.3, 0.4, 0.5, 1.0)
CASES = [(name, a) for name in RULES for a in GRID]
QUICK = [("MAJ3", 0.0), ("MAJ3", 0.3)]


def law(w, q):
    total, n = sum(w), len(w)
    return sum(1 for k in range(n + 1) for g in combinations(range(n), k)
               if not (sum(w[i] for i in g) >= q or sum(w[i] for i in g) >= total - q + 1))


def abstain_tpm(w, q, eta, a):
    tpm = input_tpm(table_of(w, q), len(w), eta)
    tpm[:, 1:] = tpm[:, 1:] * (1 - a)
    return tpm


def whole(case):
    name, a = case
    w, q, _ = RULES[name]
    n = len(w)
    tpm = abstain_tpm(w, q, ETA, a)
    net = pyphi.Network(tpm, cm=cm_numeric(tpm), node_labels=labels_for(n))
    best, best_state, count = 0.0, None, 0
    for index in reachable_states(tpm, n + 1):
        state = tuple((index >> i) & 1 for i in range(n + 1))
        v = float(new_big_phi.sia(pyphi.Subsystem(net, state, tuple(range(n + 1)))).phi)
        count += 1
        if v > best:
            best, best_state = v, list(state)
    return dict(form=name, weights=list(w), q=q, n=n, eta=ETA, a=a, n_states=count, whole_phi=best,
                argmax_state=best_state)


def show(x):
    print(f"{x['form']:<7} eta={x['eta']:<4} a={x['a']:<4} states={x['n_states']} whole={x['whole_phi']:.6f}")


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--write", action="store_true")
    args = ap.parse_args()
    if not gate_c1():
        raise SystemExit("C1 controls failed")
    cases = QUICK if args.quick else CASES
    with Pool(os.cpu_count() or 1) as pool:
        rows = pool.map(whole, cases, chunksize=1)
    if args.quick:
        for x in rows:
            show(x)
        return
    by = {(x["form"], x["a"]): x for x in rows}
    crossover = json.load(open(ROOT / "org_frontier/studies/factor_crossover/results/results.json"))["detail"]
    flip = {(r["form"], r["eta"], r["eps"]): r["ratio"] for r in crossover}
    detail = []
    for (name, a), x in by.items():
        if a in (0.0, 1.0):
            continue
        w, q, claim = RULES[name]
        n, R = len(w), law(w, q)
        phi0 = by[(name, 0.0)]["whole_phi"]
        ratio = x["whole_phi"] / phi0
        f, b = 1 / (1 + a ** n), R * (1 - a) ** n
        pred = f if claim == "H1" else min(f, b)
        detail.append(dict(form=name, claim=claim, n=n, R=R, a=a, phi0=phi0, whole_phi=x["whole_phi"], ratio=ratio,
                           factor_prime=f, branch2=b, predicted=pred, abs_err=abs(ratio - pred),
                           predicted_ok=abs(ratio - pred) <= TOL, flip_ratio=flip.get((name, ETA, a)),
                           n_states=x["n_states"], argmax_state=x["argmax_state"]))
    ok = lambda c: all(r["predicted_ok"] for r in detail if r["claim"] == c)  # noqa: E731
    h3 = all(by[(name, 1.0)]["whole_phi"] <= 1e-9 for name in RULES)
    h4_rows = [dict(form=r["form"], a=r["a"], ratio=r["ratio"], flip_ratio=r["flip_ratio"],
                    ok=r["flip_ratio"] is not None and r["ratio"] >= r["flip_ratio"] - 1e-12)
               for r in detail if r["a"] <= 0.4]
    scores = {"H1": ok("H1"), "H2": ok("H2"), "H3": h3, "H4": all(r["ok"] for r in h4_rows)}
    scores = {k: "SUPPORTED" if v else "REFUTED" for k, v in scores.items()}
    for r in sorted(detail, key=lambda r: (r["claim"], r["form"], r["a"])):
        print(f"{r['form']:<7} a={r['a']:<4} whole={r['whole_phi']:.6f} ratio={r['ratio']:.6f} "
              f"pred={r['predicted']:.6f} err={r['abs_err']:.2e} {'ok' if r['predicted_ok'] else 'MISS'}")
    print(f"points predicted: {sum(r['predicted_ok'] for r in detail)} of {len(detail)}")
    for k, v in scores.items():
        print(f"{k}: {v}")
    if args.write:
        out = Path(__file__).parent / "results" / "results.json"
        out.parent.mkdir(exist_ok=True)
        out.write_text(json.dumps(dict(
            pyphi=version("pyphi"), phi_eps=PHI_EPS, tol=TOL, hypotheses_commit=HYPOTHESES_COMMIT, eta=ETA,
            scores=scores, points_predicted=sum(r["predicted_ok"] for r in detail), points_total=len(detail),
            a1_whole={name: by[(name, 1.0)]["whole_phi"] for name in RULES}, h4_rows=h4_rows,
            detail=detail), indent=1) + "\n")


if __name__ == "__main__":
    main()
