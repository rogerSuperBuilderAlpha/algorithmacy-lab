"""Stop position and disagreement: features, constants and frozen models. No PyPhi call here.

Setting: PyPhi walks a fixed list of cuts and stops at the first with phi <= 0 (new_big_phi/__init__.py 380-392); it reports the lowest-scoring cut it read. All earlier cuts score above 0, so
the reported cut IS the cut it stopped at (F1). "Disagree" = the full search finds a lower key. Scored = PyPhi stopped and reported score < -1e-9.
Models (frozen in predictions.json by fit_models.py; the same numpy logistic regression as disagreement_predictor_v2/fit_v2.py):
  A = [N_reported/(n-1), log10(-score)]            (no stop information)
  B = A + [stop/n_cuts, log10(stop+1)]              (v2's four features)
  C = A + one-hot(stop position)                    (3 nodes only; identity of the stopped cut)
A and B are fitted per size: 3 nodes on the 2,820 scored 3-node rows of three_node_recall/results/train.json; 4 nodes on the 4-node scored rows of disagreement_predictor (#1132) and
disagreement_predictor_v2 (#1145) results (605 rows).
"""
import json
import math
from pathlib import Path

import numpy as np

SCORE_EPS = 1e-9
SEEDS = dict(test3=20261208, test4=20261209)
COUNTS = dict(test3=3000, test4=800)
PERM_SEED, N_PERM = 31, 200
HERE = Path(__file__).parent
ROOT = Path(__file__).resolve().parents[3]
STUDIES = ROOT / "org_frontier" / "studies"


def scored(rows):
    return [r for r in rows if r.get("valid") and r["stop"] is not None and r["pyphi_score"] < -SCORE_EPS]


def feat_a(r):
    return [r["n_reported"] / (r["n"] - 1), math.log10(-r["pyphi_score"])]


def feat_b(r):
    return feat_a(r) + [r["stop"] / r["n_cuts"], math.log10(r["stop"] + 1)]


def feat_c(r, n_pos=22):
    oh = [0.0] * n_pos
    oh[r["stop"]] = 1.0
    return feat_a(r) + oh


def lin_prob(model, x):
    z = model["intercept"] + float(np.dot(model["coef"], np.asarray(x)[model["cols"]]))
    return 1 / (1 + math.exp(-z))


def load_models():
    return json.loads((HERE / "predictions.json").read_text())["models"]


def training_rows():
    t3 = scored(json.loads((STUDIES / "three_node_recall/results/train.json").read_text())["rows"])
    for r in t3:
        r["n"] = 3
    t4 = []
    for p in ("disagreement_predictor/results/results.json", "disagreement_predictor_v2/results/results.json"):
        t4 += [r for r in json.loads((STUDIES / p).read_text())["rows"] if r["family"] == "random" and r["n"] == 4 and r.get("valid") and r["stop"] is not None and r["pyphi_score"] < -SCORE_EPS]
    return t3, t4
