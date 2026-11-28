"""Post-hoc description of factor_crossover results (found AFTER the run; not pre-registered).

Run from the repo root: python org_frontier/studies/factor_crossover/posthoc.py [--write]
Reads results/results.json only; no PyPhi. R is the counting-law number: groups of parties (including the
empty one) too small to settle the vote alone (weight < q and weight < W - q + 1).
"""
import argparse
import json
from itertools import combinations
from pathlib import Path

HERE = Path(__file__).parent
RULES = {"MAJ3": ((1, 1, 1), 2), "2of4": ((1, 1, 1, 1), 2), "1112q3": ((1, 1, 1, 2), 3),
         "1122q3": ((1, 1, 2, 2), 3), "1113q3": ((1, 1, 1, 3), 3), "1112q2": ((1, 1, 1, 2), 2),
         "3of5": ((1,) * 5, 3), "2of5": ((1,) * 5, 2)}
TOL = 1e-9


def law(w, q):
    total, n = sum(w), len(w)
    return sum(1 for k in range(n + 1) for g in combinations(range(n), k)
               if not (sum(w[i] for i in g) >= q or sum(w[i] for i in g) >= total - q + 1))


def crossover(n, R):
    """Root of R((1-e)^n + e^n) = 1 in (0, 0.5), or None if R((1-e)^n + e^n) >= 1 on the whole interval."""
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


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--write", action="store_true")
    args = ap.parse_args()
    d = json.load(open(HERE / "results" / "results.json"))
    rows, exc_low, exc_high = [], [], []
    n_low = n_low_ok = n_high = n_high_ok = 0
    for r in d["detail"]:
        w, q = RULES[r["form"]]
        n, R, e = len(w), law(w, q), r["eps"]
        if e in (0.0, 0.5):
            continue
        branch2 = R * (1 - e) ** n
        pred = min(r["factor"], branch2)
        ok = abs(r["ratio"] - pred) <= TOL
        row = dict(form=r["form"], eta=r["eta"], eps=e, n=n, R=R, ratio=r["ratio"], factor=r["factor"],
                   branch2=branch2, pred_min=pred, ok=ok)
        rows.append(row)
        if e <= 0.4:
            n_low += 1
            n_low_ok += ok
            if not ok:
                exc_low.append(row)
        else:
            n_high += 1
            n_high_ok += ok
            if not ok:
                exc_high.append(row)
    cross = {k: dict(n=len(w), R=law(w, q), eps_star=crossover(len(w), law(w, q)))
             for k, (w, q) in RULES.items()}
    for k, v in cross.items():
        print(f"{k:<7} n={v['n']} R={v['R']:<3} crossover eps* = {v['eps_star']}")
    print(f"eps <= 0.4: {n_low_ok} of {n_low} points equal min(factor, R(1-eps)^n) within {TOL}")
    for x in exc_low:
        print("  exception", x["form"], x["eta"], x["eps"], f"measured {x['ratio']:.6f} min {x['pred_min']:.6f}")
    print(f"eps > 0.4 (0.44, 0.45, 0.48): {n_high_ok} of {n_high}")
    for x in exc_high:
        print("  exception", x["form"], x["eta"], x["eps"], f"measured {x['ratio']:.6f} min {x['pred_min']:.6f}")
    # smallest-ratio rule: which branch is lower at each point where the measured value is below Phi0
    if args.write:
        (HERE / "results" / "posthoc.json").write_text(json.dumps(dict(
            tol=TOL, crossover=cross, n_low=n_low, n_low_ok=n_low_ok, n_high=n_high, n_high_ok=n_high_ok,
            exceptions_low=exc_low, exceptions_high=exc_high, rows=rows), indent=1) + "\n")


if __name__ == "__main__":
    main()
