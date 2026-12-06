"""Post-hoc description of the 288 strongly connected non-binders (labelled post hoc in FINDINGS).

Reads results/results.json; no PyPhi. Run: python org_frontier/studies/three_node_orbits/posthoc.py
"""
import itertools
import json
import sys
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))
from org_frontier.studies.three_node_orbits.run import INS, ev, node_type, strongly_connected, tables  # noqa: E402

d = json.load(open(Path(__file__).with_name("results") / "results.json"))
by = {r["code"]: r for r in d["rows"]}
binds = lambda c: by[c]["phi_some"] > 1e-9
sc = [c for c in range(4096) if strongly_connected(c)]

xor_sc = [c for c in sc if any(node_type(m) == "xor" for m in tables(c))]
print(f"strongly connected forms with a parity (XOR-type) node: {len(xor_sc)}; binding: {sum(map(binds, xor_sc))}")
three_one = [c for c in sc if all(node_type(m) == "one-input" for m in tables(c))]
print(f"strongly connected forms of three one-input nodes: {len(three_one)}; binding: {sum(map(binds, three_one))}")


def special(m):
    vals = [ev(m, a, b) for a in (0, 1) for b in (0, 1)]
    for k, (a, b) in enumerate(itertools.product((0, 1), (0, 1))):
        if vals.count(vals[k]) == 1:
            return (a, b), vals[k]


# all-AND-type forms: edge j->i "matches" when j's special output equals the value i's rule waits for from j.
# Renaming a node's two values flips both sides, so the six match bits are unchanged by renaming.
all_and = [c for c in range(4096) if all(node_type(m) == "and" for m in tables(c))]
edges = [(0, 1), (0, 2), (1, 0), (1, 2), (2, 0), (2, 1)]
pat = defaultdict(set)
for c in all_and:
    sp = [special(m) for m in tables(c)]
    key = {}
    for i in range(3):
        (pa, pb), _ = sp[i]
        j, k = INS[i]
        key[(j, i)] = int(sp[j][1] == pa)
        key[(k, i)] = int(sp[k][1] == pb)
    pat[tuple(key[e] for e in edges)].add((binds(c), round(by[c]["phi_some"], 6)))
mixed = [k for k, v in pat.items() if len({b for b, _ in v}) > 1]
nb = sorted(k for k, v in pat.items() if not any(b for b, _ in v))
phis = Counter(p for v in pat.values() for b, p in v if b)
print(f"all-AND forms: {len(all_and)}; match patterns {len(pat)}; patterns with mixed verdicts {len(mixed)}")
print(f"patterns that never bind: {len(nb)}; bind: {len(pat) - len(nb)}; phi values by pattern: {dict(sorted(phis.items()))}")
by_ones = Counter((sum(k), any(b for b, _ in v)) for k, v in pat.items())
print("patterns by number of matching edges (ones, binds): ", dict(sorted(by_ones.items())))
(Path(__file__).with_name("results") / "posthoc.json").write_text(json.dumps(dict(
    xor_sc=len(xor_sc), xor_sc_binding=sum(map(binds, xor_sc)),
    three_one_input=len(three_one), three_one_input_binding=sum(map(binds, three_one)),
    all_and=len(all_and), match_patterns=len(pat), mixed_patterns=len(mixed),
    never_bind_patterns=[list(k) for k in nb], edges=edges,
    phi_by_pattern={"|".join(map(str, k)): sorted(p for b, p in v) for k, v in sorted(pat.items())}), indent=1) + "\n")
