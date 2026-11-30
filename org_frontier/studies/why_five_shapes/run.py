"""Why the determining pair sets are complete bipartite graphs (see hypotheses.md).

Run from the repo root: python org_frontier/studies/why_five_shapes/run.py [--quick] [--write]
Analysis only: reads the stored tie tables of state_pattern_shapes; no new PyPhi run.
"""
import argparse, itertools, json, time
from pathlib import Path

HERE = Path(__file__).parent
SRC = HERE.parent / "state_pattern_shapes" / "results" / "results.json"
EPS = 1e-9
PERMS = list(itertools.permutations(range(4)))
FEATS = [(a, b) for a in range(4) for b in range(a + 1, 4)]


def moved(c, p):
    new = [0] * 5
    for m in range(4):
        new[p[m]] = (c >> m) & 1
    new[4] = (c >> 4) & 1
    return sum(b << i for i, b in enumerate(new))


def bits4(c):
    return tuple((c >> m) & 1 for m in range(4))


def bitS(c):
    return (c >> 4) & 1


def support(s):
    return frozenset(i for i in range(4) if s[i])


def feat_vec(p):
    return tuple(p[a] < p[b] for a, b in FEATS)


def min_feature_set(verdict):
    for r in range(7):
        for S in itertools.combinations(range(6), r):
            seen, ok = {}, True
            for p, val in zip(PERMS, verdict):
                key = tuple(feat_vec(p)[i] for i in S)
                if seen.setdefault(key, val) != val:
                    ok = False
                    break
            if ok:
                return frozenset(FEATS[i] for i in S)


def relevant_strings(ties, binding):
    causes = list(dict.fromkeys(t[0] for t in ties))
    use0 = any(bitS(c) == 0 for c in causes)
    trel = [c for c in causes if bitS(c) == (0 if use0 else 1)]
    strings = sorted({bits4(c) for c in trel})
    in_b = {bits4(c) for c in trel if c in binding}
    return strings, in_b


def support_minimal(strings):
    out = []
    for s in strings:
        sup = support(s)
        if any(t != s and support(t) < sup for t in strings):
            continue
        out.append(s)
    return out


def sides(mins, in_b):
    plus, minus = set(), set()
    for s in mins:
        (plus if s in in_b else minus).update(support(s))
    return frozenset(plus), frozenset(minus)


def in_scope(st):
    causes = [t[0] for t in st["ties"]]
    binding = frozenset(t[0] for t in st["ties"] if t[2] > EPS)
    return len(set(causes)) >= 2 and bool(binding)


def analyse_state(st):
    ties = st["ties"]
    causes = [t[0] for t in ties]
    binding = frozenset(t[0] for t in ties if t[2] > EPS)
    winners, verdict = [], []
    for p in PERMS:
        pick = min(causes, key=lambda c: moved(c, p))
        winners.append(bits4(pick))
        verdict.append(pick in binding)
    possible = frozenset(winners)
    strings, in_b = relevant_strings(ties, binding)
    mins = frozenset(support_minimal(strings))
    plus, minus = sides(mins, in_b)
    predicted = frozenset(tuple(sorted((a, b))) for a in plus for b in minus if a != b)
    actual = frozenset(tuple(sorted(e)) for e in min_feature_set(verdict))
    return dict(
        state=st["state"],
        n_true=sum(verdict),
        winners_eq_minimal=possible == mins,
        disjoint=plus.isdisjoint(minus),
        edges_eq=predicted == actual,
        plus=sorted(plus),
        minus=sorted(minus),
        both_sides=bool(plus) and bool(minus),
        always_true=all(verdict),
        never=not any(verdict),
        n_edges=len(actual),
    )


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--write", action="store_true")
    args = ap.parse_args()
    data = json.loads(SRC.read_text())
    classes = data["classes"]
    print(f"classes {len(classes)}")
    if args.quick:
        return
    t0 = time.time()
    rows = []
    n_states = n_w = n_d = n_e = 0
    h4_has = h4_ok = h5_has = h5_ok = h6_has = h6_ok = 0
    for cl in classes:
        states = []
        has_always = has_both = False
        for st in cl["states"]:
            if not in_scope(st):
                continue
            row = analyse_state(st)
            states.append(row)
            n_states += 1
            n_w += int(row["winners_eq_minimal"])
            n_d += int(row["disjoint"])
            n_e += int(row["edges_eq"])
            if row["always_true"]:
                has_always = True
            if row["both_sides"]:
                has_both = True
        # class binding set from stored ties
        binds = 0
        for p in PERMS:
            ok = False
            for st in cl["states"]:
                if not in_scope(st):
                    continue
                causes = [t[0] for t in st["ties"]]
                binding = frozenset(t[0] for t in st["ties"] if t[2] > EPS)
                if min(causes, key=lambda c: moved(c, p)) in binding:
                    ok = True
                    break
            binds += int(ok)
        sensitive = 0 < binds < 24
        if has_always:
            h4_has += 1
            h4_ok += int(binds == 24)
        if sensitive:
            h5_has += 1
            h5_ok += int(has_both)
        if (not has_always) and (not has_both):
            h6_has += 1
            h6_ok += int(binds == 0)
        rows.append(dict(
            rep=cl["rep"], binds=binds, sensitive=sensitive,
            has_always=has_always, has_both=has_both, states=states,
        ))
    seconds = time.time() - t0
    score = dict(
        classes=len(rows),
        states_in_scope=n_states,
        h1_winners_eq_minimal=n_w,
        h2_disjoint=n_d,
        h3_edges_eq=n_e,
        h4_always_true_classes=h4_has,
        h4_all_bind=h4_ok,
        h5_sensitive_classes=h5_has,
        h5_has_both_sides=h5_ok,
        h6_neither_classes=h6_has,
        h6_never_bind=h6_ok,
        seconds=round(seconds, 3),
    )
    print(json.dumps(score, indent=1))
    if args.write:
        (HERE / "results").mkdir(exist_ok=True)
        (HERE / "results" / "results.json").write_text(json.dumps(dict(score=score, rows=rows), separators=(",", ":")) + "\n")
        (HERE / "results" / "score.json").write_text(json.dumps(score, indent=1) + "\n")


if __name__ == "__main__":
    main()
