"""Post-hoc clause counts (the pre-registered scores are in results/score.json)."""
import json
from collections import Counter
from pathlib import Path

HERE = Path(__file__).parent
data = json.loads((HERE / "results" / "results.json").read_text())
clauses, types = Counter(), Counter()
for rec in data["records"]:
    if rec["effect_ties"]:
        continue
    for st in rec["states"]:
        clauses[st["clause"]] += 1
        types[{0: "empty", 1: "single", 2: "vee"}.get(st["n_edges"], "other")] += 1
print(json.dumps(dict(clauses=dict(clauses), graph_types=dict(types)), indent=2))
