"""Exploratory census of the 19 published overlap cases.

Run from the repo root: python org_frontier/studies/nineteen_overlap_census/score.py
Hypotheses were fixed in hypotheses.md before any run of this script.
No new PyPhi: this rereads three published results files on this checkout.
"""
import json, sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).parent
ROOT = Path(__file__).resolve().parents[3]
SOURCES = [
    dict(
        study="exclusive_set_one_sided",
        family="five-party-seed0",
        n_parties=5,
        s_bit=5,
        path=ROOT / "org_frontier/studies/exclusive_set_one_sided/results/results.json",
    ),
    dict(
        study="three_group_fresh_overlaps",
        family="five-party-seed1",
        n_parties=5,
        s_bit=5,
        path=ROOT / "org_frontier/studies/three_group_fresh_overlaps/results/results.json",
    ),
    dict(
        study="three_group_four_party",
        family="four-party-seed0",
        n_parties=4,
        s_bit=4,
        path=ROOT / "org_frontier/studies/three_group_four_party/results/results.json",
    ),
]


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


def is_containment(plus_u, minus_u):
    a, b = set(plus_u), set(minus_u)
    return bool(a and b and (a < b or b < a))


def leftover_shape(plus_u, minus_u):
    a, b = set(plus_u), set(minus_u)
    left = sorted((len(a - b), len(b - a)))
    return tuple(left)


def census():
    cases = []
    for src in SOURCES:
        payload = json.loads(src["path"].read_text())
        for rec in payload["records"]:
            if rec.get("effect_ties"):
                continue
            for st in rec["states"]:
                if st.get("disjoint"):
                    continue
                plus_u = list(st["plus_union"])
                minus_u = list(st["minus_union"])
                a, b = set(plus_u), set(minus_u)
                actual = edges_of(st["actual"])
                predicted = three_group(plus_u, minus_u)
                extras = sorted(predicted - actual) if actual is not None else None
                dropped = sorted(actual - predicted) if actual is not None else None
                ok = actual is not None and predicted == actual
                is_super = actual is not None and predicted > actual
                if ok:
                    verdict = "match"
                elif is_super:
                    verdict = "strict-superset-miss"
                else:
                    verdict = "other-miss"
                containment = is_containment(plus_u, minus_u)
                cases.append(dict(
                    study=src["study"],
                    family=src["family"],
                    m=rec["m"],
                    state=st["state"],
                    mediator_on=bool(st["state"] & (1 << src["s_bit"])),
                    plus_union=sorted(plus_u),
                    minus_union=sorted(minus_u),
                    plus_size=len(a),
                    minus_size=len(b),
                    intersection_size=len(a & b),
                    leftover_plus=len(a - b),
                    leftover_minus=len(b - a),
                    leftover_shape=list(leftover_shape(plus_u, minus_u)),
                    containment=containment,
                    proper_overlap=(not containment),
                    actual=st["actual"],
                    predicted=sorted(predicted),
                    n_extras=len(extras) if extras is not None else None,
                    n_dropped=len(dropped) if dropped is not None else None,
                    extras=extras,
                    dropped=dropped,
                    verdict=verdict,
                ))

    n = len(cases)
    n_match = sum(c["verdict"] == "match" for c in cases)
    n_super = sum(c["verdict"] == "strict-superset-miss" for c in cases)
    n_other = sum(c["verdict"] == "other-miss" for c in cases)
    n_cont = sum(c["containment"] for c in cases)
    n_proper = sum(c["proper_overlap"] for c in cases)
    matches = [c for c in cases if c["verdict"] == "match"]
    supers = [c for c in cases if c["verdict"] == "strict-superset-miss"]
    others = [c for c in cases if c["verdict"] == "other-miss"]

    other_ok = (
        n_other == 1
        and others[0]["m"] == 1753521664
        and others[0]["state"] == 63
        and others[0]["proper_overlap"] is True
        and others[0]["family"] == "five-party-seed1"
    )

    def split(rows):
        return dict(
            n=len(rows),
            containment=sum(c["containment"] for c in rows),
            proper_overlap=sum(c["proper_overlap"] for c in rows),
        )

    def dist(key, rows=None):
        rows = cases if rows is None else rows
        c = Counter(tuple(r[key]) if isinstance(r[key], list) else r[key] for r in rows)
        return {str(k): v for k, v in sorted(c.items(), key=lambda kv: (str(type(kv[0])), kv[0]))}

    match_shapes = sorted({tuple(c["leftover_shape"]) for c in matches})
    super_shapes = sorted({tuple(c["leftover_shape"]) for c in supers})

    out = dict(
        n_overlaps=n,
        n_matches=n_match,
        n_strict_superset_misses=n_super,
        n_other_misses=n_other,
        c1_checksum_ok=(n == 19 and n_match == 5 and n_super == 13 and n_other == 1),
        n_containment=n_cont,
        n_proper_overlap=n_proper,
        c2_containment_plus_proper=n_cont + n_proper,
        matches_split=split(matches),
        strict_superset_misses_split=split(supers),
        c5_other_miss_is_published_proper_overlap=other_ok,
        intersection_size_distribution=dist("intersection_size"),
        leftover_shape_distribution=dist("leftover_shape"),
        leftover_shape_distribution_by_verdict=dict(
            match=dist("leftover_shape", matches),
            strict_superset_miss=dist("leftover_shape", supers),
            other_miss=dist("leftover_shape", others),
        ),
        mediator_on_count=sum(c["mediator_on"] for c in cases),
        mediator_on_by_verdict=dict(
            match=sum(c["mediator_on"] for c in matches),
            match_n=len(matches),
            strict_superset_miss=sum(c["mediator_on"] for c in supers),
            strict_superset_miss_n=len(supers),
            other_miss=sum(c["mediator_on"] for c in others),
            other_miss_n=len(others),
        ),
        all_matches_share_one_leftover_shape=len(match_shapes) == 1,
        match_leftover_shapes=[list(s) for s in match_shapes],
        all_strict_superset_misses_share_one_leftover_shape=len(super_shapes) == 1,
        strict_superset_miss_leftover_shapes=[list(s) for s in super_shapes],
        cases=cases,
    )
    return out


def main():
    sc = census()
    skip = {"cases"}
    print(json.dumps({k: v for k, v in sc.items() if k not in skip}, indent=2))
    if "--write" in sys.argv:
        (HERE / "results").mkdir(exist_ok=True)
        (HERE / "results" / "census.json").write_text(json.dumps(sc, indent=2) + "\n")
        print("wrote results/census.json")


if __name__ == "__main__":
    main()
