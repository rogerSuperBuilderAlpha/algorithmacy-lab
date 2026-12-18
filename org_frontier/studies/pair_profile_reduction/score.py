"""Score pair_profile_reduction against hypotheses.md.

python org_frontier/studies/pair_profile_reduction/score.py
"""
import csv, os
from collections import defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
EPS = 1e-6
rows = list(csv.DictReader(open(os.path.join(HERE, "results", "cells.csv"))))
unr = [r for r in rows if r["triad"] == "unreachable"]
ok = [r for r in rows if r["triad"] != "unreachable"]
for r in ok:
    for k in ("triad", "AM", "MB", "AB"):
        r[k] = float(r[k])
print(f"cells {len(rows)}, reachable {len(ok)}, unreachable {len(unr)}")


def v(b):
    return "SUPPORTED" if b else "REFUTED"


# C1
c1 = max(r["triad"] for r in ok if r["fA"] == "2" and r["fB"] == "2" and r["fM"] == "8")
print(f"C1 copy/AND/copy max triad phi {c1:.6f} -> {'PASS' if abs(c1 - 2.0) < EPS else 'FAIL'}")

prof = defaultdict(list)
for r in ok:
    prof[(r["AM"], r["MB"], r["AB"])].append(r["triad"])
multi = {p: vs for p, vs in prof.items() if max(vs) - min(vs) > EPS}
print(f"H1 profiles {len(prof)}, profiles with >1 triad phi value {len(multi)} -> {v(len(multi) > 0)}")
for p in sorted(multi, key=lambda p: -len(multi[p]))[:5]:
    vals = sorted(set(round(x, 6) for x in multi[p]))
    print(f"   profile AM={p[0]:.6f} MB={p[1]:.6f} AB={p[2]:.6f}: {len(multi[p])} cells, triad values {vals}")

h2 = [r for r in ok if r["triad"] > EPS and max(r["AM"], r["MB"], r["AB"]) <= EPS]
print(f"H2 cells with triad phi > 0 and all pairs 0: {len(h2)} -> {v(len(h2) > 0)}")
h3 = [r for r in ok if abs(r["AB"]) > EPS]
print(f"H3 cells with phi_AB != 0: {len(h3)} -> {v(len(h3) == 0)}")


def both(fm):
    fm = int(fm)
    da = any(((fm >> (a | (b << 1))) & 1) != ((fm >> ((1 - a) | (b << 1))) & 1) for a in (0, 1) for b in (0, 1))
    db = any(((fm >> (a | (b << 1))) & 1) != ((fm >> (a | ((1 - b) << 1))) & 1) for a in (0, 1) for b in (0, 1))
    return da and db


pos = [r for r in ok if r["triad"] > EPS]
bad = [r for r in pos if not (both(r["fM"]) and r["fA"] in ("2", "3") and r["fB"] in ("2", "3"))]
print(f"H4 triad phi > 0 cells {len(pos)}, outside the predicted rules {len(bad)} -> {v(len(bad) == 0)}")
beat = [r for r in pos if r["triad"] > max(r["AM"], r["MB"], r["AB"]) + EPS]
print(f"H5 triad beats best pair {len(beat)}/{len(pos)} = {len(beat)/max(len(pos),1):.4f} -> {v(len(beat) >= len(pos) / 2)}")

# descriptive
zero_twin = [r for r in pos if any(x <= EPS for x in prof[(r["AM"], r["MB"], r["AB"])])]
print(f"D1 triad-positive cells sharing a profile with a triad-zero cell: {len(zero_twin)}/{len(pos)}")
print(f"D2 distinct triad phi values: {sorted(set(round(r['triad'], 6) for r in ok))}")
below = [r for r in pos if r["triad"] < max(r["AM"], r["MB"], r["AB"]) - EPS]
print(f"D3 triad-positive cells where a pair beats the triad: {len(below)}")
