"""Post-hoc (not pre-registered): widen the "top" pattern to any single node's position. Run: python org_frontier/studies/odd_counts_three_nodes/posthoc.py"""
import itertools, json
from collections import Counter
from pathlib import Path

HERE = Path(__file__).parent
R = json.loads((HERE / "results" / "results.json").read_text())["records"]
P = list(itertools.permutations(range(3)))
c = Counter()
for r in R:
    v = [x > 1e-9 for x in r["phi"]]
    k = sum(v)
    if not 0 < k < 6:
        continue
    pos = any(all(v[i] == (p[a] == j) for i, p in enumerate(P)) or all(v[i] != (p[a] == j) for i, p in enumerate(P))
              for a in range(3) for j in range(3))
    pair = any(all(v[i] == (p[a] < p[b]) for i, p in enumerate(P)) for a, b in itertools.permutations(range(3), 2))
    c[(k, "pair" if pair else "position" if pos else "other")] += 1
print({f"{k}:{n}": v for (k, n), v in sorted(c.items())})
