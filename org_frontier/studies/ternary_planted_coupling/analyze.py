"""Score the planted-coupling hypotheses (O04). Locked rules: hypotheses.md (commit 5df1e08d).

Run:  python org_frontier/studies/ternary_planted_coupling/analyze.py
"""
import csv
import os
from collections import defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))


def load(name):
    rows = list(csv.DictReader(open(os.path.join(HERE, "results", f"panel_{name}.csv"))))
    for r in rows:
        for k in ("bidirectional", "reads", "in_core"):
            r[k] = r[k] == "True"
        r["influence"] = float(r["influence"])
        r["core_size"] = int(r["core_size"])
        r["form"] = int(r["form"])
    return rows


def main():
    P, Q = load("P"), load("Q")
    print("TERNARY COUPLING WITH PLANTED FAILURES (O04) — exact multivalued IIT-4.0 Φ")
    print("=" * 78)
    nb = [r for r in P if not r["bidirectional"]]
    print(f"PANEL P: forms={len({r['form'] for r in P})} node-obs={len(P)} non-bidirectional={len(nb)}")
    print(f"  non-bidirectional in core: {sum(r['in_core'] for r in nb)}/{len(nb)}")
    for kind in ("deaf", "unread"):
        g = [r for r in P if r["planted"] == kind]
        print(f"  planted {kind}: in core {sum(r['in_core'] for r in g)}/{len(g)}; "
              f"non-bidirectional {sum(not r['bidirectional'] for r in g)}/{len(g)}")
    extra = [r for r in nb if not r["planted"]]
    print(f"  non-planted nodes that are non-bidirectional anyway: {len(extra)} (in core {sum(r['in_core'] for r in extra)})")
    sizes = defaultdict(int)
    for f in {r["form"]: r["core_size"] for r in P}.items():
        sizes[f[1]] += 1
    print("  core size over forms: " + ", ".join(f"{k} nodes={v}" for k, v in sorted(sizes.items())))
    bi = [r for r in P if r["bidirectional"]]
    print(f"  bidirectional nodes in core: {sum(r['in_core'] for r in bi)}/{len(bi)}")
    print()
    z = [r for r in Q if r["influence"] == 0]
    print(f"PANEL Q: forms={len({r['form'] for r in Q})} node-obs={len(Q)} zero-influence={len(z)}")
    print(f"  zero-influence observations in core: {sum(r['in_core'] for r in z)}/{len(z)}")
    other = [r for r in Q if not r["planted"]]
    oin = sum(r["in_core"] for r in other)
    print(f"  other party in core: {oin}/{len(other)} = {100 * oin / len(other):.1f}%")
    zo = [r for r in other if r["influence"] == 0]
    print(f"  other party also zero-influence: {len(zo)}")
    print()
    h1 = sum(r["in_core"] for r in nb) == 0 and len(nb) > 0
    h2 = sum(r["in_core"] for r in z) == 0 and len(z) > 0
    h3 = all(k <= 2 for k in sizes)
    h4 = oin / len(other) >= 0.5
    s = lambda b: "SUPPORTED" if b else "REFUTED"
    print(f"  H1 coupling necessary (P): {s(h1)}")
    print(f"  H2 zero influence excludes (Q): {s(h2)}")
    print(f"  H3 no three-node core (P): {s(h3)}")
    print(f"  H4 other party in core >= 50% (Q): {s(h4)}")
    print(f"verdict: {'COUPLING_NECESSARY_TERNARY' if h1 and h2 else 'COUPLING_FAILS_TERNARY'}")
    print("=" * 78)


if __name__ == "__main__":
    main()
