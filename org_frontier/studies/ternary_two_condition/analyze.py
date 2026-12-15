"""Score the ternary two-condition hypotheses (O04). Locked rules: hypotheses.md (commit 1485a1e3).

Run:  python org_frontier/studies/ternary_two_condition/analyze.py
Reads results/panel_F.csv and results/panel_M.csv written by run.py.
"""
import csv
import os
from collections import defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))


def load(name):
    rows = list(csv.DictReader(open(os.path.join(HERE, "results", f"panel_{name}.csv"))))
    out = [{"form": int(r["form"]), "node": r["node"], "bidirectional": r["bidirectional"] == "True",
            "influence": float(r["influence"]), "influence_pairs": float(r["influence_pairs"]),
            "in_core": r["in_core"] == "True"} for r in rows]
    return out, len({r["form"] for r in out})


def auc(rows, key):
    pos = [r[key] for r in rows if r["in_core"]]
    neg = [r[key] for r in rows if not r["in_core"]]
    if not pos or not neg:
        return float("nan")
    return sum((p > n) + 0.5 * (p == n) for p in pos for n in neg) / (len(pos) * len(neg))


def table(rows, key):
    out = []
    for v in sorted({r[key] for r in rows}):
        g = [r for r in rows if r[key] == v]
        out.append((v, len(g), sum(r["in_core"] for r in g) / len(g)))
    return out


def report(name, rows, nforms):
    bi = [r for r in rows if r["bidirectional"]]
    nb = [r for r in rows if not r["bidirectional"]]
    print(f"PANEL {name}: forms={nforms} node-obs={len(rows)} bidirectional={len(bi)} non-bidirectional={len(nb)}")
    print(f"  non-bidirectional in core: {sum(r['in_core'] for r in nb)}/{len(nb)}")
    print("  P(in core) by primary influence (bidirectional):")
    tab = table(bi, "influence")
    for v, n, p in tab:
        print(f"    influence {v:.4f}  n={n:>5}  P(in core)={100 * p:5.1f}%")
    a1, a2 = auc(bi, "influence"), auc(bi, "influence_pairs")
    print(f"  rank-AUC primary={a1:.3f}  secondary(pairs)={a2:.3f}")
    nz = [t for t in tab if t[0] > 0]
    tb = len(nz) >= 2 and nz[-1][2] > nz[0][2]
    print(f"  top bin P={100 * nz[-1][2]:.1f}% vs bottom non-zero bin P={100 * nz[0][2]:.1f}%  top>bottom: {tb}")
    return nb, a1, tb


def main():
    F, nF = load("F")
    M, nM = load("M")
    print("TERNARY TWO-CONDITION ACCOUNT (O04) — exact multivalued IIT-4.0 Φ, 3 nodes x 3 states")
    print("=" * 78)
    nbF, aF, tF = report("F (full family)", F, nF)
    print()
    _, aM, tM = report("M (mediated)", M, nM)
    zero = [r for r in M if r["influence"] == 0]
    full = [r for r in M if r["influence"] == 1.0]
    print(f"  zero-influence observations in core: {sum(r['in_core'] for r in zero)}/{len(zero)}")
    print(f"  influence 1.0 in core: {sum(r['in_core'] for r in full)}/{len(full)}")
    both = defaultdict(int)
    for r in M:
        both[r["form"]] += r["in_core"]
    print(f"  forms with both W and C in core: {sum(v == 2 for v in both.values())}/{nM}")
    print()
    h1 = sum(r["in_core"] for r in nbF) == 0
    h2 = sum(r["in_core"] for r in zero) == 0
    h3 = aF >= 0.60 and aM >= 0.60 and tF and tM
    h4 = bool(full) and all(r["in_core"] for r in full)
    s = lambda b: "SUPPORTED" if b else "REFUTED"
    print(f"  H1 coupling necessary (F): {s(h1)}")
    print(f"  H2 zero influence excludes (M): {s(h2)}")
    print(f"  H3 graded pivotality (both panels): {s(h3)}  (AUC F {aF:.3f}, M {aM:.3f})")
    print(f"  H4 influence 1.0 guarantees inclusion (M): {s(h4)}")
    v = ("TWO_CONDITION_HOLDS_TERNARY" if h1 and h2 and h3 else "COUPLING_ONLY" if h1 and h2
         else "TWO_CONDITION_FAILS_TERNARY")
    print(f"verdict: {v}")
    print("=" * 78)


if __name__ == "__main__":
    main()
