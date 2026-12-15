"""reachability_holdout: post-hoc descriptives (written after the scored run; not pre-registered).

python -m org_frontier.studies.reachability_holdout.posthoc
Which forms bind, how large Phi gets, and the largest predecessor count among positive cells.
"""

import csv
from collections import Counter
from pathlib import Path

from org_frontier.studies.reachability_holdout.run import NAMES, TOL, label, rule_A, rule_B, st, states

HERE = Path(__file__).parent / "results"


def main():
    for part in ("A", "B"):
        n = 3 if part == "A" else 4
        sts = states(n)
        vals, forms, maxpre, binders = Counter(), 0, 0, []
        top = (0.0, None, None)
        for row in csv.DictReader(open(HERE / f"part_{part.lower()}.csv")):
            params = (int(row["p1"]), int(row["p2"]), int(row["p3"])) if part == "A" else (int(row["p1"]), int(row["p2"]))
            rule = rule_A(*params) if part == "A" else rule_B(*params)
            pre = Counter(st(rule(s)) for s in sts)
            phis = [float(x) for x in row["phi"].split(";")]
            pos = [(i, p) for i, p in enumerate(phis) if p > TOL]
            forms += 1
            if pos:
                binders.append((params, [st(sts[i]) for i, _ in pos]))
                for i, p in pos:
                    vals[round(p, 6)] += 1
                    maxpre = max(maxpre, pre[st(sts[i])])
                    if p > top[0]:
                        top = (p, label(part, params), st(sts[i]))
        print(f"Part {part}: forms={forms} binding={len(binders)}; positive cells by value: "
              + ", ".join(f"{v}: {c}" for v, c in sorted(vals.items(), reverse=True)))
        print(f"  largest Phi {top[0]:.6f} at {top[1]} state {top[2]}")
        print(f"  largest predecessor count among positive cells: {maxpre} of {len(sts)} states")
        pc = Counter(len(s) for _, s in binders)
        print("  binding forms by number of positive states: " + ", ".join(f"{k}: {v}" for k, v in sorted(pc.items())))
        if part == "A":
            print("  binding forms by f: " + ", ".join(f"{NAMES[k]}: {v}" for k, v in sorted(Counter(p[0] for p, _ in binders).items())))
        else:
            print("  binding forms by g (top 6): " + ", ".join(f"{k}: {v}" for k, v in Counter(p[0] for p, _ in binders).most_common(6)))
        print("  first binders: " + "; ".join(f"{label(part, p)} -> {s}" for p, s in binders[:3]))


if __name__ == "__main__":
    main()
