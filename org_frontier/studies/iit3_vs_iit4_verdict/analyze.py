"""O05: cross-tabulate the IIT 3.0 and IIT 4.0 verdicts on the 256 strict-mediation forms.

Reads results/iit3_phi.csv (from run_iit3.py, PyPhi 1.2.0) and recomputes the IIT 4.0 side with the repo's
pinned PyPhi through classify_rules. Hypotheses: hypotheses.md (commit 808f925a).

Run:  PYPHI_WELCOME_OFF=true PYTHONPATH=. python org_frontier/studies/iit3_vs_iit4_verdict/analyze.py
"""
import csv
import os
import sys

_REPO = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
if _REPO not in sys.path:
    sys.path.insert(0, _REPO)
os.environ.setdefault("PYPHI_WELCOME_OFF", "true")

from scipy.stats import spearmanr

from org_frontier.classifier.classifier import classify_rules
from org_frontier.corpus.population import enumerate_family

HERE = os.path.dirname(os.path.abspath(__file__))
EPS = 1e-9


def main():
    iit3 = {r["label"]: r for r in csv.DictReader(open(os.path.join(HERE, "results", "iit3_phi.csv")))}
    committed = {r["label"]: r for r in csv.DictReader(
        open(os.path.join(_REPO, "org_frontier", "corpus", "results", "population.csv")))}
    rows = []
    for label, rules in enumerate_family():
        v = classify_rules(rules)
        p3 = float(iit3[label]["iit3_max_phi"])
        rows.append({"label": label, "iit4_structure": v.structure, "iit4_max_phi": "%.6f" % v.max_phi,
                     "iit3_structure": "triadic" if p3 > EPS else "dyadic", "iit3_max_phi": "%.6f" % p3,
                     "iit3_state": iit3[label]["iit3_state"],
                     "committed_iit4": committed[label]["structure"]})
    with open(os.path.join(HERE, "results", "crosstab_forms.csv"), "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0].keys()))
        w.writeheader()
        w.writerows(rows)

    n = len(rows)
    h0 = all(r["iit4_structure"] == r["committed_iit4"] for r in rows)
    t4 = sum(r["iit4_structure"] == "triadic" for r in rows)
    t3 = sum(r["iit3_structure"] == "triadic" for r in rows)
    both = [r for r in rows if r["iit4_structure"] == "triadic" and r["iit3_structure"] == "triadic"]
    only3 = [r for r in rows if r["iit4_structure"] == "dyadic" and r["iit3_structure"] == "triadic"]
    only4 = [r for r in rows if r["iit4_structure"] == "triadic" and r["iit3_structure"] == "dyadic"]
    agree = n - len(only3) - len(only4)
    print("O05 — IIT 3.0 (PyPhi 1.2.0) vs IIT 4.0 (repo pin) on the 256 strict-mediation forms")
    print("=" * 78)
    print(f"  H0 4.0 recompute matches committed population.csv: {h0}  (4.0 triadic {t4}/{n})")
    print(f"  IIT 3.0 triadic: {t3}/{n}")
    print("  crosstab            3.0 triadic   3.0 dyadic")
    print(f"    4.0 triadic       {len(both):>8}      {len(only4):>8}")
    print(f"    4.0 dyadic        {len(only3):>8}      {n - t4 - len(only3):>8}")
    rate = agree / n
    h1 = rate >= 0.90
    h2 = len(only4) == 0
    print(f"  agreement {agree}/{n} = {rate:.4f}   H1 (>= 0.90): {'SUPPORTED' if h1 else 'REFUTED'}")
    print(f"  4.0-only triadic forms: {len(only4)}   H2 (all disagreements are 3.0-only): "
          f"{'SUPPORTED' if h2 else 'REFUTED'}")
    if len(both) >= 5:
        rho = spearmanr([float(r["iit3_max_phi"]) for r in both], [float(r["iit4_max_phi"]) for r in both])[0]
        print(f"  Spearman rho (max Φ, both triadic, n={len(both)}): {rho:.3f}   H3 (>= 0.5): "
              f"{'SUPPORTED' if rho >= 0.5 else 'REFUTED'}")
    else:
        print(f"  H3 descriptive only: {len(both)} forms both triadic")
    for name, grp in (("3.0-only triadic", only3), ("4.0-only triadic", only4)):
        for r in grp:
            print(f"    {name}: {r['label']}  Φ3={r['iit3_max_phi']} Φ4={r['iit4_max_phi']} (3.0 state {r['iit3_state']})")
    verdict = ("VERSION_ROBUST" if h1 and agree == n else "VERSION_ROBUST_MOSTLY" if h1 else "VERSION_DEPENDENT")
    print(f"verdict: {verdict}")
    print("=" * 78)
    return 0 if h0 else 1


if __name__ == "__main__":
    raise SystemExit(main())
