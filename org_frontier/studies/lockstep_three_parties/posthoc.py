"""Post-hoc tabulation (labelled post hoc in FINDINGS): which commits bind, and at what Φ.

Reads results/results.json; no PyPhi. Run: python org_frontier/studies/lockstep_three_parties/posthoc.py
"""
import itertools
import json
from collections import Counter
from pathlib import Path

d = json.load(open(Path(__file__).with_name("results") / "results.json"))
INS = list(itertools.product((0, 1), repeat=3))
COUNT_REPS = [(0, 0, 0), (1, 0, 0), (1, 1, 0), (1, 1, 1)]
rows = d["rows"]
full = []
for r in rows:
    if r["klass"] == "full":
        h = dict(zip(INS, r["h"]))
        full.append(dict(by_count=[h[x] for x in COUNT_REPS], phi_some=r["phi_some"], phi_every=r["phi_every"]))
fails = [f["by_count"] for f in full if f["phi_some"] <= 1e-9]
print("full-symmetric commits that factor (value of h when 0, 1, 2, 3 inputs are 1):", fails)
phis = Counter(round(r["phi_some"], 6) for r in rows if r["phi_some"] > 1e-9)
print("Φ (some tie choice) of binding commits:", dict(sorted(phis.items())))
pair = [r for r in rows if r["klass"] == "pair"]
pc = Counter((round(r["phi_some"], 6), round(r["phi_every"], 6)) for r in pair)
print("pair-only commits by (Φ some, Φ every):", {str(k): v for k, v in sorted(pc.items())})
(Path(__file__).with_name("results") / "posthoc.json").write_text(json.dumps(dict(
    full_symmetric_failures_by_count=fails, binding_phi_values={str(k): v for k, v in sorted(phis.items())},
    pair_only_by_phi_some_every={str(k): v for k, v in sorted(pc.items())}, full_symmetric=full), indent=1) + "\n")
