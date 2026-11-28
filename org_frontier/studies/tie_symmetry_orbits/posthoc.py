"""Post-hoc tabulation from results/results.json (found after H1-H5 were scored; descriptions, not tests).

Run from the repo root: python org_frontier/studies/tie_symmetry_orbits/posthoc.py [--write]
"""
import json, sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).parent
E = 1e-9
R = json.loads((HERE / "results" / "results.json").read_text())["rows"]


def best(r):
    return max(r["states"], key=lambda s: (max(s["phis"]), -s["n_pairs"]))


out = {}
for name, rows in (("binds_every", [r for r in R if r["binds_every"]]), ("some_not_every", [r for r in R if not r["binds_every"]])):
    bs = [best(r) for r in rows]
    out[name] = dict(
        classes=len(rows),
        by_group_order=dict(sorted(Counter(r["group_order"] for r in rows).items())),
        classes_with_a_single_orbit_state=sum(any(s["n_orbits"] == 1 and s["n_pairs"] > 1 for s in r["states"]) for r in rows),
        classes_with_an_untied_state=sum(any(s["n_pairs"] == 1 for s in r["states"]) for r in rows),
        best_state_orbits=dict(sorted(Counter(s["n_orbits"] for s in bs).items())),
        best_state_distinct_phi=dict(sorted(Counter(len(set(s["phis"])) for s in bs).items())),
        best_state_single_orbit=sum(s["n_orbits"] == 1 for s in bs),
        value_tie_dependent_at_best_state=sum(len(set(s["phis"])) > 1 for s in bs),
        states_total=sum(len(r["states"]) for r in rows),
        pairs_total=sum(s["n_pairs"] for r in rows for s in r["states"]),
        orbits_total=sum(s["n_orbits"] for r in rows for s in r["states"]),
    )
tp = sum(s["n_pairs"] for r in R for s in r["states"])
to = sum(s["n_orbits"] for r in R for s in r["states"])
out["all"] = dict(classes=len(R), pairs=tp, orbits=to, reduction=round(1 - to / tp, 6),
                  violations=sum(s["n_violations"] for r in R for s in r["states"]),
                  by_group_order=dict(sorted(Counter(r["group_order"] for r in R).items())))
if "--write" in sys.argv:
    (HERE / "results" / "posthoc.json").write_text(json.dumps(out, indent=1) + "\n")
print(json.dumps(out))
