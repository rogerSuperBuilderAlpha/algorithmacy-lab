"""Scores H1-H7 and tabulates extra descriptions from results/results.json.

Run from the repo root: python org_frontier/studies/default_tie_rule/posthoc.py [--write]
Everything under "scored" is what hypotheses.md predicted; everything under "post_hoc" was added after scoring.
"""
import json, sys
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).parent
E = 1e-9
res = json.loads((HERE / "results" / "results.json").read_text())
A = [s for r in res["part_a"] for s in r["states"]]
B = res["part_b"]
by = defaultdict(list)
for r in B:
    by[r["rep"]].append(r)
mixed = [rep for rep, rs in by.items() if 0 < sum(r["phi_default"] > E for r in rs) < len(rs)]
scored = dict(
    classes=len(res["part_a"]), states=len(A), classes_b=len(by), tables_b=len(B),
    cause_default_is_first=sum(s["cause_is_first"] for s in A), effect_default_is_first=sum(s["effect_is_first"] for s in A),
    cause_default_in_ties=sum(s["cause_in_ties"] for s in A), effect_default_in_ties=sum(s["effect_in_ties"] for s in A),
    cause_default_is_min_index=sum(s["cause_is_min_index"] for s in A), effect_default_is_min_index=sum(s["effect_is_min_index"] for s in A),
    cause_ties_ascending=sum(s["cause_ties_ascending"] for s in A), effect_ties_ascending=sum(s["effect_ties_ascending"] for s in A),
    phi_some_constant_classes=sum(max(r["phi_some"] for r in rs) - min(r["phi_some"] for r in rs) < E for rs in by.values()),
    phi_every_constant_classes=sum(max(r["phi_every"] for r in rs) - min(r["phi_every"] for r in rs) < E for rs in by.values()),
    default_verdict_mixed_classes=len(mixed),
    default_binds_tables=sum(r["phi_default"] > E for r in B),
    default_binds_share=round(sum(r["phi_default"] > E for r in B) / len(B), 6),
)
post = dict(
    default_binds_per_class=dict(sorted(Counter(sum(r["phi_default"] > E for r in rs) for rs in by.values()).items())),
    tied_effect_states=sum(s["n_effect"] > 1 for s in A), tied_cause_states=sum(s["n_cause"] > 1 for s in A),
    phi_some_tables_binding=sum(r["phi_some"] > E for r in B),
    phi_default_values=sorted({round(r["phi_default"], 6) for r in B})[:12],
    default_phi_above_some=sum(r["phi_default"] > r["phi_some"] + E for r in B),
)
out = dict(scored=scored, post_hoc=post)
if "--write" in sys.argv:
    (HERE / "results" / "posthoc.json").write_text(json.dumps(out, indent=1) + "\n")
print(json.dumps(out))
