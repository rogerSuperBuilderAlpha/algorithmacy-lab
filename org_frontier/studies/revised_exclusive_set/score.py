"""Score the pre-registered three-group clause on published exclusive_set_one_sided results.

Run from the repo root: python org_frontier/studies/revised_exclusive_set/score.py [--write]
Hypotheses were fixed in hypotheses.md before any run of this script.
"""
import json, sys
from pathlib import Path

HERE = Path(__file__).parent
ROOT = Path(__file__).resolve().parents[3]
PUBLISHED = ROOT / "org_frontier" / "studies" / "exclusive_set_one_sided" / "results" / "results.json"


def edges_of(pairs):
    return {tuple(sorted(e)) for e in pairs}


def three_group(plus_u, minus_u):
    """Complete three-group diagram on (A-B, B-A, A∩B); empty groups allowed."""
    a, b = set(plus_u), set(minus_u)
    parts = [a - b, b - a, a & b]
    edges = set()
    for i in range(3):
        for j in range(i + 1, 3):
            for x in parts[i]:
                for y in parts[j]:
                    edges.add(tuple(sorted((x, y))))
    return edges


def score(records):
    n = n_overlap = n_disjoint = 0
    h1 = h2 = h3 = 0
    overlap_misses = []
    disjoint_misses = []
    for rec in records:
        for st in rec["states"]:
            n += 1
            actual = edges_of(st["actual"]) if st["actual"] is not None else None
            predicted = three_group(st["plus_union"], st["minus_union"])
            ok = actual is not None and predicted == actual
            h3 += int(ok)
            if st["disjoint"]:
                n_disjoint += 1
                h2 += int(ok)
                if not ok:
                    disjoint_misses.append(dict(m=rec["m"], state=st["state"],
                                               actual=st["actual"],
                                               predicted=sorted(predicted)))
            else:
                n_overlap += 1
                h1 += int(ok)
                if not ok:
                    overlap_misses.append(dict(m=rec["m"], state=st["state"],
                                              plus_union=st["plus_union"],
                                              minus_union=st["minus_union"],
                                              actual=st["actual"],
                                              predicted=sorted(predicted)))
    return dict(
        published_records=len(records),
        states_in_scope=n,
        overlapping_states=n_overlap,
        disjoint_union_states=n_disjoint,
        h1_overlap_eq=h1,
        h2_disjoint_eq=h2,
        h3_all_eq=h3,
        h4_single_clause=True,
        overlap_misses=overlap_misses,
        disjoint_misses=disjoint_misses,
    )


def main():
    recs = json.loads(PUBLISHED.read_text())["records"]
    sc = score(recs)
    print(json.dumps(sc, indent=2))
    if "--write" in sys.argv:
        (HERE / "results").mkdir(exist_ok=True)
        (HERE / "results" / "score.json").write_text(json.dumps(sc, indent=2) + "\n")
        # keep a pointer to the published data rather than copying the large table
        (HERE / "results" / "results.json").write_text(json.dumps(dict(
            source="org_frontier/studies/exclusive_set_one_sided/results/results.json",
            score=sc,
        ), indent=2) + "\n")


if __name__ == "__main__":
    main()
