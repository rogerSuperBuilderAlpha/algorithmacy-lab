"""reachability_holdout: score hypotheses H1-H6 from results/part_a.csv and results/part_b.csv.

python -m org_frontier.studies.reachability_holdout.score
Rules are rebuilt from the saved form parameters; predecessors come from the noiseless rule.
"""

import csv
from pathlib import Path

from org_frontier.studies.reachability_holdout.run import TOL, rule_A, rule_B, st, states

HERE = Path(__file__).parent / "results"


def load(part):
    n = 3 if part == "A" else 4
    sts = states(n)
    cells = []
    for row in csv.DictReader(open(HERE / f"part_{part.lower()}.csv")):
        if part == "A":
            rule = rule_A(int(row["p1"]), int(row["p2"]), int(row["p3"]))
        else:
            rule = rule_B(int(row["p1"]), int(row["p2"]))
        phis = [float(x) for x in row["phi"].split(";")]
        causes, effects = row["cause"].split(";"), row["effect"].split(";")
        pre = {}
        for s in sts:
            pre.setdefault(st(rule(s)), []).append(st(s))
        binds = any(p > TOL for p in phis)
        for i, s in enumerate(sts):
            k = st(s)
            cells.append(dict(pos=phis[i] > TOL, npre=len(pre.get(k, [])), binds=binds,
                              cause_pre=causes[i] in pre.get(k, []), eff_next=effects[i] == st(rule(s))))
    return cells, sum(1 for c in cells if c["binds"]) // len(sts)


def share(cs):
    return (sum(c["pos"] for c in cs), len(cs))


def main():
    verdict = {}
    for part in ("A", "B"):
        cells, nbind = load(part)
        pos = [c for c in cells if c["pos"]]
        bind = [c for c in cells if c["binds"]]
        print(f"Part {part}: cells={len(cells)} positive={len(pos)} binding forms={nbind} binder cells={len(bind)}")
        by = {}
        for c in bind:
            by.setdefault(c["npre"], []).append(c)
        print("  binder cells by predecessors (positive/total): "
              + ", ".join(f"{n}: {share(v)[0]}/{share(v)[1]}" for n, v in sorted(by.items())))
        allby = {}
        for c in cells:
            allby.setdefault(c["npre"], []).append(c)
        print("  all cells by predecessors (positive/total): "
              + ", ".join(f"{n}: {share(v)[0]}/{share(v)[1]}" for n, v in sorted(allby.items())))
        h1 = [c for c in cells if c["npre"] == 0 and c["pos"]]
        h2 = [c for c in pos if not c["cause_pre"]]
        one = share(by.get(1, []))
        h3 = 0 < one[0] < one[1]
        h4 = [c for c in pos if c["npre"] >= 4]
        two = share(by.get(2, []))
        hi = [c for n, v in by.items() if n >= 3 for c in v]
        hi_s = share(hi)
        sh = lambda t: t[0] / t[1] if t[1] else float("nan")  # noqa: E731
        h5 = bool(two[1] and one[1] and hi_s[1]) and sh(two) > sh(one) and sh(two) > sh(hi_s)
        eff = sum(c["eff_next"] for c in cells)
        h6 = eff / len(cells) >= 0.98
        print(f"  unreachable cells={sum(c['npre'] == 0 for c in cells)}, of which positive={len(h1)}")
        print(f"  positive with cause a predecessor={len(pos) - len(h2)}/{len(pos)}")
        print(f"  one-predecessor binder cells positive={one[0]}/{one[1]}; two={two[0]}/{two[1]}; three or more={hi_s[0]}/{hi_s[1]}")
        print(f"  positive cells with 4 or more predecessors={len(h4)}")
        print(f"  specified effect = noiseless next state in {eff}/{len(cells)} cells ({100 * eff / len(cells):.2f}%)")
        for k, v in (("H1", not h1), ("H2", not h2), ("H3", h3), ("H4", not h4), ("H5", h5), ("H6", h6)):
            verdict.setdefault(k, {})[part] = v
    for k, v in verdict.items():
        print(f"{k}: {'SUPPORTED' if all(v.values()) else 'REFUTED'} (A {'holds' if v['A'] else 'fails'}, B {'holds' if v['B'] else 'fails'})")


if __name__ == "__main__":
    main()
