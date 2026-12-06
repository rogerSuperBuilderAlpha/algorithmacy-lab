"""Post-hoc (not pre-registered): graph type of each state's minimal feature set, and the complement relation between shapes.
Run: python org_frontier/studies/state_pattern_shapes/posthoc.py [--write]"""
import itertools, json, sys
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).parent
EPS = 1e-9
PERMS = list(itertools.permutations(range(4)))
FEATS = [(a, b) for a in range(4) for b in range(a + 1, 4)]
R = json.loads((HERE / "results" / "results.json").read_text())


def moved(c, p):
    new = [0] * 5
    for m in range(4):
        new[p[m]] = (c >> m) & 1
    new[4] = (c >> 4) & 1
    return sum(b << i for i, b in enumerate(new))


def fvec(p):
    return tuple(p[a] < p[b] for a, b in FEATS)


def min_set(v):
    for r in range(7):
        for S in itertools.combinations(range(6), r):
            m, ok = {}, True
            for p, val in zip(PERMS, v):
                if m.setdefault(tuple(fvec(p)[i] for i in S), val) != val:
                    ok = False
                    break
            if ok:
                return S


def gtype(S):
    deg = Counter()
    for i in S:
        a, b = FEATS[i]
        deg[a] += 1
        deg[b] += 1
    return f"{len(S)} edges, degrees {sorted(deg.values(), reverse=True)}"


by_shape, comp_found, vecs = defaultdict(Counter), 0, set()
shapes = Counter()
for cl in R["classes"]:
    for st in cl["states"]:
        T = tuple(t[0] for t in st["ties"])
        Bs = frozenset(t[0] for t in st["ties"] if t[2] > EPS)
        if len(set(T)) < 2 or not Bs:
            continue
        v = tuple(min(T, key=lambda c: moved(c, p)) in Bs for p in PERMS)
        S = min_set(v)
        by_shape[(sum(v), len(S))][gtype(S)] += 1
        shapes[(sum(v), len(S))] += 1
        vecs.add(v)
comp_vecs = sum(tuple(not x for x in v) in vecs for v in vecs)
out = dict(
    graph_types={f"{k[0]},{k[1]}": dict(c) for k, c in sorted(by_shape.items())},
    distinct_verdict_functions=len(vecs), functions_whose_complement_also_occurs=comp_vecs,
    shapes_whose_complement_shape_occurs=sorted(f"{s},{k}" for (s, k) in shapes if (24 - s, k) in shapes),
    shapes_whose_complement_shape_absent=sorted(f"{s},{k}" for (s, k) in shapes if (24 - s, k) not in shapes),
)
print(json.dumps(out, indent=1))
if "--write" in sys.argv:
    (HERE / "results" / "posthoc.json").write_text(json.dumps(out, indent=1))
