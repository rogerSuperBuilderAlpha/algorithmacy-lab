"""Fits M1 and M2 on the 3-node training set (results/train.json, seed 20261206) and writes models.json (no PyPhi call).
Same numpy logistic regression as disagreement_predictor_v2/fit_v2.py (L2 1.0 on standardised features). Columns with zero variance in training are dropped.
Also prints 10-fold cross-validated accuracy, recall and precision at THRESH (fixed folds: row index mod 10) for M0, M1, M2 and M1 at 0.5.
Run from the repo root: python org_frontier/studies/three_node_recall/fit_models.py
"""
import json
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))
from org_frontier.studies.disagreement_predictor_v2.fit_v2 import fit  # noqa: E402
from org_frontier.studies.three_node_recall import laws  # noqa: E402

HERE = Path(__file__).parent


def fit_cols(X, y, cols):
    b, w = fit(X[:, cols], y)
    return dict(intercept=float(b), coef=[float(v) for v in w], cols=list(cols))


def metrics(p, y):
    p, y = np.asarray(p, bool), np.asarray(y, bool)
    tp = int((p & y).sum())
    return dict(acc=round(float((p == y).mean()), 4), recall=round(tp / int(y.sum()), 4), precision=round(tp / max(1, int(p.sum())), 4), predicted=int(p.sum()), disagree=int(y.sum()), n=len(y))


def main():
    rows = laws.scored(json.loads((HERE / "results" / "train.json").read_text())["rows"])
    y = np.array([r["disagree"] for r in rows], bool)
    Xb = np.array([laws.base_features(r) for r in rows])
    Xe = np.array([laws.ext_features(r) for r in rows])
    cols_b = [0, 1, 2, 3]
    cols_e = [j for j in range(Xe.shape[1]) if Xe[:, j].std() > 0]
    out = dict(train=dict(n=len(rows), disagree=int(y.sum())), thresh=laws.THRESH)
    out["M1"] = fit_cols(Xe, y, cols_b)
    out["M2"] = fit_cols(Xe, y, cols_e)
    out["cv"] = {}
    folds = np.arange(len(y)) % 10
    for name, X, cols in (("M1", Xe, cols_b), ("M2", Xe, cols_e)):
        pr = np.zeros(len(y))
        for f in range(10):
            tr, te = folds != f, folds == f
            b, w = fit(X[tr][:, cols], y[tr])
            pr[te] = 1 / (1 + np.exp(-(b + X[te][:, cols] @ np.asarray(w))))
        out["cv"][name] = metrics(pr > laws.THRESH, y)
        if name == "M1":
            out["cv"]["M1_at_0.5"] = metrics(pr > 0.5, y)
    out["cv"]["M0"] = metrics([laws.m0_predict(r) for r in rows], y)  # not refitted: plain accuracy on the training rows
    out["in_sample"] = {k: metrics([laws.lin_predict(out[k], Xe[i]) > laws.THRESH for i in range(len(y))], y) for k in ("M1", "M2")}
    (HERE / "models.json").write_text(json.dumps(out, indent=1))
    print(json.dumps({k: out[k] for k in ("train", "cv", "in_sample")}, indent=1))
    print("M1", out["M1"])
    print("M2 cols", cols_e)


if __name__ == "__main__":
    main()
