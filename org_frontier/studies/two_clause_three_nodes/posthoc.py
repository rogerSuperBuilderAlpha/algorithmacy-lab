"""Post-hoc summary of the 48 overlapping-support states (not pre-registered)."""
import json
from collections import Counter
from pathlib import Path

HERE = Path(__file__).parent
data = json.loads((HERE / "results" / "results.json").read_text())
types = Counter()
fail = ok_overlap = 0
for rec in data["records"]:
    if rec["effect_ties"]:
        continue
    for st in rec["states"]:
        types[{0: "empty", 1: "single", 2: "vee"}.get(st["n_edges"], "other")] += 1
        if st["disjoint"]:
            continue
        if st["edges_eq"]:
            ok_overlap += 1
        else:
            fail += 1
print(json.dumps(dict(graph_types=dict(types), overlap_ok=ok_overlap, overlap_fail=fail), indent=2))
