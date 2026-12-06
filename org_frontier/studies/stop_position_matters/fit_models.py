"""Fits the frozen models A, B (3 and 4 nodes) and C (3 nodes) and writes models.json. No PyPhi call. Run from the repo root: python org_frontier/studies/stop_position_matters/fit_models.py"""
import json
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))
from org_frontier.studies.stop_position_matters import laws  # noqa: E402

HERE = Path(__file__).parent


def fit(X, y, l2=1.0):
    """Same as disagreement_predictor_v2/fit_v2.py `fit` (Newton steps, L2 1.0 on standardised features, none on the intercept), with zero-variance columns left unscaled."""
    X, y = np.asarray(X, float), np.asarray(y, float)
    mu, sd = X.mean(0), X.std(0)
    sd = np.where(sd == 0, 1.0, sd)
    Z = np.hstack([np.ones((len(X), 1)), (X - mu) / sd])
    w = np.zeros(Z.shape[1])
    pen = np.eye(len(w)) * l2
    pen[0, 0] = 0
    for _ in range(50):
        p = 1 / (1 + np.exp(-Z @ w))
        g = Z.T @ (p - y) + pen @ w
        H = (Z * (p * (1 - p))[:, None]).T @ Z + pen
        w = w - np.linalg.solve(H, g)
    raw = w[1:] / sd
    return w[0] - float((raw * mu).sum()), raw


def fit_cols(X, y, cols):
    b, w = fit(X[:, cols], y)
    return dict(intercept=float(b), coef=[float(v) for v in w], cols=list(cols))


def cv_acc(X, y, cols, folds_mod=10):
    folds = np.arange(len(y)) % folds_mod
    ok = 0
    for f in range(folds_mod):
        tr, te = folds != f, folds == f
        b, w = fit(X[tr][:, cols], y[tr])
        ok += int(((b + X[te][:, cols] @ np.asarray(w) > 0) == y[te]).sum())
    return round(ok / len(y), 4)


def main():
    t3, t4 = laws.training_rows()
    out = dict(train=dict(n3=len(t3), n4=len(t4)), models={}, cv={})
    y3 = np.array([r["disagree"] for r in t3], bool)
    y4 = np.array([r["disagree"] for r in t4], bool)
    X3b = np.array([laws.feat_b(r) for r in t3])
    X4b = np.array([laws.feat_b(r) for r in t4])
    X3c = np.array([laws.feat_c(r) for r in t3])
    cols_c = [j for j in range(X3c.shape[1]) if X3c[:, j].std() > 0]
    out["models"]["A3"] = fit_cols(X3b, y3, [0, 1])
    out["models"]["B3"] = fit_cols(X3b, y3, [0, 1, 2, 3])
    out["models"]["C3"] = fit_cols(X3c, y3, cols_c)
    out["models"]["A4"] = fit_cols(X4b, y4, [0, 1])
    out["models"]["B4"] = fit_cols(X4b, y4, [0, 1, 2, 3])
    out["cv"] = dict(A3=cv_acc(X3b, y3, [0, 1]), B3=cv_acc(X3b, y3, [0, 1, 2, 3]), C3=cv_acc(X3c, y3, cols_c), A4=cv_acc(X4b, y4, [0, 1]), B4=cv_acc(X4b, y4, [0, 1, 2, 3]))
    (HERE / "models.json").write_text(json.dumps(out, indent=1))
    print(json.dumps(dict(train=out["train"], cv=out["cv"])))


if __name__ == "__main__":
    main()
