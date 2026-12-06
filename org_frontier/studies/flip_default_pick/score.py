"""Score hypotheses.md from results/results.json and the stored five_party_ties rows. Run from the repo root:
python org_frontier/studies/flip_default_pick/score.py [--write]"""
import json, sys
from pathlib import Path

HERE = Path(__file__).parent
R = json.loads((HERE / "results" / "results.json").read_text())
rows = {r["profile"]: r for r in json.loads((HERE.parent / "five_party_ties" / "results" / "results.json").read_text())["rows"]
        if r["group"] == "symmetric"}
flip = lambda p: "".join("1" if c == "0" else "0" for c in p)[::-1]
T = {t["profile"]: t for t in R["tables"]}
close = lambda a, b: abs(a - b) <= 1e-6
d, c = R["differing"], R["controls"]
out = dict(
    h1=sum(close(T[p]["high"], rows[flip(p)]["phi"]) for p in d), n_diff=len(d),
    h2=sum(close(T[p]["high"], rows[flip(p)]["phi"]) for p in c), n_ctrl=len(c),
    h3=sum(close(T[p]["low"], rows[p]["phi"]) for p in d + c), n_all=len(d + c),
    h4_effect_tie_profiles=sum(T[p]["effect_ties"] for p in d + c),
    h5_diff_low_high_differ=sum(not close(T[p]["low"], T[p]["high"]) for p in d),
    h5_ctrl_low_high_differ=sum(not close(T[p]["low"], T[p]["high"]) for p in c),
    h6_seconds=R["seconds"],
    h1_failures=[p for p in d if not close(T[p]["high"], rows[flip(p)]["phi"])],
    h2_failures=[p for p in c if not close(T[p]["high"], rows[flip(p)]["phi"])],
    h3_failures=[p for p in d + c if not close(T[p]["low"], rows[p]["phi"])],
)
print(json.dumps(out, indent=1))
if "--write" in sys.argv:
    (HERE / "results" / "score.json").write_text(json.dumps(out, indent=1))
