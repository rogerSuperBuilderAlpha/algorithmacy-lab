"""Score hypotheses.md from results/results.json. Run: python org_frontier/studies/state_pattern_shapes/score.py [--write]"""
import itertools, json, sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).parent
EPS = 1e-9
PERMS = list(itertools.permutations(range(4)))
ID = (0, 1, 2, 3)
FEATS = [(a, b) for a in range(4) for b in range(a + 1, 4)]
SHAPES = {(0, 0), (24, 0), (4, 4), (6, 3), (8, 2), (10, 3), (12, 1), (12, 4), (14, 3)}
R = json.loads((HERE / "results" / "results.json").read_text())


def moved(c, p):
    bits = [(c >> i) & 1 for i in range(5)]
    new = [0] * 5
    for m in range(4):
        new[p[m]] = bits[m]
    new[4] = bits[4]
    return sum(b << i for i, b in enumerate(new))


def compose(p, g):
    return tuple(p[g[m]] for m in range(4))


def fvec(p):
    return tuple(p[a] < p[b] for a, b in FEATS)


def min_sets(v):
    for r in range(7):
        out = []
        for S in itertools.combinations(range(6), r):
            m, ok = {}, True
            for p, val in zip(PERMS, v):
                if m.setdefault(tuple(fvec(p)[i] for i in S), val) != val:
                    ok = False
                    break
            if ok:
                out.append(S)
        if out:
            return out


shape_count, in_scope, unique, max_size = Counter(), 0, 0, 0
non_unique, over4 = [], []
n_sens, pair_checks, pair_ok, set_ok, set_checks = 0, 0, 0, 0, 0
bad_inv, bad_set = [], []
for cl in R["classes"]:
    if cl["effect_ties"]:
        continue
    fam = []
    for st in cl["states"]:
        T = tuple(t[0] for t in st["ties"])
        Bs = frozenset(t[0] for t in st["ties"] if t[2] > EPS)
        fam.append((T, Bs))
    B = set()
    for k, p in enumerate(PERMS):
        if any(min(T, key=lambda c: moved(c, p)) in Bs for T, Bs in fam):
            B.add(k)
    states = []
    for T, Bs in fam:
        if len(set(T)) < 2 or not Bs:
            continue
        v = [min(T, key=lambda c: moved(c, p)) in Bs for p in PERMS]
        ms = min_sets(v)
        states.append((v, ms))
        in_scope += 1
        unique += len(ms) == 1
        if len(ms) != 1:
            non_unique.append(cl["rep"])
        sz = len(ms[0])
        max_size = max(max_size, sz)
        if sz > 4:
            over4.append(cl["rep"])
        shape_count[(sum(v), sz)] += 1
    if not (0 < len(B) < 24):
        continue
    n_sens += 1
    Bp = {PERMS[k] for k in B}
    for g in PERMS:
        if g == ID or {compose(p, g) for p in Bp} != Bp:
            continue
        pair_checks += 1
        ok_inv = all(v[i] == v[PERMS.index(compose(p, g))] for v, _ in states for i, p in enumerate(PERMS))
        pair_ok += ok_inv
        if not ok_inv:
            bad_inv.append((cl["rep"], g))
        images = all({tuple(sorted((g[a], g[b]))) for a, b in (FEATS[i] for i in ms[0])} == {FEATS[i] for i in ms[0]} for _, ms in states)
        set_checks += 1
        set_ok += images
        if not images:
            bad_set.append((cl["rep"], g))
n_shape = sum(c for s, c in shape_count.items() if s in SHAPES)
out = dict(
    classes=len(R["classes"]), effect_tie_classes=sum(c["effect_ties"] for c in R["classes"]),
    states_in_scope=in_scope,
    h1_unique=unique, h1_not_unique_classes=sorted(set(non_unique)),
    h2_max_size=max_size, h2_over4_classes=sorted(set(over4)),
    h3_in_nine_shapes=n_shape, h3_share=round(n_shape / in_scope, 4) if in_scope else None,
    shape_counts={f"{s[0]},{s[1]}": c for s, c in sorted(shape_count.items())},
    h4_sensitive_classes=n_sens,
    h5_pairs=pair_checks, h5_state_invariant=pair_ok, h5_failures=bad_inv[:5],
    h6_pairs=set_checks, h6_set_mapped=set_ok, h6_failures=bad_set[:5],
    h7_effect_tie_classes=sum(c["effect_ties"] for c in R["classes"]),
    h8_mean_seconds=round(sum(c["seconds"] for c in R["classes"]) / len(R["classes"]), 2),
    seconds_sum=round(R["seconds_sum"]),
)
print(json.dumps(out, indent=1))
if "--write" in sys.argv:
    (HERE / "results" / "score.json").write_text(json.dumps(out, indent=1))
