"""Post-hoc (not pre-registered): which classes combine in the networks with two or more non-constant states. Run: python org_frontier/studies/three_node_state_patterns/posthoc.py"""
import itertools, json
from pathlib import Path

HERE = Path(__file__).parent
PERMS = list(itertools.permutations(range(3)))
R = json.loads((HERE / "results" / "results.json").read_text())["records"]


def name(v):
    if len(set(v)) == 1:
        return None
    for a, b in itertools.permutations(range(3), 2):
        if all(v[i] == (p[a] < p[b]) for i, p in enumerate(PERMS)):
            return f"pair node{a} before node{b} ({sum(v)} of 6)"
    for a in range(3):
        for j in range(3):
            if all(v[i] == (p[a] == j) for i, p in enumerate(PERMS)):
                return f"position node{a} at {j} ({sum(v)} of 6)"
            if all(v[i] != (p[a] == j) for i, p in enumerate(PERMS)):
                return f"not-position node{a} at {j} ({sum(v)} of 6)"
    return "other"


for r in R:
    if r["effect_ties"] or len(set(r["verdict"])) < 2:
        continue
    nc = [name(s["v"]) for s in r["states"] if name(s["v"])]
    if len(nc) >= 2:
        print(r["seed"], r["k"], "verdict", sum(r["verdict"]), "of 6;", nc)
