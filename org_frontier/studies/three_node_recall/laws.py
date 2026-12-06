"""Three-node recall of the "full search finds a lower cut" predictor. Features, constants and frozen models; no PyPhi call here.

Rows come from gen_data.py (3-node random networks: PyPhi's walk output plus all 22 cut scores). Scored = valid, PyPhi stopped, reported score < -1e-9.
M0 = predictor v2 unchanged (threshold: its linear score > 0, i.e. probability 0.5). M1 = the same four features refitted on the 3-node training set, predict when probability > THRESH.
M2 = M1's features plus eleven extra read-off features (see ext_features), same fit, predict when probability > THRESH. Coefficients are frozen in predictions.json by fit_models.py.
"""
import json
import math
from pathlib import Path

import numpy as np

from org_frontier.studies.disagreement_predictor_v2 import laws as v2

TRAIN_SEED, TRAIN_COUNT = 20261206, 4000
TEST_SEED, TEST_COUNT = 20261207, 2500
SCORE_EPS = 1e-9
THRESH = 0.4
PERM_SEED, N_PERM = 23, 10000
PLACEBO_SEED, N_PLACEBO = 29, 200
HERE = Path(__file__).parent


def scored(rows):
    return [r for r in rows if r.get("valid") and r["stop"] is not None and r["pyphi_score"] < -SCORE_EPS]


def base_features(r):
    return [r["stop"] / r["n_cuts"], r["n_reported"] / 2, math.log10(-r["pyphi_score"]), math.log10(r["stop"] + 1)]


def ext_features(r):
    """base four + log10(-score/min(II_c,II_e)), II_c, II_e, log10(min II), log10(-phi) (0 if phi >= 0), number of negative read cut scores, minimum read cut score, mean read cut score, the 9 cut-matrix bits, the 3 state bits."""
    cs = r["cut_scores"][: r["stop"] + 1]
    ii = min(r["ii_c"], r["ii_e"])
    cm = [int(c) for c in r["cut_matrix"]]
    st = [int(c) for c in r["state"]]
    return base_features(r) + [math.log10(-r["pyphi_score"] / ii), r["ii_c"], r["ii_e"], math.log10(ii), math.log10(-r["phi"]) if r["phi"] < 0 else 0.0,
                               sum(1 for c in cs if c < 0), min(cs), float(np.mean(cs))] + cm + st


def m0_predict(r):
    return bool(v2.v2_predict(v2.features(r["stop"], r["n_cuts"], r["n_reported"], 3, r["pyphi_score"])))


def load_models():
    return json.loads((HERE / "predictions.json").read_text())["models"]


def lin_predict(model, x):
    """model = dict(intercept, coef, cols); x is the full feature vector; returns probability."""
    z = model["intercept"] + float(np.dot(model["coef"], np.asarray(x)[model["cols"]]))
    return 1 / (1 + math.exp(-z))
