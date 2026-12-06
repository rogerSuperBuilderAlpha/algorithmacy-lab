"""Post-hoc analysis of results/results.json (not pre-registered): permutation control, errors by size, structured families, networks without a scoreable reported cut.
Run from the repo root: python org_frontier/studies/disagreement_predictor_v2/posthoc.py (numpy only, no PyPhi).
"""
import collections
import json
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))
from org_frontier.studies.disagreement_predictor_v2 import laws  # noqa: E402
from org_frontier.studies.disagreement_predictor_v2.fit_v2 import features, fit, predict  # noqa: E402

HERE = Path(__file__).parent
rows = json.loads((HERE / "results" / "results.json").read_text())["rows"]
src = json.loads((ROOT / "org_frontier/studies/disagreement_predictor/results/results.json").read_text())["rows"]
tr = [x for x in src if x["family"] == "random" and x["stop"] is not None and x["valid"]]
X, y = [features(x) for x in tr], [bool(x["disagree"]) for x in tr]
st = [x for x in rows if "v2" in x and x["family"] == "random" and x["n"] in (3, 4)]
Xt = [laws.features(x["stop"], x["n_cuts"], x["n_reported"], x["n"], x["pyphi_score"]) for x in st]
yt = [x["disagree"] for x in st]
accs = []
for s in range(300):
    b, w = fit(X, y, shuffle_seed=1000 + s)
    accs.append(float(np.mean([predict(b, w, xx) == t for xx, t in zip(Xt, yt)])))
v2acc = float(np.mean([x["v2"] == x["disagree"] for x in st]))
out = dict(
    permutation=dict(fits=300, seeds="1000..1299", mean=float(np.mean(accs)), sd=float(np.std(accs)), p95=float(np.percentile(accs, 95)), min=min(accs), max=max(accs), n_at_least_v2=sum(a >= v2acc for a in accs), v2_accuracy=v2acc),
    errors_random_3_4=dict(false_negatives=sum(1 for x in st if x["disagree"] and not x["v2"]), false_positives=sum(1 for x in st if not x["disagree"] and x["v2"])),
    by_size={},
    unscored=collections.Counter(),
    structured={},
)
for n in (3, 4, 5):
    s = [x for x in rows if "v2" in x and x["family"] == "random" and x["n"] == n]
    d = sum(x["disagree"] for x in s)
    out["by_size"][n] = dict(stopped=len(s), disagree=d, caught=sum(x["v2"] and x["disagree"] for x in s), predicted=sum(x["v2"] for x in s))
for x in rows:
    if x["stop"] is not None and "v2" not in x:
        out["unscored"][f"{x['family']}{x['n']}"] += 1
out["unscored"] = dict(out["unscored"])
for fam in ("parity_hub", "line", "pairs"):
    s = [x for x in rows if x["family"] == fam]
    sc = [x for x in s if "v2" in x]
    out["structured"][fam] = dict(networks=len(s), stopped=sum(x["stop"] is not None for x in s), scored=len(sc), disagree=sum(x["disagree"] for x in sc), v2_correct=sum(x["v2"] == x["disagree"] for x in sc),
                                  always_disagree_correct=sum(x["disagree"] for x in sc))
out["float_noise_disagree"] = [dict(n=x["n"], tag=x["tag"], state=x["state"], pyphi_score=x["pyphi_score"], full_score=x["full_score"]) for x in rows if x["disagree"] and "v2" not in x]
(HERE / "results" / "posthoc.json").write_text(json.dumps(out, indent=1))
print(json.dumps(out, indent=1))
