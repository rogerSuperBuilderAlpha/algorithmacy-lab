"""Fits predictor v2 on the 677 stopped random networks of `disagreement_predictor` (PR #1132, results/results.json). No PyPhi call.

Logistic regression, numpy only (Newton steps, L2 penalty 1.0 on the weights of standardised features, none on the intercept). Features (all read from the stored rows):
  x1 = stop / n_cuts, x2 = N_reported / (n - 1), x3 = log10(-reported score), x4 = log10(stop + 1).
Prints the raw-feature coefficients that go into laws.py, the training accuracy and a 10-fold cross-validated accuracy (fixed fold assignment: row index mod 10).
Run from the repo root: python org_frontier/studies/disagreement_predictor_v2/fit_v2.py
"""
import json
import math
from pathlib import Path

import numpy as np

SRC = Path(__file__).resolve().parents[1] / "disagreement_predictor" / "results" / "results.json"


def features(row):
    n = row["n"]
    return [row["stop"] / row["n_cuts"], row["n_reported"] / (n - 1), math.log10(-row["pyphi_score"]), math.log10(row["stop"] + 1)]


def fit(X, y, l2=1.0, shuffle_seed=None):
    X, y = np.asarray(X, float), np.asarray(y, float)
    if shuffle_seed is not None:
        y = np.random.default_rng(shuffle_seed).permutation(y)
    mu, sd = X.mean(0), X.std(0)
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
    b = w[0] - float((raw * mu).sum())
    return b, raw


def predict(b, raw, x):
    return b + float(np.dot(raw, x)) > 0


def main():
    rows = [r for r in json.loads(SRC.read_text())["rows"] if r["family"] == "random" and r["stop"] is not None and r["valid"]]
    X = [features(r) for r in rows]
    y = [bool(r["disagree"]) for r in rows]
    b, raw = fit(X, y)
    acc = sum(predict(b, raw, x) == t for x, t in zip(X, y)) / len(y)
    folds = np.arange(len(y)) % 10
    ok = 0
    for f in range(10):
        tr = [i for i in range(len(y)) if folds[i] != f]
        te = [i for i in range(len(y)) if folds[i] == f]
        bb, rr = fit([X[i] for i in tr], [y[i] for i in tr])
        ok += sum(predict(bb, rr, X[i]) == y[i] for i in te)
    print(f"n={len(y)} disagree_share={sum(y) / len(y):.4f}")
    print(f"intercept={float(b)!r}")
    print(f"coef={[float(v) for v in raw]!r}")
    print(f"train_accuracy={acc:.4f} cv10_accuracy={ok / len(y):.4f}")
    bs, rs = fit(X, y, shuffle_seed=7)
    print(f"shuffled_labels intercept={float(bs)!r} coef={[float(v) for v in rs]!r}")


if __name__ == "__main__":
    main()
