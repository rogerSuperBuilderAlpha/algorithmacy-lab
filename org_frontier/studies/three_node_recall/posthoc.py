"""Post-hoc (not pre-registered): paired comparison of M1 with M0 and M1 at other thresholds, on the stored test rows. numpy only.
Run from the repo root: python org_frontier/studies/three_node_recall/posthoc.py [--write]
"""
import json
import math
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))
from org_frontier.studies.three_node_recall import laws  # noqa: E402

HERE = Path(__file__).parent
rows = laws.scored(json.loads((HERE / "results" / "results.json").read_text())["rows"])
mod = laws.load_models()
y = np.array([r["disagree"] for r in rows], bool)
Xe = np.array([laws.ext_features(r) for r in rows])
pr1 = np.array([laws.lin_predict(mod["M1"], x) for x in Xe])
p0 = np.array([laws.m0_predict(r) for r in rows], bool)
p1 = pr1 > laws.THRESH
b = int(((p1 == y) & (p0 != y)).sum())  # M1 right, M0 wrong
c = int(((p1 != y) & (p0 == y)).sum())  # M0 right, M1 wrong
nn = b + c
pval = min(1.0, 2 * sum(math.comb(nn, i) for i in range(0, min(b, c) + 1)) / 2 ** nn)
out = dict(mcnemar=dict(m1_right_m0_wrong=b, m0_right_m1_wrong=c, exact_two_sided_p=pval))
sweep = {}
for t in (0.5, 0.45, 0.4, 0.35, 0.3):
    p = pr1 > t
    tp = int((p & y).sum())
    sweep[str(t)] = dict(acc=float((p == y).mean()), recall=tp / int(y.sum()), precision=tp / max(1, int(p.sum())), predicted=int(p.sum()))
out["m1_threshold_sweep_on_test"] = sweep
by = {}
for lo, hi in ((0, 0), (1, 2), (3, 6), (7, 21)):
    idx = [i for i, r in enumerate(rows) if lo <= r["stop"] <= hi]
    yy = y[idx]
    by[f"stop {lo}-{hi}"] = dict(n=len(idx), disagree=int(yy.sum()), m0_correct=int((p0[idx] == yy).sum()), m1_correct=int((p1[idx] == yy).sum()))
out["by_stop_position"] = by
print(json.dumps(out, indent=1))
if "--write" in sys.argv:
    (HERE / "results" / "posthoc.json").write_text(json.dumps(out, indent=1))
