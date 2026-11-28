"""Score hypotheses.md. Run from the repo root: python org_frontier/studies/flip_default_rest/score.py [--write]"""
import json, sys
from pathlib import Path

HERE = Path(__file__).parent
S = HERE.parent
R = json.loads((HERE / "results" / "results.json").read_text())
P = json.loads((S / "flip_default_pick" / "results" / "results.json").read_text())
rows = {r["profile"]: r for r in json.loads((S / "five_party_ties" / "results" / "results.json").read_text())["rows"]
        if r["group"] == "symmetric"}
flip = lambda p: "".join("1" if c == "0" else "0" for c in p)[::-1]
close = lambda a, b: abs(a - b) <= 1e-6
new = {t["profile"]: t for t in R["tables"]}
allt = {**{t["profile"]: t for t in P["tables"]}, **new}
out = dict(
    n_new=len(new),
    h1=sum(close(t["high"], rows[flip(p)]["phi"]) for p, t in new.items()),
    h2=sum(close(t["low"], rows[p]["phi"]) for p, t in new.items()),
    h3_effect_tie_profiles=sum(t["effect_ties"] for t in new.values()),
    h4_low_high_differ=sum(not close(t["low"], t["high"]) for t in new.values()),
    h5_n=len(allt),
    h5_low=sum(close(t["low"], rows[p]["phi"]) for p, t in allt.items()),
    h5_high=sum(close(t["high"], rows[flip(p)]["phi"]) for p, t in allt.items()),
    h6_seconds=R["seconds"],
    h1_failures=[p for p, t in new.items() if not close(t["high"], rows[flip(p)]["phi"])],
    h2_failures=[p for p, t in new.items() if not close(t["low"], rows[p]["phi"])],
    n_binding_new=sum(1 for t in new.values() if t["high"] > 1e-9 or t["low"] > 1e-9),
)
print(json.dumps(out, indent=1))
if "--write" in sys.argv:
    (HERE / "results" / "score.json").write_text(json.dumps(out, indent=1))
