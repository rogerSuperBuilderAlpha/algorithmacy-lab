"""Score hypotheses.md from results/results.json. Run: python org_frontier/studies/odd_counts_three_nodes/score.py [--write]"""
import itertools, json, sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).parent
EPS = 1e-9
PERMS = list(itertools.permutations(range(3)))
R = json.loads((HERE / "results" / "results.json").read_text())


def pattern(v):
    for a, b in itertools.permutations(range(3), 2):
        if all(v[i] == (p[a] < p[b]) for i, p in enumerate(PERMS)):
            return "pair"
    top = lambda p: p.index(2)
    for c in range(3):
        if all(v[i] == (top(p) == c) for i, p in enumerate(PERMS)) or all(v[i] == (top(p) != c) for i, p in enumerate(PERMS)):
            return "top"
    return "other"


ok = [r for r in R["records"] if not r["effect_ties"]]
sens = []
for r in ok:
    v = [x > EPS for x in r["phi"]]
    if 0 < sum(v) < 6:
        sens.append(dict(k=r["k"], count=sum(v), pattern=pattern(v), vec=v))
cnt = Counter(s["count"] for s in sens)
pat = Counter((s["count"], s["pattern"]) for s in sens)
k3 = [s for s in sens if s["count"] == 3]
k24 = [s for s in sens if s["count"] in (2, 4)]
out = dict(
    n_networks=len(R["records"]), n_effect_tie_networks=len(R["records"]) - len(ok), n_sensitive=len(sens),
    count_distribution={str(k): v for k, v in sorted(cnt.items())},
    h1_in_2_3_4=sum(s["count"] in (2, 3, 4) for s in sens),
    h2_k3=len(k3),
    h3_k3_pair=sum(s["pattern"] == "pair" for s in k3), h3_n=len(k3),
    h4_k24_top=sum(s["pattern"] == "top" for s in k24), h4_n=len(k24),
    pattern_by_count={f"{c}:{p}": v for (c, p), v in sorted(pat.items())},
    other_networks=[s["k"] for s in sens if s["pattern"] == "other"],
    h7_mean_seconds_per_table=round(R["seconds_sum"] / len(R["records"]), 3),
)
print(json.dumps(out, indent=1))
if "--write" in sys.argv:
    (HERE / "results" / "score.json").write_text(json.dumps(out, indent=1))
