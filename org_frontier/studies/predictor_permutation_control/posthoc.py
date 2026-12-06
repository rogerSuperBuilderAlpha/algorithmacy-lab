"""Post-hoc (not pre-registered): confidence intervals, pooling with #1145's test set, and one two-feature refit. numpy only.
Run from the repo root: python org_frontier/studies/predictor_permutation_control/posthoc.py [--write]
"""
import json
import math
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))
from org_frontier.studies.disagreement_predictor_v2.fit_v2 import features as train_features, fit  # noqa: E402
from org_frontier.studies.predictor_permutation_control import laws  # noqa: E402

HERE = Path(__file__).parent
rows = json.loads((HERE / "results" / "results.json").read_text())["rows"]
sc = [r for r in rows if r["valid"] and r["stop"] is not None and r["pyphi_score"] < -laws.SCORE_EPS]
for r in sc:
    r["x"] = laws.features(r["stop"], r["n_cuts"], r["n_reported"], r["n"], r["pyphi_score"])
    r["v2c"] = bool(laws.v2_predict(r["x"])) == r["disagree"]


def wilson(k, n, z=1.96):
    p = k / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return round(c - h, 4), round(c + h, 4)


out = {"by_size": {}}
for n in (3, 4, 5):
    s = [r for r in sc if r["n"] == n]
    k = sum(r["v2c"] for r in s)
    out["by_size"][str(n)] = dict(correct=k, of=len(s), acc=k / len(s), wilson95=wilson(k, len(s)))
s34 = [r for r in sc if r["n"] in (3, 4)]
k = sum(r["v2c"] for r in s34)
out["random_3_4"] = dict(correct=k, of=len(s34), acc=k / len(s34), wilson95=wilson(k, len(s34)))
k2, n2 = 436, 597  # #1145's H1 count (disagreement_predictor_v2 FINDINGS)
out["pooled_with_1145_random_3_4"] = dict(correct=k + k2, of=len(s34) + n2, acc=(k + k2) / (len(s34) + n2), wilson95=wilson(k + k2, len(s34) + n2))
src = [x for x in json.loads((ROOT / "org_frontier/studies/disagreement_predictor/results/results.json").read_text())["rows"] if x["family"] == "random" and x["stop"] is not None and x["valid"]]
Xtr, ytr = np.array([train_features(x) for x in src]), [bool(x["disagree"]) for x in src]
b, w = fit(Xtr[:, [1, 2]], ytr)  # one refit on features N_reported/(n-1) and log10(-score) only, the same fitting code
Xte = np.array([r["x"] for r in s34])[:, [1, 2]]
pred = (b + Xte @ np.asarray(w)) > 0
y = np.array([r["disagree"] for r in s34])
out["two_feature_refit"] = dict(intercept=float(b), coef=[float(v) for v in w], test_acc=float((pred == y).mean()), v2_acc=float(np.mean([r["v2c"] for r in s34])))
print(json.dumps(out, indent=1))
if "--write" in sys.argv:
    (HERE / "results" / "posthoc.json").write_text(json.dumps(out, indent=1))
