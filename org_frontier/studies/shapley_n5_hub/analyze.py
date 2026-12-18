"""Score the five-node Shapley hypotheses (O02). Locked rules: hypotheses.md (commit ceadb6f3).

Run:  python org_frontier/studies/shapley_n5_hub/analyze.py
"""
import csv
import os
import sys

_REPO = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
if _REPO not in sys.path:
    sys.path.insert(0, _REPO)
os.environ.setdefault("PYPHI_WELCOME_OFF", "true")

from org_frontier.threads.shapley_membership._harness import auc

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    rows = []
    for w in (0, 1):
        rows += list(csv.DictReader(open(os.path.join(HERE, "results", f"nodes_{w}.csv"))))
    for r in rows:
        for k in ("shapley", "grand_marginal", "best_marginal", "influence"):
            r[k] = float(r[k])
        r["in_core"] = r["in_core"] == "True"
    rows.sort(key=lambda r: (int(r["form"]), r["node"]))
    forms = {r["form"] for r in rows}
    print("SHAPLEY PIVOTALITY AT FIVE NODES (O02) — hub family, exact IIT-4.0 Φ")
    print("=" * 78)
    print(f"  forms={len(forms)} node-obs={len(rows)} in core={sum(r['in_core'] for r in rows)}")
    a = {k: auc([(r[k], r["in_core"]) for r in rows]) for k in ("shapley", "best_marginal", "grand_marginal", "influence")}
    for k, v in a.items():
        print(f"  rank-AUC {k:<15} {v:.3f}")
    parties = [r for r in rows if r["node"] != "S"]
    med = [r for r in rows if r["node"] == "S"]
    print(f"  parties only: Shapley AUC {auc([(r['shapley'], r['in_core']) for r in parties]):.3f}, "
          f"influence AUC {auc([(r['influence'], r['in_core']) for r in parties]):.3f}")
    print(f"  mediator in core: {sum(r['in_core'] for r in med)}/{len(med)}")
    for lo, hi, name in ((-9, -1e-9, "Shapley < 0"), (-1e-9, 1e-9, "Shapley = 0"), (1e-9, 0.5, "0 < Shapley < 0.5"),
                         (0.5, 99, "Shapley >= 0.5")):
        g = [r for r in rows if lo <= r["shapley"] < hi] if name != "Shapley = 0" else \
            [r for r in rows if abs(r["shapley"]) < 1e-9]
        print(f"  {name:<18} n={len(g):>4}  in core {sum(r['in_core'] for r in g)}")
    neg_in = [r for r in rows if r["shapley"] < -1e-9 and r["in_core"]]
    hi_out = [r for r in rows if r["shapley"] >= 0.5 and not r["in_core"]]
    for r in neg_in[:10]:
        print(f"    exception: negative Shapley in core  form {r['form']} {r['node']} Shapley {r['shapley']:.4f}")
    for r in hi_out[:10]:
        print(f"    exception: Shapley>=0.5 out of core form {r['form']} {r['node']} Shapley {r['shapley']:.4f}")
    h1 = a["shapley"] >= 0.80
    h2 = a["shapley"] > a["influence"]
    h3 = not neg_in and not hi_out
    s = lambda b: "SUPPORTED" if b else "REFUTED"
    print(f"  H1 Shapley AUC >= 0.80: {s(h1)}")
    print(f"  H2 Shapley beats influence: {s(h2)}")
    print(f"  H3 categorical extremes: {s(h3)} ({len(neg_in)} negative-in, {len(hi_out)} high-out)")
    v = "SHAPLEY_HOLDS_N5" if h1 and h2 else "SHAPLEY_WEAKENS_N5" if h2 else "SHAPLEY_FAILS_N5"
    print(f"verdict: {v}")
    print("=" * 78)


if __name__ == "__main__":
    main()
