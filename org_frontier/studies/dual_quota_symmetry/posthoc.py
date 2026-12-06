"""Post-hoc (after results.json; not pre-registered): is whole Phi constant on each orbit of party permutations and duality, and how many orbits share a value?

Run from the repo root: python org_frontier/studies/dual_quota_symmetry/posthoc.py --write   (reads results/results.json, no Phi computed)
For each point, the tables of the family F and the random tables with their duals (the latter group excludes tables already in F) are grouped by orbit under
(permute the parties, take the dual table). Reported: number of tables and orbits, number of distinct whole-Phi values over orbits, and the number of orbits that contain two different whole-Phi values.
"""
import argparse
import itertools
import json
import sys
from pathlib import Path

HERE = Path(__file__).parent


def permute(table, n, perm):
    out = []
    for x in range(2 ** n):
        y = 0
        for i in range(n):
            if (x >> i) & 1:
                y |= 1 << perm[i]
        out.append(table[y])
    return tuple(out)


def dual(table, n):
    m = 2 ** n - 1
    return tuple(1 - table[m ^ x] for x in range(2 ** n))


def orbit(table, n):
    seen = set()
    for p in itertools.permutations(range(n)):
        t = permute(table, n, p)
        seen.add(t)
        seen.add(dual(t, n))
    return frozenset(seen)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--write", action="store_true")
    args = ap.parse_args()
    res = json.loads((HERE / "results" / "results.json").read_text())
    fam = {(len(r["weights"]), tuple(r["table"])) for r in res["rules"]}
    out = {}
    for pt in ((0.25, 0.43), (0.15, 0.30)):
        rows = {(r["n"], tuple(r["table"])): r["whole"] for r in res["phi"] if (r["eta"], r["eps"]) == pt and not r["onesided"]}
        for name, sel in (("F", lambda k: k in fam), ("random", lambda k: k not in fam)):
            ks = [k for k in rows if sel(k)]
            orbs = {}
            for k in ks:
                orbs.setdefault(orbit(k[1], k[0]), []).append(k)
            vals = sorted(rows[v[0]] for v in orbs.values())
            distinct = 1 + sum(1 for i in range(1, len(vals)) if vals[i] - vals[i - 1] > 1e-6)
            mixed = sum(1 for v in orbs.values() if max(rows[k] for k in v) - min(rows[k] for k in v) > 1e-9)
            out[f"{pt} {name}"] = dict(tables=len(ks), orbits=len(orbs), distinct_whole_phi_over_orbits=distinct, orbits_with_two_different_phi=mixed)
            print(pt, name, out[f"{pt} {name}"], flush=True)
    if args.write:
        (HERE / "results" / "posthoc.json").write_text(json.dumps(out, indent=1) + "\n")


if __name__ == "__main__":
    sys.exit(main())
