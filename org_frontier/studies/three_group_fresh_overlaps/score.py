"""Score the pre-registered three-group clause on the seed-1 sample.

Run from the repo root: python org_frontier/studies/three_group_fresh_overlaps/score.py
Hypotheses were fixed in hypotheses.md before any run of run.py or this script.
"""
import json, sys
from pathlib import Path

HERE = Path(__file__).parent
RESULTS = HERE / "results" / "results.json"


def edges_of(pairs):
    return {tuple(sorted(e)) for e in pairs} if pairs is not None else None


def three_group(plus_u, minus_u):
    a, b = set(plus_u), set(minus_u)
    parts = [a - b, b - a, a & b]
    edges = set()
    for i in range(3):
        for j in range(i + 1, 3):
            for x in parts[i]:
                for y in parts[j]:
                    edges.add(tuple(sorted((x, y))))
    return edges


def score(payload):
    recs = payload["records"]
    n = n_overlap = n_disjoint = 0
    h1 = h2 = h3 = 0
    overlap_misses = []
    disjoint_misses = []
    n_effect = 0
    for rec in recs:
        if rec.get("effect_ties"):
            n_effect += 1
            continue
        for st in rec["states"]:
            n += 1
            actual = edges_of(st["actual"])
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
                    overlap_misses.append(dict(
                        m=rec["m"], state=st["state"],
                        plus_union=st["plus_union"], minus_union=st["minus_union"],
                        actual=st["actual"], predicted=sorted(predicted),
                        is_superset=(actual is not None and predicted > actual),
                    ))
    misses_super = all(m["is_superset"] for m in overlap_misses)
    # H4 vacuously true if no overlapping misses
    h4 = True if not overlap_misses else misses_super
    meta = payload.get("meta", {})
    out = dict(
        rules=len(recs),
        effect_tie_rules=n_effect,
        states_in_scope=n,
        overlapping_states=n_overlap,
        disjoint_union_states=n_disjoint,
        h1_overlap_eq=h1,
        h1_n=n_overlap,
        h2_disjoint_eq=h2,
        h2_n=n_disjoint,
        h3_all_eq=h3,
        h3_n=n,
        h4_misses_are_supersets=h4,
        h5_overlap_appears=n_overlap >= 1,
        intersection_with_seed0=meta.get("intersection_with_compare_seed"),
        seconds=payload.get("seconds"),
        overlap_misses=overlap_misses,
        disjoint_misses=disjoint_misses,
    )
    return out


def main():
    payload = json.loads(RESULTS.read_text())
    sc = score(payload)
    print(json.dumps({k: v for k, v in sc.items() if k not in ("overlap_misses", "disjoint_misses")}, indent=2))
    print(json.dumps(dict(
        overlap_misses=len(sc["overlap_misses"]),
        disjoint_misses=len(sc["disjoint_misses"]),
        h4_misses_are_supersets=sc["h4_misses_are_supersets"],
        h5_overlap_appears=sc["h5_overlap_appears"],
    )))
    if "--write" in sys.argv:
        (HERE / "results").mkdir(exist_ok=True)
        (HERE / "results" / "score.json").write_text(json.dumps(sc, indent=2) + "\n")


if __name__ == "__main__":
    main()
