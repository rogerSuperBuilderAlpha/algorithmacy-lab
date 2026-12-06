"""Post-hoc (not pre-registered): the same permutations as H3 on the #1154 test rows (where the single-column permutations looked null), and the stop table for 4 nodes. numpy only.
Run from the repo root: python org_frontier/studies/stop_position_matters/posthoc.py [--write]
"""
import json
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))
from org_frontier.studies.disagreement_predictor_v2 import laws as v2  # noqa: E402
from org_frontier.studies.stop_position_matters import laws  # noqa: E402

HERE = Path(__file__).parent
old = json.loads((ROOT / "org_frontier/studies/predictor_permutation_control/results/results.json").read_text())["rows"]
rows = [r for r in old if r["valid"] and r["stop"] is not None and r["pyphi_score"] < -1e-9 and r["n"] in (3, 4)]
X = np.array([v2.features(r["stop"], r["n_cuts"], r["n_reported"], r["n"], r["pyphi_score"]) for r in rows])
y = np.array([r["disagree"] for r in rows], bool)
pred = lambda M: (v2.INTERCEPT + M @ np.asarray(v2.COEF)) > 0
base = float((pred(X) == y).mean())
rng = np.random.default_rng(laws.PERM_SEED)


def drop(cols):
    a = []
    for _ in range(laws.N_PERM):
        Xp = X.copy()
        idx = rng.permutation(len(X))
        for c in cols:
            Xp[:, c] = X[idx, c]
        a.append(float((pred(Xp) == y).mean()))
    return 100 * (base - float(np.mean(a)))


out = dict(source="predictor_permutation_control rows (random 3- and 4-node, scored)", n=len(rows), v2_acc=base, corr_x1_x4=float(np.corrcoef(X[:, 0], X[:, 3])[0, 1]),
           drop_x1=drop([0]), drop_x4=drop([3]), drop_joint=drop([0, 3]), drop_score=drop([2]))
new = json.loads((HERE / "results" / "results.json").read_text())
s4 = laws.scored(new["rows4"])
t = {}
for nm, (lo, hi) in {"0": (0, 0), "1-5": (1, 5), "6-20": (6, 20), "21-60": (21, 60), "61+": (61, 10 ** 9)}.items():
    b = [r for r in s4 if lo <= r["stop"] <= hi]
    if b:
        t[nm] = dict(n=len(b), k1_share=float(np.mean([sum(1 for c in r["cut_scores"] if c <= 0) == 1 for r in b])), disagree_rate=float(np.mean([r["disagree"] for r in b])))
out["four_node_stop_table"] = t
print(json.dumps(out, indent=1))
if "--write" in sys.argv:
    (HERE / "results" / "posthoc.json").write_text(json.dumps(out, indent=1))
