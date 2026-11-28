"""Predictor v2 for "the full search finds a lower-scoring cut than PyPhi reports" (prediction side, no PyPhi call).

Background (`full_search_cut`, `disagreement_predictor`): PyPhi walks its list of cuts, stops at the first cut with phi <= 0 and reports the best cut it read; the full search reads every cut.
Only networks where PyPhi stopped can disagree. Rule R from PR #1132 had precision 92/92 but caught 92 of 303 disagreements (30%) and its accuracy was 64.6%.

Predictor v2 (a FIT, not derived): logistic regression fitted by `fit_v2.py` on the 677 stopped random networks of PR #1132 (the training set here; those networks are not in the test set).
Features, all read from PyPhi's reported cut: x1 = stop / n_cuts, x2 = N_reported / (n - 1), x3 = log10(-reported score), x4 = log10(stop + 1); predict "disagree" when
INTERCEPT + COEF . x > 0. Training accuracy 73.3%, 10-fold cross-validated 72.7% on that set (the share that disagree is 51.4%).
Control predictor: the same fit with the training labels shuffled (numpy seed 7); it must not predict the test labels.
"""
import math

import numpy as np

INTERCEPT = -5.186142605061104
COEF = (-5.389735809835255, 4.363637589429283, -0.8426338142216785, -1.192626506458213)
SHUF_INTERCEPT = 0.33500652010489096
SHUF_COEF = (-1.0715077202325607, 0.10317809292581773, 0.16230759075270762, 0.03216524806895783)

RANDOM_SEED = 20261202
RANDOM_COUNTS = {3: 400, 4: 400, 5: 150}
STRUCT_Q = (0.05, 0.15, 0.30)
PARITY_PQ = ((0.10, 0.10), (0.20, 0.30), (0.05, 0.40))  # (hub noise, people noise)
PARITY_SIZES = (3, 4, 5)  # nodes: 1 hub + 2, 3, 4 people
LINE_SIZES = (3, 4, 5)
PAIRS_SIZE = 4


def features(stop, n_cuts, n_reported, n, score):
    return [stop / n_cuts, n_reported / (n - 1), math.log10(-score), math.log10(stop + 1)]


def v2_predict(x):
    return INTERCEPT + float(np.dot(COEF, x)) > 0


def shuffled_predict(x):
    return SHUF_INTERCEPT + float(np.dot(SHUF_COEF, x)) > 0


def rule_r(n_reported, nmin):
    return n_reported >= 2 * nmin


def n_min(n):
    return n - 1


def random_cases():
    rng = np.random.default_rng(RANDOM_SEED)
    cases = []
    for n, count in RANDOM_COUNTS.items():
        for i in range(count):
            tpm = rng.uniform(0.02, 0.98, size=(2 ** n, n))
            state = tuple(int(v) for v in rng.integers(0, 2, size=n))
            cases.append(dict(family="random", n=n, i=i, tpm=tpm.round(6).tolist(), state=state))
    return cases


def _past(idx, n):
    return [(idx >> j) & 1 for j in range(n)]


def _with_states(family, n, tag, tpm):
    cases = []
    for sidx in range(2 ** n):
        state = tuple((sidx >> j) & 1 for j in range(n))
        cases.append(dict(family=family, n=n, tag=tag, i=sidx, tpm=tpm, state=state))
    return cases


def structured_cases():
    """Parity hub, line (no ring closure) and two disjoint pairs; every present state. Non-hub or non-threshold wiring; probabilities are P(node = 1 next)."""
    cases = []
    for n in PARITY_SIZES:  # node 0 = hub = parity of people (flipped w.p. p); each person copies the hub (flipped w.p. q)
        for p, q in PARITY_PQ:
            tpm = []
            for idx in range(2 ** n):
                past = _past(idx, n)
                par = sum(past[1:]) % 2
                row = [(1 - p) if par else p] + [(1 - q) if past[0] else q for _ in range(n - 1)]
                tpm.append(row)
            cases += _with_states("parity_hub", n, f"{p},{q}", tpm)
    for n in LINE_SIZES:  # node 0 copies itself, node i copies node i - 1 (no closing link)
        for q in STRUCT_Q:
            tpm = []
            for idx in range(2 ** n):
                past = _past(idx, n)
                tpm.append([(1 - q) if past[max(i - 1, 0) if i else 0] else q for i in range(n)])
            cases += _with_states("line", n, f"{q}", tpm)
    n = PAIRS_SIZE  # nodes (0,1) and (2,3): each copies its partner
    for q in STRUCT_Q:
        tpm = []
        for idx in range(2 ** n):
            past = _past(idx, n)
            tpm.append([(1 - q) if past[i ^ 1] else q for i in range(n)])
        cases += _with_states("pairs", n, f"{q}", tpm)
    return cases
