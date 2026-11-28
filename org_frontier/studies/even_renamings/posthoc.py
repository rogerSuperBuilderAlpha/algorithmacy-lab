"""POST HOC (not pre-registered): which elements form the right stabilisers of the 26 sensitive classes?
Run from the repo root after run.py --write: python org_frontier/studies/even_renamings/posthoc.py
"""
import itertools, json
from collections import Counter
from pathlib import Path

HERE = Path(__file__).parent
PERMS = list(itertools.permutations(range(4)))
rows = json.loads((HERE / "results" / "results.json").read_text())["rows"]


def compose(p, g):
    return tuple(p[g[m]] for m in range(4))


def right_stab(B):
    Bp = {PERMS[k] for k in B}
    return [g for g in PERMS if {compose(p, g) for p in Bp} == Bp]


sens = [r for r in rows if 0 < r["size"] < 24]
elems = Counter()
for r in sens:
    for g in right_stab(r["binding"]):
        if g != (0, 1, 2, 3):
            elems[str(g)] += 1
# the element shared by all 26 (if any)
common = set(PERMS)
for r in sens:
    common &= set(right_stab(r["binding"]))
out = dict(nonidentity_right_stabiliser_elements=dict(sorted(elems.items())), shared_by_all_sensitive=[list(g) for g in sorted(common)],
           sensitive=len(sens))
(HERE / "results" / "posthoc.json").write_text(json.dumps(out, indent=1) + "\n")
print(json.dumps(out, indent=1))
