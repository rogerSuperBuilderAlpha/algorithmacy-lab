"""Prospective test of the two-curve rule min(factor, R(1-eps)^n) on rules it was not fitted to.

Run from the repo root: python org_frontier/studies/factor_branches/run.py [--quick] [--write]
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
from org_frontier.probes.weighted_quorum.probe_weighted_quorum import cm_numeric, gate_c1, labels_for  # noqa: E402
from org_frontier.studies.dummy_party_noise.run import noisy_tpm  # noqa: E402

HYPOTHESES_COMMIT = "f09fb6530f7eaf1a25020a912f7538da27dd22e9"
ETA = 0.2
TOL = 1e-9
REL_TOL = 1e-10
RULES = {  # name: (weights, quota, claim)
    "3of4": ((1, 1, 1, 1), 3, "H1"),
    "1222q3": ((1, 2, 2, 2), 3, "H2"),
    "1123q3": ((1, 1, 2, 3), 3, "H2"),
    "1123q4": ((1, 1, 2, 3), 4, "H2"),
    "1133q4": ((1, 1, 3, 3), 4, "H2"),
    "1of4": ((1, 1, 1, 1), 1, "H3"),
    "OR3": ((1, 1, 1), 1, "H3"),
    "AND3": ((1, 1, 1), 3, "H3"),
    "4of5": ((1,) * 5, 4, "H4"),
}
G4 = (0.1, 0.2, 0.3, 0.34, 0.38, 0.4)
G5 = (0.3, 0.35)
CASES = [(name, e) for name, (w, _, _) in RULES.items() for e in (0.0,) + (G5 if len(w) == 5 else G4)]
QUICK = [("1133q4", 0.0), ("1133q4", 0.4)]


def law(w, q):
    total, n = sum(w), len(w)
    return sum(1 for k in range(n + 1) for g in combinations(range(n), k)
               if not (sum(w[i] for i in g) >= q or sum(w[i] for i in g) >= total - q + 1))


def crossover(n, R):
    f = lambda e: R * ((1 - e) ** n + e ** n) - 1  # noqa: E731
    if f(0.0) <= 0:
        return 0.0
    if f(0.5 - 1e-12) >= 0:
        return None
    lo, hi = 0.0, 0.5 - 1e-12
    for _ in range(100):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if f(mid) > 0 else (lo, mid)
    return lo


def factor(n, eps):
    r = eps / (1 - eps)
    return 1.0 / (1.0 + r ** n)


def whole(case):
    name, eps = case
    w, q, _ = RULES[name]
    n = len(w)
    tpm = noisy_tpm(w, q, ETA, eps)
    net = pyphi.Network(tpm, cm=cm_numeric(tpm), node_labels=labels_for(n))
    best, count = 0.0, 0
    for index in reachable_states(tpm, n + 1):
        state = tuple((index >> i) & 1 for i in range(n + 1))
        best = max(best, float(new_big_phi.sia(pyphi.Subsystem(net, state, tuple(range(n + 1)))).phi))
        count += 1
    return dict(form=name, weights=list(w), q=q, n=n, eta=ETA, eps=eps, n_states=count, whole_phi=best)


def show(x):
    print(f"{x['form']:<7} eta={x['eta']:<4} eps={x['eps']:<4} states={x['n_states']} whole={x['whole_phi']:.6f}")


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
    by = {(x["form"], x["eps"]): x for x in rows}
    detail = []
    for (name, eps), x in by.items():
        if eps == 0.0:
            continue
        w, q, claim = RULES[name]
        n, R = len(w), law(w, q)
        phi0 = by[(name, 0.0)]["whole_phi"]
        ratio = x["whole_phi"] / phi0
        f, b = factor(n, eps), R * (1 - eps) ** n
        pred = min(f, b)
        detail.append(dict(form=name, claim=claim, n=n, R=R, eps=eps, phi0=phi0, whole_phi=x["whole_phi"],
                           ratio=ratio, factor=f, branch2=b, predicted=pred, curve="factor" if f <= b else "counting",
                           abs_err=abs(ratio - pred), predicted_ok=abs(ratio - pred) <= TOL,
                           factor_matched=abs(ratio - f) <= REL_TOL, n_states=x["n_states"]))
    d = {(r["form"], r["eps"]): r for r in detail}

    def ok(claim):
        return all(r["predicted_ok"] for r in detail if r["claim"] == claim)

    h5_rows, h5 = [], True
    for name, (w, q, _) in RULES.items():
        n, R = len(w), law(w, q)
        c = crossover(n, R)
        if c is None or c <= 0.1:
            continue
        for r in detail:
            if r["form"] != name:
                continue
            want = r["eps"] < c
            good = r["factor_matched"] is want
            h5_rows.append(dict(form=name, eps=r["eps"], eps_star=c, factor_expected=want,
                                factor_matched=r["factor_matched"], ok=good))
            h5 = h5 and good
    scores = {"H1": ok("H1"), "H2": ok("H2"), "H3": ok("H3"), "H4": ok("H4"), "H5": h5}
    scores = {k: "SUPPORTED" if v else "REFUTED" for k, v in scores.items()}
    for r in sorted(detail, key=lambda r: (r["claim"], r["form"], r["eps"])):
        print(f"{r['form']:<7} eps={r['eps']:<4} whole={r['whole_phi']:.6f} ratio={r['ratio']:.6f} "
              f"pred={r['predicted']:.6f} curve={r['curve']} err={r['abs_err']:.2e} "
              f"{'ok' if r['predicted_ok'] else 'MISS'}")
    n_ok = sum(r["predicted_ok"] for r in detail)
    print(f"points predicted: {n_ok} of {len(detail)}")
    for k, v in scores.items():
        print(f"{k}: {v}")
    if args.write:
        out = Path(__file__).parent / "results" / "results.json"
        out.parent.mkdir(exist_ok=True)
        out.write_text(json.dumps(dict(
            pyphi=version("pyphi"), phi_eps=PHI_EPS, tol=TOL, hypotheses_commit=HYPOTHESES_COMMIT, eta=ETA,
            scores=scores, points_predicted=n_ok, points_total=len(detail), h5_rows=h5_rows,
            detail=detail), indent=1) + "\n")


if __name__ == "__main__":
    main()
