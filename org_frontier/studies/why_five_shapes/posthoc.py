"""Post-hoc (not pre-registered): two-clause repair of the six overlap states, and the four no-in-scope classes.
Run: python org_frontier/studies/why_five_shapes/posthoc.py [--write]"""
import itertools, json, sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).parent
SRC = HERE.parent / "state_pattern_shapes" / "results" / "results.json"
OURS = HERE / "results" / "results.json"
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


def support(s):
    return frozenset(i for i in range(4) if s[i])


def min_feature_set(verdict):
    def feat_vec(p):
        return tuple(p[a] < p[b] for a, b in FEATS)

    for r in range(7):
        for S in itertools.combinations(range(6), r):
            seen, ok = {}, True
            for p, val in zip(PERMS, verdict):
                key = tuple(feat_vec(p)[i] for i in S)
                if seen.setdefault(key, val) != val:
                    ok = False
                    break
            if ok:
                return frozenset(tuple(sorted(FEATS[i])) for i in S)


def gtype(edges):
    if not edges:
        return "empty"
    deg = Counter()
    for a, b in edges:
        deg[a] += 1
        deg[b] += 1
    ds = tuple(sorted(deg.values(), reverse=True))
    n = len(edges)
    return {1: "single", 2: "vee", 3: "star" if ds == (3, 1, 1, 1) else f"three-{ds}", 4: "C4" if ds == (2, 2, 2, 2) else f"four-{ds}"}.get(n, f"{n}-{ds}")


def in_scope(st):
    causes = [t[0] for t in st["ties"]]
    binding = frozenset(t[0] for t in st["ties"] if t[2] > EPS)
    return len(set(causes)) >= 2 and bool(binding)


data = json.loads(SRC.read_text())
ours = json.loads(OURS.read_text())
two_clause_ok = 0
overlap = []
types = Counter()
for cl in data["classes"]:
    for st in cl["states"]:
        if not in_scope(st):
            continue
        causes = [t[0] for t in st["ties"]]
        binding = frozenset(t[0] for t in st["ties"] if t[2] > EPS)
        winners, verdict = [], []
        for p in PERMS:
            pick = min(causes, key=lambda c: moved(c, p))
            winners.append(bits4(pick))
            verdict.append(pick in binding)
        actual = min_feature_set(verdict)
        plus = set()
        minus = set()
        w_plus = [w for w, v in zip(winners, verdict) if v]
        w_minus = [w for w, v in zip(winners, verdict) if not v]
        for w in w_plus:
            plus |= set(support(w))
        for w in w_minus:
            minus |= set(support(w))
        if plus.isdisjoint(minus):
            pred = frozenset(tuple(sorted((a, b))) for a in plus for b in minus if a != b)
        else:
            ip = set.intersection(*[set(support(w)) for w in w_plus]) if w_plus else set()
            im = set.intersection(*[set(support(w)) for w in w_minus]) if w_minus else set()
            pred = frozenset(tuple(sorted((a, b))) for a in ip for b in im if a != b)
            overlap.append(dict(rep=cl["rep"], state=st["state"], type=gtype(actual), plus=sorted(plus), minus=sorted(minus)))
        two_clause_ok += int(pred == actual)
        types[gtype(actual)] += 1

no_scope = []
by = {c["rep"]: c for c in data["classes"]}
for row in ours["rows"]:
    if row["states"]:
        continue
    cl = by[row["rep"]]
    full = 0
    for p in PERMS:
        best = 0.0
        for st in cl["states"]:
            if not st["ties"]:
                continue
            pick = min(st["ties"], key=lambda t: moved(t[0], p))
            best = max(best, pick[2])
        full += int(best > EPS)
    no_scope.append(dict(rep=row["rep"], in_scope_binds=row["binds"], full_class_binds=full))

out = dict(
    two_clause_ok=two_clause_ok,
    states=sum(types.values()),
    overlap_states=overlap,
    graph_types=dict(types),
    no_in_scope_classes=no_scope,
)
print(json.dumps(out, indent=1))
if "--write" in sys.argv:
    (HERE / "results" / "posthoc.json").write_text(json.dumps(out, indent=1) + "\n")
