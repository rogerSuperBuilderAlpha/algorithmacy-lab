"""onset_all_cuts: builds the table sets, the eta grid and the formula values WITHOUT evaluating any phi (no cause/effect repertoire is computed).
Writes tables.json. The only PyPhi call is the partition enumerator, used to record where in the enumeration order the cut 'all voters -> S' falls."""
import json, math, sys
from pathlib import Path
import numpy as np
HERE = Path(__file__).parent
sys.path.insert(0, str(HERE.parents[2]))
from pyphi.partition import system_partitions

OUT = HERE / "tables.json"
# source tables: #1476 (onset_closed_form) and #1489 (onset_equation_out_of_sample), non-dummy only
OLD = {  # name: (weights, quota)   (#1476 brackets and new predictions, from its study.py)
    "1of2": ((1, 1), 1), "1of3": ((1, 1, 1), 1), "1of4": ((1,) * 4, 1), "2of4": ((1,) * 4, 2), "w211q2": ((2, 1, 1), 2),
    "w2111q2": ((2, 1, 1, 1), 2), "w3211q2": ((3, 2, 1, 1), 2), "w3211q3": ((3, 2, 1, 1), 3), "1of5": ((1,) * 5, 1), "2of5": ((1,) * 5, 2),
    "w21111q2": ((2, 1, 1, 1, 1), 2), "w21111q3": ((2, 1, 1, 1, 1), 3), "w31111q2": ((3, 1, 1, 1, 1), 2), "w22111q2": ((2, 2, 1, 1, 1), 2),
}
Q = (0.25, 0.5, 0.75)  # fractions of the way from eta* to 1/2


def table_of(w, q):
    n = len(w)
    return tuple(int(sum(wi * ((x >> i) & 1) for i, wi in enumerate(w)) >= q) for x in range(2 ** n))


def p1(t, n, e):
    return sum(t[x] * e ** bin(x).count("1") * (1 - e) ** (n - bin(x).count("1")) for x in range(2 ** n))


def ii(p, u):
    return p * (math.log2(p / u) + 1) if p > 0 else 0.0


def gap(t, n, e):
    a, f = p1(t, n, e), sum(t) / 2 ** n
    return ii(a, f) - ii(1 - a, 1 - f)


def root(t, n):
    prev, k = 1e-6, 1
    if gap(t, n, prev) > 0:
        return 0.0
    while prev < 0.5 - 1e-4:
        cur = min(1e-6 + k * 1e-4, 0.5 - 1e-9)
        if gap(t, n, cur) > 0:
            lo, hi = prev, cur
            while hi - lo > 1e-13:
                m = (lo + hi) / 2
                lo, hi = (lo, m) if gap(t, n, m) > 0 else (m, hi)
            return hi
        prev, k = cur, k + 1
    return None


def formula(t, n, e):
    a, f = p1(t, n, e), sum(t) / 2 ** n
    return a * math.log2(a / f)


def cut_positions(n):
    """0-based positions in the SET_UNI/BI enumeration of the cut matrices: voters -> S (ones at rows 1..n, column 0) and S -> voters (ones at row 0, columns 1..n)."""
    pos, cnt = {}, 0
    for i, p in enumerate(system_partitions(tuple(range(n + 1)), node_labels=None, partition_scheme="SET_UNI/BI")):
        c = np.asarray(p.cut_matrix(n + 1))
        ones = sorted(map(tuple, zip(*np.nonzero(c))))
        if ones == [(i_, 0) for i_ in range(1, n + 1)]:
            pos["voters_to_S"] = i
        if ones == [(0, j) for j in range(1, n + 1)]:
            pos["S_to_voters"] = i
        cnt += 1
    pos["n_cuts"] = cnt
    return pos


def main():
    tabs, seen = [], {}
    for name, (w, q) in OLD.items():
        tabs.append(dict(name=name, source="#1476", n=len(w), w=list(w), q=q, table=list(table_of(w, q))))
    d = json.loads(Path("/workspace/fs45/repo/org_frontier/studies/onset_equation_out_of_sample/results/results.json").read_text())
    for x in d["tables"]:
        if x["dummy"] != 0:
            continue
        tabs.append(dict(name=x["name"], source="#1489", n=x["n"], w=x["w"], q=x["q"], table=list(table_of(tuple(x["w"]), x["q"])), published_eta_star=x["eta_star"]))
    out, dup = [], 0
    for x in tabs:
        key = tuple(x["table"])
        if key in seen:
            dup += 1
            seen[key].setdefault("also", []).append(x["name"])
            continue
        seen[key] = x
        n, t = x["n"], key
        r = root(t, n)
        f = sum(t) / 2 ** n
        x["f"], x["eta_star"] = f, r
        if "published_eta_star" in x:
            assert abs(x["published_eta_star"] - r) < 1e-9, (x["name"], x["published_eta_star"], r)
        etas = [("below_0.8", 0.8 * r), ("below_5e-6", r - 5e-6), ("above_5e-6", r + 5e-6)] + [(f"above_q{q}", r + q * (0.5 - r)) for q in Q]
        x["grid"] = [dict(label=l, eta=e, p1=p1(t, n, e), formula=formula(t, n, e) if p1(t, n, e) < f else None) for l, e in etas]
        out.append(x)
    pos = {n: cut_positions(n) for n in (2, 3, 4, 5)}
    json.dump(dict(tables=out, cut_positions=pos, duplicates_dropped=dup), open(OUT, "w"), indent=1)
    from collections import Counter
    print("tables", len(out), "duplicates dropped", dup, dict(Counter((x["source"], x["n"]) for x in out)))
    print("cut positions", pos)


if __name__ == "__main__":
    main()
