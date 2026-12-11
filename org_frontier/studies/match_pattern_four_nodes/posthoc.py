"""Post-hoc tabulation (labelled post hoc in FINDINGS): binding share by out-match profile and by matched edges.

Reads results/results.json; no PyPhi. Run: python org_frontier/studies/match_pattern_four_nodes/posthoc.py
"""
import json
from collections import Counter
from pathlib import Path

d = json.load(open(Path(__file__).with_name("results") / "results.json"))
rows = d["rows"]
b = lambda r: r["phi_some"] > 1e-9
print(f"scored forms: {len(rows)}; binding: {sum(map(b, rows))}")
by_zero = Counter((sum(1 for m in r["out_matches"] if m == 0), b(r)) for r in rows)
by_k = Counter((sum(r["out_matches"]), b(r)) for r in rows)
by_min = Counter((min(r["out_matches"]), b(r)) for r in rows)
table = lambda c: {str(k): dict(binds=c[(k, True)], fails=c[(k, False)]) for k in sorted({k for k, _ in c})}
print("by number of nodes with zero out-matches:", json.dumps(table(by_zero)))
print("by minimum out-matches:", json.dumps(table(by_min)))
print("by total matched edges:", json.dumps(table(by_k)))
(Path(__file__).with_name("results") / "posthoc.json").write_text(json.dumps(dict(
    by_zero_out_match_nodes=table(by_zero), by_min_out_matches=table(by_min), by_matched_edges=table(by_k)), indent=1) + "\n")
