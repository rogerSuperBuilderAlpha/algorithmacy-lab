"""POST HOC (written after seeing score.json): where the flip pairs differ in default phi, and the extra non-binders.
Run from the repo root: python org_frontier/studies/five_count_profiles/posthoc.py [--write]"""
import json, sys
from pathlib import Path

HERE = Path(__file__).parent
rows = {r["profile"]: r for r in json.loads((HERE.parent / "five_party_ties" / "results" / "results.json").read_text())["rows"]
        if r["group"] == "symmetric"}
EPS = 1e-9
flip = lambda p: "".join("1" if c == "0" else "0" for c in p)[::-1]
diff = sorted(p for p in rows if abs(rows[p]["phi"] - rows[flip(p)]["phi"]) > 1e-6)
tie_dep = sorted(p for p, r in rows.items() if r["tie_dependent"])
out = dict(
    default_differs=diff, n_default_differs=len(diff),
    differs_all_tie_dependent=all(rows[p]["tie_dependent"] and rows[flip(p)]["tie_dependent"] for p in diff),
    n_tie_dependent=len(tie_dep),
    tie_dependent_whose_flip_differs=sum(1 for p in tie_dep if p in diff),
    binds_by_default_pairs=[(p, flip(p), rows[p]["phi"] > EPS, rows[flip(p)]["phi"] > EPS) for p in diff if p < flip(p)],
    nonbinders_outside_M={p: dict(flip=flip(p), phi_max=rows[p]["phi_tie_max"], phi=rows[p]["phi"]) for p in ["001011", "001100", "110011", "110100"]},
    binders_phi_values=sorted({round(r["phi_tie_max"], 6) for r in rows.values() if r["phi_tie_max"] > EPS}),
    nonbinders_are_tie_dependent=sum(1 for p, r in rows.items() if r["phi_tie_max"] <= EPS and r["tie_dependent"]),
)
print(json.dumps(out, indent=1))
if "--write" in sys.argv:
    (HERE / "results" / "posthoc.json").write_text(json.dumps(out, indent=1))
