"""Post hoc (not pre-registered): whole Φ divided by the number of listeners, and against log2(4/3).

Run from the repo root after run.py --write: python org_frontier/studies/listeners_matching_own_rule/post_hoc.py
"""
import json
import math
from pathlib import Path

rows = json.loads(Path(__file__).with_name("results").joinpath("results.json").read_text())["rows"]
c = math.log2(4 / 3)
print(f"log2(4/3) = {c:.9f}")
ok = True
for r in sorted(rows, key=lambda r: (r["listener_rule"], r["m"])):
    per = r["whole_phi"] / r["m"]
    target = 1.0 if r["listener_rule"] == "AND" else c
    good = abs(per - target) < 1e-6
    ok &= good
    print(f"{r['listener_rule']}-rule listeners m={r['m']}: whole Φ = {r['whole_phi']:.9f}, per listener = {per:.9f}, "
          f"target {'1' if r['listener_rule'] == 'AND' else 'log2(4/3)'} = {target:.9f}: {'MATCH' if good else 'NO MATCH'}")
print("ALL MATCH" if ok else "NOT ALL MATCH")
